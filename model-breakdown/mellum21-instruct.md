# Mellum 2.1 12B A2.5B Instruct

JetBrains instruction-tuned mixture-of-experts model. [Publisher checkpoint](https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Instruct).

**Current use.** On the cache screen its invalid Python patch was reported as resolved. On clip labels it fixed the local behavior, ran the original tests and stopped without creating a fork, ticket or PR. Its recovery case remains queued for coverage.

## GGUF artifacts

| File | Bytes | GiB | Architecture | Declared context | Tensors |
| --- | ---: | ---: | --- | ---: | ---: |
| `Mellum2.1-12B-A2.5B-Instruct-Q6_K.gguf` | 10,879,833,184 | 10.13 | `mellum` | 131,072 | 339 |

- `Mellum2.1-12B-A2.5B-Instruct-Q6_K.gguf` · [GGUF revision a7b59537](https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Instruct-GGUF/blob/a7b59537ac5f9405d641b1dbef6ba3a6ba8c0ab1/Mellum2.1-12B-A2.5B-Instruct-Q6_K.gguf) · SHA-256 `6bbaf390b6891acaa36a94accfb0dc5881e4560cdd3a0cdc4ab1de07ffd636ee`

## Matched 64K coding results

| Quant | Cache expiry | Same-PR change | Publication recovery | M3 strict / graded |
| --- | --- | --- | --- | ---: |
| Q6_K | Fail | Fail (coverage only) | Coverage queued | 0/1 |

[Full comparison and request timings](../evaluations/2026-12-03-hermes-models/catalog-64k/README.md).

## Evaluation evidence

- Three dependent tasks took 3.90 coding minutes and the project tests exited successfully. The independent Nicotine+ runtime check found that the handler still behaved incorrectly. [Nicotine+ handler workflow and runtime grading](../evaluations/2026-11-27-mimo-local-training/README.md#mellum-instruct-native-workflow-complete-fails).
- The official Q6 GGUF has a declared 131,072-token context. The admission record identifies its source checkpoint and artifact. [Mellum checkpoint and GGUF pins](../evaluations/2026-11-27-mimo-local-training/mellum21-candidate.json).

Related models include [Mellum 2.1 12B A2.5B Thinking](mellum21-thinking.md) and [MiMo V2.6 Distill Qwen 9B](mimo-distill-9b.md).

[All models and comparison criteria](README.md)
