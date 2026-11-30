# Qwen3.6-35B-A3B IQ3_S: P100 capacity and native-history compatibility

The pinned13,676,723,168-byte public GGUF passes98,304context at41/41GPU
layers with automatic fitting disabled. Sampled GPU use reaches13,788MiB
and minimum free memory2,487MiB. The loader reports12,634.81MiB GPU model
buffers,397.85MiB host model buffers and540MiB GPU KV. Three genuine short
function-call/result/history requests pass. Study swap remains0; aggregate
process PSS reaches1.45GiB while cgroup usage includes reclaimable file cache.
See the [exact receipt](moe35-iq3-capacity.json).

This is not a native Hermes/MCP coding pass. Inputs are only293-415tokens;
loaded98k does not qualify80k-input speed or recall. First call22.89s includes
a cold293-token prefill; cached subsequent requests take1.12s and0.49s.
All23retained models, templates, profiles/credentials, owner work and the stage
volume are preserved; Vibe98k is restored and full Codex runtime unchanged.
The strict opaque-network-hash verifier failed across planned owner restart;
its original failure is retained and preservation reconciled under explicit
configuration/connectivity scope. New coding-stage snapshots additionally
record restart-stable network membership/aliases before execution.

A fresh matched Wolfram whole-workflow case is registered for this candidate,
MiMo9B Q6 and retained VibeQ4, one independent45-minute task per arm. It
requires correct loading/provider-error handling, meaningful regression tests,
accurate docs, actual upstream issue/personal fork/branch/commit/unmerged PR
and truthful final reporting. All32native schemas/roles/transport and actual
SDK main/aux serialization pass operator admission. No private grader answers
are fed back, and the entire family is excluded from SFT/loss data. No model
quality winner or production promotion has been established.

## Environment finding during the exposed trial

The [routing diagnostic](python-tool-routing-confound.json) confirms that
code-execution subprocess aliases can lose the installed dependency source.
The [isolated correction](python-tool-routing-correction.json) reproduces
those two failures on the original image through the real CLI and passes all
eight routes on a separately built candidate. Direct-registry calls alone
missed this behavior. The correction changes neither packages nor CUDA/model
weights; no production image is replaced. The exposed35B actor finishes with
its frozen image as diagnostic evidence; queued MiMo/Vibe arms are held before
exposure. Do not assign missing-dependency failures solely to model ability or
replay the current task under the correction. New independent comparison and
configuration/task admission remain required.
