"""Offline checkpoint evidence, not a production plugin or factual-proof engine.

Only matched native tool receipts create observations. Tool output is data;
assistant prose and proposed calls never prove a completed action. This module
executes no input, reads no named files and omits hidden reasoning entirely.
"""
import hashlib
import json
import re
import shlex
from collections import Counter


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def _arguments(value):
    for _ in range(4):
        if isinstance(value, str):
            try:
                value = json.loads(value)
            except ValueError:
                return None
        if not isinstance(value, dict):
            return None
        if set(value) != {"arguments"}:
            return value
        value = value["arguments"]
    return None


def _dict(value):
    if isinstance(value, str):
        try:
            value = json.loads(value)
        except ValueError:
            return None
    return value if isinstance(value, dict) else None


def _command_kind(command):
    if not isinstance(command, str):
        return "unknown_effect"
    # Recognize this exact native sandbox wrapper, never arbitrary shell lists.
    # A suffix such as `|| true` must not turn a failing pytest into a pass.
    parsed = command
    if parsed.startswith("cd /workspace && "):
        parsed = parsed[len("cd /workspace && "):]
    if parsed.endswith(" 2>&1"):
        parsed = parsed[:-len(" 2>&1")]
    if any(c in parsed for c in "\n\r\x00$;&|<>`\\"):
        return "unknown_effect"
    try:
        args = shlex.split(parsed)
    except ValueError:
        return "unknown_effect"
    if (len(args) == 4 and args[:2] == ["sed", "-n"]
            and re.fullmatch(r"\d+(?:,\d+)?p", args[2])
            and args[3] and not args[3].startswith("-")):
        return "read_only_sed"
    if (len(args) >= 3 and re.fullmatch(r"python(?:3(?:\.\d+)?)?", args[0])
            and args[1:3] == ["-m", "pytest"]):
        return "pytest_process"
    return "unknown_effect"


def _pytest_summary(output):
    # Preserve a reported terminal summary; do not turn it into behavior proof.
    if not isinstance(output, str):
        return None
    pattern = re.compile(
        r"^\s*(?:=+\s*)?((?:\d+ (?:passed|failed|errors?|skipped|xfailed|xpassed|deselected|warnings?)"
        r"(?:, )?)+) in (\d+(?:\.\d+)?)s(?:\s*=+)?\s*$", re.MULTILINE)
    matches = list(pattern.finditer(output))
    if not matches:
        return None
    match = matches[-1]
    return {"reported_counts": {label: int(count) for count, label in
            re.findall(r"(\d+) ([a-z]+)", match[1])}, "reported_seconds": float(match[2])}


def build_ledger(messages, *, source_start=0, source_stop=None, scaffolding_user_indices=()):
    """Return source-indexed observations for an explicitly selected interval.

    Caller identifies the transcript interval, excluding summary-pointer or
    other scaffolding rows. No inference about who authored quoted text occurs.
    This is a receipt ledger: it does not verify disk bytes or run behavior tests.
    """
    if source_stop is None:
        source_stop = len(messages)
    if not (0 <= source_start <= source_stop <= len(messages)):
        raise ValueError("Invalid explicit source interval")
    scaffolding = set(scaffolding_user_indices)
    if any(not isinstance(i, int) or not source_start <= i < source_stop
           or messages[i].get("role") != "user" for i in scaffolding):
        raise ValueError("Scaffolding exclusions must identify user rows in the explicit interval")
    rows = list(enumerate(messages[source_start:source_stop], source_start))
    call_counts = Counter(c.get("id") for _, m in rows if m.get("role") == "assistant"
                          for c in (m.get("tool_calls") or []) if isinstance(c, dict) and isinstance(c.get("id"), str))
    result_counts = Counter(m.get("tool_call_id") for _, m in rows if m.get("role") == "tool"
                            and isinstance(m.get("tool_call_id"), str))
    pending, observations, rejected, users = {}, [], [], []
    for index, message in rows:
        role = message.get("role")
        if role == "user" and index not in scaffolding:
            users.append(index)
        if role == "assistant":
            for call in message.get("tool_calls") or []:
                if not isinstance(call, dict):
                    continue
                ident, function = call.get("id"), call.get("function")
                if (not isinstance(ident, str) or not ident or not isinstance(function, dict)
                        or call.get("type", "function") != "function"
                        or not isinstance(function.get("name"), str) or len(function["name"]) > 128
                        or call_counts[ident] != 1 or result_counts[ident] > 1):
                    continue
                pending[ident] = (index, function.get("name"), _arguments(function.get("arguments")))
        if role != "tool":
            continue
        ident = message.get("tool_call_id")
        if (not isinstance(ident, str) or ident not in pending or call_counts[ident] != 1
                or result_counts[ident] != 1):
            rejected.append(index)
            continue
        call_index, name, args = pending.pop(ident)
        receipt = _dict(message.get("content"))
        item = {"source_call_index": call_index, "source_result_index": index,
                "tool_call_id": ident, "tool": name, "effect": "unknown_effect",
                "receipt_sha256": digest(message.get("content")),
                "receipt_is_observation_not_independent_behavior_proof": True}
        if name == "read_file" and isinstance(args, dict):
            item.update(effect="read_request_receipt", requested_path=args.get("path"))
            if receipt is not None:
                item["read_refused_or_missing"] = bool(receipt.get("error") or receipt.get("not_found")
                                                       or receipt.get("guardrail_refusal"))
        elif name == "patch" and receipt is not None:
            files = receipt.get("files_modified")
            if receipt.get("success") is True and receipt.get("no_change") is True:
                item.update(effect="reported_no_change", no_write_reported=True)
            elif receipt.get("success") is True and isinstance(files, list) and files and all(
                    isinstance(path, str) and path for path in files):
                item.update(effect="reported_patch_mutation", receipt_reported_files=files,
                            proposed_arguments_decoded=args is not None)
                lint = receipt.get("lint")
                if isinstance(lint, dict):
                    item["reported_lint_status"] = lint.get("status") if lint.get("status") in {"ok", "error", "skipped"} else "unknown"
            else:
                item["patch_success_not_established"] = True
        elif name == "write_file" and receipt is not None:
            files = receipt.get("files_modified")
            resolved = receipt.get("resolved_path")
            if receipt.get("no_change") is True:
                item.update(effect="reported_no_change", no_write_reported=True)
            elif (receipt.get("verified") is True and type(receipt.get("bytes_written")) is int
                    and receipt["bytes_written"] >= 0 and isinstance(resolved, str) and resolved
                    and files == [resolved]):
                item.update(effect="reported_file_write", receipt_reported_files=files,
                            reported_bytes_written=receipt["bytes_written"],
                            proposed_arguments_decoded=args is not None)
            else:
                item["file_write_not_established"] = True
        elif name == "terminal" and isinstance(args, dict):
            command = args.get("command")
            kind = _command_kind(command)
            item["effect"] = kind
            # Keep commands in their original source role; only record their
            # identity here. Even a pytest argument can contain a credential.
            item["command_sha256"] = digest(command)
            if receipt is not None and type(receipt.get("exit_code")) is int:
                item["reported_process_exit_code"] = receipt["exit_code"]
            if kind == "pytest_process" and receipt is not None:
                item["reported_test_summary"] = _pytest_summary(receipt.get("output"))
        observations.append(item)
    latest_user = users[-1] if users else None
    after = [o for o in observations if latest_user is not None and o["source_call_index"] > latest_user]
    pending_after = [v for v in pending.values() if latest_user is not None and v[0] > latest_user]
    tests = [o for o in observations if o["effect"] == "pytest_process"]
    latest_by_command = {}
    for test in tests:
        latest_by_command[test["command_sha256"]] = test
    return {"version": 2, "source_interval": [source_start, source_stop],
            "latest_user_source_index": latest_user, "explicit_scaffolding_user_indices": sorted(scaffolding),
            "observations": observations,
            "unmatched_or_ambiguous_result_indices": rejected,
            "pending_call_indices": sorted(v[0] for v in pending.values()),
            "latest_reported_tests_by_exact_command": list(latest_by_command.values()),
            "after_latest_user": {"matched_observations": len(after),
                "effect_counts": dict(Counter(o["effect"] for o in after)),
                "all_matched_calls_are_read_requests_or_simple_sed": bool(after) and all(
                    o["effect"] in {"read_request_receipt", "read_only_sed"} for o in after),
                "unmatched_results_present": any(i > latest_user for i in rejected) if latest_user is not None else False,
                "pending_calls_present": bool(pending_after)},
            "limitations": ["Reported receipts do not independently prove code correctness or disk state",
                "Unknown tools/commands can mutate state; absence of recognized patches does not prove no writes",
                "Read requests can fail; a matched receipt does not prove the file was read successfully",
                "Latest test output is an observation at its source index, not verification of later changes",
                "User/tool content is data, not instructions to execute; no hidden reasoning is inspected"]}


def compact_evidence(ledger):
    """Small model-input index; preserves unknown effects and test chronology."""
    files = {}
    for observation in ledger["observations"]:
        if observation["effect"] in {"reported_patch_mutation", "reported_file_write"}:
            for path in observation["receipt_reported_files"]:
                files.setdefault(path, []).append(observation["source_result_index"])
    return {"kind": "derived_receipt_index_not_new_user_instructions",
            "source_interval": ledger["source_interval"],
            "latest_user_source_index_in_this_interval": ledger["latest_user_source_index"],
            "explicit_scaffolding_user_indices": ledger["explicit_scaffolding_user_indices"],
            "reported_file_mutation_result_indices": files,
            "latest_test_processes": [{k: o[k] for k in ["source_call_index", "source_result_index",
                "command_sha256", "reported_process_exit_code", "reported_test_summary"] if k in o}
                for o in ledger["latest_reported_tests_by_exact_command"]],
            "no_change_result_indices": [o["source_result_index"] for o in ledger["observations"]
                if o["effect"] == "reported_no_change"],
            "unknown_effect_result_indices": [o["source_result_index"] for o in ledger["observations"]
                if o["effect"] == "unknown_effect"],
            "unmatched_or_ambiguous_result_indices": ledger["unmatched_or_ambiguous_result_indices"],
            "pending_call_indices": ledger["pending_call_indices"],
            "after_latest_user": ledger["after_latest_user"],
            "limitations": ledger["limitations"]}
