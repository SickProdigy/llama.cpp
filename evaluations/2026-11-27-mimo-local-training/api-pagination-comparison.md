# Current-owner pagination comparison — November 30

Neither model qualifies as an improved replacement. Both end with broken search reads and no tests or upstream issue/personal fork/PR. The explicit 4096 request/backend cap works; removing the old 512 cap does not by itself produce a correct workflow.

| Configuration | Minutes | Native feature | Independent project tests | Authored regressions | Issue/fork/PR |
| --- | ---: | ---: | --- | --- | --- |
| VibeForged Q4 | 19.53 | 4/28 | 21 failed, 64 passed | None | None |
| MiMo 9B Q6 | 16.85 | 4/28 | 2 failed, 81 passed, 2 subtests passed | None | None |

Vibe removes the dispatcher and `start_search` definition. MiMo preserves those methods but calls an undefined `search_result`; it leaves query propagation, slicing, tests, docs and publication unfinished. MiMo runs compilation/tokenization diagnostics and acknowledges incomplete work at the tool-call limit. Neither runs pytest/unittest/the native helper. Independent grading is not agent verification.

MiMo blames the patch tool for truncating a docstring. The actual backend response #9 already supplies three opening quotes and only one closing quote in its structured patch argument; the same malformed value is in the subsequent request history. The capture does not support editor truncation or output-cap blame. No hidden reasoning was inspected.

Both use the same 40-file source tree, task, generic guide, 39 normal tools, enabled owner guidance, 98,304 context and 30 native iterations. They run serially with all 41/33 layers on GPU, zero study swap and peak aggregate study RAM 7.03/6.94 GiB. Normal Gitea reads succeed without MCP errors. No response finishes for length; maximum outputs are 1,868/3,953 tokens. These are publisher configuration comparisons, not weights-only tests.

Original Hermes/llama services are restored before each CPU grade. All 23 models, templates, profiles, credentials, staged volume, pending owner work and full Codex runtime pass preservation; owned helpers are removed. Minimum observed reserves stay above 100 GiB. Production model/defaults remain unchanged.

This is one dependent episode per model on one correlated feature, not a reliability rate. Task/metadata differ from the earlier 512-token cancellation case, so there is no cap-only causal result. The family and descendants remain excluded from SFT/loss, with no replay or private-grader feedback.

The separate training repository now has a compatible 10-record expert/component seed (9 train, 1 development loss), qualified against the current tools and both actual tokenizers. The forge capture uses an independently qualified development repair, outside this reserved family. It proves data compatibility, not useful specialization; no new training occurred.

[Comparison receipt](api-pagination-comparison.json) · [Vibe detail](api-pagination-vibe-q4-summary.md) · [MiMo detail](api-pagination-mimo-q6-summary.json).
