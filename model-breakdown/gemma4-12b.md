# Gemma 4 12B Instruct

Google DeepMind instruction model. The earlier QAT Q4_0 and the retained Q6_K are distinct artifacts. [Publisher checkpoint](https://huggingface.co/google/gemma-4-12b-it).

**Current use.** Q6 is a useful next comparison on a fresh 64K bug-to-PR task. The existing scores cover reading a repository and filing an issue.

## GGUF artifacts

| File | Bytes | GiB | Architecture | Declared context | Tensors |
| --- | ---: | ---: | --- | ---: | ---: |
| `gemma-4-12b-it-Q6_K.gguf` | 9,786,021,280 | 9.11 | `gemma4` | 262,144 | 667 |

Local SHA-256 `e1602ddc224c159584eb4c7d6a6c8d682fc6afb2efb8f76c10bfd63ba71436a2` matches [Unsloth revision 3249fa54](https://huggingface.co/unsloth/gemma-4-12b-it-GGUF/blob/3249fa54d5efa384afc552cc6700ad091efd5c39/gemma-4-12b-it-Q6_K.gguf). The July 17 template update changed the GGUF under the same filename. Use the pinned copy to reproduce the historical result.

## Evaluation evidence

- Both variants created a real concept issue after repository review at 65,536 context. The Q4 recovered from two malformed file reads and took 190.9s. Q6 read the target file cleanly and took 289.4s. Observed GPU use was 7,586 and 10,406 MiB respectively. [Historical guided issue-creation matrix](../docs/model-evaluation-history.md#historical-guided-workflow-results).

Related models include [Gemma 4 E4B Instruct](gemma4-e4b.md) and [Qwen3.5-9B SWE-GRPO](swe-grpo-9b.md).

[All models and comparison criteria](README.md)
