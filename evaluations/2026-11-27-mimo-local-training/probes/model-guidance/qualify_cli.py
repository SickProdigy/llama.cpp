"""Real CLI prompt-gate controls against a local scripted API; no model calls."""
import hashlib
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from pathlib import Path
import subprocess
import tempfile
import threading
from ruamel.yaml import YAML

results = []
for name, model, setting, expected in (
    ("opaque-auto", "local-guidance-control", "auto", False),
    ("opaque-on", "local-guidance-control", True, True),
    ("qwen-off", "qwen-guidance-control", False, False),
):
    seen = []

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def do_POST(self):
            body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
            seen.append(body)
            if body.get("stream"):
                chunks = [{"id": "control", "object": "chat.completion.chunk", "created": 0,
                           "model": model, "choices": [{"index": 0,
                           "delta": {"role": "assistant", "content": "ACK"}, "finish_reason": None}]},
                          {"id": "control", "object": "chat.completion.chunk", "created": 0,
                           "model": model, "choices": [{"index": 0, "delta": {}, "finish_reason": "stop"}]}]
                payload = ("".join("data: " + json.dumps(x) + "\n\n" for x in chunks) + "data: [DONE]\n\n").encode()
                content_type = "text/event-stream"
            else:
                payload = json.dumps({"id": "control", "object": "chat.completion", "created": 0,
                           "model": model, "choices": [{"index": 0, "message": {"role": "assistant", "content": "ACK"},
                           "finish_reason": "stop"}], "usage": {"prompt_tokens": 1, "completion_tokens": 1, "total_tokens": 2}}).encode()
                content_type = "application/json"
            self.send_response(200)
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)

    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        # Container-owned tmpfs is removed by the exact outer helper cleanup.
        # Native short-lived log writers can outlive CLI exit; avoid rmtree races.
        temporary = tempfile.mkdtemp(prefix="guidance-cli-control-")
        root = Path(temporary)
        home = root / "home"
        workspace = root / "workspace"
        home.mkdir(); workspace.mkdir()
        endpoint = "http://127.0.0.1:" + str(server.server_address[1]) + "/v1"
        config = {"model": {"default": model, "provider": "custom:guidance-control", "base_url": endpoint,
                           "api_key": "synthetic-local-control", "context_length": 98304, "max_tokens": 128},
                  "custom_providers": [{"name": "guidance-control", "base_url": endpoint,
                                        "api_key": "synthetic-local-control", "model": model}],
                  "fallback_providers": [], "platform_toolsets": {"cli": ["terminal"]},
                  "agent": {"tool_use_enforcement": setting, "execution_guidance": setting,
                            "disabled_toolsets": ["skills", "memory"], "max_turns": 1, "run_budget_seconds": 30},
                  "terminal": {"backend": "local", "cwd": str(workspace), "timeout": 5},
                  "plugins": {"enabled": [], "entries": {}}, "mcp_servers": {},
                  "title_generation": {"enabled": False, "model_upgrade_enabled": False},
                  "telemetry": {"enabled": False}, "approvals": {"single_query_mode": "deny"}}
        with (home / "config.yaml").open("w") as stream:
            YAML().dump(config, stream)
        env = {**os.environ, "HOME": str(home), "HERMES_HOME": str(home),
               "HERMES_WRITE_SAFE_ROOT": str(workspace) + ":" + str(home),
               "PYTHONDONTWRITEBYTECODE": "1"}
        argv = ["/opt/hermes/bin/hermes", "chat", "--cli", "--oneshot", "-Q", "--max-turns", "1",
                "--run-budget", "30", "--query", "Configuration control only: reply ACK.",
                "--in", str(workspace), "--accept-hooks"]
        run = subprocess.run(argv, cwd=workspace, env=env, capture_output=True, text=True, timeout=90)
        Path("/out", name + ".stdout.log").write_text(run.stdout)
        Path("/out", name + ".stderr.log").write_text(run.stderr)
        assert run.returncode == 0, "Inspect private CLI control logs"
        assert len(seen) == 1, "Unexpected native request count"
        request = seen[0]
        system = "\n".join(str(m.get("content", "")) for m in request["messages"] if m["role"] == "system")
        actual = {"tool_use_enforcement": "# Tool-use enforcement" in system,
                  "execution_guidance": "# Execution discipline" in system}
        assert actual == {key: expected for key in actual}, actual
        assert request.get("tools"), "Gate test must actually advertise native tools"
        results.append({"control": name, "model": model, "setting": setting,
                        "actual_headers": actual, "native_CLI_exit": run.returncode,
                        "scripted_API_requests": len(seen), "system_UTF8_bytes": len(system.encode()),
                        "system_sha256": hashlib.sha256(system.encode()).hexdigest(),
                        "tool_names": [t["function"]["name"] for t in request["tools"]]})
    finally:
        server.shutdown(); server.server_close(); thread.join(5)
print(json.dumps({"passed": True, "actual_native_CLI": True, "controls": results,
                  "model_inference_calls": 0, "forge_mutations": 0,
                  "production_config_changed": False,
                  "source_sha256": {str(path): hashlib.sha256(path.read_bytes()).hexdigest() for path in (Path("/opt/hermes/agent/prompt_builder.py"), Path("/opt/hermes/agent/system_prompt.py"), Path("/opt/hermes/agent/agent_init.py"))},
                  "scope": "Prompt-switch software qualification only, not a new task/model-quality result"}))
