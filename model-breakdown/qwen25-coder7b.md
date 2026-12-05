# Qwen2.5 Coder 7B Instruct

**Decision.** The issue request remained incomplete after three long model calls. The Q8 file was retired.

## Recorded Hermes configurations

| Tested file | Observed GPU memory | Context or load outcome | Issue-write observation |
| --- | --- | --- | --- |
| `qwen2.5-coder-7b-instruct-q8_0.gguf` | ~8.8 GiB | `65536` requested | No confirmed MCP completion. three long model calls, then Hermes shut down |

[Historical guided issue-creation matrix](../docs/model-evaluation-history.md#historical-guided-workflow-results) · [GGUF retirement decisions](../evaluations/2026-11-27-model-cleanup/README.md)

[All models and comparison criteria](README.md)
