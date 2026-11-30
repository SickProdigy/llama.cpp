"""Small local Git controls, no model/provider/forge calls or pretrained weights."""
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import tempfile

probe = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("scoped_operator", probe / "clone_operator.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
controls = []
with tempfile.TemporaryDirectory(prefix="scoped-checkout-operator-") as temporary:
    state = Path(temporary)
    source = state / "source"
    source.mkdir()
    (source / "README.md").write_text("Local operator qualification fixture.\n")
    guide = (probe / "fixture-guide.md").read_bytes()
    (state / "guide.md").write_bytes(guide)
    digest = hashlib.sha256(guide).hexdigest()
    env = {**os.environ, "GIT_CONFIG_NOSYSTEM": "1", "GIT_CONFIG_GLOBAL": "/dev/null"}

    def git(*args):
        return subprocess.check_output(["git", "-c", "core.hooksPath=/dev/null", *args],
                                       env=env, stderr=subprocess.PIPE, text=True).strip()

    git("init", "-b", "main", str(source))
    git("-C", str(source), "add", "README.md")
    git("-C", str(source), "-c", "user.name=Operator", "-c", "user.email=operator@invalid.local",
        "commit", "-m", "Local fixture")
    payload = {"name": "qualified", "url": source.as_uri(), "public_url": source.as_uri(),
               "token": "synthetic-not-a-credential", "guidance_file": "guide.md",
               "guidance_sha256": digest}
    result = module.prepare(payload, state)
    assert result["guidance_origin"] == "explicit-fixture-guide"
    assert (state / "worktrees/qualified/AGENTS.md").read_bytes() == guide
    assert not git("-C", str(state / "worktrees/qualified"), "status", "--porcelain")
    controls.append("explicit_pinned_guide_and_clean_checkout")
    for name, update in (("wrong-hash", {"guidance_sha256": "0" * 64}),
                         ("traversal", {"guidance_file": "../outside.md"}),
                         ("../escape", {}),
                         ("credential-url", {"url": "https://user:synthetic-token@invalid.local/repo.git"}),
                         ("query-url", {"url": "https://invalid.local/repo.git?token=synthetic"})):
        try:
            module.prepare({**payload, "name": name, **update}, state)
        except ValueError:
            pass
        else:
            raise AssertionError("Unsafe guide/name accepted")
    controls.append("wrong_hash_escaping_paths_and_credential_URLs_rejected_before_clone")
    (source / "AGENTS.md").write_text("Tracked repository instructions win.\n")
    git("-C", str(source), "add", "AGENTS.md")
    git("-C", str(source), "-c", "user.name=Operator", "-c", "user.email=operator@invalid.local",
        "commit", "-m", "Repository guidance")
    try:
        module.prepare({**payload, "name": "tracked-conflict"}, state)
    except ValueError as error:
        assert "never overwrite" in str(error)
    else:
        raise AssertionError("Conflicting tracked guide overwritten")
    assert (state / "worktrees/tracked-conflict/AGENTS.md").read_bytes() == (source / "AGENTS.md").read_bytes()
    controls.append("conflicting_tracked_guidance_preserved")
    tracked = (source / "AGENTS.md").read_bytes()
    (state / "tracked-guide.md").write_bytes(tracked)
    result = module.prepare({**payload, "name": "tracked-ok", "guidance_file": "tracked-guide.md",
                             "guidance_sha256": hashlib.sha256(tracked).hexdigest()}, state)
    assert result["guidance_origin"] == "repository"
    controls.append("matching_repository_guidance_retained")
print(json.dumps({"passed": True, "controls": controls, "model_calls": 0,
                  "forge_mutations": 0, "GPU_access": False,
                  "source_sha256": {name: hashlib.sha256((probe / name).read_bytes()).hexdigest()
                                    for name in ("clone_operator.py", "fixture-guide.md", "qualify.py")},
                  "scope": "Local Git/software controls only; new full-case CLI/context admission still required"}))
