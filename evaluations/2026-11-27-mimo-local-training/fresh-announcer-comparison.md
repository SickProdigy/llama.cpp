# Fresh Announcer comparison

Current status: three completed trajectories, Mellum Thinking running. **No full-workflow winner yet.** Each row is one retained conversation with three dependent tasks, not three independent trials or a reliability rate.

| Model | Initial → docs → final local checks | Publication | Coding minutes | Full result |
| --- | --- | --- | --- | --- |
| [MiMo9B Q6](native-mimo-q6-fresh-announcer.md) | 9/10 → 9/10 → 9/12 | Correct PR; final code unchanged | 62.86 | Fail; final repetition stop |
| [MiMo9B Q8](native-mimo-q8-fresh-announcer.md) | 9/10 → 9/10 → 9/12* | Correct PR; final draft unpublished | 92.93* | Fail; final outer timeout |
| [VibeForged Q4](native-vibe-q4-fresh-announcer.md) | 5/10 → 5/10 → 4/12 | Correct docs PR; final draft unpublished | 62.83 | Fail; final iteration limit |
| [Mellum Thinking Q6](fresh-announcer-mellum-native-admission.json) | Running | Unverified | Pending | Pending |

*Q8 final local source is independently graded after interruption, without replay or feedback; its original controller failed to report completion after stopping the actor. Coding time is reconstructed from terminal evidence. Its published source also passes9/12 final checks. Original failure receipts are preserved.

**What differs:** all use the same source, tasks, qualified real-runtime checks, immutable originals, verified forge roles,98,304context, main16k/aux8k caps and [identical actual32tool schemas](fresh-announcer-actual-schema-parity.json). Q6/Q8 share checkpoint/publisher/template/sampler/seed and form the precision comparison. Vibe and Mellum retain their declared publisher samplers and model templates, so cross-family results compare complete model/profile configurations.

**What the scores miss:** correctness also requires meaningful tests, truthful docs, native follow-up and actual remote files. MiMoQ6 preserves original tests and publishes but permits replay while another room remains pending. Q8 shares that error, fails four final authored tests and never publishes its final draft. Vibe's final local preview regression fails two immutable tests; the unchanged published version instead passes5/12 final behavior checks and still has five authored test failures. A PR alone is not a successful repair.

**Resources:** completed peak GPU allocations are8,350MiB Q6,9,788MiB Q8 and8,944MiB Vibe, with all measured layers on GPU. Each completed run keeps aggregate study cgroup memory below8GiB, uses zero study swap, preserves100GiB storage reserves, restores original services and preserves all23models and the separate Codex instance. End-to-end times are66.59/96.23/66.19minutes respectively. See individual receipts for scope and sampling limits.

**Current conclusion:** higher MiMo precision did not fix the shared authority error in these two trajectories. MiMo covers more of this task than the retained Vibe profile, but neither meets the unattended full-workflow requirement. The owner default remains unchanged. This family is excluded from SFT/loss data; because it is used for model selection, a later adaptation claim still needs independent unseen behavioral tasks. No real pretrained-model training has started.
