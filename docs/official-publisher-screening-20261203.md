# Model provenance and staged coding evaluation

Current owner preferences are recorded in [model direction](https://github.com/SickProdigy/llm-training/blob/main/docs/model-direction.md). The [milestone board](https://github.com/SickProdigy/llm-training/blob/main/docs/coding-agent-milestones.md) now defines the main target: a local coding-agent harness with Codex-like behavior and Gitea. Qwen, DeepSeek and gpt-oss are preferred families, not restrictions; [research](coding-agent-research-20261203.md) includes alternate clients and specialist fine-tunes. Compare official instruction checkpoints and documented community adaptations; official-only selection and Granite-first priority are no longer the proposed direction. Longer coding runs are welcome when they produce useful results and reusable evidence. A passing compatibility probe does not choose a training base or production replacement.

## What “base” means here

A raw pretrained base model has not received the instruction/tool training expected of a chat agent. An official instruction-tuned model can be the starting checkpoint for our own fine-tuning. Granite 4.2 is in this second category. Q6 describes the GGUF quantization, not the training stage. Our training pipeline uses the matching original checkpoint, not the Q6 file directly.

## Source policy

Use developer checkpoints as references and consider documented community fine-tunes. Prefer developer-published GGUFs when available for an official reference. Pin repository revision, file size and SHA256. A community quantization of unchanged publisher weights is different from an additional community fine-tune, but still adds an artifact supplier to verify. We have not audited VibeForged's training provenance and have no evidence establishing malicious behavior. Reputation, official publication and matching hashes do not prove the absence of learned undesirable behavior; our own fine-tuning does not erase that uncertainty.

## Previously researched additional candidates

| Candidate | Role | Source |
| --- | --- | --- |
| Granite 4.2 8B Q6 | Downloaded official comparison; priority undecided | [IBM checkpoint](https://huggingface.co/ibm-granite/granite-4.2-8b) and [IBM GGUF](https://huggingface.co/ibm-granite/granite-4.2-8b-GGUF) |
| Qwen 3.5 official 4B/9B | Compare the original publisher model rather than an extra community fine-tune | [Qwen 4B](https://huggingface.co/Qwen/Qwen3.5-4B) and [Qwen 9B](https://huggingface.co/Qwen/Qwen3.5-9B); verify the existing conversion lineage before use |
| Nemotron 3 Nano 4B | Smaller alternative for usability and later training-fit investigation | [NVIDIA checkpoint](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16) and [NVIDIA GGUF](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-GGUF) |

Granite's pinned Q6 artifact is `granite-4.2-8b-Q6_K.gguf`, revision `40810e10af3567962da08f06a982d795f4238bd5`, 7,216,480,384 bytes, SHA256 `5ad3d67f6fe09a448031029bead7f6a088697ca2787c0c5640bf964c59df1a21`. Its download completed with size and SHA256 verified in ignored HDD artifacts under `llm-training/artifacts/candidate-staging/granite42-official-q6-20261203/`. After the authorized SSD retirements, the copy in `models/granite-4.2-8b-Q6_K.gguf` passed the same SHA-256 check.

## Short screening before coding trials

1. Verify provenance, template/mode handling, GPU placement and memory. Compatibility is not a quality win.
2. Use a fresh, small real Gitea workflow: infer the selected upstream/account, open the requested upstream issue and prepare a personal fork. Independently read back the actual effects.
3. Only candidates that pass advance to a small coding task with original tests, a meaningful regression and truthful completion.

Use the five-minute deadline only for the initial small agent screen, not as a universal coding-task limit. Longer coding trials are authorized when they answer a defined question about correctness, tool use or practical usability. Freeze a task-appropriate wall-clock and turn/output budget before each comparison; record checkpoints and stop for safety limits, repeated unrecovered errors or sustained lack of progress. Do not automatically extend or retry a failed scored conversation.

Preserve the task and source revision, model and quantization provenance, template and sampling settings, context and GPU/RAM placement, tool calls and observable outputs, code diff, independent test results, actual Gitea effects and completion-report accuracy. Report loading, agent time, restoration and total elapsed time separately. A slow successful run remains a success with its cost recorded; a timeout or interrupted run must retain its partial evidence and termination reason.

Use these records to distinguish model limitations from serving, prompt, context and MCP failures, and to choose the next comparison. Verified successful examples may later become training candidates only after review and exclusion checks; failed attempts remain diagnostic evidence. Freeze each new protocol before model exposure; do not reuse completed scored tasks or claim the new short screen is equivalent to the old 39-tool coding cohorts. This document defines the direction; the new agent screen and longer trials have not run yet.

## Owner-specific adaptation

Choose a useful, sufficiently documented starting checkpoint from measured official/community comparisons before a larger training effort. Train on independently verified tool workflows, recovery, preferences and accurate completion reports. Retrieve changing repository facts and bot-command documentation from current sources. Qualify the chosen model and actual training hardware separately; inference fit is not training fit. Keep all prior held-out families excluded and never use hidden reasoning or failed outcomes as positive targets.

## Granite SSD smoke test

The pinned b12723 test backend loaded the verified SSD artifact with CPU-only inference, a requested 2,048-token context, Jinja and thinking disabled for the request. Its first synthetic response returned a structured `read_fixture` call with arguments `{"name":"alpha"}` and finish reason `tool_calls`. The request used 279 prompt tokens and 30 completion tokens. This checks the initial parser path. P100 fit and the Hermes coding workflow remain pending.

A separate CPU run sent the structured call back in assistant history with a synthetic tool result. Granite returned the exact result code `TULIP-7948` and emitted no repeat call. Both requests used a 2,048-token context, Jinja, temperature zero, thinking disabled and a 128-token output cap. The isolated test container exited after the checks.

The corrected isolated P100 run reported a 98,304-token slot with one slot, requested q4_0 K/V, flash attention on and GPU offload requested for all layers. At readiness, nvidia-smi reported 11,690 MiB used and 4,585 MiB free. The same synthetic tool call and dependent reply passed. Exact layer placement did not appear in the captured logs. The first GPU attempt reached health but exited before inference because a diagnostic log filter returned no matches. Both runs restarted the original backend on exit. These are short-request measurements at the allocated context size.
