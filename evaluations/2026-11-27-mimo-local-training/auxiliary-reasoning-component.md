# Auxiliary reasoning cap — completed component diagnostic

**A 2,048 auxiliary reasoning budget does not produce a usable summary for this selected input.** It ends normally instead of exhausting the total output cap, but its visible answer is another literal tool invocation. This does not qualify a new profile or change any native workflow score.

The diagnostic reuses the frozen failed auxiliary request from the completed MiMo Q6 comparison. Its 34,258 input tokens, typed messages, no-tools setting, template, sampler, seed, total cap and backend are unchanged. Only `reasoning_budget_tokens` changes from -1 to 2,048. Backend launch arguments differ only in isolated network identity. No actor conversation is resumed and no tool or forge operation executes.

| Observation | Historical unrestricted component | New 2,048 component |
| --- | --- | --- |
| Actual input | 34,258 tokens | 34,258 tokens |
| Total output cap | 8,192 | 8,192 |
| Completion tokens | 8,192 in each of two identical requests | 2,095 |
| Finish | `length` | `stop` |
| Visible output | No visible summary | 158 characters of literal terminal-call syntax |
| Usable checkpoint | No | No |

The new visible text requests `sed -n '100,150p' autospamignore/__init__.py` inside XML tool-call syntax. It supplies no retrospective record of the user's task, progress or observed test failures. Offline classification with the qualified guard 0.1.2 rejects it. The guard is not installed in this direct inference diagnostic and no call is dispatched.

The response takes **235.69 seconds**: the backend reports 149.57 seconds processing the prompt and 86.08 seconds generating. Launch through original-runtime restoration takes 360.72 seconds. These are selected component observations, not a cold/warm throughput benchmark or reliability estimate. One static budget-exhaustion marker is observed in the private backend log; no exact internal reasoning-token count is claimed and no hidden reasoning text is extracted.

## Preservation and scope

All 33 layers are on GPU at 98,304 context; GPU peak is 8,350 MiB. Aggregate study cgroup peak is 6.55 GiB, process PSS peak 1.76 GiB and study swap zero. All observed Docker/model/staging reserves exceed 100 GiB, with minimum Docker 106.77 GiB and model 158.87 GiB. No resource guard event or measurement error occurs.

Strict checks for all 23 models, profiles, owner source, runtime and separate Codex state pass, the original alias/context is restored and exact owned cleanup completes. No model/image download, production replacement, real forge mutation or training occurs. The source family and slash children remain excluded from SFT/loss. The captured historical failure is development-selection evidence; neither this replay nor its output is an untouched evaluation or positive training example.

The native [format guard qualification](compression-guard-native-qualification.md) remains valid as a software result. It does not turn a rejected invocation or deterministic fallback into a faithful model summary. A different auxiliary configuration or route would need its own factual/provenance check before any fresh full-workflow trial. No new experiment is queued by this report.

[Input/model/protocol hashes, response metadata and preservation receipts](auxiliary-reasoning-component-result.json) · [Unchanged native comparison](autospam-reasoning-comparison.md)
