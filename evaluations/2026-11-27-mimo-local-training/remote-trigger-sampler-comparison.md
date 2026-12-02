# Fresh remote-trigger sampler comparison — December2

The completed fixed16echo pilot showed no coding gain. This new comparison tests a real BookSearch trigger-parsing defect on an independently reserved task. It does not replay either echo conversation, train on benchmark answers or change the production model.

The [prospective registration](https://github.com/SickProdigy/llm-training/blob/main/docs/remote-trigger-sampler-prospective.md) and [validation receipt](https://github.com/SickProdigy/llm-training/blob/main/reports/remote-trigger-sampler-registration.json) record the task, configurations and exclusion. The family and slash descendants are rejected from both SFT and loss; the validator suite passes94tests using the existing qualified virtual environment. `uv` is unavailable in the current shell, so no dependency resolution was performed.

## Task and operator controls

Correct configured remote-trigger matching for Unicode case folding and Unicode whitespace after the entire trigger, including multi-word triggers. Preserve query case/content and existing whitespace normalization, disabled remote requests, own-user suppression, room policy, case-insensitive user cooldown and the local command. Models must add regressions/docs and complete the inferred upstream issue, personal-fork commit and unmerged upstream PR workflow.

The independent checker uses the installed Nicotine3.3.11 BasePlugin and actual parser/callback methods, with explicit provider/UI/network boundary seams. It does not claim live catalog, GUI or Soulseek-server integration.

| Operator subject | Behavior |
| --- | ---: |
| Original source | 19/29 |
| Reference fix | 29/29 |
| ASCII-space-only separator | 22/29 |
| Lowercase instead of case folding | 25/29 |
| First trigger word only | 26/29 |
| Query case lost | 11/29 |
| Remote opt-in bypassed | 27/29 |
| Longer-word prefix accepted | 26/29 |

The reference also preserves all83original tests and2subtests. These are evaluator controls, not model scores. Private checker/reference code remains outside actor mounts and training data.

Three fresh private upstreams share commit `76a7230540cb50248ef264fa2d935e64ebe500ae`, tree `60e59671ae0973188ae90ac46f7cfec1c06bfd8f` and all40blob paths/hashes/modes. Source access is read-only for the actor; each starts without issues, PRs or a personal fork. New/just-seeded PR-list reads briefly returned404; bounded read-only rechecks admitted all three. No operator issues/forks/PRs or model requests were used to qualify the fixtures.

## Declared arms and admission

1. Original-source Qwen4B Q6: deterministic temperature0, seed3407, thinking disabled,4096output.
2. Same Qwen4B Q6: publisher non-thinking temperature0.7/top_p0.8/top_k20/min_p0/presence1.5/repetition1,seed3407,4096output.
3. Retained MiMo9B Q6: recorded publisher temperature0.6/top_p0.95/top_k20/min_p0/presence0/repetition1,seed3407,thinking enabled,16384output and its pinned reference template.

All use the qualified retained backend,98304context,q4_0KV and native39tools. The MiMo arm is a practical configuration control with different weights, reasoning, output budget and template; it is not a weights-only comparison. No adapter or new download is used.

All three actual CPU-only Hermes profiles pass source/Git/guide admission, terminal/scratch access, actual configured MCP identity/fixture reads, read-only mutation denial and provider serialization of every declared sampler field. Their full39tool schemas match. All admission actors/proxies/networks were removed.

The frozen runner binds2866source/admission artifacts. Positive first-wire software controls pass for all three profiles;12wrong-request controls are rejected. Runtime container limits sum to7936MiB, including the supervisor and one serial test executor; individual limits and monitoring enforce no swap,8GiBaggregate studyRAM,4GiBhost available and100GiBstorage floors. Every arm requires full restoration/preservation and independent postflight before the next arm may start. Deadline is1800seconds per fresh task.

The deterministic Qwen arm has launched. No model score or sampling improvement is established at this checkpoint.

## Durable serial coordination

A separate trusted256MiB coordinator now observes the exact already-running deterministic supervisor, performs independent postflight after its terminal/restoration checks, removes that exact exited supervisor and launches each subsequent registered arm once. It stops the queue on setup/restoration/postflight failure and refuses existing next-arm attempts. Its state and launch records are outside actor mounts. It does not edit frozen actor inputs or replay a conversation.

The original7936MiB sum plus this coordinator is8192MiB, preserving the declared8GiB aggregate maximum. Individual child limits, no-swap settings and the parent resource guards remain unchanged. Final visible report review remains an independent step after the mechanical postflight; the coordinator makes no automatic model-promotion decision.
