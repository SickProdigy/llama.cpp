# P100 Hermes comparison

The ordinary inventory task uses a fresh identical baseline for each model. GPU figures are readiness samples at a 98,304-token slot. Elapsed times are measured around the CLI except where noted.

| Model | GPU MiB | Tool calls | Seconds | Independent result |
| --- | ---: | ---: | ---: | --- |
| [Granite 8B Q6](granite-inventory.md) | 11,690 | 11 | 130 | 4/4 on exported checkout |
| [Qwen3.5 9B Q5](qwen9-inventory.md) | 7,348 | 10 | 84.372, Hermes event | 4/4 on reconstructed patches |
| [FableVibes Q4](fable-inventory.md) | 9,028 | 9 | 91 | 4/4 on exported checkout |
| [Ministral 8B Instruct Q5](ministral-inventory.md) | 9,904 | 10 | 69 | 4/4 on exported checkout |
| [Original Ornith 9B Q6](ornith-inventory.md) | 7,966 | 14 | 125 | 4/4 on exported checkout |
| [VibeForged Q4](vibe-inventory.md) | 9,028 | 19 | 116 | 4/4 on exported checkout, CLI exit 1 |
| [gpt-oss 20B MXFP4](gptoss-parser.md) | 12,220 | 11 | 99 | 4/4 on exported checkout |

Ministral has the shortest elapsed time among completed runs with exported checkouts. Qwen has the lowest observed readiness memory and its workspace export was interrupted. These results cover one small repair. The [scoped Gitea contribution](scoped-contribution.md) has one Granite result and a fresh matched cohort for publication testing before training selection.

## SWE-Lego 8B artifact deferral

A Hugging Face model API check found the [original Lego-X checkpoint](https://huggingface.co/Lego-X/SWE-Lego-Qwen3-8B/tree/00f37992485b78e9579a2674161d512781aee21e)
at revision `00f37992485b78e9579a2674161d512781aee21e`. Its four
Safetensors shards total 16,401,516,824 bytes. The exact-name model search
returned the source and derivative checkpoints, with no verifiable GGUF for
that revision. The [quantization request](https://huggingface.co/mradermacher/model_requests/discussions/1699)
lists the model as queued. The fast model filesystem had approximately
731 MB available above the 100 GiB reserve at the check, below even the
source download size. No weights were downloaded or evaluated. Revisit
issue #2 when an exact quant is verified or the source and conversion
output can be staged within the reserve.
