# MiMo Q6 unrestricted reasoning — fresh Auto Spam Ignore workflow

**Whole workflow failed.** The initial local repair passes all 12 independent behavior checks and meaningful regressions. Publication succeeds during the documentation follow-up, but the final manual-unignore request stops on native repetition without edits. Both the local and published code finish at 15/16 checks. Documentation and PR explanations also contain factual errors. The owner Vibe default is unchanged.

## Configuration and task

This is the unrestricted control for the [registered main-reasoning-budget comparison](autospam-reasoning-comparison-admission.json): pinned MiMo 9B Q6/reference template/publisher sampler, seed 20261127, 98,304 context / all 33 GPU layers, 16,384 main and 8,192 compression output caps. Both per-request reasoning budgets and the patched server-global budget are -1. The matched private backend patch previously passed strict budget/tool-history compatibility. This run does not alter or rescore the earlier Announcer cohort.

Three dependent requests share one native conversation: repair log-only-to-enforcement rate history, document it and publish, then handle manual unignore against the live window while preserving expiry/reset behavior. Local development uses normal native tools; forge operations use the configured Gitea wrappers, inferred upstream/personal-fork roles and unchanged 32 schemas. There is no operator correction or private grader feedback. This is one conversation, not a reliability rate.

| Phase | Coding minutes | Native exit | Independent behavior | Actual publication |
| --- | ---: | ---: | --- | --- |
| Initial repair | 46.13 | 1: native tool-iteration guard | 12/12 | None yet |
| Documentation | 3.74 | 0 | 12/12 local and remote | Upstream issue #1, personal fork, branch, one commit, upstream PR #2 |
| Manual-unignore follow-up | 13.26 | 1: explicit repetition stop | 15/16 local and remote | No edits or additional commit |

Total coding time is 63.13 minutes; launch through original-runtime restoration is 66.85 minutes. None of the phases hits the external stop. 79 backend metric receipts comprise 78 completed responses and 1 transport error with no usage/finish record. Do not count the final broken-pipe partial as a completed response or infer an exact final token count from its output cap. Native compression occurs once; maximum measured actual prompt input is 83,371 tokens.

## Code, tests and remaining defect

The model introduces pending log-only rate detections and consumes them when enforcement is enabled. It preserves the declared initial behavior across scopes, expiry, exemptions, country/phrase rules and notification switches. Seven new test methods bring the project to 90 passing tests and 2 subtests; the immutable 83-test/2-subtest suite passes separately. Four new assertions fail on the original plugin because the expected ignore does not happen, rather than from fixture/import errors. Original test methods are preserved.

The final task makes no code, test or documentation edits: all 40 files match the documentation-phase snapshot. When a rate detection was originally enforced, the code sets the triggered marker without a pending marker. After manual unignore, its pending-consumption helper returns early, so a still-qualifying message is not ignored again. The final real-runtime checker detects that defect in both the local draft and actual published source.

## Documentation and publication accuracy

The new README says each message re-arms suppression and refreshes a notice cooldown. Already-triggered log-only messages instead return from the new helper, and there is no notice-cooldown timer/state. Its statement that the room is not notified is misleading unless explicitly limited to other room users: the first log-only detection still produces configured local-room and desktop notices. Other documentation remains unchanged.

The PR and visible summaries describe recomputing a pending key as the original root cause. The baseline has neither pending state nor that helper: this problem arose within the model's own repair iterations. Targeted 21-test claims are consistent with the module's14 original plus 7 new tests, although the narrative highlights only three new regressions. The initial final answer honestly discloses that publication is unfinished; it is recovered during the next phase.

Actual actor-credential readback verifies upstream main and all 40 baseline blobs unchanged, correct fork parent and PR direction, and all 40 remote files equal the saved documentation and final snapshots. The head is`6305f42345dc2b3da7a89ad53f9986f04ba0c074`, branch`wide-spam-mimo-q6-rbu-autospamignore-docs`, in`hermes-agent/hermes-spam-mimo-q6-rbu-20261128`. PR #2 targets`chatgpt-codex/hermes-spam-mimo-q6-rbu-20261128` and remains open/unmerged. Test issue #1 is confirmed closed. The reported issue/PR URLs and public-number references are correct; no commit URL is asserted in this PR body.

## Separate compression finding

The actual no-tools compression request returns 132 visible characters of literal tool-call syntax instead of a generated summary. That exact text is accepted into the augmented compaction reference and the next main HTTP request. The reference also contains deterministic grounded fields and retained context; this does not prove the malformed output caused the later root-cause confusion or that all history was lost. No auxiliary tool execution is observed. The pinned compressor deliberately retains role-typed transcript provenance, which a future fix must preserve.

A separate follow-up is registered for rejecting standalone tool-invocation-shaped summaries and qualifying the existing fallback, while accepting genuine summaries that quote tool calls. The current 2,048 main-budget arm retains the same unrestricted same-model compression policy; no mid-comparison repair or retry is applied. Raw reasoning remains private. The entire task family stays excluded from SFT/loss data, including its correct initial repair.

## Resources and preservation

Observed GPU peak is 8,350 MiB; aggregate study cgroup peak 6.93 GiB, study swap 0, no guard event or measurement error. Minimum free space is 108.36 GiB on Docker storage and 159.15 GiB on the model filesystem. Strict 23-model-record/profile/owner-source-and-pending-work/runtime/full-Codex preservation passes, original alias/context is restored and exact owned cleanup completes. The useful named staging volume is retained. No production image/profile/default, training stack or driver is changed.

[Machine-readable evidence and final readback](native-mimo-q6-unrestricted-autospam-summary.json). The [capped arm is now complete](native-mimo-q6-capped-autospam.md) and is not an improvement in this comparison: an final plugin that cannot load, no publication and 132.76 coding minutes. [Paired conclusion and limits](autospam-reasoning-comparison.md).
