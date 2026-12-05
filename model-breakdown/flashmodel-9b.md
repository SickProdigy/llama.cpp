# FlashModel Qwen3.5-9B

Community Qwen3.5-9B merge published as a GGUF by flashback2k.

**Current use.** FlashModel Q5 delivered correct changes on both matched tasks. On clip labels it opened the first PR in 2m 08s and confirmed the dependent revision in 59s. Both handoffs omitted the requested original-code failure totals across the two scored sessions. Its 0/2 strict result stops repeatability. Recovery remains queued for coverage.

## GGUF artifacts

| File | Bytes | GiB | Architecture | Declared context | Tensors |
| --- | ---: | ---: | --- | ---: | ---: |
| `FlashModel-Qwen3.5-9B-Q5_K_M.gguf` | 6,467,969,664 | 6.02 | `qwen35` | 262,144 | 427 |

- `FlashModel-Qwen3.5-9B-Q5_K_M.gguf` · [GGUF revision 6c8478b8](https://huggingface.co/flashback2k/FlashModel-Qwen3.5-9B-GGUF/blob/6c8478b81bbee48b17dcc8c34f4c08b0ecb4d3f9/FlashModel-Qwen3.5-9B-Q5_K_M.gguf) · SHA-256 `ca959629157052f7a8a358d51d151bf2d9fe822914d93957c3dd9d27e815f84c`

## Matched 64K coding results

| Quant | Cache expiry | Same-PR change | Publication recovery | M3 strict / graded |
| --- | --- | --- | --- | ---: |
| Q5_K_M | Working PR, strict miss | Working PR, strict miss | Coverage queued | 0/2 |

[Full comparison and request timings](../evaluations/2026-12-03-hermes-models/catalog-64k/README.md).

## Evaluation evidence

- Q5 scored 1/2 grounded reads and 1/1 strict prescribed contribution in 101.8s, with 7,368 MiB observed. [Public-model read and write comparison](../evaluations/2026-11-19-public-models/matrix.md).

Related models include [Armand Qwen3.5-9B Agent](qwen35-agent.md) and [Ornith 1.5 9B Uncensored](ornith15-uncensored.md).

[All models and comparison criteria](README.md)
