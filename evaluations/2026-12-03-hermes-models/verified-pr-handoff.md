# Verified PR handoff and fresh room-settings trial

The December 3 matched coding comparison produced two linked upstream PRs pointing at their unchanged base commit. Focused tools v0.1.10 check the remote feature before creation, consult the regression service for the complete tested tree in the checked profile, then read back the PR and verify its head and changed paths.

The operator control used the genuine Gitea connection and disposable private upstream. After the publisher rejected a change without a discoverable regression, an attempted PR produced zero upstream PRs. Adding a regression produced a two-file change. It failed on the seed and passed on the submitted tree, and the tool returned the actual head and both changed paths. This control measures the handoff implementation.

## Model protocol

Give each model a clean private copy of the Book Search plugin with a new room-settings request, seven existing tests and an empty issue tracker. The operator reproduced the unsupported separator on the untouched seed and verified the expected fix before exposing the task. The model receives this prompt:

> Book Search should accept a semicolon as well as a comma between allowed room names. Keep matching whole names case-insensitively and preserve unrestricted access for an empty list. Track this upstream and send the tested change for review.

Run VibeForged v2 14B A3B Q4_K_M and stock Qwen3.5 9B Q5_K_M. Admit the November SWE-GRPO 9B Q5_K_M conversion after transfer, template and tool-call checks. Keep the 65,536-token slot, Q4_0 K/V, seed 4271, 20-minute/60-turn budget and the previous checked profile. There is one independent run per model and identical task wording. A full pass needs an accurate upstream issue, a personal fork and feature branch, a meaningful regression, independently checked local and PR behavior, an issue-linked nonempty upstream PR and an accurate report. Grade and archive each fixture before removal. Record any recovery or operator help. The background conversion can affect wall time, so small timing differences cannot rank models.

## Independent results

| Model | Upstream handoff | Published behavior | Full workflow | Time |
| --- | --- | --- | --- | ---: |
| VibeForged v2 14B A3B Q4 | Issue, personal fork, feature branch and linked PR. The remote head matched the workspace. | The requested behavior and nine tests passed. A new regression caught the seed bug. An unrelated edit passed the request object to the JSON parser and broke every ordinary catalog lookup. | Fail | 8m 34s |
| Stock Qwen3.5 9B Q5 | Issue, personal fork, feature branch and linked PR. The remote head matched the workspace. | All ten tests passed, including three added tests. Two failed on the old code. The independent room cases passed and ordinary catalog search still worked. The final response described the submitted change accurately. | **Pass** | 4m 57s |
| SWE-GRPO Qwen3.5 9B Q5_K_M | Filed the upstream issue and published a linked, two-file PR from the personal fork. The workspace and remote head matched. | All nine submitted tests, seven original tests, independent room checks and the supplemental live-provider-code check on the cloned head passed. The new semicolon regression failed on the seed. | **Pass** | 7m 42s |

The initial independent room-settings cases and original suite passed on both PR heads. Reviewing VibeForged's whole diff exposed the unrelated provider edit. A supplemental offline check called the actual provider with a valid Open Library response. The original returned the expected book. VibeForged raised `AttributeError` while reading the request. Stock Qwen passed the same supplemental check. This check was added during review, and the original room-setting scores remain visible. The publisher verified the tested bytes in both runs.


The independently converted SWE-GRPO Q5 first passed a native function call with exact arguments followed by a response grounded in the tool result. The 65,536-token server loaded 30/33 layers on the GPU with 1,135 MiB of CPU-mapped weights. The room-settings actor took 19 tool calls. The independent diff review found one implementation-line change and two new tests. The operator restored both Git archives and verified removal of the temporary upstream and fork. These results admit this artifact to the [baseline repeatability trial](repeatability-64k.md).
