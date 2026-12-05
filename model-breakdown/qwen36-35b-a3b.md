# Qwen3.6-35B-A3B

**Configuration.** Q4_K_XL and IQ3_S.

**Decision.** At 98,304 context IQ3_S fit all 41 layers on the P100 and passed the short tool-history check. On a fresh coding task it mishandled a running callback, added four tests of which one failed, and published nothing. The Q4 CPU-expert run passed an earlier prescribed contribution in 154.3s. These are different quants and task demands.

## Evidence

- [35B IQ3_S hardware and tool qualification](../evaluations/2026-11-27-mimo-local-training/moe35-iq3-capacity.md)
- [Queued callback comparison against the 35B model](../evaluations/2026-11-27-mimo-local-training/api-dispatch-exploratory-comparison.md)
- [Public-model read and write comparison](../evaluations/2026-11-19-public-models/matrix.md)
- [GGUF retirement decisions](../evaluations/2026-11-27-model-cleanup/README.md)

[All models and comparison criteria](README.md)
