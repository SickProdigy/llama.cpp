# Stock Qwen PR handoffs on a dedicated P100

Stock Qwen3.6-27B IQ3_S fixed a public-function parsing bug, opened a linked upstream PR and updated the same PR on a follow-up in both disposable projects. A deterministic handoff produced accurate revision identifiers and regression counts on both published heads in the second project. This is one fresh paired task, outside the December 5 repeatability scores.

| Owner request | Model text, ordinary run | Verified handoff run |
| --- | --- | --- |
| Split a label only at its first equals sign | PR in 6m 42s, final response in 7m 19s. Three submitted tests passed. The same suite had one failure on the original. | PR in 6m 45s, final model response in 7m 22s. Four submitted tests passed. The same suite had one failure on the original. |
| Add a keyword-only option on the same PR | Final response in 4m 36s. Six tests passed. Original code had one failure and one error. | Final model response in 3m 57s. Eight tests passed. Original code had one failure and three errors. |

Both initial published heads passed five independent checks, including repeated delimiters, a leading delimiter, Unicode and whitespace. Both follow-ups passed eight independent checks including rejection of a second positional argument and preservation of an explicitly empty value. The final commits descended from the first and matched the checked out files. Running the final submitted tests against the first PR revisions produced one error in the ordinary run and three in the verified run.

The ordinary raw answers reported the suite counts accurately and omitted full revision identifiers. In the second run the model's follow-up described three new tests failing on old code. Its raw answer omitted the complete original-suite failure and error counts. The owner-visible handoff included the upstream PR link, exact tested head, original implementation revision and the two observed suite summaries. For an open PR the renderer omits the merge-commit field. The published commit subject identifies the follow-up change.

Both sessions used the same seed checkout, owner prompts, Hermes skills, tools and stock 64K model settings, with 13,330 MiB reported in use at backend readiness. Each session generated its own implementation and tests. The second arm recorded the existing regression receipts outside the actor mounts. At each handoff the operator renderer matched the tested tree to a fresh clone of the upstream PR head and read the PR again before displaying the result. PR display time and independent grading are outside the model response timings. Raw answers remain separately scored. This evaluation does not change the production Hermes gateway.

## Workspace and retirement

Tool arguments showed both agents writing and removing a scratch probe within the selected checkout. A separate experiment exercised the actual Hermes terminal function in two isolated workers. Git stayed clean, two project tests passed, and a C program compiled and ran in both. With Hermes home under the checkout its default temporary directory was already inside that tree. An explicit write to the system temporary directory succeeded in the ordinary worker. A read-only worker root with a checkout-local temporary directory refused that write. This covers the tested commands and worker mounts. Adopting it for a full gateway requires qualifying Hermes's writable profile and socket paths separately.

Both upstreams and forks were private disposable copies. Four Git archives were restored and checked before authenticated deletion checks returned 404. The retained registration, prompts, per-turn observations, sanitized answers and scratch results are in [the run record](results.json). The renderer and its negative controls are in [the evaluator](../harness/README.md#verified-pr-handoff).
