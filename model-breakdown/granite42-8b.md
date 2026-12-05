# Granite 4.2 8B

IBM Granite post-trained 8B model, distributed as an official Q6 GGUF. [Publisher checkpoint](https://huggingface.co/ibm-granite/granite-4.2-8b).

**Current use.** A supervised Gitea coding candidate. It delivered a tested cache fix and omitted the original test failure count in its report. On clip labels, the fix and tests reached its fork, but it never created the required upstream issue or PR. The two sessions produced one working delivery and zero strict passes. Writes outside the checkout also disqualify it from repeatability. The recovery case remains queued for coverage.

## GGUF artifacts

| File | Bytes | GiB | Architecture | Declared context | Tensors |
| --- | ---: | ---: | --- | ---: | ---: |
| `granite-4.2-8b-Q6_K.gguf` | 7,216,480,384 | 6.72 | `granite` | 131,072 | 363 |

- `granite-4.2-8b-Q6_K.gguf` · [GGUF revision 40810e10](https://huggingface.co/ibm-granite/granite-4.2-8b-GGUF/blob/40810e10af3567962da08f06a982d795f4238bd5/granite-4.2-8b-Q6_K.gguf) · SHA-256 `5ad3d67f6fe09a448031029bead7f6a088697ca2787c0c5640bf964c59df1a21`

## Matched 64K coding results

| Quant | Cache expiry | Same-PR change | Publication recovery | M3 strict / graded |
| --- | --- | --- | --- | ---: |
| Q6_K | Working PR, strict miss | Fail | Coverage queued | 0/2 |

[Full comparison and request timings](../evaluations/2026-12-03-hermes-models/catalog-64k/README.md).

## Evaluation evidence

- On December 5, Granite 4.2 8B Q6 opened a linked upstream PR in 9m 38s and finished in 10m 40s. Both original tests, six submitted tests and all five hidden checks passed. Two of four added checks failed on the seed. Its final report omitted that failure count. The 64K slot used 10,090 MiB of GPU memory at readiness. [Matched 64K comparison](../evaluations/2026-12-03-hermes-models/catalog-64k/README.md).

- The inventory run used 11,690 MiB at readiness with a 98,304-token slot. Its repair passed all four independent checks in 130s, and its authored regressions failed on the original implementation. [Granite inventory repair and regression checks](../evaluations/2026-12-03-hermes-models/granite-inventory.md).
- In the matched contribution trial it completed local work and made no Gitea writes. [Matched local repair and Gitea contribution](../evaluations/2026-12-03-hermes-models/scoped-contribution.md).

Related models include [Ornith 1.5 9B](ornith15-9b.md) and [Qwen3.5-9B](qwen35-9b.md).

[All models and comparison criteria](README.md)
