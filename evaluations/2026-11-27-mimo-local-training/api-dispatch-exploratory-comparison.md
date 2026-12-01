# Completed retained-model exploratory extension

**Neither stronger retained configuration completes the workflow.**

| Model/configuration | Native time | Result |
|---|---:|---|
| [Mellum Thinking Q6,16kmain](api-dispatch-exploratory-mellum-result.md) |10.09min|Incorrect queued cancellation; no regression/docs/publication|
| [35B IQ3,4kmain,thinkingoff](api-dispatch-exploratory-35b-result.md) |23.69min|Queued callback suppression, but unsafe running/race behavior;4newtests,1fails; no docs/publication|

Both have strict1/14feature scores, but these are correlated checks with wording limits, not accuracy percentages. Actual native event-queue controls distinguish the failure modes: Mellum still executes a retired queued callback;35B suppresses it but wrongly claims an already-running operation did not execute.35Balso lacks synchronization around start/cancel and mishandles completion races. Original83tests+2subtests pass for both; original test success alone is insufficient.

The [primary MiMo/Vibe pair](api-dispatch-expiry-comparison.md) left baseline4/14unchanged and published nothing. The extension was selected after those failures; it is not a predeclared arm of the original pair. All models see the same complete coding/testing/upstream-issue/personal-fork/unmerged-PR task, without private oracle/reference feedback. Samplers, thinking and output limits differ by configuration. No overall reliability, weights-only ranking or model promotion follows.

Actual workspace facts/forge identity/full guide/39tools/98k/allGPU gates pass. All1925primary and1924exploratory inputs stay unchanged. Production is restored, full preservation passes and all owned resources are removed. The23models, extra35B, stage and training artifacts remain retained. [Paired receipt](api-dispatch-exploratory-comparison.json).

Next is a fresh task under a separately qualified native persistent-goal/iteration-budget configuration, not a replay to repair these scores. The installed CLI has a distinct native goal-worker continuation path; the current one-shot commands do not enable it. Its judge, state/stop behavior and invocation still need offline qualification. Goal mode may help finish missing work; it does not itself prove coding correctness. Private grader/reference checks must never be goal gates or actor hints.
