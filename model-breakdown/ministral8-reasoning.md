# Ministral 3 8B Reasoning 2512

Mistral AI reasoning checkpoint, evaluated separately from 8B Instruct.

**Current use.** The prescribed contribution worked on one trial. Zero grounded read answers in that batch limit the case for promoting it.

## GGUF artifacts

| File | Bytes | GiB | Architecture | Declared context | Tensors |
| --- | ---: | ---: | --- | ---: | ---: |
| `Ministral-3-8B-Reasoning-2512-Q5_K_M.gguf` | 6,059,266,976 | 5.64 | `mistral3` | 262,144 | 309 |

- `Ministral-3-8B-Reasoning-2512-Q5_K_M.gguf` · [GGUF revision 4413bc9b](https://huggingface.co/mistralai/Ministral-3-8B-Reasoning-2512-GGUF/blob/4413bc9b7b091ddad28101650d1395f5e045a328/Ministral-3-8B-Reasoning-2512-Q5_K_M.gguf) · SHA-256 `f757e064451e98bca57b98eb0a5c863a9a935a9efe12d7621fb24b7054fc6341`

## Evaluation evidence

- At 98,304 context the Q5 created the required contribution and returned the required URLs in 96.5s. It scored 0/2 grounded reads. [Matched read, write and hardware matrix](../evaluations/2026-11-19-newer-models/matrix.md).

Related models include [Ministral 3 8B Instruct 2512](ministral8-instruct.md) and [Gemma 4 E4B Instruct](gemma4-e4b.md).

[All models and comparison criteria](README.md)
