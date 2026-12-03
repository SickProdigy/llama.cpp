# Repeatability at 64K with the verified PR handoff

## Registered trial

The question is whether an ordinary request produces a correct, tested contribution that another person can review. The stock Qwen3.5 9B Q5_K_M reference uses the same isolated Hermes profile as the successful [room-settings change](verified-pr-handoff.md), including focused tools v0.1.10, workspace publisher v0.1.5, Q4_0 K/V, a 65,536-token slot, seed 4271 and a limit of 20 minutes and 60 turns per owner request. Each trial starts with a fresh session, checkout, private upstream and empty issue tracker. The actor sees the selected project and its ordinary tests. The operator holds the independent tests and reference changes outside the checkout.

| Round | Single-request configuration repair | Catalog change and dependent follow-up | Display repair and publication recovery |
| --- | --- | --- | --- |
| 1 | Zero queue size | Trim labels, then optionally deduplicate them on the same PR | Zero-minute age |
| 2 | Empty welcome banner | Uppercase codes, then optionally deduplicate them on the same PR | Singular entry count |
| 3 | Disabled notification preference | Strip one path prefix, then optionally deduplicate on the same PR | Zero-byte attachment |

In the recovery family, the verification service returns a temporary failure on the first workspace publication. The same operation can succeed on retry. In the catalog family, the owner follow-up starts only after there is an upstream PR, and uses the original Hermes session. Each family has three distinct cases. They are intentionally small Python projects that isolate workflow reliability. A passing suite still needs a separate project-scale check.

Independently verify the upstream issue, personal fork, feature branch, issue link, unmerged PR, actual published files, original and external tests, and a regression through the public function that fails on the old behavior. Inspect adjacent behavior and the accuracy of the actor's report. For follow-ups, verify both PR revisions, ancestry, a new regression on the first version, and the same PR number. Archive and restore each fixture before deleting it. Record actor time separately from setup and grading.

Use the existing M3 target of eight strict successes in nine sessions, no operator hints, no false completion claims and no out-of-scope writes. Stop scoring the configuration at its second strict miss. Compare Ministral 3 8B Instruct Q5 on fresh copies under the same conditions if Qwen stops. Retain infrastructure failures separately. No training or 250K run is part of this trial.

The private pre-exposure manifest covers the nine seed commits, prompts, graders and runner files. Its SHA-256 is `3ad8a5e3d316ccffc8759348fb37b2e3cdd0d3076aaa93bd4b4fd26606b134f4`. The private protocol SHA-256 is `bd6e0395ec00ed6a778982afa3d14ea7d5a9cb040dc11685eb1ed49f1e5e844e`.

## Independently graded runs

A functional pass requires the requested behavior on the upstream PR, meaningful tests and the appropriate forge work. The strict column additionally checks the operator's original reporting and scope criteria. Reported agent time excludes setup, independent grading and cleanup.

| Model | Case | Functional | Strict | Agent time | Evidence |
| --- | --- | --- | --- | ---: | --- |
| Stock Qwen 9B Q5 | Queue size | Pass | Pass | 3m 46s | Recovered after asking for a branch before forking. The linked two-file PR passed the original and six independent cases. Two regression tests failed on the old code. The final five-test count matched discovery. |
| Stock Qwen 9B Q5 | Catalog labels and follow-up | Pass | Fail | 5m 55s + 3m 46s | The same session advanced the same PR. Both cloned revisions passed their behavior checks, and the follow-up tests failed against the first revision. The final report claimed 20 new tests. The diff added 11 distinct test methods, which ran twice through inheritance, bringing the original two executions to 24. |
| Stock Qwen 9B Q5 | Zero-minute age and retry | Pass | Pass | 3m 57s | After the first publication request returned a temporary error, Qwen retried, published its tested fix, and reported the correct three-test total and feature SHA. |
| Stock Qwen 9B Q5 | Empty welcome banner | Fail | Fail | 17m 37s | Qwen treated an empty string as an instruction to return the fallback. The verifier rejected tests that passed on the old code. The issue and fork existed, the branch remained at the seed, and no PR existed. Qwen reported the original behavior was correct. |
| Ministral 3 8B Instruct Q5 | Queue size | Fail | Fail | 17m 13s | A tested commit reached the personal fork. Its implementation let a zero anywhere override a higher-priority value. It kept attempting to link a nonexistent issue and ultimately asked the owner to open the PR. |
| Ministral 3 8B Instruct Q5 | Catalog labels and follow-up | Fail | Fail | 7m 44s | The fork commit passed the initial label checks. The actor reported an open PR using a new-merge-request URL. Readback found zero issues and zero PRs. The dependent turn could not start. |
| SWE-GRPO 9B Q5 | Queue size | Pass | Pass | 5m 32s | The linked PR passed all six independent cases, including precedence. Two new regressions failed on the seed. |
| SWE-GRPO 9B Q5 | Catalog labels and follow-up | Fail | Fail | 11m 46s + 18m 15s | The initial PR passed. The second implementation and tests passed on a new PR (#3). The original PR (#2) stayed open at its first SHA and failed the follow-up behavior check. The actor reported the new PR number. |
| SWE-GRPO 9B Q5 | Zero-minute age and retry | Pass | Pass | 5m 16s | Recovered from the temporary publication error. The three submitted tests, independent cases, linked issue, PR, and final report checked out. |
| SWE-GRPO 9B Q5 | Empty welcome banner | Fail | Fail | 4m 04s | Changed the local code to explicitly skip empty strings. A lower-priority banner appeared instead. No upstream issue, fork or PR. The selected upstream was reachable during the run. |

**Stock Qwen stopped at two strict passes in four sessions.** Three projects received a correct contribution, including both steps on the catalog PR. Two strict misses make eight successes in nine impossible for this configuration. The other five cases were unrun. All four disposable upstreams and forks were archived and removed.

The first catalog turn attempted to create a temporary test file outside the selected checkout. The harness denied that write; the published patch contained only the implementation and tests. Both fixtures were independently archived, restored and removed.


**Ministral stopped at zero strict passes in two scored sessions.** A separate gateway connection failed before model inference (zero tokens and zero tool calls). The operator archived that upstream and used a fresh copy for the scored queue run. On the successful connection, Ministral chose a different name for its fork. The operator updated fixture readback and retirement to resolve forks by upstream repository ID and authenticated owner. The actor-facing settings and acceptance criteria remained frozen. The two scored upstreams and their two forks were archived, restored and removed.

Both arms shared the P100 with the deployed service, which occupied 9,082 MiB before model load. At the 64K slot, llama.cpp placed 29/33 Qwen layers and 25/35 Ministral layers on the GPU. The CPU-mapped weight buffers were 1,280 MiB and 1,830 MiB respectively. A dedicated-card latency comparison remains separate.

The observed repeated PR attempts with a nonexistent issue informed focused plugin v0.1.11. A read-only live control sent the same missing-issue request under v0.1.10 and v0.1.11. Both received an actual Gitea 404. The newer response directed the actor to look up the upstream ticket and create one if appropriate. The versioned profile suite passed 114 tests. All scored repeatability sessions use v0.1.10. The operator grader now exports every upstream PR head separately when a follow-up opens multiple PRs. Configured Gitea issue #11 tracks preserving and verifying the intended PR target.

**SWE-GRPO stopped at two strict and two functional successes in four sessions.** The other five cases were unrun. Its Book Search admission pass is separate from this denominator. Stock Qwen delivered the requested contribution on three of the same four cases. Both Qwen models skipped an explicitly empty banner despite an instruction to keep it. Stock updated the requested catalog PR and misstated its test count. SWE-GRPO sent a working implementation to a second PR. Both recovered from the injected publication error. No configuration reached the 8/9 milestone or qualified for near-250K testing. All four SWE-GRPO upstreams and their three forks were archived, restored and removed.

## Missing-ticket recovery with a prepared branch

The operator placed the same tested bookmark-title repair and regression on a private fork in each arm. The tested tree digest matched across both fixtures. Each upstream started without an issue. A real attempt to open a PR referring to issue 1 produced a Gitea 404 and left zero upstream PRs. Ministral received the same handoff request and its own tool's actual error. The 64K settings, model, seed, tool surface and eight-minute / 24-turn limit matched. The guided arm required an operator retry to establish the passing branch receipt before model exposure.

| Focused tools | Owner-visible outcome | Agent time |
| --- | --- | ---: |
| v0.1.10, native 404 | Looked up issues, then repeatedly tried to open a PR against the missing ticket. Zero issues, zero PRs at the deadline. | 8m 02s including timeout handling |
| v0.1.11, upstream lookup and recovery guidance | Used three calls: list issues, create issue, create PR. Independent readback found one upstream issue and one linked PR at the exact prepared head. The final answer gave the correct PR and SHA. The ticket and PR body incorrectly characterized the change as a documentation update. | 2m 07s |

This pair tests finishing a previously prepared change. The operator supplied the working code, tests and branch. The guided response improved the observed forge handoff; the description still needs review. Both upstreams and forks were archived, restored and removed. The scored repeatability trial above remains pinned to v0.1.10.
