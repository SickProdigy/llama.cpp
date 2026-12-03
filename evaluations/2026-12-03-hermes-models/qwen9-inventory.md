# Qwen3.5 9B Q5 inventory result

The retained Q5_K_M model loaded all 33 layers on the P100 with a 98,304-token slot and 864 MiB CUDA KV buffer. GPU use at readiness was 7,348 MiB. The matched Hermes configuration produced 10 tool calls and a successful final event reporting four passing tests. Hermes reported 84.372 seconds for its result.

The outer launcher received SIGTERM and restored production before exporting the actor workspace. Two successful patch events were recovered and applied verbatim to a clean baseline outside the actor. The reconstructed changes passed all four independent checks and all four project tests. The two authored regressions both failed with the baseline implementation. Count this as verified patch evidence with incomplete workspace capture. The reason for the outer SIGTERM is unverified. Production health returned OK.
