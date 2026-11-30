# Explicit project guidance for future operator checkouts

The completed short comparison inherited an unrelated whole-project guide through its old clone helper. This separate helper requires `guidance_file` (relative to operator state) and its `guidance_sha256` before cloning. It does not silently fall back to that old guide. Existing tracked AGENTS content is preserved and must agree with the declared guidance; a conflicting guide stops preparation without overwriting it.

The generic fixture guide contains workflow/boundary policy, not task answers or native edge-case assertions. Select project-specific additions only when applicable to the actual source tree. Future full-repository fixtures should retain their normal test/native compatibility support; do not give actors private graders or reference fixes.

Credentials are accepted through the operator payload and subprocess environment, not credentialed URLs. No payload or captured Git stderr is printed. Existing checkout paths are refused. The state root defaults to `/state`; local qualification overrides it with a temporary directory through the Python API. Normal helper execution reads one JSON payload on stdin and emits source/guide provenance.

Run `python3 qualify.py` from this directory. It uses local temporary Git repositories, synthetic non-credentials and no model/forge/GPU calls. Four controls cover the pinned guide/clean checkout, wrong hashes/path escapes/credential URLs, preservation of conflicting tracked guidance and retention of matching repository guidance. [Actual receipt](../../scoped-checkout-software-qualification.json).

Status: software-qualified only. This has not modified production, any completed actor/profile/controller, or the running CPU base export. A new independent case still requires source-tree, actual CLI, tool-schema, sampler/cap and actual injected-context admission before model exposure. Do not replay the completed short actors with this helper for a better score.
