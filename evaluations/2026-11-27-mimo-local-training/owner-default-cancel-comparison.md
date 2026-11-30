# Current-owner coding/Gitea comparison

Neither model completes the requested workflow on the full40-file baseline with normal39 tools and equal guidance gates.

| Model | Coding time | Feature behavior | New regression tests | Issue / fork / PR |
| --- | --- | --- | --- | --- |
| Retained Vibe Q4 |5.02min|13/13 native checks; accurate docs|None|0 /0 /0|
| MiMo9B Q6 |6.30min|No changes; loads but command absent. Feature cases not run.|None|0 /0 /0|

Independent original suites pass83 tests +2 subtests for both. These are operator checks, not tests authored or run by either agent. Vibe exhausts iterations after33 completed requests; MiMo stops after19 with the native CLI's output-budget-exhaustion diagnostic. Neither is externally timed out and neither claims success.

The normal Gitea transport is present and usable. Vibe's identity read succeeds but its file read names the wrong owner/repository and is denied; it also tries `gh`/GitHub. MiMo uses Gitea discovery and eventually reads the correct upstream tree, but performs no mutation. Both receive the full generic project guide in their first system message. Direct external Git/DNS remains blocked by the isolated network; the complete selected checkout and MCP are available.

**Configured4096 is not effective4096:** both actors omit request cap fields, while the backend512-token limit binds. Vibe has five512-token `length` responses; MiMo has four. The [new native wire control](output-budget-wire-qualification.json) proves explicit provider `extra_body.max_tokens4096` reaches the API for both identities with the same39 tools, using a scripted local endpoint. It does not prove better model behavior or override of a lower backend cap. A new prospective task must align both backend and request budgets; do not replay these episodes.

MiMo fits all33 layers on the P100 at98k/8,350MiB, with peak study cgroup usage7.02GiB and zero swap. Both arms pass strict cleanup/preservation. Original Vibe98k/Hermes are restored, Codex is unchanged, all23 model metadata records/credentials/templates/staging/owner pending files remain intact, and both reserves exceed100GiB. No production default changes, dataset additions or improved-model claim follow. This is a new current-profile case related to earlier Beets work, not a new application domain. [Vibe detail](owner-default-vibe-cancel-summary.json), [MiMo detail](owner-default-mimo-cancel-summary.json).
