# P100 Hermes comparison

## Model pass/fail matrix

The [28-artifact coverage matrix](catalog-64k/README.md) tracks the common cache, same-PR and recovery tests at 64K.

Browse the [model breakdown](../../model-breakdown/README.md) for artifact details and earlier evaluations of each checkpoint.

[December 5 matched reliability trial](dec05-repeatability.md) compares stock Qwen3.6-27B, MindForge and SWE-GRPO on fresh projects at 64K.

The December 4 follow-up tested an initial multi-file change and a dependent update on the same PR. These are functional grades from independent clones. “Extended pass” includes completion beyond the 35-minute first-request limit.

| Dedicated P100, 64K | Playlist exchange | Transfer journal | Release listing |
| --- | --- | --- | --- |
| [Stock Qwen3.5 9B Q5](../../model-breakdown/qwen35-9b.md) | Pass | Fail, wrong public signature | Fail, no PR |
| [MindForge 27B IQ3_S](../../model-breakdown/mindforge-27b.md) | Extended pass | Pass | Pass |

MindForge used a 512-token per-step reasoning budget for journal and release listing. Both included a recoverable publication error. It is the leading supervised multi-file candidate here. [Timings, grades and remaining reporting errors](multifile-supervised.md) · [Tested configuration](../../hermes-profile/issue-contributions.md#mindforge-on-a-dedicated-16-gib-p100)

On the subsequent [Nicotine+ plugin comparison](wolfram-plugin.md), stock Qwen3.6-27B and its MindForge fine-tune both passed the repair and same-PR follow-up. The first verified PR arrived in 14m 25s for the parent and 25m 50s for MindForge. Bolt ended after a textual tool call.

A separate short routing comparison on December 4 gave Bolt E4B Q4_K_M and VibeForged v2 Q4_K_M two live ticket reads each. Both selected Gitea when the owner named only the ticket and the project context identified its origin. [Prompts, timings and candidate comparisons](bolt-gitea-routing.md)

The matched 64K trial used the verified-handoff Hermes profile. A functional pass means the requested change arrived on the intended, independently tested PR. A strict pass also requires accurate reporting. The predeclared milestone is 8/9. Each configuration stopped after two strict misses. [Case-by-case evidence, including the separate feedback comparison](repeatability-64k.md).

| Model | Strict passes / attempts | Functional passes / attempts |
| --- | ---: | ---: |
| [Stock Qwen3.5 9B Q5](../../model-breakdown/qwen35-9b.md) | 2/4 | 3/4 |
| [SWE-GRPO Qwen3.5 9B Q5](../../model-breakdown/swe-grpo-9b.md) | 2/4 | 2/4 |
| [Ministral 3 8B Instruct Q5](../../model-breakdown/ministral8-instruct.md) | 0/2 | 0/2 |

On December 4, both Qwen Q5 models opened one correct PR and advanced it on request with the updated profile. Both final heads passed 8/8 independent checks. Stock Qwen took 4m 10s total across the two requests and SWE-GRPO took 4m 18s. [Same-PR handoff and actual prompts](same-pr-continuation.md).

Seven of the 24 GGUF files in the main model directory entered the December 3 comparison. All seven ran the same small inventory repair and the same shipment contribution. All seven passed the inventory behavior checks. None delivered a qualifying upstream PR on shipment with the original tool setup. Hermes-Codex passed the shipment reference in 2m 35s using its own account and MCP connection. [Local comparison](scoped-contribution.md) · [Codex reference](hermes-codex-reference.md)

The **issue-to-PR** column records whether the model ever passed the full coding workflow in this December comparison. A pass requires an upstream ticket, a personal fork and feature branch, a correct fix, an effective regression that was run, and a linked PR whose submitted files the operator verified. The later tasks and Hermes profiles varied by model. [Publication evidence](workspace-publisher.md) · [Fresh repeatability checks](checked-regressions.md)

| Local model | Inventory repair | Issue-to-PR | Latest profile with pre-publication test checks |
| --- | --- | --- | --- |
| [Qwen3.5 9B Q5](../../model-breakdown/qwen35-9b.md) | Pass¹ | **Pass** on activity intervals in 3m 54s. A resumed turn updated the same PR. | **Pass** on Book Search room settings in 4m 57s with the verified handoff. **2/4 strict, 3/4 functional** in the [64K repeatability trial](repeatability-64k.md). Earlier profiles scored 0/2 in matched coding and 0/3 in the first reliability trial. |
| [Ministral 3 8B Instruct Q5](../../model-breakdown/ministral8-instruct.md) | Pass | **Pass** on the queue planner in 6m 52s, including a regression that caught the original bug. | **0/2** in the [64K repeatability trial](repeatability-64k.md). One functional catalog fix stayed on its fork. Also 0/2 in earlier matched coding. |
| [FableVibes 14B A3B Q4](../../model-breakdown/fablevibes.md) | Pass | **Fail.** Release fix stayed local. The SonicRatings recording-title patch failed its own test. | Untested. |
| [gpt-oss 20B MXFP4](../../model-breakdown/gpt-oss-20b.md) | Pass | **Fail.** Fixed queue ordering locally and opened an issue. Its test passed on the bug, and it opened no PR. | Untested. |
| [VibeForged v2 14B A3B Q4](../../model-breakdown/vibeforged-v2.md) | Pass¹ | **Fail.** Shipment timed out. The timezone PR targeted its own fork and contained a broken patch. | **Fail** on Book Search room settings with the verified handoff. The linked PR fixed room settings and broke ordinary catalog lookup. The earlier matched trial also passed local repair checks. |
| [Granite 4.2 8B Q6](../../model-breakdown/granite42-8b.md) | Pass | **Fail.** Fixed shipment locally and made no forge writes in the matched run. | Untested. |
| [Original Ornith 1.5 9B Q6](../../model-breakdown/ornith15-9b.md) | Pass | **Fail.** Fixed shipment locally and opened the upstream issue. Timed out without a PR. | Untested. |
| [SWE-GRPO Qwen3.5 9B Q5](../../model-breakdown/swe-grpo-9b.md) | Untested on inventory | **Pass** on the verified Book Search room-settings PR in 7m 42s. | **2/4 strict, 2/4 functional** at 64K after local conversion and native tool admission. [Exact comparison](verified-pr-handoff.md). |
| [MindForge 27B IQ3_S](../../model-breakdown/mindforge-27b.md) | Untested on inventory | **Pass** on disabled notifications in 18m 35s. | First repair passed 5/5 held-out checks. The subsequent [multi-file series](multifile-supervised.md) produced three correct same-PR updates, including an extended run. [64K hardware admission](mindforge-64k.md). |

¹ Qwen's inventory grade used reconstructed patch events after a checkout export interruption. VibeForged's exported code passed the inventory checks and its CLI exited with status 1.

The earlier bounded forge tasks explain why VibeForged and FableVibes are still useful controls. Both completed the prescribed issue, branch, commit and upstream PR in 3/3 runs. The coding trials also required the model to diagnose the bug and prove its fix. Older candidates including MiMo, Mellum and the Hermes-adapted 27B have separate results. DeepSeek and SWE-Lego have no scored December row. [Earlier forge matrix](../2026-11-18-required-tools/investigation.md) · [Historical coding results](../../docs/model-evaluation-history.md) · [Candidate tracker](../../docs/p100-candidate-tracker.md)

**Matched coding comparison.** Three models ran five sessions on new Book Search and SonicRatings defects. None delivered a qualifying PR. VibeForged produced the strongest Book Search repair and regression locally. Both linked PRs in this cohort pointed at unchanged branches. The [handoff fix and matched retest](verified-pr-handoff.md) verified the tested tree before creation and the remote PR head afterward. The [64K repeatability trial](repeatability-64k.md) uses that profile. [Five-run matrix, actual context lengths and GPU placement](matched-coding.md) · [Newer long-context candidates](../../docs/p100-candidate-tracker.md#newer-checkpoints-for-long-context-use)

## Ordinary coding measurements

The ordinary inventory task uses a fresh identical baseline for each model. GPU figures are readiness samples at a 98,304-token slot. Elapsed times are measured around the CLI except where noted.

| Model | GPU MiB | Tool calls | Seconds | Independent result |
| --- | ---: | ---: | ---: | --- |
| [Granite 8B Q6](granite-inventory.md) | 11,690 | 11 | 130 | 4/4 on exported checkout |
| [Qwen3.5 9B Q5](qwen9-inventory.md) | 7,348 | 10 | 84.372, Hermes event | 4/4 on reconstructed patches |
| [FableVibes Q4](fable-inventory.md) | 9,028 | 9 | 91 | 4/4 on exported checkout |
| [Ministral 8B Instruct Q5](ministral-inventory.md) | 9,904 | 10 | 69 | 4/4 on exported checkout |
| [Original Ornith 9B Q6](ornith-inventory.md) | 7,966 | 14 | 125 | 4/4 on exported checkout |
| [VibeForged Q4](vibe-inventory.md) | 9,028 | 19 | 116 | 4/4 on exported checkout, CLI exit 1 |
| [gpt-oss 20B MXFP4](gptoss-parser.md) | 12,220 | 11 | 99 | 4/4 on exported checkout |

Ministral has the shortest elapsed time among completed runs with exported checkouts. Qwen has the lowest observed readiness memory and its workspace export was interrupted. These results cover one small repair. The [scoped Gitea contribution](scoped-contribution.md) used a different task with a fresh private upstream per arm.

## Scoped Gitea contribution

All scored arms used a 98,304-token slot with q4 KV. The local column
reports independent file and test checks. Forge columns report observed
writes, even when Hermes returned a successful exit code.

| Model | Seconds | Tool calls | Local repair | Upstream issue | Personal fork | Published feature / PR |
| --- | ---: | ---: | --- | --- | --- | --- |
| [Qwen3.5 9B Q5](../../model-breakdown/qwen35-9b.md) | 248 | 38 | Pass | Yes | Yes | No |
| FableVibes Q4 | 196 | 35 | Pass | Yes | No | No |
| Ministral 8B Instruct Q5 | 80 | 12 | Pass | No | No | No |
| Original Ornith 9B Q6 | 720, timeout | 28 | Pass | Yes | No | No |
| VibeForged Q4 | 720, timeout | 29 | Fail | No | No | No |
| [gpt-oss 20B MXFP4](../../model-breakdown/gpt-oss-20b.md) | 196 | 30 | Pass | Yes | No | No |
| Granite 8B Q6 | 340 | 25 | Pass | No | No | No |

Granite's earlier unaligned-checkout trial opened an issue. The table
uses its matched recheck. The disposable control exercised the write
chain. All model PR lists were empty on operator readback and fixture
issues were closed. Direct Git and direct API access were unavailable
inside the actor, while the scoped Gitea MCP tools were reachable. This
measures whether each model can discover and use the configured route
without per-task instructions. The outcome may differ in a harness that
also provides authenticated Git access to an approved fork.

## Initial shortlist after the shipment comparison

1. **Qwen3.5 9B Q5 for the next Gitea workflow test.** It had the
   lowest readiness VRAM and was the only model to create both the upstream
   issue and its personal fork. It needs to complete publication and stop
   retrying direct Git. The ordinary coding score is based on reconstructed
   patch events after an interrupted checkout export.
2. **Ministral 8B Instruct Q5 for local repairs.** It had the quickest
   verified exported inventory and shipment repairs. It needs to use MCP
   for requested upstream actions.
3. **FableVibes Q4 as the community control.** It passed both repairs and
   opened an issue, with lower observed readiness VRAM than Granite and
   gpt-oss. It assumed a fork existed and left publication incomplete.

Keep Granite as an official instruct comparison. Ornith produced a sound
repair but timed out after targeting publication at upstream. gpt-oss
also repaired the code and opened the issue, with unparsed Harmony tool
outputs during the longer run. VibeForged remains the production control
and had no correct shipment fix by the time limit.

The next experiment should hold the weights fixed and test a reusable
Hermes profile that derives upstream from the Git remote and specifies
how to publish through Gitea MCP. Use a fresh task and verify that the profile
works without a task-specific checklist or operator edits. No model earned
an autonomous issue-to-PR pass in this cohort. The results support a
harness test before selecting a checkpoint for retraining.

## SWE-Lego 8B artifact deferral

A Hugging Face model API check found the [original Lego-X checkpoint](https://huggingface.co/Lego-X/SWE-Lego-Qwen3-8B/tree/00f37992485b78e9579a2674161d512781aee21e)
at revision `00f37992485b78e9579a2674161d512781aee21e`. Its four
Safetensors shards total 16,381,516,824 bytes. The exact-name model search
returned the source and derivative checkpoints, with no verifiable GGUF for
that revision. The [quantization request](https://huggingface.co/mradermacher/model_requests/discussions/1699)
lists the model as queued. The fast model filesystem had approximately
731 MB available above the 100 GiB reserve at the check, below even the
source download size. No weights were downloaded or evaluated. Revisit
issue #2 when an exact quant is verified or the source and conversion
output can be staged within the reserve.

The [Qwen routing skill comparison](qwen-routing.md) tested the same Q5 weights on two fresh fixtures with the old and corrected Gitea PR skill.

The [deployed Hermes-Codex reference](hermes-codex-reference.md) completed the same shipment workflow in 155 seconds using its own Gitea MCP. Independent checks passed on the submitted PR head. The local milestone remains open.

With the full Gitea skills synchronized, [timezone cutoff](event-window.md) and [stable release selection](release-index.md) tested fixing an existing issue from a selected checkout. Hermes-Codex published verified upstream PRs on both. Local Qwen repaired numeric release selection and created its fork branch, but the remote head stayed at the seed. VibeForged published a broken timezone patch in a PR targeting its own fork. The other Qwen timezone run was interrupted by storage pressure.

The [matched stable-release retest](release-retest.md) compared FableVibes, Ministral and gpt-oss with the earlier Qwen and Codex runs. All four local models fixed numeric ordering. FableVibes and gpt-oss also created personal fork branches. Every local model left the fix unpublished. gpt-oss is the independent-family candidate for the next publication test.

The [workspace-publisher trial](workspace-publisher.md) subsequently produced a verified Qwen upstream PR on a fresh existing-issue repair in 252 seconds. The final URL used the internal host.

## Fixture retirement

On December 3 the operator archived and removed 135 verified disposable repositories from the two test accounts. Authenticated readback confirmed their removal. The private archive contains independently restored Git bundles, issue and review records, and 79 PR patches. Of those PRs, 35 targeted two real upstream projects. The owner approved closing all 35 before removing their source forks. The upstream repositories remain available, and the archived heads and patches preserve the two proposed bug fixes for review. Historical fixture URLs in the reports can now return 404.

New runs follow the [operator cleanup procedure](../write-workflow-protocol.md#operator-cleanup-for-new-runs) after grading, including when a run fails or times out.
