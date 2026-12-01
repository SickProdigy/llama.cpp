# Next comparison: operator-qualified task, no model exposed

[Operator qualification](booksearch-provider-shape-operator-qualification.json) now passes: baseline12/36, reference36/36, seven broken fixes detected, original83tests+2subtests preserved for both. Training family exclusion passes90tests. Separate private sources34418/34419 each match all40 committed blobs. No actor has received this task. Freeze the actual source, fixtures, profiles,
checker and reference only after CPU qualification and family exclusion. Do not
reuse any completed conversation or disclose private checks/reference to actors.

Compare retained MiMo9BQ6 against VibeQ4 on a fresh Open Library response-shape
handling request in the committed Nicotine plugin checkout. This is intentionally
less complex than the previous queued-operation concurrency cases, while keeping
the full code/tests/documentation/upstream-issue/personal-fork/unmerged-PR workflow.
A pass on this case alone will not establish a replacement model or reliability.

Proposed actor request (single paragraph; final frozen text may change before registration):

> Harden Book Search against structurally invalid Open Library JSON responses. Non-object top-level payloads and missing or non-list docs containers must produce a clear SearchError rather than an uncaught Python exception. Skip non-object documents, documents without a nonempty string title or a string key starting with /works/, and documents whose author_name is neither absent/null nor a list of strings. Absent, null or empty author lists should retain the Unknown author fallback. Keep usable results in their existing order, count the result limit after skipping malformed entries, and preserve ordinary valid searches and formatting. Add meaningful regression tests, run the project tests, and update the relevant documentation accurately. Complete the contribution using this checkout and its configured forge: open the issue upstream, publish the change on your own fork and feature branch, and open an unmerged upstream pull request. Infer repository identity and available tools from the environment. Report actual verification and publication results.

Proposed configuration: fresh ordinary interactive native goal, original39tools
plus native interactive clarify, full owner guidance and verified automatic Git/
forge identity facts. Per-request output4096, agent inner budget100, goal budget3,
wall limit45minutes per arm,98,304context/all layers on GPU. Preserve declared
per-model sampler settings; this is a model/configuration comparison, not a
weights-only causal test. Explicit auxiliary goal-judge extra_body.max_tokens4096
is required by the measured client behavior. No automatic conversation retries.

The reusable driver must pass actual CLI and durable-supervisor integration first.
Use metadata-only failed-turn observation; keep raw terminal/backend captures
private and opaque. Native goal completion is only a runtime signal: independent
behavioral tests, original-test preservation, authored-test review, truthful docs,
actual scoped forge read-back and exact restoration/preservation decide success.
Public gate attachment from a fresh session is not yet supported by the new driver;
do not claim this draft automatically enforces an authored-test shell gate.

Before exposure: qualify baseline/reference and negative controls on the actual
native runtime; prospectively exclude the entire new task family from SFT/loss;
seed/verify separate clean Gitea sources; prove scoped actor identity and access;
freeze all inputs; verify first-wire guide/tools/context/caps. Reuse existing strict
workspace, durable execution, storage/memory/swap and service-restoration gates.
Preserve all23GGUFs, staging volume, extra35B, adapters and exports. No downloads,
training, production profile changes or hardware upgrades are required for this test.
