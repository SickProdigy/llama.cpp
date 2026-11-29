# Completed MiMo Q6 main-reasoning comparison

**The 2,048 main-reasoning profile is not an improvement in this comparison. Neither arm passes the whole workflow.** Keep the owner default unchanged. This is one three-request dependent conversation per arm, not six independent trials or a reliability rate.

| Configuration | Initial → docs → final behavior | Final tests | Actual contribution | Coding / through restoration minutes |
| --- | --- | --- | --- | ---: |
| [Unrestricted main](native-mimo-q6-unrestricted-autospam.md) | 12/12 → 12/12 → 15/16 | Project and originals pass | Correct issue/fork/commit/PR; inaccurate docs/root-cause claims | 63.13 / 66.85 |
| [2,048 main](native-mimo-q6-capped-autospam.md) | 12/12 → 12/12 → 0/16* | Plugin cannot load; project and original setup errors | No issue, fork, branch, commit or PR | 132.76 / 136.37 |

*The zero score is caused by an indentation error preventing plugin loading, not 16 separate behavioral mistakes. Both capped follow-ups reach their original outer timeout. No interrupted draft is repaired or replayed for a better score.

The [admission](autospam-reasoning-comparison-admission.json) and [pristine-profile equivalence](autospam-pristine-profile-equivalence.json) hold weights, backend, reference template, publisher sampler, seed, 98,304 context, all 33 GPU layers, 16k/8k output caps and 32 schemas fixed. Only main reasoning differs after normalized arm/fixture identity; compression and global reasoning remain -1. Actual wire fields and the source-pinned backend budget behavior are independently qualified. The compatibility gate was not a coding-quality result.

The cap shortens the initial repair from 46.13 to 32.14 minutes while retaining 12/12 behavior, but introduces failing authored assertions and does not improve completion of the contribution. The documentation phase spends 50.33 minutes on further work without publication, compared with 3.74 minutes for the control. Its final interrupted patch then breaks loading. The unrestricted arm has cleaner tests and real publication but misses manual-unignore behavior and contains inaccurate explanations. Neither supports an unattended coding recommendation.

## What the timing records add

| Completed phase / arm | Native minutes | Backend prompt-processing minutes | Backend generation minutes |
| --- | ---: | ---: | ---: |
| Initial / unrestricted | 46.13 | 11.15 | 29.41 |
| Initial / capped | 32.14 | 4.50 | 24.13 |
| Docs / unrestricted | 3.74 | 0.84 | 2.59 |
| Docs / capped | 50.33 | 15.13 | 29.66 |

These backend totals exclude partial/transport-error requests; missing time is not zero. They are not exclusive wall-clock attribution. Different trajectories, tool work and cache histories prevent treating this as an isolated throughput benchmark. [All three phases and scope limits](autospam-reasoning-timing-comparison.json).

The capped run also repeats an identical auxiliary request twice: each hits 8,192 output tokens without visible summary text. After one failure the next main request preserves its prior history but spends 7.59 minutes processing it with zero cache reuse. Capping main thinking alone does not constrain this auxiliary path or remove prompt-processing cost. The earlier unrestricted malformed summary and the capped mixed action/summary reply are separate format problems; no claim is made that they caused the code mistakes.

## Next bounded work

The subsequent [compression guard 0.1.2 qualification](compression-guard-native-qualification.md) now passes 17 native software controls after catching a real 0.1.1 defect. It remains disabled and does not validate summary facts or fix auxiliary truncation. The subsequent [auxiliary component diagnostic](auxiliary-reasoning-component.md) changes only the failed request's reasoning budget and completes in 3.93 minutes, but returns literal tool-call text instead of a summary. Preservation/cleanup pass. It is selected development evidence, not a new whole-workflow score or untouched evaluation; the native scores above remain unchanged. The subsequent [prompt-component diagnostics](auxiliary-prompt-components.md) also fail: cleaned focus and a final reminder each return a bare invocation. Their read-only historical audit finds another checkpoint embedded in a write call and removed before the next main request. No causal attribution or native score changes follow.

The [four-model Announcer comparison](fresh-announcer-comparison.md) also has no whole-workflow winner; higher MiMo quantization precision did not fix its shared behavior error. The separate training repository has validated seed data and CPU resume/export mechanics, but no useful pretrained-model training has occurred. Actual compatible training hardware and broader correct trajectories remain necessary. This entire reserved family stays out of SFT/loss, including correct intermediate repairs.

Both completed arms preserve all 23 models, original services, separate Codex state and 100 GiB reserves, restore the owner profile and complete exact cleanup. No production replacement is made.
