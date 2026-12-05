# Armand Qwen3.5-9B Agent

armand0e community Qwen3.5-9B agent checkpoint.

**Current use.** The Q5 agent tune passed the full cache-expiry test in 2m 28s to PR and accurately reported four passes and two seed failures.

## GGUF artifacts

| File | Bytes | GiB | Architecture | Declared context | Tensors |
| --- | ---: | ---: | --- | ---: | ---: |
| `Qwen3.5-9B-Agent.q5_k_m.gguf` | 6,467,971,392 | 6.02 | `qwen35` | 262,144 | 427 |

- `Qwen3.5-9B-Agent.q5_k_m.gguf` · [GGUF revision f333035f](https://huggingface.co/armand0e/Qwen3.5-9B-Agent-GGUF/blob/f333035ff910881722350b2703e80749c8725393/Qwen3.5-9B-Agent.q5_k_m.gguf) · SHA-256 `ec90ccf000f6684e917954c501882c319ec3fae4b03d0dda9006afc1dc569477`

## Matched 64K coding results

| Quant | Cache expiry | Same-PR change | Publication recovery | M3 strict / graded |
| --- | --- | --- | --- | ---: |
| Q5_K_M | Strict pass | Started | Unrun | 1/1 |

[Full comparison and request timings](../evaluations/2026-12-03-hermes-models/catalog-64k/README.md).

## Evaluation evidence

- Q5 scored 1/2 grounded reads and 0/1 correct contributions. The contribution session ended in 55s. [Public-model read and write comparison](../evaluations/2026-11-19-public-models/matrix.md).

Related models include [FlashModel Qwen3.5-9B](flashmodel-9b.md) and [Qwen3.5-9B Toolcall Preview](qwen35-toolcall-preview.md).

[All models and comparison criteria](README.md)
