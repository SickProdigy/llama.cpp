# NVIDIA Nemotron Nano 9B v2

NVIDIA hybrid Mamba/Transformer model, served from a bartowski Q5_K_M conversion. [Publisher checkpoint](https://huggingface.co/nvidia/NVIDIA-Nemotron-Nano-9B-v2).

**Current use.** Keep as a tool-history control. Correct retrieval values and schema handling did not lead to an independently verified coding contribution.

## GGUF artifacts

| File | Bytes | GiB | Architecture | Declared context | Tensors |
| --- | ---: | ---: | --- | ---: | ---: |
| `nvidia_NVIDIA-Nemotron-Nano-9B-v2-Q5_K_M.gguf` | 7,069,805,920 | 6.58 | `nemotron_h` | 1,048,576 | 341 |

- `nvidia_NVIDIA-Nemotron-Nano-9B-v2-Q5_K_M.gguf` · [GGUF revision b2daccaf](https://huggingface.co/bartowski/nvidia_NVIDIA-Nemotron-Nano-9B-v2-GGUF/blob/b2daccafb3d123ea94653720a0db1f5db9c698ff/nvidia_NVIDIA-Nemotron-Nano-9B-v2-Q5_K_M.gguf) · SHA-256 `09dae3403033e80a411f1f9b03c55712f9ea0c4a4302537027d293f3d9718b3d`

## Matched 64K coding results

| Quant | Cache expiry | Same-PR change | Publication recovery | M3 strict / graded |
| --- | --- | --- | --- | ---: |
| Q5_K_M | Fail | Started | Unrun | 0/1 |

[Full comparison and request timings](../evaluations/2026-12-03-hermes-models/catalog-64k/README.md).

## Evaluation evidence

- At 98,304 it offloaded 57/57 GPU layers and reached 7,790 MiB. It retrieved three markers at 79,986 input tokens but added Markdown fences to the required raw JSON. The coding comparison with Vibe produced no completed contribution. NVIDIA documents 128K despite the larger context in the GGUF header. [Nemotron hardware, tool-history and coding results](../docs/next-model-candidates-20261202.md).

Related models include [Qwen3.6 14B A3B VibeForged v2](vibeforged-v2.md) and [NVIDIA Nemotron 3.5 Bolt E4B](bolt-e4b.md).

[All models and comparison criteria](README.md)
