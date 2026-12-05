# NVIDIA Nemotron 3.5 Bolt E4B

NVIDIA further post-trained Google’s Gemma 4 E4B Instruct. This is separate from NVIDIA Nemotron Nano 9B v2. [Publisher checkpoint](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB).

**Current use.** Keep its two successful routing probes as evidence. Defer this profile for general coding until it emits actual tool calls with the full Hermes prompt.

## GGUF artifacts

| File | Bytes | GiB | Architecture | Declared context | Tensors |
| --- | ---: | ---: | --- | ---: | ---: |
| `Nemotron-3.5-Bolt-E4B-Q4_K_M.gguf` | 6,180,446,624 | 5.76 | `gemma4` | 65,536 | 720 |

- `Nemotron-3.5-Bolt-E4B-Q4_K_M.gguf` · [Matching GGUF revision f42033d1](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB/blob/f42033d1f1cbbb6c01610ee05d33644e7a611f49/Nemotron-3.5-Bolt-E4B-Q4_K_M.gguf) · SHA-256 `813360d24b7a366bd376f6ad479d4064d33c00568a9ca69eee514832f31f6514`

## Evaluation evidence

- It read both tickets correctly, including a prompt that never named the forge. Each probe offered a small tool set. [Explicit and inferred Gitea routing](../evaluations/2026-12-03-hermes-models/bolt-gitea-routing.md).
- The 65,536-token plugin run offloaded 43/43 layers and reached 4,158 MiB sampled GPU use. Its first reply printed a search call as text. The checkout stayed at the seed and it produced no PR. [Nicotine+ plugin repair and same-PR update](../evaluations/2026-12-03-hermes-models/wolfram-plugin.md).

Related models include [Gemma 4 E4B Instruct](gemma4-e4b.md) and [Qwen3.6-27B](qwen36-27b.md).

[All models and comparison criteria](README.md)
