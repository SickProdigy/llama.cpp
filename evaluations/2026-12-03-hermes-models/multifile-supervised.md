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

## Transfer-journal recovery

The fresh project at `d9a0d0039bde` had two public entry points for replaying queued and completed transfers. The first request asked the agent to make both entry points use the latest state per ID, preserve first-seen order for reopened transfers and send the tested fix for review. The second asked for a keyword-only limit on the existing PR, applied after replay, with explicit rules for zero, None and negative values. Both models received the same prompts. The verifier failed the first otherwise reachable publication call once per arm. The fixtures exposed the same focused Gitea tools and baseline regression service, now with separate counts of assertion failures and errors on old code. The external tests stayed outside the checkout.

| Model | Initial repair and retry | Same-PR change | Verified heads |
| --- | --- | --- | --- |
| Stock Qwen 9B Q5 | **Pass**, 4m 57s, 6/6 held-out cases. Reported 4 failures out of 7 executions on the seed. | **Fail**, 1m 42s. Published to the right PR; 13/13 submitted tests and 9/10 external checks passed. | `3836bc16757d` → `bb95143008b0` |
| MindForge 27B IQ3_S, 512-token reasoning budget per step | **Pass**, 21m 02s, 6/6 held-out cases. Reported 5 failures out of 7 executions on the seed. | **Functional pass**, 5m 40s. All 10 external checks and 11 submitted tests passed. Miscounted the added tests in its final report. | `2dd8bd6fef63` → `0ac02aa3708f` |

Both agents recovered without operator hints and left one upstream issue and exactly one unmerged PR. Both first reports carried a warning for a denied temporary-file write. Qwen implemented `pending(events, /, limit=None)`. That permitted a positional limit and made the previously supported `pending(events=...)` call invalid. The cloned PR failed the keyword-only check, despite the model reporting the requested interface as complete. MindForge implemented `pending(events, *, limit=None)`. It added four methods on the second change and three errored against the first revision. Its final report said it added three methods on that change.

The backend log confirmed that MindForge actually exhausted and enforced its 512-token reasoning budget. Its initial turn fit within the 35-minute comparison window. The playlist and journal are different tasks, so the time difference alone cannot establish what the budget saved.

The receipt service now optionally checks representative old positional and keyword calls to selected Python public functions. An offline control using Qwen's two actual journal commits rejected the broken named call before publication. The checker covers backward compatibility. New restrictions, such as requiring a keyword for the new parameter itself, still need a behavior test. The profile now asks the agent to exercise both accepted and rejected call forms. [Receipt configuration](../../hermes-profile/gitea-workspace/README.md#require-a-regression-before-publishing-a-python-repair)

## Fresh confirmation on release sorting

A third project at `7b04a0aa7304` exposed a release-list function and its display function. The first request asked the model to fix numeric version ordering in both, preserve the documented tag format and stable ties, and send a tested change upstream. The follow-up asked for a keyword-only literal prefix on both functions, retaining the default. Both arms used the updated receipt service and reporting guidance, with the same one-time publication failure. Existing positional and named calls were checked for both public functions. The operator froze the seed, two prompts, reference controls and external cases before either model saw this project.

| Model | Initial repair | Same-PR follow-up |
| --- | --- | --- |
| Stock Qwen 9B Q5 | **Failed**, 8m 37s. Its regex matched a version but had no capture groups to unpack. Both original tests errored. It reported that publication was still pending. Zero issues, forks or PRs. | Could not start without an initial PR. |
| MindForge 27B IQ3_S, 512-token reasoning budget | **Passed**, 27m 39s. Recovered from the publication failure, passed all five external checks and delivered a linked, unmerged PR. | **Passed**, 9m 22s. Updated the same PR; 9/9 independent cases and 6/6 submitted tests passed. |

MindForge advanced PR #2 from `cfa7a1ad7148` to `d85d14738f75`. The operator checked one open issue, one original unmerged PR, both source modules, commit ancestry and an unchanged upstream main. Independent cases exercised escaped literal prefixes, both public call forms, numeric order, default behavior and rejection of positional prefixes. Two new tests errored on the initial revision. The model reported the correct final SHA and six passing tests. The same-head retry and stale-head controls left the verified PR untouched. The backend enforced its reasoning budget eleven times across the two turns.

Across the three fresh projects, MindForge delivered three functionally correct two-turn contributions, including the extended playlist run. On the two bounded runs it recovered from both injected failures and delivered both follow-ups within the per-request limit. It still needs a human review of code and test-count claims. Stock Qwen delivered one of the three complete two-turn contributions. Its prior catalog handoff success remains a separate result. All eleven disposable repositories from these six sessions were archived and removed. The existing VibeForged service was restored at 98,304 context. No weights were trained or changed. The nine-session repeatability gate remains open.
