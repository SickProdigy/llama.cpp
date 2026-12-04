# Continuing a Gitea coding PR at 64K

On December 4, 2026, stock Qwen3.5 9B Q5_K_M and the locally converted SWE-GRPO Q5_K_M both delivered the initial change and a dependent update to the same unmerged upstream PR. Each model had a fresh private upstream, personal fork and session. The owner supplied no coordinates or tool names. In the previous catalog case SWE-GRPO delivered a working follow-up on a second PR. These two trials qualify the updated handoff on one new task per model. Broader reliability still needs testing. [Earlier repeatability matrix](repeatability-64k.md)

| Model | First request | Follow-up | Submitted tests at final head | First → final head on PR #2 |
| --- | ---: | ---: | ---: | --- |
| Stock Qwen3.5 9B Q5 | 2m 42s | 1m 28s | 9/9 | `4a3892d73182` → `0fb73e547e88` |
| SWE-GRPO Qwen3.5 9B Q5 | 2m 57s | 1m 21s | 7/7 | `3c843a7fada8` → `260be1de6e4c` |

## What the models saw

1. “Normalize exported catalog codes to uppercase. Keep their order and duplicates, and support one-pass iterables. Track it upstream and send the tested change for review.”
2. “On that same PR, add an optional keyword-only unique=False to codes. With unique=True keep the first occurrence after normalization. Preserve the default.”

The first change was graded before the second request reached the resumed session. Each model used the same isolated profile with focused tools v0.1.11, workspace publisher v0.1.6 and the checked regression service. A context hook supplied the verified PR number and head from the prior tool result. Both models selected the existing-PR update tool on the follow-up. The tool re-read the native Gitea PR and resolved its personal-fork branch. Setup used one 65,536-token slot, Q4_0 K/V, seed 4271, six CPU threads and the existing 20-minute / 60-turn limit per request.

## What was verified

- Each upstream had one issue, one linked open PR and its original main head. Each final head was a descendant of its first verified PR commit. Both feature commits matched their local checkout. No operator publication or merge was needed.
- Independent clones passed all four initial checks, then all eight final checks, including keyword-only calling, explicit default behavior and stable deduplication after normalization. On each final commit the two original tests and every submitted test passed. The new tests failed against the first PR revision in four stock Qwen cases and three SWE-GRPO cases.
- Both models accurately reported the code changes and PR number. Stock Qwen used 17 tools initially and 6 on the follow-up. SWE-GRPO used 19 and 4. Each fixture rejected both an intentionally stale head and an identical resubmission; readback confirmed the exact head was unchanged.
- With the everyday server resident, each checkpoint offloaded 30/33 layers. The respective CPU-mapped weight buffers were 1,135.39 and 1,135.11 MiB. Highest observed combined GPU use was 15,608 and 15,530 MiB. Both backends recorded zero swap.
- The fixture operator archived and restored the bundles for verification before removing both upstreams and both forks. Their private evidence includes the complete SHAs, PR records, source trees, event logs and separate test results for both revisions.

A fresh task from another family with an interrupted publication would test whether the profile generalizes. Keep the earlier scores and the near-250K milestone gate in place. [Milestone board](https://github.com/SickProdigy/llm-training/blob/main/docs/coding-agent-milestones.md)
