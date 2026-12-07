# P100 coding-agent candidate tracker

The [model breakdown](../model-breakdown/README.md) connects each checkpoint and quantization to the evaluations behind its current role.

Updated December 5, 2026. Tracking issues live on the configured Gitea service under `sickprodigy/llama.cpp`. The [P100 Hermes comparison](../evaluations/2026-12-03-hermes-models/README.md) records the ordinary coding task, and the [shipment contribution comparison](../evaluations/2026-12-03-hermes-models/scoped-contribution.md) records local correctness and Gitea readback.

Hermes Agent is the primary harness. [Deferred alternatives](harness-alternatives.md) are tracked in Gitea #7/#8 and the existing SWE-Lego #2 route.

The December 5 matched comparison in Gitea #13 covered all 28 retained GGUF configurations at 64K. Twenty delivered the cache-expiry PR, 13 delivered both revisions on the same PR, and 18 delivered the recovery PR. Twelve delivered all three core tasks. No configuration reached the unattended 8/9 gate. The results include per-request timings, peak prompt sizes, scope violations and the reasons scoring stopped. [64K catalog comparison](../evaluations/2026-12-03-hermes-models/catalog-64k/README.md).

## Current candidates

| Gitea issue | Candidate | Verified stage |
| --- | --- | --- |
| #5 | Qwen3.5 9B Q5 | Opened a shipment issue and fork. Verified linked upstream PRs on settings reading and activity intervals. The issue-linked focused interval run also filed the ticket, returned correct web URLs and updated the same PR on resume. Full-project verification has varied. |
| #5 | FableVibes Q4 | Opened a shipment issue. On release selection it fixed ordering, added a meaningful regression and created a personal fork branch. The fix required an undeclared dependency and the branch stayed at the seed. |
| #5 | VibeForged v2 Q4 | Passed the ordinary coding checks. Shipment trial reached 720 seconds with unchanged code and no issue or PR. |
| #6 | Ministral 3 8B Instruct Q5 | Completed the focused queue-planner issue, regression, fork and linked upstream PR in 412 seconds. On the earlier native release task its fork calls failed, it imported an undeclared dependency and its regression passed on the seed. |
| #3 | Granite 4.2 8B Q6 | Delivered the December 5 cache-expiry PR in 9m 38s. All five hidden checks passed. Its handoff omitted the two seed failures. [Matched results](../evaluations/2026-12-03-hermes-models/catalog-64k/README.md). |
| #1 | Original Ornith 1.5 9B Q6 | Passed both local tasks and opened an upstream issue. Shipment trial reached 720 seconds after requesting branch and file writes against upstream. |
| #4 | gpt-oss 20B MXFP4 | Passed the parser probe and both local tasks, with historical Harmony parsing errors. On release selection it made a dependency-free fix and a personal fork branch, then timed out without a regression or published changes. |
| #9 | Qwen3.6-27B IQ3_S and MindForge-27B IQ3_S | Both passed a real plugin repair and a same-PR follow-up at 64K. The parent delivered the first PR in 14m 25s, MindForge in 25m 50s. [Verified PR heads and original-code controls](../evaluations/2026-12-03-hermes-models/wolfram-plugin.md). On December 7 stock also delivered the library repair and its update with verified handoffs. The step-26 owner adapter failed file discovery. [Owner adapter comparison](https://github.com/SickProdigy/llm-training/blob/d723a2707202f288389d432107168fef7e79bbe8/reports/qwen36-focused-forge-library.json) |
| #12 | NVIDIA Nemotron 3.5 Bolt E4B Q4_K_M | Passed explicit and inferred Gitea ticket reads at 64K on the P100. Selected Gitea with GitHub offered first. On the [full plugin repair](../evaluations/2026-12-03-hermes-models/wolfram-plugin.md), it emitted its first tool call as text and ended with no changes or PR. Defer this profile. [Measured alongside VibeForged](../evaluations/2026-12-03-hermes-models/bolt-gitea-routing.md) |
| #2 | SWE-Lego Qwen3 8B | Exact GGUF unverified. Source checkpoint staging and conversion exceed current space above the SSD reserve. |

The [workspace-publisher report](../evaluations/2026-12-03-hermes-models/workspace-publisher.md) records the first verified existing-issue Qwen PR in this cohort. The [matched stable-release comparison](../evaluations/2026-12-03-hermes-models/release-retest.md) identifies Qwen and gpt-oss for a controlled workspace-publisher trial. FableVibes is the community control.

OpenHands LM7B remains a lower-priority research comparison, not a newly queued download. DeepSeek remains of interest, but an exact supported checkpoint and fit plan must be identified before opening a model-testing issue. The old unsupported-architecture file is not evidence against every DeepSeek model. Other families can enter when new evidence justifies a specific test.

The [matched coding trials](../evaluations/2026-12-03-hermes-models/matched-coding.md) produced zero qualifying PRs in five sessions. Keep VibeForged as the local Book Search control. Configured Gitea issue #10 is closed. With the [verified handoff](../evaluations/2026-12-03-hermes-models/verified-pr-handoff.md), Qwen passed the room-settings workflow and VibeForged published a real fix with an unrelated catalog regression. The [64K trial](../evaluations/2026-12-03-hermes-models/repeatability-64k.md) measures repeatability.

## Newer checkpoints for long-context use

Gitea issue #9 tracks recent coding checkpoints by release, tool-use evidence and measured P100 memory at the 65,536 and 98,304 baselines, with an eventual target of about 250K usable context. The first custom-conversion candidate is a November Qwen3.5 9B software-engineering tune at Q5_K_M. MindForge-27B at IQ3 is a larger option. The retained November Mellum 2.1 12B Q6 supplies a measured 98K capacity control. A December 3 Hub search found no exact-name GGUF for the first two checkpoints. The converted SWE-GRPO Q5_K_M is installed alongside the other models. It is 6,494,706,208 bytes (6.05 GiB), with 379 tensors, a 262,144-token declaration and a template verified against the pinned source. SHA-256 is `9bd64e9fc599dbbc6f6961460ecc802709b7ff8e8e6f91c8e807b2f2d90445a1`. The conversion used an F32 intermediate and llama.cpp revision `abca6920035ed77c1d80eaf23d066e9d3a7c5b23`. At 64K on the P100 it passed the native tool-result check and the [room-settings issue-to-PR test](../evaluations/2026-12-03-hermes-models/verified-pr-handoff.md) in 7m 42s. In the subsequent [repeatability trial](../evaluations/2026-12-03-hermes-models/repeatability-64k.md) it passed two of four cases and hit the two-miss limit. On December 4 the MindForge IQ3_S worker finished after verifying all 12 source shards. The finalizer recorded 12,619,862,304 bytes (11.75 GiB), SHA-256 `6f4b21f47dad166151283775c30ea3f320e189515909b63f1421ebeb0ac392ab`, 755 tensors and a chat template matching the pinned source. The artifact is on the conversion SSD. On a dedicated P100 it passed the 65,536-token native tool/result check and completed a tested Gitea contribution in 18m 35s. All 65 layers offloaded and GPU use peaked at an observed 13,724 MiB. MindForge subsequently passed two further multi-file repairs and their same-PR updates with a 512-token reasoning budget, plus an extended uncapped playlist run. [Matched results](../evaluations/2026-12-03-hermes-models/multifile-supervised.md). [Hardware measurements and independent grading](../evaluations/2026-12-03-hermes-models/mindforge-64k.md). [9B source revision](https://huggingface.co/mliu444/qwen3.5-9b-swe-grpo/tree/d33b26f5e3018007840818958caa5cccb2be43e0) · [27B source revision](https://huggingface.co/centre-for-swe/MindForge-27B/tree/7b071d483456d72714be2fca732da7356fb18ffa) · [Mellum capacity measurement](../evaluations/2026-11-27-mimo-local-training/mellum21-capacity.json)

### Download the tested conversions

| GGUF | Size | Public release with source revision, license and SHA-256 |
| --- | ---: | --- |
| MindForge-27B IQ3_S | 11.75 GiB | [MindForge-27B-GGUF](https://huggingface.co/sickprodigy/MindForge-27B-GGUF/tree/3d5794d51b387a549eaa8df0e3d79083dc8c34da) |
| Qwen3.5-9B SWE-GRPO Q5_K_M | 6.05 GiB | [Qwen3.5-9B-SWE-GRPO-GGUF](https://huggingface.co/sickprodigy/Qwen3.5-9B-SWE-GRPO-GGUF/tree/0fbc2a44877db1728b93c40016cd97a276e03547) |

### Native windows and the 250K target

The December 3 header check read the architecture-specific context length in all 24 installed GGUFs. These are artifact declarations. The subsequently converted SWE-GRPO and MindForge GGUFs also declare 262,144 in their verified headers.

| Declared window | Checked files or configurations |
| ---: | --- |
| 262,144 | 18 GGUFs, including stock Qwen3.5 9B Q5, VibeForged v2 and FableVibes Q4/Q6, both Ministral 3 8B variants, the retained Hermes 27B quants and Gemma 4 12B. Both proposed source checkpoints also declare 262,144. [SWE-GRPO config](https://huggingface.co/mliu444/qwen3.5-9b-swe-grpo/blob/d33b26f5e3018007840818958caa5cccb2be43e0/config.json) · [MindForge config](https://huggingface.co/centre-for-swe/MindForge-27B/blob/7b071d483456d72714be2fca732da7356fb18ffa/config.json) |
| 131,072 | Both Mellum 2.1 12B variants, gpt-oss-20B, Granite 4.2 8B and Gemma 4 E4B. Keep these as controls for long sessions with Hermes compaction. |
| 1,048,576 | NVIDIA Nemotron Nano 9B v2 Q5. Only the file declaration was checked in this inventory. |

Stock Qwen3.5 9B Q5 and VibeForged Q4 previously ran with 262,144-token slots on one P100 and peaked at 9,712 and 10,462 MiB respectively. The bulk task supplied about 49,925 Qwen-tokenized reference tokens plus the conversation. Both missed coding requirements. Use those runs as capacity evidence when planning the near-full test. [Measured runs](../evaluations/2026-11-21-goal-investigation/fresh-matrix.md) · [Input and runtime protocol](../evaluations/2026-11-21-goal-investigation/protocol.md)

For each new candidate, record the source and GGUF context declarations, configured slot, actual input and output reservation. Keep 64K/98K as basic coding baselines. Schedule the 250K follow-up only for the exact model, quantization and harness profile with documented passes on the ordinary coding contribution (M2) and repeatability and recovery (M3). Link both results in the model issue. Keep candidates with pending or failed baseline checks in the baseline queue. For a qualified finalist whose declared window supports it, compare a near-250K single request with the same project workflow distributed over a smaller window with normal Hermes compaction. Put a decision-relevant project fact early and a conflicting or superseded detail later. Verify the subsequent edit, test, tool action and PR head. Record compaction events and surviving facts, prompt-processing speed, time to first token, peak GPU memory, host spill and total task time. A 262,144 slot leaves 12,144 tokens beyond 250,000 input tokens for output and any prompt overhead excluded from that input count.

At 262,144, estimated full-attention Q4_0 K/V for the two hybrid checkpoints is about 2.25 GiB (SWE-GRPO 9B) and 4.5 GiB (MindForge 27B). Recurrent state, weights, compute buffers and runtime allocations are additional. If useful weights plus cache exceed one card or RAM offload makes the session too slow, a two-P100 layer split is a hardware comparison. Measure the same weights, exact prompt and single-session latency against one card. [llama.cpp multi-GPU modes](https://github.com/ggml-org/llama.cpp/blob/master/docs/multi-gpu.md)

## Triangulated evidence and limits

- **P100-specific community advice:** [discussion](https://www.reddit.com/r/LocalAIServers/comments/1xxf7du/which_model_should_i_run_on_my_tesla_p100_16gb/) recommends Qwen3.5 9B for coding/agents. This is advice, not a controlled executed comparison. Larger suggestions in that thread include small-context or RAM tradeoffs; they do not establish our mostly-GPU large-context fit.
- **Executed small-model comparison:** a [firsthand Atomic Agent report](https://www.reddit.com/r/LocalLLM/comments/1xynbo2/coding_agent_on_16gb_all_local_qwen_35_4b_vs_9b/) describes Qwen9B at 8/10 checks on one CSV-to-HTML task on a 16GB M4 using llama.cpp Q4/64k. Hardware differs, task breadth is tiny and the author discloses affiliation. Treat it as corroboration of candidacy, not a Gitea reliability score or a sampler prescription.
- **Ornith developer evidence:** [model card](https://huggingface.co/ornith-ai/Ornith-1.5-9B) reports coding benchmarks and explicitly describes modified templates and large-context evaluation. Those results use other serving/harness conditions. [Publisher GGUF](https://huggingface.co/ornith-ai/Ornith-1.5-9B-GGUF) provides a concrete Q6 candidate. [Firsthand Hermes discussion](https://www.reddit.com/r/hermesagent/comments/1wbciea/orinth159b_local_8g/) includes older-hardware and MTP variants; throughput claims are not reproduced here and variant differences matter.
- **Local counterevidence:** our [November19 investigation](../evaluations/2026-11-19-public-models/investigation.md) measured retained uncensored Ornith Q5, Ministral8B and GPT-OSS under focused tools. Successful small forge operations coexisted with grounding failures or native-tool failures. These results outrank generic recommendations for those exact configurations, but do not evaluate original Ornith Q6 or an alternate client.
- **Specialist training evidence:** [SWE-Lego](https://github.com/LegoX/SWE-Lego) supplies a coding-agent SFT/evaluation recipe and reported 8B results. This is a reproducibility lead, not independent P100 verification. Its project/environment and quantization differences remain admission work.

No source checked demonstrates our full agent-harness/Gitea workflow on the same P100 with the same context and artifact. Popularity, parameter count, synthetic tool syntax and one successful demo cannot settle the choice.

## Hardware interpretation

The P100 supports half-precision compute; [NVIDIA's PCIe datasheet](https://www.nvidia.com/content/dam/en-zz/Solutions/Data-Center/tesla-p100/pdf/nvidia-tesla-p100-PCIe-datasheet.pdf) documents FP16 performance. That does not make a modern BF16/FP8 training recipe compatible. FP16 is not a requirement that every weight be stored at 16 bits: GGUF Q4/Q6 weights and runtime compute/cache formats are separate choices. Roughly 9B parameters at two bytes per weight already exceed 16 GiB before context and work buffers, while quantized weights can leave more room. Measure exact artifacts; do not infer memory use from nominal parameter count alone. Another 16GB GPU or a unified-memory Mac is not a P100 throughput proxy.

## Pinned research artifacts

Publisher metadata checked December 3. The original Ornith Q6 GGUF is staged under `models/`. SWE-Lego remains deferred.

- Original Ornith publisher GGUF revision `abdd624b12ebf020b767fff532ff44fe552b28c3`; `Ornith-1.5-9B-Q6_K.gguf`; 7,558,901,696 bytes; LFS SHA256 `b6f76e74f86245b3caee014b797c10dca931c4dfdaabfb134eab655f81e4154a`. This is about7.04GiB of file bytes, not runtime VRAM. BF16 artifact is18,407,321,184bytes and cannot be treated as a fully GPU-resident 16GiB option.
- SWE-Lego original checkpoint revision `00f37992485b78e9579a2674161d512781aee21e`; [checkpoint](https://huggingface.co/Lego-X/SWE-Lego-Qwen3-8B). No GGUF in that repository's returned file list; no assertion that a suitable public quantization cannot exist elsewhere.

## Issue and commit workflow

Maintain one issue per model line/configuration question, with variants/runs as comments. Before creating an issue, check open and closed entries for duplicates. New research can justify an issue without a download; state its exact status. A new generic recommendation alone is not a reason to resurrect a retired file.

After each meaningful stage: commit the sanitized protocol/report and tracker status; add a dated issue comment containing model/runtime/profile pins, task identity, actual results and memory/timings, intervention/termination classification, report path, commit SHA and next decision. Update the issue summary/checklist to reflect the latest stage. Never overwrite old scores, claim an interrupted run completed, or publish raw/private traces and credentials. Avoid comments for every poll or token. Close with a reasoned keep/defer/reject decision; do not close merely because loading succeeded. Continue updating the same issue when new evidence changes that decision.

Cross-project coordination is `sickprodigy/llm-training` Gitea #1. That issue tracks milestones and optional adaptation, linking model evidence rather than duplicating model issues. See the [milestone board](https://github.com/SickProdigy/llm-training/blob/main/docs/coding-agent-milestones.md).

## Alternative to fully autonomous execution

A [firsthand planner/executor report](https://www.reddit.com/r/LocalLLaMA/comments/1xg29rq/a_briefing_file_that_lets_a_big_model_write_plans/) describes a stronger model writing task cards and verifying a local9B's work, with inaccurate local-model reports caught by checks. This suggests a separately declared supervised arm using current task specs and executable checks. Count planning labor, cloud calls, verification and interventions. Do not feed reference fixes or held-out answers into task cards, and never label assisted success as autonomous local success. This is a fallback or useful division of work, not a replacement for the owner's main low-intervention target.
