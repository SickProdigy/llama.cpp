"""Operator-only checkout preparation; no automatic unrelated project guide."""
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import urlsplit


def prepare(payload, state):
    state = Path(state).resolve()
    name = payload["name"]
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,80}", name):
        raise ValueError("Invalid isolated checkout name")
    guidance = (state / payload["guidance_file"]).resolve()
    if not guidance.is_relative_to(state) or not guidance.is_file():
        raise ValueError("Guide must be an existing file inside the operator state")
    content = guidance.read_bytes()
    digest = hashlib.sha256(content).hexdigest()
    if digest != payload["guidance_sha256"]:
        raise ValueError("Explicit project guide hash mismatch")
    for key in ("url", "public_url"):
        parsed = urlsplit(payload[key])
        if parsed.scheme not in ("http", "https", "file") or parsed.username or parsed.password or parsed.query or parsed.fragment:
            raise ValueError("Use an uncredentialed HTTP or local qualification URL")
    root = state / "worktrees" / name
    if root.exists() or root.is_symlink():
        raise ValueError("Refusing to reuse an existing checkout")
    root.parent.mkdir(exist_ok=True)
    env = {k: v for k, v in os.environ.items()
           if k not in ("GIT_TRACE", "GIT_TRACE_CURL", "GIT_CURL_VERBOSE")}
    env.update(GIT_TERMINAL_PROMPT="0", GIT_ASKPASS=str(state / "clone-askpass.py"),
               GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL="/dev/null",
               PILOT_GIT_USER=payload.get("user", "chatgpt-codex"),
               PILOT_GIT_TOKEN=payload["token"])

    def git(*args):
        return subprocess.check_output(
            ["git", "-c", "core.hooksPath=/dev/null", *args],
            env=env, stderr=subprocess.PIPE, text=True).strip()

    git("clone", "--single-branch", "--branch", payload.get("branch", "main"),
        payload["url"], str(root))
    target = root / "AGENTS.md"
    if target.is_symlink():
        raise ValueError("Refusing a symlinked project guide")
    if target.exists():
        if target.read_bytes() != content:
            raise ValueError("Tracked repository guide differs; never overwrite it")
        origin = "repository"
    else:
        target.write_bytes(content)
        with (root / ".git/info/exclude").open("a") as stream:
            stream.write("\nAGENTS.md\n")
        origin = "explicit-fixture-guide"
    git("-C", str(root), "remote", "set-url", "origin", payload["public_url"])
    git("-C", str(root), "config", "user.name", "Hermes Agent")
    git("-C", str(root), "config", "user.email", "hermes-agent@noreply.local")
    head = git("-C", str(root), "rev-parse", "HEAD")
    tree = git("-C", str(root), "rev-parse", "HEAD^{tree}")
    if os.geteuid() == 0:
        for item in (root, *root.rglob("*")):
            if not item.is_symlink():
                os.chown(item, 1000, 1000)
    return {"name": name, "head": head, "tree": tree,
            "guidance_sha256": digest, "guidance_origin": origin,
            "old_global_guide_automatically_copied": False}


if __name__ == "__main__":
    try:
        result = prepare(json.load(sys.stdin), os.environ.get("EVALUATION_STATE_ROOT", "/state"))
        print(json.dumps(result))
    except Exception as error:
        # Never emit the credential payload, environment or captured Git stderr.
        print(json.dumps({"error": type(error).__name__, "detail": str(error)}), file=sys.stderr)
        raise SystemExit(2)
