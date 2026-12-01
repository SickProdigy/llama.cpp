# Mellum Thinking exploratory API result

**Mellum edits the code but does not fix the behavior or complete publication.** It finishes in10.09native minutes, exit0, with no external interruption. Frozen strict feature score is1/14; original83tests+2subtests pass, but no regression test or documentation is added. No issue, fork, commit or PR is created.

The patch adds a started Event and tries to cancel the return from `events.invoke_main_thread` through scheduled-event APIs. That return is not a cancellable scheduled-event handle, and the queued callback has no retirement guard. A separate check using the actual native Nicotine event queue proves the decisive failure: the HTTP worker returns503 “Core operation did not execute”, then the main thread still calls the operation. The final assistant claim that the operation was retired is incorrect. Passing original tests does not establish this new behavior.

Two branch-write attempts target the upstream owner instead of a personal fork; the declared scoped lease rejects them. No forge write succeeds. This does not establish universal MCP inability.

Actual checkout facts, configured-forge identity, full guide,39tools,16kmain cap and all29GPUlayers at98,304context pass. Thinking is enabled; auxiliary cap is8192. This exploratory arm was selected after the primary pair failed, and its settings differ: no weights-only or reliability-rate claim follows. Frozen scores also have correlated cases and message-vocabulary limits; the actual-queue evidence, independent of vocabulary, establishes this failure.

All1924exploratory inputs remain unchanged. Production restores before independent grading; full model/profile/stage/owner/Codex preservation and exact cleanup pass. Hidden reasoning and failed outcomes are not training data. The35B arm also finishes without a full workflow pass; see the [completed exploratory comparison](api-dispatch-exploratory-comparison.md). No model is promoted. [Detailed receipt](api-dispatch-exploratory-mellum-result.json).
