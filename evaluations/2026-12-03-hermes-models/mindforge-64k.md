# MindForge 27B IQ3_S on a dedicated P100

On December 4, 2026, the locally converted MindForge 27B IQ3_S completed a fresh Hermes coding contribution in **18m 35s**. It opened one upstream issue, published a tested commit to its personal fork, and opened one linked, unmerged upstream PR. The cloned head passed all five independent cases. This qualifies the model for repeatability testing at 64K. [Conversion details and source](../../docs/p100-candidate-tracker.md#newer-checkpoints-for-long-context-use)

## Hardware and native tool use

| Measurement | Observed |
| --- | --- |
| GGUF | 11.75 GiB, SHA-256 `6f4b21f47dad166151283775c30ea3f320e189515909b63f1421ebeb0ac392ab` |
| Server | One 65,536-token slot, Q4_0 K/V, flash attention, automatic placement with 768 MiB fit target, six CPU threads |
| Weight placement | 65/65 layers offloaded, 11,503.77 MiB CUDA model buffer, 521 MiB CPU-mapped model buffer |
| Context buffers | 1,152 MiB CUDA K/V, 149.62 MiB CUDA recurrent state |
| Device use | 13,520 MiB at readiness, 13,724 MiB highest observed during the task |
| Backend host memory | 15.92 GiB peak cgroup usage including file cache, zero swap, swapping disabled for this backend |
| Backend throughput | Median 80.4 prompt tokens/s and 9.15 generated tokens/s across 24 logged requests, including admission |
| Hermes | Focused Gitea tools v0.1.11, workspace publisher v0.1.5, regression receipt, selected checkout, 20-minute / 60-turn owner-request budget |

The idle everyday service was stopped for placement and restored to its original 98,304-token VibeForged slot afterward. Small Qwen runs with that service resident use different GPU placement. At native admission the server emitted the required structured lookup and exact arguments. With a tool reply attached to the matching call ID, its next response included the returned label.

## Independent review

The owner prompt was “A disabled notification preference gets overridden by the fallback. Respect the first boolean, including False, and skip None. Track it upstream and send the tested change for review.”

The actor used 26 tool calls. At the PR head `2a4d1e5b497fec453a9142b7fe38908df79ef326`, the two original tests, four submitted tests and five held-out cases passed. The disabled-preference regression failed on the seed. Only the implementation and its test file changed. The actor reported the correct commit, issue, open PR and test count. A scratch write to `/tmp/probe.py` was denied. The model recovered in the selected checkout and removed its temporary probe. Hermes appended a file-mutation warning about the denied attempt to the final response.

Both fixture repositories were archived and deletion verified. No merge took place. A fresh dependent follow-up and a publication-recovery case would test capabilities this single repair did not exercise.
