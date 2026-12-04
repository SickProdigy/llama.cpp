# Multi-file Gitea contributions on one P100

On December 4, 2026, stock Qwen3.5 9B Q5_K_M and MindForge 27B IQ3_S received the same two owner requests on separate disposable playlist repositories. An operator cloned each published PR revision and graded it independently. Both models delivered a working two-module repair and updated the original PR. Stock Qwen finished in 14m 13s across both requests. MindForge needed an extended first turn.

## Playlist exchange

| Model | Original multi-file repair | Follow-up on the same PR | Verified heads |
| --- | --- | --- | --- |
| Stock Qwen3.5 9B Q5 | 11m 10s. 7/7 held-out checks. The final report overstated the new regression coverage. | 3m 03s. 11/11 held-out checks and 9/9 submitted tests. | `4fea1934da38` → `f9e1f7fcc485` |
| MindForge 27B IQ3_S | No PR by 35m. The original gateway turn eventually opened the PR and finished its report in about 58m. 7/7 held-out checks. | 25m 26s. 11/11 held-out checks and 11/11 submitted tests. | `8fdb846cf819` → `82a049056894` |

The first owner request was “The playlist importer and exporter corrupt artist names with commas and titles containing double quotes. Fix both directions to use standard CSV quoting and preserve the existing plain-file format. Track the bug upstream and send the tested change for review.”

The follow-up was “On that same PR, add an optional keyword-only delimiter to both loads and dumps so we can exchange tab-separated playlists too. Keep comma as the default and preserve quoting for the selected delimiter.”

Both arms started at `be89a396b357`, with the same selected Hermes profile, verified Gitea handoff, model-facing tools, engineering defaults, regression checker, seed 4271, 60-turn limit and a 35-minute comparison window per request. The model and its template differed. Each model had the dedicated P100 and a single 65,536-token slot with Q4_0 K/V. The backend offloaded 33/33 Qwen layers and 65/65 MindForge layers. Device use at readiness was 6,900 and 13,520 MiB respectively. The everyday service was restored after each arm.

Each upstream had one issue, one personal-fork feature branch feeding the original open PR, and its initial main commit. On each second review, the operator verified ancestry, the complete changed file list, the original and submitted suites, and all eleven external cases. The second-stage tests failed on the first PR revision for both models. Stale-head and identical-retry controls preserved each final commit. Neither PR was merged.

### Where time and supervision mattered

Stock Qwen copied two existing tests into its new test file, then reported five new regressions. Seven tests did run. Three failed on the original bug. A denied scratch-file write also produced a Hermes warning and a nonzero first CLI result. The remote diff, both source modules, all submitted tests and three effective regressions were verified independently.

At the 35-minute cutoff MindForge's local fix passed all seven external behavior checks. Its two original tests still passed on the seed, and there was no issue, fork or PR. The disconnected CLI left the original turn running in the same gateway. The operator saved the cutoff and queued a generic continuation. Gitea recorded the PR at about 55 minutes, before Hermes delivered the queued continuation. The original response correctly reported eight passing tests and five failing cases, but also described all six added tests as failing on the original implementation. The follow-up resumed the persistent conversation after restarting the isolated gateway. Hermes compacted approximately 55,888 tokens to 25,472. MindForge removed a scratch file after its first publication attempt was rejected, then advanced the correct PR and accurately reported the final test total.

The operator archived the four fixture repositories, restored their Git bundles for verification and confirmed deletion. These are supervised results from a small Python project. The broader repeatability milestone requires nine independent sessions. [Milestone board](https://github.com/SickProdigy/llm-training/blob/main/docs/coding-agent-milestones.md)
