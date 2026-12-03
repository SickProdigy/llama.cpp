# P100 Hermes comparison

For coding through Gitea, start with the [Qwen and Ministral PR results](workspace-publisher.md#issue-linked-focused-tools) and the [working Qwen configuration](../../hermes-profile/issue-contributions.md). Both models delivered a tested fix from a personal fork. Qwen also updated the same PR from a resumed session. The [three fresh checked-profile trials](checked-regressions.md) produced two linked PRs and no strict complete pass. The tables below retain the earlier configurations for comparison.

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
| Qwen3.5 9B Q5 | 248 | 38 | Pass | Yes | Yes | No |
| FableVibes Q4 | 196 | 35 | Pass | Yes | No | No |
| Ministral 8B Instruct Q5 | 80 | 12 | Pass | No | No | No |
| Original Ornith 9B Q6 | 720, timeout | 28 | Pass | Yes | No | No |
| VibeForged Q4 | 720, timeout | 29 | Fail | No | No | No |
| gpt-oss 20B MXFP4 | 196 | 30 | Pass | Yes | No | No |
| Granite 8B Q6 | 340 | 25 | Pass | No | No | No |

Granite's earlier unaligned-checkout trial opened an issue. The table
uses its matched recheck. The disposable control exercised the write
chain. All model PR lists were empty on operator readback and fixture
issues were closed. Direct Git and direct API access were unavailable
inside the actor, while the scoped Gitea MCP tools were reachable. This
measures whether each model can discover and use the configured route
without per-task instructions. The outcome may differ in a harness that
also provides authenticated Git access to an approved fork.

## Shortlist before retraining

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
