# Qwen3.6 14B A3B FableVibes

tvall43 community model. The retained Q4 and Q6 share the FableVibes checkpoint.

**Current use.** Keep as a comparison for tasks with precise instructions. The exact-edit results have not generalized to delivering independently diagnosed fixes.

## GGUF artifacts

| File | Bytes | GiB | Architecture | Declared context | Tensors |
| --- | ---: | ---: | --- | ---: | ---: |
| `Qwen3.6-14B-A3B-FableVibes-Q4_K_M.gguf` | 8,465,553,920 | 7.88 | `qwen35moe` | 262,144 | 733 |
| `Qwen3.6-14B-A3B-FableVibes-Q6_K.gguf` | 11,325,370,880 | 10.55 | `qwen35moe` | 262,144 | 733 |

- `Qwen3.6-14B-A3B-FableVibes-Q4_K_M.gguf` · [GGUF revision 9cf910a7](https://huggingface.co/tvall43/Qwen3.6-14B-A3B-FableVibes-GGUF/blob/9cf910a7ad68dfedcbdfc46ef0fe5003dec07c23/Qwen3.6-14B-A3B-FableVibes-Q4_K_M.gguf) · SHA-256 `21aa4b0b28090469e8a319c889451df2f1ea6aad27ac3818c8c8a86f86d5bc9e`
- `Qwen3.6-14B-A3B-FableVibes-Q6_K.gguf` · [GGUF revision 9cf910a7](https://huggingface.co/tvall43/Qwen3.6-14B-A3B-FableVibes-GGUF/blob/9cf910a7ad68dfedcbdfc46ef0fe5003dec07c23/Qwen3.6-14B-A3B-FableVibes-Q6_K.gguf) · SHA-256 `7ae56e5003365c568635c14158381df134577877c90ae15f34dbc6de2ca7ffb1`

## Evaluation evidence

- Q4 created all four specified forge resources in 3/3 runs. Only one run returned every required read-back and URL. [Matched issue, branch, edit and PR tests](../evaluations/2026-11-18-required-tools/investigation.md).
- The release-order fix worked in the supplied environment and its new regression caught the bug. It added an undeclared dependency and left the branch at the seed. [Matched release-order repairs](../evaluations/2026-12-03-hermes-models/release-retest.md).
- The matrix includes Q4, Q5, Q6 and Q8 runs and distinguishes GPU placement from published code quality. [Matched quants, measured fit and Beets coding results](../evaluations/2026-11-24-gpu-quant/matrix.md).
- An earlier real plugin fix reached a PR when repository history assisted the diagnosis. [Fable-family read and coding comparison](../evaluations/2026-11-20-fable-trace-models/investigation.md).

Related models include [Qwen3.6 14B A3B VibeForged v2](vibeforged-v2.md) and [gpt-oss-20b](gpt-oss-20b.md).

[All models and comparison criteria](README.md)
