# Qwen3.8-27B Hermes-adapted

Community Hermes-adapted checkpoint. Several public quantizations were tested with distinct GPU placements.

**Current use.** Retain Q4 where a slower supervised run is acceptable and IQ3_XXS for GPU-fit comparisons. Correctness varied across tasks and quants.

## GGUF artifacts

| File | Bytes | GiB | Architecture | Declared context | Tensors |
| --- | ---: | ---: | --- | ---: | ---: |
| `Qwen3.8-27B-hermes-IQ3_XXS.gguf` | 11,637,692,064 | 10.84 | `qwen35` | 262,144 | 866 |
| `Qwen3.8-27B-hermes-Q4_K_M.gguf` | 16,810,714,560 | 15.66 | `qwen35` | 262,144 | 866 |

- `Qwen3.8-27B-hermes-IQ3_XXS.gguf` · [GGUF revision 10fdf357](https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-GGUF/blob/10fdf357f14825c61ad7eb42a932e1f1e4390e8f/Qwen3.8-27B-hermes-IQ3_XXS.gguf) · SHA-256 `390a54c26ed8fc42a558f073e5745b7c0c1922086bbcc07e2e6357a7b527c345`
- `Qwen3.8-27B-hermes-Q4_K_M.gguf` · [GGUF revision 10fdf357](https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-GGUF/blob/10fdf357f14825c61ad7eb42a932e1f1e4390e8f/Qwen3.8-27B-hermes-Q4_K_M.gguf) · SHA-256 `6512bb1c2595575fc0aed39b7d72a6aaf71084b1164b5d3749f87a6c2a3d3bf3`

## Evaluation evidence

- On fresh Spam and Announcer projects Q4 published working changes in about 116 coding minutes each, with qualifications on Announcer reporting and documentation. Q3_K_M failed the Spam repair. [Wider-memory matched coding comparison](../evaluations/2026-11-23-wide-memory/comparison.md).
- At 98,304 the Q4_K_M capacity run needed CPU offload. IQ3_XXS fit on GPU and passed the marker probes. The comparison also includes IQ4_XS and fresh coding failures. [Matched quants, measured fit and Beets coding results](../evaluations/2026-11-24-gpu-quant/matrix.md).

Related models include [Devstral Small 2 24B Instruct 2512](devstral-small2-24b.md) and [GLM-4.7-Flash](glm47-flash.md).

[All models and comparison criteria](README.md)
