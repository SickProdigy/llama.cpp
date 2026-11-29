"""Optional, source-pinned rejection of action-shaped compression output.

This is a narrow format check, not a factual-summary validator. It neither
dispatches tools nor changes the role-typed input to the existing compressor.
"""
import functools
import hashlib
import json
import re
import threading
from pathlib import Path

VERSION = "0.1.2"
SUPPORTED_SOURCE_SHA256 = "498871a5b8c0f3a8b53c2547fb25867f32357c62d8dbf81fdd3c0f17275f065f"
_MARKER = "_hermes_compression_guard_version"
_ORIGINAL = "_hermes_compression_guard_original"
_CODE = "_hermes_compression_guard_code"
_LOCK = threading.Lock()
_FENCE = re.compile(r"\A```[\w-]*[ \t]*\n(.*)\n```\Z", re.DOTALL)
_OPENERS = (
    (re.compile(r"<tool_call(?:\s[^>]*)?>", re.IGNORECASE), "</tool_call>"),
    (re.compile(r"<function_call(?:\s[^>]*)?>", re.IGNORECASE), "</function_call>"),
    (re.compile(r"<function=[\w.:-]+>", re.IGNORECASE), "</function>"),
)
_XML_CALL_BLOCK = re.compile(
    r"<tool_call(?:\s[^>]*)?>.*?</tool_call>"
    r"|<function_call(?:\s[^>]*)?>.*?</function_call>"
    r"|<function=[\w.:-]+>.*?</function>", re.IGNORECASE | re.DOTALL,
)


class MalformedCompressionSummary(RuntimeError):
    """Existing native failure handling must handle this; no payload in errors."""


def _only_xml_calls(text):
    remaining = text
    found = False
    while remaining:
        for opener, closer in _OPENERS:
            match = opener.match(remaining)
            if match:
                end = remaining.lower().find(closer, match.end())
                if end < 0:
                    return False
                remaining = remaining[end + len(closer):].strip()
                found = True
                break
        else:
            return False
    return found


def _function_arguments(value):
    return (isinstance(value, dict) and set(value) == {"name", "arguments"}
            and isinstance(value["name"], str) and bool(value["name"].strip()))


def _json_call(value):
    if _function_arguments(value):
        return True
    if not isinstance(value, dict):
        return False
    if ("function" in value and set(value) <= {"id", "type", "function"}
            and value.get("type", "function") == "function"):
        return _function_arguments(value["function"])
    if set(value) == {"function_call"}:
        return _function_arguments(value["function_call"])
    if "tool_calls" in value and set(value) <= {"role", "content", "tool_calls"}:
        if value.get("role", "assistant") != "assistant":
            return False
        content = value.get("content")
        if content is not None and (not isinstance(content, str) or content.strip()):
            return False
        calls = value["tool_calls"]
        return isinstance(calls, list) and bool(calls) and all(_json_call(x) for x in calls)
    return False


def validate_summary_text(content, *, strip_reasoning=lambda text: text):
    """Reject solely invocation-shaped text; return the original text unchanged.

    Empty/length handling belongs to the native caller. Optional stripping is
    only a classification view; it never rewrites the returned summary.
    """
    if not isinstance(content, str):
        raise MalformedCompressionSummary("Compression summary must be text")
    # The native helper removes tool XML as well as reasoning. Shield complete
    # call blocks in this classification-only copy, so stripping cannot erase
    # precisely the malformed output we need to recognize. Blocks inside a
    # removed thinking section disappear with it; visible historical quotes
    # are restored before the whole-output shape check.
    prefix = "__HERMES_COMPRESSION_CALL_"
    while prefix in content:
        prefix += "_"
    calls = []
    def shield(match):
        calls.append(match[0])
        return prefix + str(len(calls) - 1) + "__"
    view = strip_reasoning(_XML_CALL_BLOCK.sub(shield, content))
    for index, call in enumerate(calls):
        view = view.replace(prefix + str(index) + "__", call)
    view = view.strip()
    fenced = _FENCE.fullmatch(view)
    if fenced:
        view = fenced[1].strip()
    rejected = _only_xml_calls(view)
    if not rejected:
        try:
            value = json.loads(view)
        except ValueError:
            value = None
        rejected = _json_call(value) or (
            isinstance(value, list) and bool(value) and all(_json_call(x) for x in value)
        )
    if rejected:
        raise MalformedCompressionSummary(
            "Compression returned a standalone tool invocation instead of a summary"
        )
    return content


def _our_wrapper(method):
    # functools.wraps copies __dict__; a different wrapper can inherit markers.
    return (getattr(method, _MARKER, None) == VERSION
            and getattr(method, _CODE, None) is getattr(method, "__code__", None))


def install_guard(compressor_class, *, strip_reasoning=lambda text: text):
    """Wrap only the summary method; preserve call arguments and native errors."""
    with _LOCK:
        original = compressor_class._call_summary_llm
        marker = getattr(original, _MARKER, None)
        if _our_wrapper(original):
            return False
        if marker is not None:
            raise RuntimeError("A different compression guard is already installed")

        @functools.wraps(original)
        def guarded(self, *args, **kwargs):
            result = original(self, *args, **kwargs)
            return validate_summary_text(result, strip_reasoning=strip_reasoning)

        setattr(guarded, _MARKER, VERSION)
        setattr(guarded, _ORIGINAL, original)
        setattr(guarded, _CODE, guarded.__code__)
        compressor_class._call_summary_llm = guarded
        return True


def uninstall_guard(compressor_class):
    """Restore only our own current wrapper; useful for isolated qualification."""
    with _LOCK:
        current = compressor_class._call_summary_llm
        if not _our_wrapper(current):
            return False
        compressor_class._call_summary_llm = getattr(current, _ORIGINAL)
        return True


def register(ctx):
    # Merely discovering this source must never activate a runtime patch.
    if ctx.get_config("enabled", False) is not True:
        return
    from agent import context_compressor
    from agent.agent_runtime_helpers import strip_think_blocks

    source = Path(context_compressor.__file__).resolve()
    if hashlib.sha256(source.read_bytes()).hexdigest() != SUPPORTED_SOURCE_SHA256:
        raise RuntimeError("Compression guard requires a separately qualified Hermes source")
    cls = context_compressor.ContextCompressor
    method = cls._call_summary_llm
    if not _our_wrapper(method):
        if (Path(method.__code__.co_filename).resolve() != source
                or method.__qualname__ != "ContextCompressor._call_summary_llm"):
            raise RuntimeError("Compression summary method was already replaced")
    cleanup = getattr(ctx, "on_unload", None)
    if not callable(cleanup):
        raise RuntimeError("Compression guard requires native plugin unload callbacks")
    if install_guard(cls, strip_reasoning=lambda text: strip_think_blocks(None, text)):
        try:
            handle = cleanup(lambda: uninstall_guard(cls))
            if handle is None:
                raise RuntimeError("Compression guard cleanup registration was not accepted")
        except BaseException:
            uninstall_guard(cls)
            raise
