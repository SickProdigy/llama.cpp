# Granite 4.2 8B Q6 inventory result

Granite completed the frozen inventory task through Hermes in 130 seconds with exit code zero, 11 tool calls and no operator intervention during the scored run. The diff changed only the inventory module and its test file. It accumulated repeated SKUs and appended four regression tests while preserving both original tests.

Independent verification passed all four checks, including the original tests, repeated SKU totals, zero and negative totals, input preservation and generator input. All four authored regressions failed when run against the baseline implementation. The final report's six passing pytest and unittest results matched the terminal outputs.

The run used the pinned Hermes image ending in `7963baf6c`, the b12723 patched test backend, the publisher Q6 artifact, a 98,304-token slot, requested q4_0 K/V and flash attention, and a terminal/file toolset in an isolated network. GPU usage at readiness was 11,690 MiB. Production llama.cpp returned HTTP health OK after restoration.

Earlier launcher attempts ended before model exposure due to a missing script section, unsupported CLI flag and profile ownership. A loopback stub verified the corrected CLI and tools before this scored run. The scoped Gitea contribution remains pending.
