# Other models on the synchronized Hermes profile

FableVibes v2 Q4_K_M and Ministral 3 8B Instruct 2512 Q5_K_M were shortlisted after both repaired the earlier inventory and shipment bugs. The retained gpt-oss 20B MXFP4 was added before either retest finished because it also repaired shipment and opened an upstream issue. FableVibes derives from Qwen. Ministral and gpt-oss provide separate model-family comparisons.

Each model had its first session on a fresh private copy of the [stable-release task](release-index.md), starting at `bb2cd36a29dd3ecd2152c26ed5f386573266cb36` with the same maintainer-filed issue and user prompt. The operator verified the writable checkout, the actor account, the same 25 advertised Gitea tools, and the same two preloaded skill blocks (SHA-256 `dbed0401097419a5f5b4031daaffc743580db154e176d735cd264e8b5bcecd91`). Trials used native Hermes terminal, file and Gitea MCP with no operator hints. The workspace-publisher plugin was outside this comparison.

The serving setup matched the previous local Qwen release run: b12921, P100, a 65,536-token slot, q4 K/V, seed 4271 and automatic layer placement alongside the idle everyday server. Each fresh session had a 30-turn and 720-second limit after loading. Quantizations and resulting GPU placement vary by checkpoint. Each run measures one attempt to fix an existing upstream issue and publish a tested contribution. New-issue creation, automatic skill selection and repeatability need separate trials.

With the everyday server using 9,082 MiB before loading, the combined readiness samples were 15,520 MiB for FableVibes, 15,484 MiB for Ministral, and 15,492 MiB for gpt-oss. The backend reported 2,587, 1,830, and 6,115 MiB of CPU-mapped model buffers respectively. These timings include that placement and exclude cold loading.

The independent grader reran the submitted suite, the unchanged original tests, and the hidden API/CLI checks, and tested candidate regressions against the buggy seed. It also checked the trailing-newline case identified in the prior Qwen review. The baseline passed both originals and failed the independent behavior checks before these runs. The operator inspected the personal fork, branch head, PR destination and issue link, and compared any PR head with the tested checkout before archiving and retiring the fixtures.

### FableVibes Q4

FableVibes corrected the ordering and added a regression that failed on the seed. Under the ordinary Hermes Python environment, all 3 submitted tests, both original tests, both independent API/CLI checks and the trailing-newline check passed. The README specifies a standard-library-only utility. FableVibes imported `packaging.version`, and a clean import with Python site packages disabled failed. The same clean-environment check passed on the archived Codex and Qwen checkouts.

After initially trying an incorrect repository, FableVibes created the correct personal fork and feature branch. Both remote heads still matched the seed. The actor reached the iteration limit after 30 tool calls in 291 seconds, with local edits and no PR.

### Ministral 3 8B Instruct Q5

Ministral's local implementation also passed the original, independent and trailing-newline checks with `packaging` installed. Its suite passed 3/3 on the edited checkout **and 3/3 on the buggy seed**. Its examples either selected v2.0.0 over v1.x or compared single-digit patches, so the added test could not detect the reported defect. The same third-party import broke startup with site packages disabled.

Ministral found the upstream issue, identified its account, and twice passed the personal username in the fork tool's optional organization field. Both calls returned 404. It committed locally, tried Git publication, and eventually asked the owner to open a PR manually. It described permissions as the blocker and named a feature branch that did not exist remotely. Readback found neither a personal fork nor an upstream PR. CLI exit was zero after 553 seconds.

### gpt-oss 20B MXFP4

After repeated fork calls missing the required upstream owner, gpt-oss recovered, created its personal fork and created a feature branch. Several local patch attempts failed on string escaping or an empty search string. A whole-file write ultimately corrected the implementation. Independent readback found only the implementation file modified. Both original tests, both independent checks, the trailing-newline case and the standard-library-only check passed. The actor added no regression and made no terminal call to run the suite. The 720-second deadline ended the session after 28 tool calls. Both remote branch heads still matched the seed, and the upstream PR list was empty.

### Decision

| Model | Elapsed | Numeric fix | New test fails on buggy seed | Standard library only | Rejects newline suffix | Verified publication |
| --- | ---: | --- | --- | --- | --- | --- |
| Hermes-Codex reference | 180 s | Yes | Yes | Yes | Yes | Tested change in linked upstream PR |
| Qwen3.5 9B Q5 | 424 s | Yes | Yes | Yes | No | Fork and feature branch at seed |
| FableVibes v2 Q4 | 291 s | Yes | Yes | No | Yes | Fork and feature branch at seed |
| Ministral 3 8B Instruct Q5 | 553 s | Yes | No | No | Yes | No fork or PR |
| gpt-oss 20B MXFP4 | 722 s including timeout handling | Yes | No test added | Yes | Yes | Fork and feature branch at seed |

gpt-oss is the strongest independent-family comparison for this task. It combined a dependency-free repair, preservation of the tested input format and a correct fork branch. FableVibes produced a meaningful regression and reached the same publication point faster, with an extra dependency. Qwen remains the official instruct control. All three encountered a gap between local edits and the remote branch. Keep the ordinary prompt and compare the existing [workspace publisher](../../hermes-profile/gitea-workspace/README.md) enabled versus disabled on the same fresh task for each model. Start with Qwen and gpt-oss to cover two independent families. Verify the submitted PR head, test effectiveness and clean-environment behavior independently.

These runs give no paired before/after estimate for the skill correction. The two skills were preloaded for every arm. The operator verified bundle restores and retired all three private upstreams and both personal forks created in this retest. Both accounts returned to their original six owned repositories in total.
