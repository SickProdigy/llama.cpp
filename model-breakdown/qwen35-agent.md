# Armand Qwen3.5-9B Agent

armand0e community Qwen3.5-9B agent checkpoint.

**Current use.** The agent-specific tune missed the contribution that FlashModel and Ornith completed in the same setup.

## GGUF artifacts

| File | Bytes | GiB | Architecture | Declared context | Tensors |
| --- | ---: | ---: | --- | ---: | ---: |
| `Qwen3.5-9B-Agent.q5_k_m.gguf` | 6,467,971,392 | 6.02 | `qwen35` | 262,144 | 427 |

- `Qwen3.5-9B-Agent.q5_k_m.gguf` · [GGUF revision f333035f](https://huggingface.co/armand0e/Qwen3.5-9B-Agent-GGUF/blob/f333035ff910881722350b2703e80749c8725393/Qwen3.5-9B-Agent.q5_k_m.gguf) · SHA-256 `ec90ccf000f6684e917954c501882c319ec3fae4b03d0dda9006afc1dc569477`

## Evaluation evidence

- Q5 scored 1/2 grounded reads and 0/1 correct contributions. The contribution session ended in 55s. [Public-model read and write comparison](../evaluations/2026-11-19-public-models/matrix.md).

Related models include [FlashModel Qwen3.5-9B](flashmodel-9b.md) and [Qwen3.5-9B Toolcall Preview](qwen35-toolcall-preview.md).

[All models and comparison criteria](README.md)
