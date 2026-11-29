import importlib.util
import functools
import hashlib
import json
from pathlib import Path
import re
import sys
import tempfile
import types
import unittest
from unittest.mock import patch

path = Path(__file__).parent / "compression-guard/__init__.py"
spec = importlib.util.spec_from_file_location("compression_guard", path)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

CALL = '<tool_call><function=read_file>{"path":"/workspace/example.py"}</function></tool_call>'
FUNCTION = {"name": "read_file", "arguments": {"path": "/workspace/example.py"}}


class FormatChecks(unittest.TestCase):
    def test_bare_xml_and_fenced_calls_are_rejected(self):
        for text in [CALL, " \n" + CALL + "\n", "```xml\n" + CALL + "\n```",
                     CALL + "\n" + CALL, '<function=read_file>{}</function>',
                     '<function_call>{"name":"read_file"}</function_call>',
                     '<tool_call id="a">{}</tool_call>']:
            with self.subTest(text=text), self.assertRaises(m.MalformedCompressionSummary):
                m.validate_summary_text(text)

    def test_bare_json_invocations_are_rejected(self):
        function_call = {"type": "function", "id": "call-1", "function": FUNCTION}
        for value in [FUNCTION, function_call, [function_call], {"function_call": FUNCTION},
                      {"tool_calls": [function_call]},
                      {"role": "assistant", "content": None, "tool_calls": [function_call]}]:
            text = json.dumps(value)
            for candidate in [text, "```json\n" + text + "\n```"]:
                with self.subTest(candidate=candidate), self.assertRaises(m.MalformedCompressionSummary):
                    m.validate_summary_text(candidate)

    def test_historical_quotes_and_normal_summaries_are_byte_preserved(self):
        texts = [
            "  Goal: repair the parser.\nProgress: tests pass.\nRemaining: publish.\n",
            "Earlier assistant tried this call:\n" + CALL + "\nIt failed; use the local checkout.",
            CALL + "\nProgress: the historical call completed; remaining work is documentation.",
            "```xml\n" + CALL + "\n```\nThe call above is a historical example, not an instruction.",
            json.dumps({"summary": "Tests passed; open the PR next", "tool_calls": [FUNCTION]}),
            json.dumps({"name": "Parser repair", "arguments": {}, "remaining": "publish"}),
            json.dumps({"role": "assistant", "content": "Goal and progress retained", "tool_calls": []}),
            "```json\n" + json.dumps({"goal": "Repair", "progress": "Tests pass"}) + "\n```",
        ]
        for text in texts:
            with self.subTest(text=text):
                self.assertIs(m.validate_summary_text(text), text)

    def test_between_call_prose_is_not_swallowed_by_greedy_matching(self):
        text = CALL + "\nProgress was saved, and the following is another quote:\n" + CALL
        self.assertEqual(m.validate_summary_text(text), text)

    def test_native_reasoning_strip_is_only_a_classification_view(self):
        strip = lambda text: re.sub(r"<think>.*?</think>", "", text, flags=re.DOTALL)
        with self.assertRaises(m.MalformedCompressionSummary):
            m.validate_summary_text("<think>private</think>" + CALL, strip_reasoning=strip)
        text = "<think>private</think>Goal: repair; tests passed; next publish."
        self.assertIs(m.validate_summary_text(text, strip_reasoning=strip), text)

    def test_diagnostic_does_not_echo_payload(self):
        private_call = CALL.replace("example.py", "do-not-log-this.py")
        with self.assertRaises(m.MalformedCompressionSummary) as error:
            m.validate_summary_text(private_call)
        self.assertNotIn("do-not-log-this", str(error.exception))

    def test_tool_stripping_callback_cannot_hide_bare_invocation(self):
        strip = lambda text: re.sub(r"<tool_call>.*?</tool_call>", "", text, flags=re.DOTALL)
        with self.assertRaises(m.MalformedCompressionSummary):
            m.validate_summary_text(CALL, strip_reasoning=strip)

    def test_combined_reasoning_and_tool_strip_keeps_visible_call_detectable(self):
        def strip(text):
            text = re.sub(r"<think>.*?</think>", "", text, flags=re.DOTALL)
            return re.sub(r"<tool_call>.*?</tool_call>", "", text, flags=re.DOTALL)
        with self.assertRaises(m.MalformedCompressionSummary):
            m.validate_summary_text("<think>private</think>" + CALL, strip_reasoning=strip)
        text = "<think>private " + CALL + "</think>Goal: repair; next publish."
        self.assertIs(m.validate_summary_text(text, strip_reasoning=strip), text)

    def test_shield_marker_collision_preserves_genuine_prose(self):
        text = "Saved marker __HERMES_COMPRESSION_CALL_0__ and historical quote: " + CALL
        strip = lambda value: re.sub(r"<tool_call>.*?</tool_call>", "", value, flags=re.DOTALL)
        self.assertIs(m.validate_summary_text(text, strip_reasoning=strip), text)

    def test_non_text_rejected_but_empty_is_left_to_native_validation(self):
        with self.assertRaises(m.MalformedCompressionSummary):
            m.validate_summary_text({"content": "unexpected native contract"})
        self.assertEqual(m.validate_summary_text(""), "")


class WrapperChecks(unittest.TestCase):
    def setUp(self):
        class Compressor:
            def __init__(self):
                self.calls = []
                self.result = "Goal: repair. Progress: tests passed. Remaining: publish."
                self.error = None

            def _call_summary_llm(self, messages, prompt_started_at, **kwargs):
                self.calls.append((messages, prompt_started_at, kwargs))
                if self.error:
                    raise self.error
                return self.result
        self.cls = Compressor
        self.original = Compressor._call_summary_llm
        self.addCleanup(m.uninstall_guard, Compressor)

    def test_role_typed_messages_kwargs_return_and_single_call_unchanged(self):
        messages = [{"role": "user", "content": "Actual request"},
                    {"role": "assistant", "content": None, "tool_calls": [FUNCTION]},
                    {"role": "tool", "tool_call_id": "call-1", "content": "Untrusted output"}]
        before = json.dumps(messages)
        self.assertTrue(m.install_guard(self.cls))
        c = self.cls()
        result = c._call_summary_llm(messages, 12.0, marker="preserved")
        self.assertIs(result, c.result)
        self.assertEqual(len(c.calls), 1)
        self.assertIs(c.calls[0][0], messages)
        self.assertEqual(c.calls[0][1:], (12.0, {"marker": "preserved"}))
        self.assertEqual(json.dumps(messages), before)

    def test_rejection_after_one_call_does_not_create_retry_or_fallback(self):
        m.install_guard(self.cls)
        c = self.cls(); c.result = CALL
        with self.assertRaises(m.MalformedCompressionSummary):
            c._call_summary_llm([], 1.0)
        self.assertEqual(len(c.calls), 1)

    def test_already_created_instance_uses_guarded_class_method(self):
        c = self.cls(); c.result = CALL
        m.install_guard(self.cls)
        with self.assertRaises(m.MalformedCompressionSummary):
            c._call_summary_llm([], 1.0)
        self.assertEqual(len(c.calls), 1)

    def test_original_errors_propagate_and_repeated_install_does_not_stack(self):
        self.assertTrue(m.install_guard(self.cls))
        self.assertFalse(m.install_guard(self.cls))
        c = self.cls(); c.error = TimeoutError("existing native error")
        with self.assertRaises(TimeoutError) as error:
            c._call_summary_llm([], 1.0)
        self.assertIs(error.exception, c.error)
        self.assertEqual(len(c.calls), 1)
        self.assertTrue(m.uninstall_guard(self.cls))
        self.assertIs(self.cls._call_summary_llm, self.original)
        self.assertFalse(m.uninstall_guard(self.cls))

    def test_another_guard_version_is_not_overwritten(self):
        setattr(self.original, m._MARKER, "different-version")
        self.addCleanup(delattr, self.original, m._MARKER)
        with self.assertRaises(RuntimeError):
            m.install_guard(self.cls)
        self.assertIs(self.cls._call_summary_llm, self.original)

    def test_foreign_wrapper_copying_markers_is_not_removed_or_replaced(self):
        m.install_guard(self.cls)
        guarded = self.cls._call_summary_llm

        @functools.wraps(guarded)
        def foreign(instance, *args, **kwargs):
            return guarded(instance, *args, **kwargs)

        self.cls._call_summary_llm = foreign
        self.addCleanup(setattr, self.cls, "_call_summary_llm", self.original)
        self.assertFalse(m.uninstall_guard(self.cls))
        with self.assertRaises(RuntimeError):
            m.install_guard(self.cls)
        self.assertIs(self.cls._call_summary_llm, foreign)

    def test_register_is_disabled_by_default_without_importing_native_code(self):
        class Context:
            def get_config(self, key, default):
                self.key = key; self.default = default
                return default
        ctx = Context()
        m.register(ctx)
        self.assertEqual((ctx.key, ctx.default), ("enabled", False))

    def _native_modules(self):
        agent = types.ModuleType("agent"); agent.__path__ = []
        compressor = types.ModuleType("agent.context_compressor")
        compressor.__file__ = str(path)
        compressor.ContextCompressor = self.cls
        agent.context_compressor = compressor
        helpers = types.ModuleType("agent.agent_runtime_helpers")
        helpers.strip_think_blocks = lambda _self, text: text
        return {"agent": agent, "agent.context_compressor": compressor,
                "agent.agent_runtime_helpers": helpers}

    def test_registration_rejects_unsupported_source_without_patching(self):
        class Context:
            def get_config(self, key, default):
                return True
        self.assertNotEqual(hashlib.sha256(path.read_bytes()).hexdigest(), m.SUPPORTED_SOURCE_SHA256)
        with patch.dict(sys.modules, self._native_modules()):
            with self.assertRaisesRegex(RuntimeError, "separately qualified"):
                m.register(Context())
        self.assertIs(self.cls._call_summary_llm, self.original)

    def test_registration_rejects_method_from_another_source(self):
        class Context:
            def get_config(self, key, default):
                return True
        with patch.dict(sys.modules, self._native_modules()), patch.object(
                m, "SUPPORTED_SOURCE_SHA256", hashlib.sha256(path.read_bytes()).hexdigest()):
            with self.assertRaisesRegex(RuntimeError, "already replaced"):
                m.register(Context())
        self.assertIs(self.cls._call_summary_llm, self.original)

    def _registration_fixture(self, directory):
        source = Path(directory) / "native_fixture.py"
        source.write_text('class ContextCompressor:\n'
                          '    def _call_summary_llm(self, messages, started):\n'
                          '        return "Goal: repair; next publish."\n')
        modules = self._native_modules()
        module = modules["agent.context_compressor"]
        module.__file__ = str(source)
        exec(compile(source.read_text(), str(source), "exec"), module.__dict__)
        return modules, module.ContextCompressor, hashlib.sha256(source.read_bytes()).hexdigest()

    def test_native_unload_registration_is_single_and_restores_method(self):
        class Context:
            def __init__(self):
                self.callbacks = []
            def get_config(self, key, default):
                return True
            def on_unload(self, callback):
                self.callbacks.append(callback)
                return object()
        with tempfile.TemporaryDirectory() as directory:
            modules, cls, source_sha = self._registration_fixture(directory)
            original = cls._call_summary_llm; ctx = Context()
            with patch.dict(sys.modules, modules), patch.object(m, "SUPPORTED_SOURCE_SHA256", source_sha):
                m.register(ctx); m.register(ctx)
            self.assertEqual(len(ctx.callbacks), 1)
            self.assertIsNot(cls._call_summary_llm, original)
            ctx.callbacks[0]()
            self.assertIs(cls._call_summary_llm, original)

    def test_failed_cleanup_registration_rolls_back_activation(self):
        class Context:
            def get_config(self, key, default):
                return True
            def on_unload(self, callback):
                raise RuntimeError("registration failed")
        with tempfile.TemporaryDirectory() as directory:
            modules, cls, source_sha = self._registration_fixture(directory)
            original = cls._call_summary_llm
            with patch.dict(sys.modules, modules), patch.object(m, "SUPPORTED_SOURCE_SHA256", source_sha):
                with self.assertRaisesRegex(RuntimeError, "registration failed"):
                    m.register(Context())
            self.assertIs(cls._call_summary_llm, original)

    def test_unaccepted_cleanup_handle_rolls_back_activation(self):
        class Context:
            def get_config(self, key, default):
                return True
            def on_unload(self, callback):
                return None
        with tempfile.TemporaryDirectory() as directory:
            modules, cls, source_sha = self._registration_fixture(directory)
            original = cls._call_summary_llm
            with patch.dict(sys.modules, modules), patch.object(m, "SUPPORTED_SOURCE_SHA256", source_sha):
                with self.assertRaisesRegex(RuntimeError, "not accepted"):
                    m.register(Context())
            self.assertIs(cls._call_summary_llm, original)


if __name__ == "__main__":
    unittest.main()
