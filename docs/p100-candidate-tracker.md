# P100 coding-agent candidate tracker

Updated December 3, 2026. Actual tracking issues live on the configured Gitea service under `sickprodigy/llama.cpp`; numbers below are Gitea numbers, not GitHub mirror issues. Public evidence links use GitHub. No new model inference was performed for this research pass.

Hermes Agent is the primary harness. [Deferred alternatives](harness-alternatives.md) are tracked in Gitea #7/#8 and the existing SWE-Lego #2 route; compare them later only if Hermes/P100 limitations justify it.

## Prioritized queue

This is an order for resolving uncertainty with limited cost, not a demonstrated quality ranking. No universal best P100 agent model is established. Keep model, quantization, client, parser and context together when comparing evidence.

| Gitea issue | Candidate / current stage | Why investigate / immediate next step |
| --- | --- | --- |
| llama.cpp #5 | Retained Qwen 9B plus Vibe/Fable controls; historical results available | Retained Hermes model/configuration comparison. Qwen9B has publisher documentation, P100-specific community interest and measured local history. Verify original conversion lineage and qualify Hermes settings and use fresh tasks; defer alternate-client comparison until justified. |
| llama.cpp #6 | Retained Ministral 3 8B Instruct Q5; narrow successes, not general reliability | Outside preferred families. Local focused contribution successes are stronger evidence than generic rankings, but grounding/native failures remain. Test fresh local-code work after client/template admission. |
| llama.cpp #3 | Granite 4.2 8B Q6; verified download, no agent qualification | Already staged official alternate family, useful without acquiring more weights. Measure template/parser and actual context fit before coding. |
| llama.cpp #1 | Original Ornith 1.5 9B Q6; new acquisition lead | Publisher coding-agent evaluation plus firsthand Hermes reports and a known GGUF route. Our retained uncensored Q5 is a different candidate. Verify artifact/template and storage before download. |
| llama.cpp #4 | Retained gpt-oss 20B MXFP4; parser admission needed | Existing P100 fit/narrow success suggests reuse is worthwhile, but exact Harmony failure must be resolved before spending on another coding run. |
| llama.cpp #2 | SWE-Lego Qwen3 8B; research-only | Agent-specific SFT and reproducible OpenHands recipe. Public GGUF route is not verified; original checkpoint repo contains no GGUF. Confirm action contract and conversion route before acquisition. |

OpenHands LM7B remains a lower-priority research comparison, not a newly queued download. DeepSeek remains of interest, but an exact supported checkpoint and fit plan must be identified before opening a model-testing issue. The old unsupported-architecture file is not evidence against every DeepSeek model. Other families can enter when new evidence justifies a specific test.

## Triangulated evidence and limits

- **P100-specific community advice:** [discussion](https://www.reddit.com/r/LocalAIServers/comments/1xxf7du/which_model_should_i_run_on_my_tesla_p100_16gb/) recommends Qwen3.5 9B for coding/agents. This is advice, not a controlled executed comparison. Larger suggestions in that thread include small-context or RAM tradeoffs; they do not establish our mostly-GPU large-context fit.
- **Executed small-model comparison:** a [firsthand Atomic Agent report](https://www.reddit.com/r/LocalLLM/comments/1xynbo2/coding_agent_on_16gb_all_local_qwen_35_4b_vs_9b/) describes Qwen9B at 8/10 checks on one CSV-to-HTML task on a 16GB M4 using llama.cpp Q4/64k. Hardware differs, task breadth is tiny and the author discloses affiliation. Treat it as corroboration of candidacy, not a Gitea reliability score or a sampler prescription.
- **Ornith developer evidence:** [model card](https://huggingface.co/ornith-ai/Ornith-1.5-9B) reports coding benchmarks and explicitly describes modified templates and large-context evaluation. Those results use other serving/harness conditions. [Publisher GGUF](https://huggingface.co/ornith-ai/Ornith-1.5-9B-GGUF) provides a concrete Q6 candidate. [Firsthand Hermes discussion](https://www.reddit.com/r/hermesagent/comments/1wbciea/orinth159b_local_8g/) includes older-hardware and MTP variants; throughput claims are not reproduced here and variant differences matter.
- **Local counterevidence:** our [November19 investigation](../evaluations/2026-11-19-public-models/investigation.md) measured retained uncensored Ornith Q5, Ministral8B and GPT-OSS under focused tools. Successful small forge operations coexisted with grounding failures or native-tool failures. These results outrank generic recommendations for those exact configurations, but do not evaluate original Ornith Q6 or an alternate client.
- **Specialist training evidence:** [SWE-Lego](https://github.com/LegoX/SWE-Lego) supplies a coding-agent SFT/evaluation recipe and reported 8B results. This is a reproducibility lead, not independent P100 verification. Its project/environment and quantization differences remain admission work.

No source checked demonstrates our full agent-harness/Gitea workflow on the same P100 with the same context and artifact. Popularity, parameter count, synthetic tool syntax and one successful demo cannot settle the choice.

## Hardware interpretation

The P100 supports half-precision compute; [NVIDIA's PCIe datasheet](https://www.nvidia.com/content/dam/en-zz/Solutions/Data-Center/tesla-p100/pdf/nvidia-tesla-p100-PCIe-datasheet.pdf) documents FP16 performance. That does not make a modern BF16/FP8 training recipe compatible. FP16 is not a requirement that every weight be stored at 16 bits: GGUF Q4/Q6 weights and runtime compute/cache formats are separate choices. Roughly 9B parameters at two bytes per weight already exceed 16 GiB before context and work buffers, while quantized weights can leave more room. Measure exact artifacts; do not infer memory use from nominal parameter count alone. Another 16GB GPU or a unified-memory Mac is not a P100 throughput proxy.

## Pinned new research artifacts

Metadata only, checked via publisher API December3; neither artifact below was downloaded in this pass.

- Original Ornith publisher GGUF revision `abdd624b12ebf020b767fff532ff44fe552b28c3`; `Ornith-1.5-9B-Q6_K.gguf`; 7,558,901,696 bytes; LFS SHA256 `b6f76e74f86245b3caee014b797c10dca931c4dfdaabfb134eab655f81e4154a`. This is about7.04GiB of file bytes, not runtime VRAM. BF16 artifact is18,407,321,184bytes and cannot be treated as a fully GPU-resident 16GiB option.
- SWE-Lego original checkpoint revision `00f37992485b78e9579a2674161d512781aee21e`; [checkpoint](https://huggingface.co/Lego-X/SWE-Lego-Qwen3-8B). No GGUF in that repository's returned file list; no assertion that a suitable public quantization cannot exist elsewhere.

## Issue and commit workflow

Maintain one issue per model line/configuration question, with variants/runs as comments. Before creating an issue, check open and closed entries for duplicates. New research can justify an issue without a download; state its exact status. A new generic recommendation alone is not a reason to resurrect a retired file.

After each meaningful stage: commit the sanitized protocol/report and tracker status; add a dated issue comment containing model/runtime/profile pins, task identity, actual results and memory/timings, intervention/termination classification, report path, commit SHA and next decision. Update the issue summary/checklist to reflect the latest stage. Never overwrite old scores, claim an interrupted run completed, or publish raw/private traces and credentials. Avoid comments for every poll or token. Close with a reasoned keep/defer/reject decision; do not close merely because loading succeeded. Continue updating the same issue when new evidence changes that decision.

Cross-project coordination is `sickprodigy/llm-training` Gitea #1. That issue tracks milestones and optional adaptation, linking model evidence rather than duplicating model issues. See the [milestone board](https://github.com/SickProdigy/llm-training/blob/main/docs/coding-agent-milestones.md).

## Alternative to fully autonomous execution

A [firsthand planner/executor report](https://www.reddit.com/r/LocalLLaMA/comments/1xg29rq/a_briefing_file_that_lets_a_big_model_write_plans/) describes a stronger model writing task cards and verifying a local9B's work, with inaccurate local-model reports caught by checks. This suggests a separately declared supervised arm using current task specs and executable checks. Count planning labor, cloud calls, verification and interventions. Do not feed reference fixes or held-out answers into task cards, and never label assisted success as autonomous local success. This is a fallback or useful division of work, not a replacement for the owner's main low-intervention target.
