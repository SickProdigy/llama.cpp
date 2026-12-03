# Official-publisher model comparison

The owner requested this direction on December 3: choose an official starting checkpoint, compare useful behavior quickly, then consider training on reviewed owner-workflow data. This replaces the previous broad, long-running comparison approach. No new training or production switch is authorized by a passing compatibility probe.

## What “base” means here

A raw pretrained base model has not received the instruction/tool training expected of a chat agent. An official instruction-tuned model can be the starting checkpoint for our own fine-tuning. Granite 4.2 is in this second category. Q6 describes the GGUF quantization, not the training stage. Our training pipeline uses the matching original checkpoint, not the Q6 file directly.

## Source policy

Prefer model-developer checkpoints and developer-published GGUFs. Pin repository revision, file size and SHA256. A community quantization of unchanged publisher weights is different from an additional community fine-tune, but still adds an artifact supplier to verify. We have not audited VibeForged's training provenance and have no evidence establishing malicious behavior. Reputation, official publication and matching hashes do not prove the absence of learned undesirable behavior; our own fine-tuning does not erase that uncertainty.

## Initial shortlist

| Candidate | Role | Source |
| --- | --- | --- |
| Granite 4.2 8B Q6 | First official candidate to screen | [IBM checkpoint](https://huggingface.co/ibm-granite/granite-4.2-8b) and [IBM GGUF](https://huggingface.co/ibm-granite/granite-4.2-8b-GGUF) |
| Qwen 3.5 official 4B/9B | Compare the original publisher model rather than an extra community fine-tune | [Qwen 4B](https://huggingface.co/Qwen/Qwen3.5-4B) and [Qwen 9B](https://huggingface.co/Qwen/Qwen3.5-9B); verify the existing conversion lineage before use |
| Nemotron 3 Nano 4B | Smaller alternative for usability and later training-fit investigation | [NVIDIA checkpoint](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16) and [NVIDIA GGUF](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-GGUF) |

Granite's pinned Q6 artifact is `granite-4.2-8b-Q6_K.gguf`, revision `40810e10af3567962da08f06a982d795f4238bd5`, 7,216,480,384 bytes, SHA256 `5ad3d67f6fe09a448031029bead7f6a088697ca2787c0c5640bf964c59df1a21`. It is being staged in ignored HDD artifacts under `llm-training/artifacts/candidate-staging/granite42-official-q6-20261203/`. No copy to the nearly full fast model disk.

## Short screening before coding trials

1. Verify provenance, template/mode handling, GPU placement and memory. Compatibility is not a quality win.
2. Use a fresh, small real Gitea workflow: infer the selected upstream/account, open the requested upstream issue and prepare a personal fork. Independently read back the actual effects.
3. Only candidates that pass advance to a small coding task with original tests, a meaningful regression and truthful completion.

Use a hard five-minute agent deadline, a small turn/output budget, and no automatic retries of a failed scored conversation. Report model loading, agent time and restoration separately, alongside total elapsed time. Stop instead of extending a weak attempt into another 45-minute run. Freeze each new protocol before model exposure; do not reuse completed scored tasks or claim the new short screen is equivalent to the old 39-tool coding cohorts. This document defines the new direction; the short agent screen has not run yet.

## Owner-specific adaptation

Choose the strongest usable official checkpoint before a larger training effort. Train on independently verified tool workflows, recovery, preferences and accurate completion reports. Retrieve changing repository facts and bot-command documentation from current sources. Qualify the chosen model and actual training hardware separately; inference fit is not training fit. Keep all prior held-out families excluded and never use hidden reasoning or failed outcomes as positive targets.
