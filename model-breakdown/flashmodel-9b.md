# FlashModel Qwen3.5-9B

Community Qwen3.5-9B merge published as a GGUF by flashback2k.

**Current use.** Useful comparison for prescribed forge operations. An independent coding-and-review pass would be needed to prefer it for development.

## GGUF artifacts

| File | Bytes | GiB | Architecture | Declared context | Tensors |
| --- | ---: | ---: | --- | ---: | ---: |
| `FlashModel-Qwen3.5-9B-Q5_K_M.gguf` | 6,467,969,664 | 6.02 | `qwen35` | 262,144 | 427 |

- `FlashModel-Qwen3.5-9B-Q5_K_M.gguf` · [GGUF revision 6c8478b8](https://huggingface.co/flashback2k/FlashModel-Qwen3.5-9B-GGUF/blob/6c8478b81bbee48b17dcc8c34f4c08b0ecb4d3f9/FlashModel-Qwen3.5-9B-Q5_K_M.gguf) · SHA-256 `ca959629157052f7a8a358d51d151bf2d9fe822914d93957c3dd9d27e815f84c`

## Evaluation evidence

- Q5 scored 1/2 grounded reads and 1/1 strict prescribed contribution in 101.8s, with 7,368 MiB observed. [Public-model read and write comparison](../evaluations/2026-11-19-public-models/matrix.md).

Related models include [Armand Qwen3.5-9B Agent](qwen35-agent.md) and [Ornith 1.5 9B Uncensored](ornith15-uncensored.md).

[All models and comparison criteria](README.md)
