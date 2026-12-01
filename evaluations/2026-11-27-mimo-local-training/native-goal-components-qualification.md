# Native goal components and judge routing

**Seven installed-component controls and both local judge-routing settings pass. Actual native CLI goal execution and model benefit are still unqualified.** [Detailed receipt](native-goal-components-qualification.json).

The component controls use injected judge decisions but the real isolated native state store. They cover state reload/continuation/done, blocked-not-done, the turn budget, parse and transport failure limits, and a real public shell gate that blocks a false claim then rechecks repaired input. Reload is within a process; this does not establish cross-process CLI resume.

The routing matrix uses the actual installed auxiliary client and six scripted localhost HTTP replies: continue, done and blocked with thinking off, then the same with thinking on. All requests advertise no tools and carry the declared4096cap and thinking setting. No real model, forge, GPU, external judge or production profile is used.

The first routing configuration reached the local endpoint but omitted the token limit despite top-level `auxiliary.goal_judge.max_tokens`. Its raw receipts/source/error remain preserved. Explicit `auxiliary.goal_judge.extra_body.max_tokens: 4096` corrects serialization in this installed version. Both current-source matrix runs pass. This is an isolated test-profile finding, not a production configuration change or evidence that a real model returns good judgments.

The Kanban component also confirms that a done verdict does not finalize its task without the native completion action. That tool is disabled in the existing39tool profile. Regular session `GoalManager` can reach done without that action, so its actual interactive CLI route is the next candidate. Do not fabricate a Kanban claim or bypass its authorization to avoid the missing tool.

Next: qualify a real native CLI invocation with scripted main/judge endpoints, same-session continuation, stop behavior, durable session state and all39tools. Preserve the full coding/testing/upstream-issue/personal-fork/unmerged-PR task. Use a fresh independent family and predeclared budgets before any real model trial. Only project-public gates may enter the actor; private oracle/reference tests and findings must never be goal gates or hints.

The helper containers use runc, no network, no GPU requests and no production profile mounts. All four stopped successful containers are archived/removed; the earlier failed helper was already removed. Production service IDs, images, start times and restart counts match the post35B-restoration snapshot. No training or model promotion occurs.

Reproducible installed-image controls are [qualify_components.py](probes/native-goals/qualify_components.py) and [qualify_judge_wire.py](probes/native-goals/qualify_judge_wire.py) (`--thinking` selects the second wire setting). They require the pinned evaluator's Hermes packages; run only with isolated HOME/HERMES_HOME, no network/GPU and an owned `/out`, as recorded in the private launch receipts.
