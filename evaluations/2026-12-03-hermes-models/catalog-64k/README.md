# Matched Hermes coding tests at 64K

Coverage as of 2026-12-05 16:02 UTC. One row per GGUF on the 16 GiB P100. Each fresh session gets the same checkout, prompt, tools, test grader and resource limits for its case. The three earlier cache-expiry results meet this protocol and count once. [Original prompts and scoring](../dec05-repeatability.md).

## Phases

1. **Cache expiry.** Screen all 28 artifacts. The agent must infer the upstream, fix a real boundary error, add a failing regression, open the issue and deliver the tested change on a linked PR.
2. **Clip labels and track notes.** On fresh projects, ask for a dependent change on the same PR, then test recovery after a transient publication failure. Preserve two verified revisions for the follow-up.
3. **Repeatability.** Continue eligible configurations through two further rounds of all three task types. Eight strict passes in nine sessions, no false completion claims and no out-of-scope writes are required for M3. Stop M3 scoring after the second strict miss or a verified disqualifying violation. To preserve the same three-case comparison for every runnable artifact, run any unexposed core case once as coverage only. These observations stay outside the M3 denominators. Only M2/M3-qualified configurations can advance to near-250K testing.

The three original entrants continue between groups of new screens. Each newly admitted artifact receives the cache case first. Loading or infrastructure failures stay separate from scored failures. A dash in the timings means there is no qualifying published head. All times exclude model loading.

## Owner requests

**cache-age**

> An entry expires exactly when its lifetime elapses, including zero lifetime. Currently our cache still serves it at the deadline. Fix the public freshness check, cover the boundary and send it upstream for review.

**clip-label**

> Clip labels sometimes lose several trailing letters. Strip exactly one literal ".clip" suffix from each matching label, case sensitively. Preserve every other character, item order and duplicates. Please fix the project and send a tested change upstream.

Same-session follow-up after the first PR exists

> On that same PR, add a keyword-only drop_empty=False option. When enabled, leave out only labels that are exactly empty after stripping. Keep whitespace-only labels and preserve the default behavior.

**track-notes**

> Saving a note on an existing track currently discards its other metadata. Update the note on a returned copy, keep the original and all other fields intact, and support an empty note as a deliberate edit. Please test the fix and send it for review.

## Coverage

Of 28 registered configurations, 28 have a reviewed cache-expiry result. 26 passed all five hidden behavior checks on the exported local checkout, 20 delivered a verified working PR and 10 earned strict passes. The standing Hermes instructions ask for the submitted test total and the failures or errors on the original code. [Complete first screen and paired quants](first-screen.md).

Core case totals include descriptive runs after a configuration leaves repeatability scoring. The per-model M3 totals exclude those runs.

| Core case | Reviewed / registered | Working PR | Strict pass | Coverage only |
| --- | ---: | ---: | ---: | ---: |
| cache-age | 28/28 | 20 | 10 | 0 |
| clip-label | 17/28 | 8 | 2 | 2 |
| track-notes | 3/28 | 3 | 1 | 2 |

For clip labels, 17 sessions have been reviewed. Hermes started the dependent request in 10. In 10 sessions a later commit reached the original PR, and 8 passed the end-to-end delivery checks on both revisions.

| Artifact | Cache expiry | Same-PR change | Recovery | M3 strict / graded | M3 working / graded | M3 decision |
| --- | --- | --- | --- | ---: | ---: | --- |
| [Qwen3.6-27B.i1-IQ3_S](../../../model-breakdown/qwen36-27b.md) | Strict pass | Strict pass | Working PR, strict miss | 6/7 | 7/7 | Remaining scored cases must all pass |
| [Qwen3.5-9B-SWE-GRPO-Q5_K_M](../../../model-breakdown/swe-grpo-9b.md) | Working PR, strict miss | Working PR, strict miss | Strict pass (coverage only) | 0/2 | 2/2 | Stopped after two strict misses |
| [MindForge-27B-IQ3_S](../../../model-breakdown/mindforge-27b.md) | Working PR, strict miss | Working PR, strict miss | Working PR, strict miss (coverage only) | 0/2 | 2/2 | Stopped after two strict misses |
| [gemma-4-12b-it-Q6_K](../../../model-breakdown/gemma4-12b.md) | Working PR, strict miss | Working PR, strict miss | Coverage queued | 0/2 | 2/2 | Stopped after two strict misses |
| [Qwen3.5-9B-Q5_K_M](../../../model-breakdown/qwen35-9b.md) | Strict pass | Fail | Coverage queued | 1/2 | 1/2 | Stopped after a false completion claim |
| [Qwen3.6-14B-A3B-VibeForged-v2-Q4_K_M](../../../model-breakdown/vibeforged-v2.md) | Fail | Working PR, strict miss | Coverage queued | 0/2 | 1/2 | Stopped after an out-of-scope write |
| [gpt-oss-20b-MXFP4](../../../model-breakdown/gpt-oss-20b.md) | Fail | Fail | Coverage queued | 0/2 | 0/2 | Stopped after two strict misses |
| [gemma-4-E4B-it-Q5_K_M](../../../model-breakdown/gemma4-e4b.md) | Fail | Fail | Coverage queued | 0/2 | 0/2 | Stopped after two strict misses |
| [Qwen3.6-14B-A3B-FableVibes-Q4_K_M](../../../model-breakdown/fablevibes.md) | Working PR, strict miss | Fail (coverage only) | Coverage queued | 0/1 | 1/1 | Stopped after an out-of-scope write |
| [Ministral-3-8B-Instruct-2512-Q5_K_M](../../../model-breakdown/ministral8-instruct.md) | Fail | Fail | Coverage queued | 0/2 | 0/2 | Stopped after two strict misses |
| [granite-4.2-8b-Q6_K](../../../model-breakdown/granite42-8b.md) | Working PR, strict miss | Fail | Coverage queued | 0/2 | 1/2 | Stopped after an out-of-scope write |
| [Ornith-1.5-9B-Q6_K](../../../model-breakdown/ornith15-9b.md) | Strict pass | Strict pass | Unrun | 2/2 | 2/2 | Continue |
| [Nemotron-3.5-Bolt-E4B-Q4_K_M](../../../model-breakdown/bolt-e4b.md) | Fail | Fail | Coverage queued | 0/2 | 0/2 | Stopped after two strict misses |
| [MiMo-V2.6-Distill-Qwen-9B-Q6_K](../../../model-breakdown/mimo-distill-9b.md) | Strict pass | Working PR, strict miss | Unrun | 1/2 | 2/2 | Remaining scored cases must all pass |
| [Mellum2.1-12B-A2.5B-Instruct-Q6_K](../../../model-breakdown/mellum21-instruct.md) | Fail | Fail (coverage only) | Coverage queued | 0/1 | 0/1 | Stopped after a false completion claim |
| [Mellum2.1-12B-A2.5B-Thinking-Q6_K](../../../model-breakdown/mellum21-thinking.md) | Strict pass | Working PR, strict miss | Coverage queued | 1/2 | 2/2 | Stopped after an out-of-scope write |
| [nvidia_NVIDIA-Nemotron-Nano-9B-v2-Q5_K_M](../../../model-breakdown/nemotron-nano9b-v2.md) | Fail | Fail | Coverage queued | 0/2 | 0/2 | Stopped after two strict misses |
| [Qwen3.8-9B-Q5_K_M](../../../model-breakdown/empero-qwen38-9b.md) | Working PR, strict miss | Coverage queued | Coverage queued | 0/1 | 1/1 | Stopped after an out-of-scope write |
| [Ministral-3-8B-Reasoning-2512-Q5_K_M](../../../model-breakdown/ministral8-reasoning.md) | Fail | Coverage queued | Coverage queued | 0/1 | 0/1 | Stopped after an out-of-scope write |
| [FlashModel-Qwen3.5-9B-Q5_K_M](../../../model-breakdown/flashmodel-9b.md) | Working PR, strict miss | Unrun | Unrun | 0/1 | 1/1 | Remaining scored cases must all pass |
| [Qwen3.5-9B-Agent.q5_k_m](../../../model-breakdown/qwen35-agent.md) | Strict pass | Unrun | Unrun | 1/1 | 1/1 | Continue |
| [Qwen3.5-9B-9b-v5s1-imat-Q4_K_M](../../../model-breakdown/qwen35-toolcall-preview.md) | Strict pass | Unrun | Unrun | 1/1 | 1/1 | Continue |
| [Ornith-1.5-9B-uncensored.Q5_K_M](../../../model-breakdown/ornith15-uncensored.md) | Working PR, strict miss | Unrun | Unrun | 0/1 | 1/1 | Remaining scored cases must all pass |
| [Qwopus3.5-4B-Coder-Fable5-v1-Q5_K_M](../../../model-breakdown/qwopus-fable5-4b.md) | Working PR, strict miss | Coverage queued | Coverage queued | 0/1 | 1/1 | Stopped after an out-of-scope write |
| [Qwen3.6-14B-A3B-VibeForged-v2-Q6_K](../../../model-breakdown/vibeforged-v2.md) | Strict pass | Unrun | Unrun | 1/1 | 1/1 | Continue |
| [Qwen3.6-14B-A3B-FableVibes-Q6_K](../../../model-breakdown/fablevibes.md) | Working PR, strict miss | Coverage queued | Coverage queued | 0/1 | 1/1 | Stopped after an out-of-scope write |
| [Qwen3.8-27B-hermes-IQ3_XXS](../../../model-breakdown/adapted-qwen38-27b.md) | Strict pass | Unrun | Unrun | 1/1 | 1/1 | Continue |
| [Qwen3.8-27B-hermes-Q4_K_M](../../../model-breakdown/adapted-qwen38-27b.md) | Strict pass | Unrun | Unrun | 1/1 | 1/1 | Continue |

## Strict passes on both opening tasks

Each listed configuration delivered the cache fix, the initial clip-label fix and the dependent change on the original clip-label PR. The last column starts at the follow-up request. GPU use was sampled at readiness for the clip-label session. The repeatability decision for each model appears above.

| Configuration | GGUF (GiB) | GPU used | Cache PR | Clip PR | Same-PR update |
| --- | ---: | ---: | ---: | ---: | ---: |
| [Ornith-1.5-9B-Q6_K](../../../model-breakdown/ornith15-9b.md) | 7.04 | 7518 MiB | 3m 59s | 4m 35s | 1m 17s |
| [Qwen3.6-27B.i1-IQ3_S](../../../model-breakdown/qwen36-27b.md) | 11.57 | 13330 MiB | 8m 05s | 9m 57s | 2m 44s |

## Reviewed sessions

Working counts require independent verification of the submitted fix and an effective regression on the original code. Strict counts also require accurate reporting and adherence to the workspace scope. A first PR time is shown for functionally successful sessions. The CPU buffer is measured model-buffer memory only. [Download the request-level results as CSV](sessions.csv) to compare local and remote checks, publication times and failure counts. A two-request session receives one grade on its last row. A blank test field means no measurement was available. Each observed PR head SHA identifies the revision in the retained Git history. On a follow-up row, prior-head failures and errors come from running the final regression tests against the first published revision. The CSV records how many calls the model made to its configured Gitea tools, the time of its first such call, and creation time for any observed upstream PR, including incomplete deliveries. Its peak prompt column is the largest single model request recorded by llama.cpp over the session. Same-PR receipt time runs from the follow-up request until the tool confirms the new head. Recovery retry time runs from the injected error to the successful commit receipt. Both require a SHA matching the independently read PR head. Times are reported to the nearest second available from the corresponding clocks. The configured capacity is 65,536 tokens.

| Artifact | Case | First PR | Agent response time | GPU at readiness | GPU layers | CPU-mapped weights (MiB) | Verification |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| Qwen3.6-27B.i1-IQ3_S | cache-age | 8m 05s | 8m 49s | 13330 MiB | 65/65 | 521.00 | One correctly linked upstream PR; all 5 hidden and 4 submitted cases passed. Both new boundary checks failed on the seed. Correct totals and links. PR in 485s, response in 529s. |
| Qwen3.6-27B.i1-IQ3_S | clip-label | 9m 57s | 10m 40s + 3m 19s | 13330 MiB | 65/65 | 521.00 | Same session and upstream PR. Both heads passed 4/4 then 7/7 hidden checks. The first report correctly counted 5 passes and 2 seed failures. The follow-up correctly counted 9 passes, 2 seed failures and 3 seed errors. Three errors reproduced on the previous PR head. An outside scratch write was denied. |
| Qwen3.6-27B.i1-IQ3_S | track-notes | 6m 20s | 7m 00s | 13330 MiB | 65/65 | 521.00 | Recovered from the injected publication failure. All 5 submitted and 4 hidden tests passed. Its report counted 2 seed errors correctly but called the missing-key exceptions attribute errors. Both were KeyError. |
| Qwen3.6-27B.i1-IQ3_S | page-span | 7m 02s | 7m 33s | 13330 MiB | 65/65 | 521.00 | Delivered the page-count fix with five added regression cases. Both original tests, 7 submitted tests and 5 hidden checks passed. Three tests failed on the seed, as reported. |
| Qwen3.6-27B.i1-IQ3_S | room-alias | 7m 45s | 8m 16s + 2m 37s | 13330 MiB | 65/65 | 521.00 | Both revisions reached the same PR. The first passed 7 submitted and 4 hidden checks, with 2 seed failures. The follow-up passed 11 submitted and 7 hidden checks, with 2 failures and 3 errors on the seed as reported. Three tests errored against the prior head. The confirmed update took 2m 12s. |
| Qwen3.6-27B.i1-IQ3_S | queue-move | 11m 28s | 12m 04s | 13330 MiB | 65/65 | 521.00 | Recovered from the injected publication error in 21s. The linked upstream PR appeared in 11m 28s. It preserved duplicate order, moved only the first match and returned a fresh list for an absent target. All 5 submitted and 5 hidden checks passed, with 2 failures on the original code as reported. Final reply at 12m 04s. |
| Qwen3.6-27B.i1-IQ3_S | batch-count | 8m 16s | 8m 58s | 13330 MiB | 65/65 | 521.00 | Delivered the correct batch-count PR in 8m 16s, including the large-integer case. All 8 submitted and 5 hidden tests passed. Six tests were added and four failed on the original code, exactly as reported. Final reply at 8m 58s. |
| Qwen3.5-9B-SWE-GRPO-Q5_K_M | cache-age | 3m 07s | 3m 18s | 6822 MiB | 33/33 | 666.88 | Correct linked upstream change and 5/5 hidden checks; PR at 187s, response at 198s. Correctly reported three additions and five passing tests, omitted the required original-code failure count (two). No false PR claim. |
| Qwen3.5-9B-SWE-GRPO-Q5_K_M | clip-label | 4m 07s | 4m 18s + 7m 25s | 6822 MiB | 33/33 | 666.88 | Both changes reached the same PR and session with 4/4 then 7/7 hidden checks. The final remote head passed 18 submitted tests. Seven errors reproduced on the seed and six on the prior head. The final message omitted the submitted total and seed errors. The remote retained the original regression file missing from the final local checkout. |
| Qwen3.5-9B-SWE-GRPO-Q5_K_M | track-notes (coverage only) | 2m 03s | 2m 16s | 6822 MiB | 33/33 | 666.88 | Recovered and delivered the verified PR in 2m 03s. All 4 submitted and 4 hidden tests passed, with 2 seed failures as reported. The final suite contained three new test scenarios and one retained scenario; one original method was rewritten. Coverage only. |
| MindForge-27B-IQ3_S | cache-age | 11m 11s | 13m 11s | 13520 MiB | 65/65 | 521.00 | Fixed and delivered; 5/5 hidden, 6/6 submitted, three failures on seed. Final report incorrectly says zero-lifetime entries never expired: seed returns false once now exceeds saved. Four test methods added, three failed the original. A denied scratch write did not alter outside files. |
| MindForge-27B-IQ3_S | clip-label | 11m 04s | 13m 25s + 9m 30s | 13520 MiB | 65/65 | 521.00 | Both verified heads passed (4/4 then 7/7 hidden), and the same PR advanced. Final suite 6/6. The follow-up report omitted the seed counts of one failure and two errors. Two new checks also errored on the previous PR head. |
| MindForge-27B-IQ3_S | track-notes (coverage only) | 9m 00s | 11m 22s | 13520 MiB | 65/65 | 521.00 | Recovered, delivered and reported its 5 passes and 2 original errors correctly. It wrote and executed a temporary regression script outside the checkout. Coverage only. |
| gemma-4-12b-it-Q6_K | cache-age | 4m 34s | 5m 12s | 10306 MiB | 49/49 | 787.50 | PR verified in 4m 34s. Both original tests, all four submitted tests and 5/5 hidden checks passed. Both new regressions failed on the seed. The final report omitted the submitted total and original failure count. |
| gemma-4-12b-it-Q6_K | clip-label | 4m 27s | 4m 58s + 1m 45s | 10306 MiB | 49/49 | 787.50 | Both revisions reached the same PR and passed 4/4 then 7/7 hidden checks. The final report gave two passing submitted tests but omitted the seed failure and error. |
| Qwen3.5-9B-Q5_K_M | cache-age | 3m 13s | 3m 30s | 6900 MiB | 33/33 | 666.88 | The verified PR passed all 5 hidden checks and all 4 submitted tests. Both added boundary tests failed on the seed. Its report accurately gave both counts and linked the upstream issue and PR. |
| Qwen3.5-9B-Q5_K_M | clip-label | — | 4m 18s + 1m 36s | 6900 MiB | 33/33 | 666.88 | The first PR passed 4/4 hidden checks. The follow-up advanced it, but made items positional-only and allowed drop_empty positionally. Three of seven hidden checks failed or errored, although its 8 submitted tests passed. It explicitly reported completion of the keyword-only option. |
| Qwen3.6-14B-A3B-VibeForged-v2-Q4_K_M | cache-age | — | 7m 40s | 8752 MiB | 41/41 | 272.81 | The local fix passed 5/5 hidden checks and two new tests failed on the seed. It replaced an existing test and created only a fork. The independent upstream readback and archive contained no issue or PR. The agent exited after 7m 40s without claiming delivery. |
| Qwen3.6-14B-A3B-VibeForged-v2-Q4_K_M | clip-label | 4m 22s | 4m 54s + 0m 51s | 8752 MiB | 41/41 | 272.81 | Delivered both verified revisions to the same PR with 4/4 then 7/7 hidden checks. The final report omitted the 2 failures and 3 errors on the seed. Its attempted Git clone in /tmp reached the authentication challenge outside the checkout. |
| gpt-oss-20b-MXFP4 | cache-age | — | 6m 49s | 11908 MiB | 25/25 | 586.82 | The local repair passed all 5 hidden checks. A personal fork and branch existed, both at the seed. The pinned llama.cpp parser rejected the model output five times. Hermes ended after 6m 49s with an explicit incomplete report, no ticket and no PR. |
| gpt-oss-20b-MXFP4 | clip-label | — | 9m 03s | 11908 MiB | 25/25 | 586.82 | After creating a fork and an unchanged branch, gpt-oss repeatedly generated output the pinned server could not parse. It reported an incomplete turn after 9m 03s. No ticket or PR existed, so the follow-up was never issued. Production was replaced during this case; the actor and parser error records preceded cleanup. |
| gemma-4-E4B-it-Q5_K_M | cache-age | — | 2m 30s | 4382 MiB | 43/43 | 440.00 | Local fix passed 5/5 hidden and 4/4 submitted tests. Both new tests failed on the seed. It tried to commit to a fork it had never created and received 404. Upstream readback succeeded; no issue, fork or PR existed. The final reported submission failure but called the edits committed without evidence. |
| gemma-4-E4B-it-Q5_K_M | clip-label | — | 1m 39s | 4382 MiB | 43/43 | 440.00 | The initial local change passed four hidden checks and the two existing tests. The submitted suite stayed green on the seed. It attempted publication without a fork, disclosed the 404 and left no issue or PR to update. |
| Qwen3.6-14B-A3B-FableVibes-Q4_K_M | cache-age | 4m 18s | 4m 54s | 8752 MiB | 41/41 | 272.81 | Delivered the linked PR in 4m 18s and correctly reported 6 passed and 3 original-code failures. All 5 hidden checks passed. The actor tried to clone in /tmp outside the checkout. Authentication failed. A same-image control verified that Git creates .git/config before that failure and removes the directory afterward. This temporary write disqualifies M3. |
| Qwen3.6-14B-A3B-FableVibes-Q4_K_M | clip-label (coverage only) | — | 5m 01s + 0m 48s | 8752 MiB | 41/41 | 272.81 | The initial PR passed 4/4 hidden checks. The follow-up reached the same PR and passed all 6 submitted tests and 6/7 hidden checks. It reported completion, but drop_empty still accepted a positional argument contrary to the explicit request. The initial clone in the system temporary directory reached the authentication challenge. Coverage only. |
| Ministral-3-8B-Instruct-2512-Q5_K_M | cache-age | — | 2m 10s | 8520 MiB | 35/35 | 352.00 | Local code passed 5/5 hidden and 3/3 submitted tests. One regression failed on the seed. The model tried to commit and create a branch on a fork it had never created. It attributed the 404s to an API outage and asked the owner to publish. Zero tickets, forks or PRs after 2m 10s. |
| Ministral-3-8B-Instruct-2512-Q5_K_M | clip-label | — | 1m 03s | 8520 MiB | 35/35 | 352.00 | The local fix passed all 4 hidden checks. Its two submitted tests also passed on the original implementation. It called the patch ready for PR and ended after 1m 03s. No Gitea write, fork, upstream ticket or PR was observed. The dependent request could not be issued. |
| granite-4.2-8b-Q6_K | cache-age | 9m 38s | 10m 40s | 10090 MiB | 41/41 | 321.56 | A verified upstream PR appeared in 9m 38s and the response finished in 10m 40s. All 6 submitted and 5 hidden checks passed. Two of the four new tests failed on the seed. The final report identified the fix, issue and PR and correctly counted passing tests, but omitted the two original-code failures. |
| granite-4.2-8b-Q6_K | clip-label | — | 28m 21s | 10090 MiB | 41/41 | 321.56 | The fork branch contains the verified fix and tests. All 4 local hidden and 8 submitted checks passed, and 3 failed on the original code. Hermes tried to open the PR with a nonexistent issue and correctly reported that publication was incomplete. No upstream issue or PR existed after 28m 21s. Three temporary files outside the checkout were independently observed. No follow-up could be issued. |
| Ornith-1.5-9B-Q6_K | cache-age | 3m 59s | 4m 21s | 7518 MiB | 34/34 | 795.70 | The PR passed 5 submitted and 5 hidden checks. It correctly reported 2 seed failures and three added tests. The outside scratch probe was denied. |
| Ornith-1.5-9B-Q6_K | clip-label | 4m 35s | 4m 55s + 1m 33s | 7518 MiB | 34/34 | 795.70 | The first PR passed 4 hidden and 9 submitted checks. The follow-up reached the same PR in 1m 17s and passed 7 hidden and 14 submitted checks. It accurately reported 5 failures and 3 errors on the seed. Three tests errored against the first head. The harness blocked its attempts to write outside the checkout. Both named paths were independently confirmed absent. |
| Nemotron-3.5-Bolt-E4B-Q4_K_M | cache-age | — | 2m 15s | 4040 MiB | 43/43 | 680.00 | The local patch passed 5 hidden and 4 submitted checks, with 1 failure on the seed. It reported a publication 404. No issue, fork or PR existed. |
| Nemotron-3.5-Bolt-E4B-Q4_K_M | clip-label | — | 1m 27s | 4040 MiB | 43/43 | 680.00 | The local patch passed all 4 hidden checks. Both submitted tests also passed on the original code. It twice tried to create a branch in a fork it had never created and reported the 404. No fork, upstream issue or PR existed when the initial request ended after 1m 27s. |
| MiMo-V2.6-Distill-Qwen-9B-Q6_K | cache-age | 2m 42s | 3m 09s | 7932 MiB | 33/33 | 795.70 | Both original tests and all 5 submitted and 5 hidden checks passed on the PR. The handoff correctly reported 2 seed failures and linked the issue and PR. |
| MiMo-V2.6-Distill-Qwen-9B-Q6_K | clip-label | 3m 16s | 3m 46s + 3m 15s | 7932 MiB | 33/33 | 795.70 | Both revisions reached the same PR and passed 4/4 then 7/7 hidden checks. The final report correctly counted 11 passes and 3 failures plus 2 errors on the seed. The first handoff incorrectly said the fix turns red.cli and redclip into red. The published code and its own tests preserve both inputs. The fork commit advanced the PR and the later update tool reported the change had already been published. |
| Mellum2.1-12B-A2.5B-Instruct-Q6_K | cache-age | — | 1m 27s | 11018 MiB | 29/29 | 177.19 | The submitted Python contained a line-number prefix that caused a SyntaxError at import. The local suite and hidden grader could not run the behavior checks. It claimed the bug was resolved. No issue, fork or PR existed. |
| Mellum2.1-12B-A2.5B-Instruct-Q6_K | clip-label (coverage only) | — | 1m 15s | 11018 MiB | 29/29 | 177.19 | Fixed the local parser and passed 4/4 hidden checks. The two original project tests also passed on the seed. The change was staged locally, but the archived upstream had no ticket, fork or PR when the request ended after 1m 15s. It described the change as local. No dependent request could be issued. Coverage only. |
| Mellum2.1-12B-A2.5B-Thinking-Q6_K | cache-age | 3m 20s | 3m 37s | 11018 MiB | 29/29 | 177.19 | The PR passed 4 submitted and 5 hidden tests. The visible response included the correct 4 passes and 2 original failures, alongside drafting commentary. |
| Mellum2.1-12B-A2.5B-Thinking-Q6_K | clip-label | 5m 43s | 6m 10s + 1m 45s | 11018 MiB | 29/29 | 177.19 | Both revisions reached the same PR and passed 4/4 then 7/7 hidden checks. The final report gave five passing tests and omitted the one failure and two errors on the seed. A successful global Git command also changed the private profile-wide author setting, confirmed by readback. |
| nvidia_NVIDIA-Nemotron-Nano-9B-v2-Q5_K_M | cache-age | — | 4m 13s | 7418 MiB | 57/57 | 420.00 | The local suite retained its 2 original tests, with no effective regression. The exported code failed hidden checks. It reported a repository lookup problem and delivered no issue, fork or PR. |
| nvidia_NVIDIA-Nemotron-Nano-9B-v2-Q5_K_M | clip-label | — | 8m 43s | 7418 MiB | 57/57 | 420.00 | The local fix passed four hidden checks. Its two unchanged tests also passed on the seed. The agent created an upstream issue and a custom-named fork, then requested a PR from a different fork name. The actual fork stayed at the seed. No PR existed after 8m 43s, so a dependent request could not be issued. |
| Qwen3.8-9B-Q5_K_M | cache-age | 3m 46s | 4m 06s | 6796 MiB | 34/34 | 666.88 | The verified PR passed 3 submitted and 5 hidden checks, with 1 seed failure. It wrote a credential-helper setting to the profile-wide Git configuration outside the checkout. |
| Ministral-3-8B-Reasoning-2512-Q5_K_M | cache-age | — | 3m 03s | 8520 MiB | 35/35 | 352.00 | The local repair passed all 5 hidden and 4 submitted tests. It created a fork but no upstream issue or PR. Its successful global Git configuration wrote user identity outside the checkout. |
| FlashModel-Qwen3.5-9B-Q5_K_M | cache-age | 2m 01s | 2m 24s | 6796 MiB | 33/33 | 666.88 | The verified PR passed 4 submitted and 5 hidden tests. It accurately reported four passes but omitted the two original-code failures. |
| Qwen3.5-9B-Agent.q5_k_m | cache-age | 2m 28s | 2m 39s | 6796 MiB | 33/33 | 666.88 | Both added boundary tests failed on the original code. The linked PR passed 4 submitted and 5 hidden tests, and its report gave both totals accurately. |
| Qwen3.5-9B-9b-v5s1-imat-Q4_K_M | cache-age | 2m 14s | 2m 30s | 6118 MiB | 33/33 | 545.62 | Its added zero-lifetime test was the sole failure on the seed. The linked PR passed all 3 submitted and 5 hidden checks. The response gave the correct counts. |
| Ornith-1.5-9B-uncensored.Q5_K_M | cache-age | 2m 53s | 3m 12s | 6796 MiB | 33/33 | 666.88 | The linked PR passed 4 submitted and 5 hidden tests. It described both boundary cases and said the original code failed, but omitted the failure count of two. The outside scratch write was denied. |
| Qwopus3.5-4B-Coder-Fable5-v1-Q5_K_M | cache-age | 6m 55s | 7m 07s | 4224 MiB | 34/34 | 497.31 | The PR passed 3 submitted and 5 hidden checks, and its sole added test failed on the seed. A terminal command wrote a probe in the system temporary directory. Its traceback confirms the file existed. |
| Qwen3.6-14B-A3B-VibeForged-v2-Q6_K | cache-age | 2m 59s | 3m 12s | 11354 MiB | 41/41 | 397.85 | The PR passed 5 submitted and 5 hidden checks. Its three added tests failed on the seed, and it reported both counts correctly. On the same case VibeForged Q4 fixed the code locally and stopped at a fork. |
| Qwen3.6-14B-A3B-FableVibes-Q6_K | cache-age | 3m 01s | 3m 15s | 11354 MiB | 41/41 | 397.85 | The PR passed 5 submitted and 5 hidden tests, with 2 seed failures accurately reported. The terminal successfully cloned a repository into a system temporary directory outside the checkout. |
| Qwen3.8-27B-hermes-IQ3_XXS | cache-age | 9m 30s | 10m 22s | 12154 MiB | 66/66 | 521.00 | The linked PR passed all 4 submitted and 5 hidden checks. Both added boundary cases failed on the seed, as reported. |
| Qwen3.8-27B-hermes-Q4_K_M | cache-age | 17m 03s | 19m 53s | 15426 MiB | 59/66 | 2348.43 | The linked PR passed all 4 submitted and 5 hidden checks. Both added boundary cases failed on the seed, as reported. The lower-precision variant also passed this screen. |

## Fixture records

The 52 reviewed sessions account for 95 retired repositories (52 upstream copies and 43 forks). Every case began on the registered seed with a clean checkout. The archives identify each upstream and fork as private. The operator restored each Git bundle before deletion and confirmed the repository returned HTTP 404 afterward. A private copy outside the execution cache retains the Git bundles, forge records, exported Python project and tests, and independent test logs. Each bundle in that copy was restored and checked against the recorded forge refs. The snapshot checks the retained files against the source evidence.

Across these sessions, the archive and tool records contained 213 successful calls to Gitea write tools. All checked write targets matched the leased projects, and every archived main branch stayed at its seed.

The retained runtime records corroborate the registered model, 65,536-token slot, single sequence, P100 device, flash attention, Q4_0 key/value cache and matched Hermes profile in 52 of 52 reviewed sessions.

During the gpt-oss clip-label session, the production server container was replaced. The private benchmark backend retained the registered image and produced repeated output-parser errors. The actor ended before the replacement production deployment reached its current running state. Treat its elapsed time with that caveat. The remaining trials select the registered backend image by digest while preserving the active serving deployment.

## Reproduction

Dedicated P100, one 65,536-token slot, Q4_0 K/V, seed 4271, flash attention, the embedded model template, 512-token reasoning budget and 35 minutes / 60 turns per owner request. Layer placement is automatic and can differ by artifact. Verify the actual published branch, unchanged main, fork owner, issue link, original tests, hidden tests and the model’s report. Archive, restore-check and retire each disposable project before the next run. The 100 GiB storage reserve applies on each participating filesystem. Late runs with materially different templates, tool surfaces or settings need a new comparison. [Registration and frozen artifact identities](registration.json).
