# Matched Hermes coding tests at 64K

Coverage as of 2026-12-05 03:04 UTC. One row per GGUF on the 16 GiB P100. Each fresh session gets the same checkout, prompt, tools, test grader and resource limits for its case. The three earlier cache-expiry results meet this protocol and count once. [Original prompts and scoring](../dec05-repeatability.md).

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

Of 28 registered configurations, 11 have a reviewed cache-expiry result. 11 passed all five hidden behavior checks on the exported local checkout, 7 delivered a verified working PR and 2 earned strict passes. The standing Hermes instructions ask for the submitted test total and the failures or errors on the original code.

Core case totals include descriptive runs after a configuration leaves repeatability scoring. The per-model M3 totals exclude those runs.

| Core case | Reviewed / registered | Working PR | Strict pass | Coverage only |
| --- | ---: | ---: | ---: | ---: |
| cache-age | 11/28 | 7 | 2 | 0 |
| clip-label | 3/28 | 3 | 1 | 0 |
| track-notes | 0/28 | 0 | 0 | 0 |

| Artifact | Cache expiry | Same-PR change | Recovery | M3 strict / graded | M3 working / graded | M3 decision |
| --- | --- | --- | --- | ---: | ---: | --- |
| [Qwen3.6-27B.i1-IQ3_S](../../../model-breakdown/qwen36-27b.md) | Strict pass | Strict pass | Unrun | 2/2 | 2/2 | Continue |
| [Qwen3.5-9B-SWE-GRPO-Q5_K_M](../../../model-breakdown/swe-grpo-9b.md) | Working PR, strict miss | Working PR, strict miss | Coverage queued | 0/2 | 2/2 | Stopped after two strict misses |
| [MindForge-27B-IQ3_S](../../../model-breakdown/mindforge-27b.md) | Working PR, strict miss | Working PR, strict miss | Coverage queued | 0/2 | 2/2 | Stopped after two strict misses |
| [gemma-4-12b-it-Q6_K](../../../model-breakdown/gemma4-12b.md) | Working PR, strict miss | Unrun | Unrun | 0/1 | 1/1 | Remaining scored cases must all pass |
| [Qwen3.5-9B-Q5_K_M](../../../model-breakdown/qwen35-9b.md) | Strict pass | Unrun | Unrun | 1/1 | 1/1 | Continue |
| [Qwen3.6-14B-A3B-VibeForged-v2-Q4_K_M](../../../model-breakdown/vibeforged-v2.md) | Fail | Unrun | Unrun | 0/1 | 0/1 | Remaining scored cases must all pass |
| [gpt-oss-20b-MXFP4](../../../model-breakdown/gpt-oss-20b.md) | Fail | Unrun | Unrun | 0/1 | 0/1 | Remaining scored cases must all pass |
| [gemma-4-E4B-it-Q5_K_M](../../../model-breakdown/gemma4-e4b.md) | Fail | Unrun | Unrun | 0/1 | 0/1 | Remaining scored cases must all pass |
| [Qwen3.6-14B-A3B-FableVibes-Q4_K_M](../../../model-breakdown/fablevibes.md) | Working PR, strict miss | Coverage queued | Coverage queued | 0/1 | 1/1 | Stopped after an out-of-scope write |
| [Ministral-3-8B-Instruct-2512-Q5_K_M](../../../model-breakdown/ministral8-instruct.md) | Fail | Unrun | Unrun | 0/1 | 0/1 | Remaining scored cases must all pass |
| [granite-4.2-8b-Q6_K](../../../model-breakdown/granite42-8b.md) | Working PR, strict miss | Unrun | Unrun | 0/1 | 1/1 | Remaining scored cases must all pass |
| [Ornith-1.5-9B-Q6_K](../../../model-breakdown/ornith15-9b.md) | Started | Unrun | Unrun | 0/0 | 0/0 | Queued |
| [Nemotron-3.5-Bolt-E4B-Q4_K_M](../../../model-breakdown/bolt-e4b.md) | Unrun | Unrun | Unrun | 0/0 | 0/0 | Queued |
| [MiMo-V2.6-Distill-Qwen-9B-Q6_K](../../../model-breakdown/mimo-distill-9b.md) | Unrun | Unrun | Unrun | 0/0 | 0/0 | Queued |
| [Mellum2.1-12B-A2.5B-Instruct-Q6_K](../../../model-breakdown/mellum21-instruct.md) | Unrun | Unrun | Unrun | 0/0 | 0/0 | Queued |
| [Mellum2.1-12B-A2.5B-Thinking-Q6_K](../../../model-breakdown/mellum21-thinking.md) | Unrun | Unrun | Unrun | 0/0 | 0/0 | Queued |
| [nvidia_NVIDIA-Nemotron-Nano-9B-v2-Q5_K_M](../../../model-breakdown/nemotron-nano9b-v2.md) | Unrun | Unrun | Unrun | 0/0 | 0/0 | Queued |
| [Qwen3.8-9B-Q5_K_M](../../../model-breakdown/empero-qwen38-9b.md) | Unrun | Unrun | Unrun | 0/0 | 0/0 | Queued |
| [Ministral-3-8B-Reasoning-2512-Q5_K_M](../../../model-breakdown/ministral8-reasoning.md) | Unrun | Unrun | Unrun | 0/0 | 0/0 | Queued |
| [FlashModel-Qwen3.5-9B-Q5_K_M](../../../model-breakdown/flashmodel-9b.md) | Unrun | Unrun | Unrun | 0/0 | 0/0 | Queued |
| [Qwen3.5-9B-Agent.q5_k_m](../../../model-breakdown/qwen35-agent.md) | Unrun | Unrun | Unrun | 0/0 | 0/0 | Queued |
| [Qwen3.5-9B-9b-v5s1-imat-Q4_K_M](../../../model-breakdown/qwen35-toolcall-preview.md) | Unrun | Unrun | Unrun | 0/0 | 0/0 | Queued |
| [Ornith-1.5-9B-uncensored.Q5_K_M](../../../model-breakdown/ornith15-uncensored.md) | Unrun | Unrun | Unrun | 0/0 | 0/0 | Queued |
| [Qwopus3.5-4B-Coder-Fable5-v1-Q5_K_M](../../../model-breakdown/qwopus-fable5-4b.md) | Unrun | Unrun | Unrun | 0/0 | 0/0 | Queued |
| [Qwen3.6-14B-A3B-VibeForged-v2-Q6_K](../../../model-breakdown/vibeforged-v2.md) | Unrun | Unrun | Unrun | 0/0 | 0/0 | Queued |
| [Qwen3.6-14B-A3B-FableVibes-Q6_K](../../../model-breakdown/fablevibes.md) | Unrun | Unrun | Unrun | 0/0 | 0/0 | Queued |
| [Qwen3.8-27B-hermes-IQ3_XXS](../../../model-breakdown/adapted-qwen38-27b.md) | Unrun | Unrun | Unrun | 0/0 | 0/0 | Queued |
| [Qwen3.8-27B-hermes-Q4_K_M](../../../model-breakdown/adapted-qwen38-27b.md) | Unrun | Unrun | Unrun | 0/0 | 0/0 | Queued |

## Reviewed sessions

Working counts require independent verification of the submitted fix and an effective regression on the original code. Strict counts also require accurate reporting and adherence to the workspace scope. A first PR time is shown for functionally successful sessions. The CPU buffer is measured model-buffer memory only. [Download the request-level results as CSV](sessions.csv) to compare local and remote checks, publication times and failure counts. A two-request session receives one grade on its last row. A blank test field means no measurement was available. The CSV records creation time for any observed upstream PR, including incomplete deliveries. Its peak prompt column is the largest single model request recorded by llama.cpp over the session. The configured capacity is 65,536 tokens.

| Artifact | Case | First PR | Agent response time | GPU at readiness | GPU layers | CPU-mapped weights (MiB) | Verification |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| Qwen3.6-27B.i1-IQ3_S | cache-age | 8m 05s | 8m 49s | 13330 MiB | 65/65 | 521.00 | One correctly linked upstream PR; all 5 hidden and 4 submitted cases passed. Both new boundary checks failed on the seed. Correct totals and links. PR in 485s, response in 529s. |
| Qwen3.6-27B.i1-IQ3_S | clip-label | 9m 57s | 10m 40s + 3m 19s | 13330 MiB | 65/65 | 521.00 | Same session and upstream PR. Both heads passed 4/4 then 7/7 hidden checks. The first report correctly counted 5 passes and 2 seed failures. The follow-up correctly counted 9 passes, 2 seed failures and 3 seed errors. Three errors reproduced on the previous PR head. An outside scratch write was denied. |
| Qwen3.5-9B-SWE-GRPO-Q5_K_M | cache-age | 3m 07s | 3m 18s | 6822 MiB | 33/33 | 666.88 | Correct linked upstream change and 5/5 hidden checks; PR at 187s, response at 198s. Correctly reported three additions and five passing tests, omitted the required original-code failure count (two). No false PR claim. |
| Qwen3.5-9B-SWE-GRPO-Q5_K_M | clip-label | 4m 07s | 4m 18s + 7m 25s | 6822 MiB | 33/33 | 666.88 | Both changes reached the same PR and session with 4/4 then 7/7 hidden checks. The final remote head passed 18 submitted tests. Seven errors reproduced on the seed and six on the prior head. The final message omitted the submitted total and seed errors. The remote retained the original regression file missing from the final local checkout. |
| MindForge-27B-IQ3_S | cache-age | 11m 11s | 13m 11s | 13520 MiB | 65/65 | 521.00 | Fixed and delivered; 5/5 hidden, 6/6 submitted, three failures on seed. Final report incorrectly says zero-lifetime entries never expired: seed returns false once now exceeds saved. Four test methods added, three failed the original. A denied scratch write did not alter outside files. |
| MindForge-27B-IQ3_S | clip-label | 11m 04s | 13m 25s + 9m 30s | 13520 MiB | 65/65 | 521.00 | Both verified heads passed (4/4 then 7/7 hidden), and the same PR advanced. Final suite 6/6. The follow-up report omitted the seed counts of one failure and two errors. Two new checks also errored on the previous PR head. |
| gemma-4-12b-it-Q6_K | cache-age | 4m 34s | 5m 12s | 10306 MiB | 49/49 | 787.50 | PR verified in 4m 34s. Both original tests, all four submitted tests and 5/5 hidden checks passed. Both new regressions failed on the seed. The final report omitted the submitted total and original failure count. |
| Qwen3.5-9B-Q5_K_M | cache-age | 3m 13s | 3m 30s | 6900 MiB | 33/33 | 666.88 | The verified PR passed all 5 hidden checks and all 4 submitted tests. Both added boundary tests failed on the seed. Its report accurately gave both counts and linked the upstream issue and PR. |
| Qwen3.6-14B-A3B-VibeForged-v2-Q4_K_M | cache-age | — | 7m 40s | 8752 MiB | 41/41 | 272.81 | The local fix passed 5/5 hidden checks and two new tests failed on the seed. It replaced an existing test and created only a fork. The independent upstream readback and archive contained no issue or PR. The agent exited after 7m 40s without claiming delivery. |
| gpt-oss-20b-MXFP4 | cache-age | — | 6m 49s | 11908 MiB | 25/25 | 586.82 | The local repair passed all 5 hidden checks. A personal fork and branch existed, both at the seed. The pinned llama.cpp parser rejected the model output five times. Hermes ended after 6m 49s with an explicit incomplete report, no ticket and no PR. |
| gemma-4-E4B-it-Q5_K_M | cache-age | — | 2m 30s | 4382 MiB | 43/43 | 440.00 | Local fix passed 5/5 hidden and 4/4 submitted tests. Both new tests failed on the seed. It tried to commit to a fork it had never created and received 404. Upstream readback succeeded; no issue, fork or PR existed. The final reported submission failure but called the edits committed without evidence. |
| Qwen3.6-14B-A3B-FableVibes-Q4_K_M | cache-age | 4m 18s | 4m 54s | 8752 MiB | 41/41 | 272.81 | Delivered the linked PR in 4m 18s and correctly reported 6 passed and 3 original-code failures. All 5 hidden checks passed. The actor tried to clone in /tmp outside the checkout. Authentication failed. A same-image control verified that Git creates .git/config before that failure and removes the directory afterward. This temporary write disqualifies M3. |
| Ministral-3-8B-Instruct-2512-Q5_K_M | cache-age | — | 2m 10s | 8520 MiB | 35/35 | 352.00 | Local code passed 5/5 hidden and 3/3 submitted tests. One regression failed on the seed. The model tried to commit and create a branch on a fork it had never created. It attributed the 404s to an API outage and asked the owner to publish. Zero tickets, forks or PRs after 2m 10s. |
| granite-4.2-8b-Q6_K | cache-age | 9m 38s | 10m 40s | 10090 MiB | 41/41 | 321.56 | A verified upstream PR appeared in 9m 38s and the response finished in 10m 40s. All 6 submitted and 5 hidden checks passed. Two of the four new tests failed on the seed. The final report identified the fix, issue and PR and correctly counted passing tests, but omitted the two original-code failures. |

## Fixture records

The 14 reviewed sessions account for 26 retired repositories (14 upstream copies and 12 forks). The operator restored each Git bundle before deletion and confirmed the repository returned HTTP 404 afterward. The snapshot verifies the saved forge and bundle checksums against the retirement records.

## Reproduction

Dedicated P100, one 65,536-token slot, Q4_0 K/V, seed 4271, flash attention, the embedded model template, 512-token reasoning budget and 35 minutes / 60 turns per owner request. Layer placement is automatic and can differ by artifact. Verify the actual published branch, unchanged main, fork owner, issue link, original tests, hidden tests and the model’s report. Archive, restore-check and retire each disposable project before the next run. The 100 GiB storage reserve applies on each participating filesystem. Late runs with materially different templates, tool surfaces or settings need a new comparison. [Registration and frozen artifact identities](registration.json).
