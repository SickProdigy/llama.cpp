# Auxiliary prompt components — completed negatives

**Neither prompt change produces a usable MiMo checkpoint on the selected failed input.** Keep the owner default and native workflow scores unchanged. These are development-selected component diagnostics, not fresh reliability trials.

Each component compares with the completed [2,048 auxiliary-budget diagnostic](auxiliary-reasoning-component.md), preserving its MiMo Q6 weights, reference template, backend, sampler, seed, 98,304 context, all 33 GPU layers, 2,048 reasoning budget and 8,192 total output cap. They run separately with fresh preservation snapshots; no tools are exposed or dispatched. The complete reserved source family remains excluded from SFT and loss evaluation.

| Component | Only input change against budget-only component | Input tokens | Completion tokens | Visible result | Request / through restoration |
| --- | --- | ---: | ---: | --- | ---: |
| Clean focus | Replace the two repeated system-focus values with the actual user text, removing the exact native runtime wrapper before the same 260-character limit | 34,256 | 2,088 | Bare `read_file` invocation; no summary | 3.88 / 6.02 min |
| Final reminder | Append a plain summary-task reminder to the final user pointer; preserve original system/focus and every other message | 34,326 | 90 | Bare `terminal` invocation for `git status` and `git log`; no summary | 2.64 / 4.79 min |

Both end with `stop`. Guard 0.1.2 rejects the completed visible output in offline classification; the guard is not installed in these direct requests. Neither output contains a retrospective record that warrants a factual-summary pass. No generated command is executed. Raw reasoning is not extracted. Prospective request hashes and exact diffs are registered before launch; lifecycle/restoration and stream-collection code remain AST-equivalent to the qualified predecessor except for declared input-token admission.

The focus lead is real but insufficient: the selected system focus repeats a native “new message arrived” wrapper matching `gateway/run_turn_runner.py`, which occupies almost all of its 260-character hint. Removing it restores substantive user intent in that hint, yet does not change the failed summary outcome. This does not prove the wrapper caused the historical failures. The final reminder also supplies no evidence of improvement.

## Older apparent summary was inside a write call

A read-only audit of completed native auxiliary request76 adds a separate provenance finding. Its 11,208 visible characters consist of a short introductory sentence plus a `write_file` invocation whose JSON content contains 10,882 characters of retrospective checkpoint text. Actual next main request77 retains the introductory sentence and mechanical anchors, but not that decoded checkpoint body or literal call. No auxiliary write actually executes.

The prior “not a standalone invocation” classification remains accurate but is insufficient to claim a useful retained model summary. Guard0.1.2 intentionally rejects solely invocation-shaped text; this prose-plus-call shape is outside that narrow rule. The embedded checkpoint's factual accuracy is unqualified. Other mechanically retained context remains present, so this is not a claim that the entire history vanished or that compaction caused the actor's code defects.

## Preservation and next gate

Both components peak at8,350MiB GPU memory. Aggregate study cgroup peaks are6.55GiB, process PSS below1.78GiB, and study swap is zero. Minimum observed Docker reserves exceed106.71GiB and model reserves158.78GiB; no guard event or measurement error occurs. All23 models, owner profile/source/pending work, original service identities/images/configuration/running state and full separate Codex state pass preservation. The original alias/context is restored and exact owned cleanup passes. No model/image download, real forge mutation, production replacement or training occurs.

The subsequent [retained Gemma diagnostic](gemma-summary-component.md) passes structured format but fails factual/provenance review by inventing completed writes and verification. Its own restoration/preservation/cleanup pass. Simultaneous cohosting is not established by adding solo VRAM numbers. No full-workflow win follows from these components.

[Machine-readable results, hashes and provenance audit](auxiliary-prompt-components-result.json).
