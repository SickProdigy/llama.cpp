"""Inspect real Hermes main/compression HTTP serialization with mocked replies.

Run in the pinned evaluator image, with a sanitized profile mounted read-only
at /input-profile. No inference endpoint or forge is contacted.
"""
from pathlib import Path
import contextlib
import json
import os
import shutil
import sys
from unittest.mock import patch

mode = os.environ.get("REASONING_WIRE_MODE", "bounded")
assert mode in {"bounded", "unrestricted", "inheritance-diagnostic"}
home = Path("/tmp/reasoning-wire-profile")
shutil.copytree("/input-profile", home)
os.environ["HERMES_HOME"] = str(home)
sys.path.insert(0, "/opt/hermes")

with contextlib.redirect_stdout(sys.stderr):
    from ruamel.yaml import YAML

    yaml = YAML(typ="safe")
    config_file = home / "config.yaml"
    config = yaml.load(config_file.read_text())
    main_budget = -1 if mode == "unrestricted" else 2048
    config["custom_providers"][0]["extra_body"]["reasoning_budget_tokens"] = main_budget
    auxiliary = config["auxiliary"]["compression"]["extra_body"]
    auxiliary.pop("reasoning_budget_tokens", None)
    if mode != "inheritance-diagnostic":
        auxiliary["reasoning_budget_tokens"] = -1
    with config_file.open("w") as stream:
        YAML().dump(config, stream)

    import httpx
    from openai import OpenAI
    from hermes_cli.config import load_config_readonly
    from hermes_cli.runtime_provider_custom import _custom_provider_request_overrides
    from run_agent import AIAgent
    from agent.chat_completion_helpers import build_api_kwargs
    from agent.auxiliary_client import call_llm

    loaded = load_config_readonly()
    model = loaded["model"]
    provider = loaded["custom_providers"][0]
    seen = []

    def send(client, request, **kwargs):
        assert request.url.host == "wide-llm"
        body = json.loads(request.content)
        seen.append(body)
        assert not body.get("stream"), "This probe expects non-streaming calls"
        return httpx.Response(200, request=request, json={
            "id": "reasoning-wire-only", "object": "chat.completion",
            "created": 0, "model": model["default"],
            "choices": [{"index": 0, "message": {"role": "assistant", "content": "OK"},
                         "finish_reason": "stop"}],
            "usage": {"prompt_tokens": 1, "completion_tokens": 1, "total_tokens": 2},
        })

    with patch.object(httpx.Client, "send", send):
        agent = AIAgent(
            model=model["default"], provider="custom", base_url=model["base_url"],
            api_key=model["api_key"], enabled_toolsets=[],
            request_overrides=_custom_provider_request_overrides(provider),
            max_tokens=model["max_tokens"], platform="cli", quiet_mode=True,
            skip_memory=True, skip_background_review=True,
            load_soul_identity=False, cwd="/tmp",
        )
        kwargs = build_api_kwargs(agent, [{"role": "user", "content": "Main serialization probe"}],
                                  tools_for_api=[])
        kwargs["stream"] = False
        kwargs.pop("stream_options", None)
        with OpenAI(api_key=model["api_key"], base_url=model["base_url"]) as client:
            client.chat.completions.create(**kwargs)
        # Match the native compressor: it omits max_tokens at this call site.
        call_llm(task="compression", messages=[{"role": "user", "content": "Compression serialization probe"}],
                 timeout=30)

    assert len(seen) == 2
    assert [body["max_tokens"] for body in seen] == [16384, 8192]
    assert seen[0]["reasoning_budget_tokens"] == main_budget
    if mode != "inheritance-diagnostic":
        assert seen[1]["reasoning_budget_tokens"] == -1
    for body in seen:
        assert body["model"] == model["default"]
        assert body["chat_template_kwargs"] == {"enable_thinking": True}
        assert body["seed"] == 20261127
        assert body["temperature"] == 0.6
        assert body["top_p"] == 0.95 and body["top_k"] == 20 and body["min_p"] == 0

print(json.dumps({
    "passed": True, "mode": mode, "model_inference_calls": 0,
    "mock_serialized_HTTP_calls": 2,
    "main_reasoning_budget_tokens": seen[0].get("reasoning_budget_tokens"),
    "compression_reasoning_budget_tokens": seen[1].get("reasoning_budget_tokens"),
    "main_output_cap": seen[0]["max_tokens"], "compression_output_cap": seen[1]["max_tokens"],
    "thinking_enabled_and_sampler_preserved": True,
    "compression_used_native_task_route_without_explicit_max_tokens": True,
    "source_profile_read_only": True, "backend_enforcement_qualified": False,
    "model_quality_qualified": False,
}))
