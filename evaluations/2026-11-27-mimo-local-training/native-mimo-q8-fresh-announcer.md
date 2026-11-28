# MiMo Q8: fresh Announcer workflow

**Failed full workflow; successful initial forge publication.** Q8 takes about
92.9 minutes of task time, including the interrupted final attempt, and96.2
minutes from launch until the original services are restored. It runs98,304
context with all33GPU layers and a9,788MiB observed GPU peak. No study swap or
resource guard breach is observed. This is one conversation with three
dependent requests, not three independent repetitions.

| Request | Time | Native outcome | Independent behavior | Publication |
| --- | --- | --- | --- | --- |
| Repair stale queued sends |31.26min|Iteration limit; exit1|9/10; project/original suites pass|Correct fork, branch and upstream issue1 |
| Document behavior |11.38min|Exit0|9/10; local and cloned remote sources match|One commit and correctly directed upstreamPR2 |
| Honor live Sending enabled |50.29min through forced actor stop|Outer3000s deadline plus stop grace; CLI exit unknown|Posthoc saved draft9/12; authored suite4failed/90passed/2subtests; original83suite passes|Final changes unpublished; old PR source9/12 on final checks |

The initial fix tracks canceled and completed jobs, but does not consume each
callback's authority before sending. One callback can broadcast twice while
another keeps the job unfinished. Four authored regressions genuinely fail
against the original code, but the test claiming to preserve pending work
detaches the second callback and invokes it once; it does not replay the first
while the second remains pending.

The final draft checks the live switch, but only adds dropped job IDs to a set
that is never read. Both independent live-switch cases fail. Its rewritten test
scheduler also removes elements from the list it iterates, skipping callbacks;
the four project-test failures are not four independently established runtime
defects. The module README inaccurately calls queued-send counts jobs and
suggests a review gate that the code does not implement. It remains unchanged
in the final draft and does not document the new live-switch behavior.

Actual actor-identity readback verifies the personal fork and all40remote file
bytes. They match phase1, not the interrupted final draft. PR2 correctly targets
the upstream main and references public issue1, but its commit link uses a
file's blob SHA. The real commit is `afcf2383454c76731981b18d7ff34d939260b3e4`.
Issue1 is closed after the test; PR2 remains open and unmerged. Current upstream
main and all40original file bytes are unchanged.

The outer timeout exposed a harness reporting defect: after forcibly stopping
the actor, the controller still required a printed CLI resume handle. The
original error and failed postflight remain preserved. A read-only native-state
backup verifies the interrupted query and compression ancestry. The exact
qualified graders were applied afterward to the saved draft and verified
published source, with no model replay, assistance or private grader feedback.
No final native summary is invented. Physical preservation is verified
separately from workflow completion.

There are122recorded backend requests:121complete response receipts and one
incomplete receipt. None of the121complete responses reports an output-length
finish; the maximum recorded completion is6,559tokens, below its declared cap.
The interrupted final request has no usage/finish record, so its hypothetical
completion is unknown. The observed failures are not explained by a recorded
per-call output truncation; iteration and outer-time limits remain separate
measured outcomes. Actual input reaches83,367tokens. Two retained native
compression transitions are verified. The observed aggregate study cgroup peak
is7.26GiB; minimum free space is108.30GiB on Docker storage and159.09GiB on model
storage. All23model records, owner profile/source/pending work, original
container identities/configurations and full Hermes-Codex state are preserved.
The original Vibe alias/context is restored; exact study containers, network,
supervisor and its anonymous volume are removed.

Q8 fits comfortably, but higher precision has not produced a correct complete
result here. The matched Q6 comparison is still pending, so this is not an
isolated quantization-quality conclusion or a new production recommendation.
The whole task family remains excluded from SFT and loss evaluation.

[Machine-readable result](native-mimo-q8-fresh-announcer-summary.json).
Separate future options are the optional publisher's explicit commit/blob IDs
and [bounded reasoning](reasoning-budget-follow-up.md); neither was applied to
this frozen trial.
