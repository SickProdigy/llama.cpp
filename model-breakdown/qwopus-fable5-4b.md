# Qwopus 3.5 4B Coder Fable5 v1

Community Qwen-family coder merge. The Q5 GGUF is published by shuhulx.

**Current use.** Keep as a small helper option. The measured P100 fit and routing result are useful when considering a spare GPU.

## GGUF artifacts

| File | Bytes | GiB | Architecture | Declared context | Tensors |
| --- | ---: | ---: | --- | ---: | ---: |
| `Qwopus3.5-4B-Coder-Fable5-v1-Q5_K_M.gguf` | 3,161,425,312 | 2.94 | `qwen35` | 262,144 | 441 |

- `Qwopus3.5-4B-Coder-Fable5-v1-Q5_K_M.gguf` · [GGUF revision 6c1f9227](https://huggingface.co/shuhulx/Qwopus3.5-4B-Coder-Fable5-v1-GGUF/blob/6c1f922760d09de87465f87554dbe5e78efcc37e/Qwopus3.5-4B-Coder-Fable5-v1-Q5_K_M.gguf) · SHA-256 `8f48d43eca68c80ec2455bd482ca4c0efab411402edc4dcee48383585b8fedc8`

## Matched 64K coding results

| Quant | Cache expiry | Same-PR change | Publication recovery | M3 strict / graded |
| --- | --- | --- | --- | ---: |
| Q5_K_M | Working PR, strict miss | Coverage queued | Coverage queued | 0/1 |

[Full comparison and request timings](../evaluations/2026-12-03-hermes-models/catalog-64k/README.md).

## Evaluation evidence

- At 98,304 it used 4,742 MiB. It selected Gitea but chose the agent fork on the read task. On the coding task it attempted local search, which the MCP-only harness blocked, and made no writes. [Fable-family read and coding comparison](../evaluations/2026-11-20-fable-trace-models/investigation.md).

Related models include [Empero Qwable 9B Claude Fable 5](qwable-9b.md) and [Qwen3.6 14B A3B FableVibes](fablevibes.md).

[All models and comparison criteria](README.md)
