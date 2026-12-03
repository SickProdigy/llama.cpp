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
