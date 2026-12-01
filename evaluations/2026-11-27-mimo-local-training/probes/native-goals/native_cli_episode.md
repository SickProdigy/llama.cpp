# Isolated native CLI goal driver

`native_cli_episode.py --config episode.json` runs one explicitly admitted native
session inside the actor. The operator's existing durable supervisor owns the
actor, absolute outer deadline, resource checks, restoration and cleanup. This
module does not select a model, modify its profile, manage a GPU, retry, grade,
publish to a forge, or automatically resume a failed conversation.

Config keys: absolute `profile`, `workspace`, fresh `output`, qualified `observer`
path; exactly one single-line `goal` or explicit paused native session `resume`;
optional `timeout` (seconds, default1800), `startup_delay` (default40) and
`public_gates` (only with an explicitly paused session whose gate list is empty).
Freeze the rendered goal and profile before model exposure. Gate commands are
public project checks, never private acceptance checks or reference feedback.

The bundled Python safe-path/site bootstrap explicitly loads
`observe_cli_episode_turn.py` before the installed native main entrypoint. The
normal installed shell launcher strips PYTHONPATH, so adding that variable alone
cannot install this observer. The wrapper calls native chat once and records only
result-present/failed/partial/interrupted/native-failed booleans, PID and time.
Installed source is not modified. Pin the qualified image and helper hashes.

The driver sends one startup status command after its declared startup delay,
then one fresh goal or explicit resume. Native continuation is automatic. It reads
only native goal metadata from SQLite and observer flags. After goal submission
it never decodes terminal output; `console.opaque` stays private and must not be
read for hidden reasoning. A64MiB capture limit and absolute wall budget fail
closed. Failure flags take precedence over goal completion. Idle is never success.

Exit0 means native judge says done, not independently verified correctness. Exit2
means native paused/cleared; exit3 means failed/interrupted turn;124 means the
driver wall budget;1 covers controller/CLI/capture failures. The result JSON keeps
the actual native goal state and separate CLI exit. The driver terminates the
remaining interactive UI/process group before returning; the outer supervisor
still removes the exact owned actor and restores any services before grading.

Current qualification uses scripted endpoints and native40tools (original39 plus
interactive clarify). Real-model/strict-workspace/first-wire/resource/forge gates
remain independent obligations. In particular, this driver does not yet attach
public gates before the first turn of a brand-new session. Do not claim it does.
No partial-provider-failure transport, automatic restart, successful model repair
or native Discord gateway equivalence is established by the CPU controls.

## Compression-lineage correction after the interrupted Vibe attempt

The default native `state.db` is authoritative; backup databases are ignored. A compression can leave a cleared parent goal plus its active successor, or briefly copy before clearing. The driver selects the unique descendant only when native session-parent links, parent compression end reasons and the goal identity/creation time/budget agree. Unrelated or branching goals remain errors. Eight unit controls and read-only resolution of the actual saved failure metadata pass. Actual native CLI/durable-supervisor compression integration remains pending; this changed helper is not admitted for new model runs yet. The frozen interrupted driver and its evidence are untouched.

Native SDK migration, real CLI resumption/continuation and durable-supervisor cleanup now pass with two authoritative goal rows and all40tools. An additional race is fixed: after explicit resume, the unchanged pre-command pause cannot terminate the run. The driver waits for native state to advance. Automatic mid-turn compression itself was not reproduced by the scripted fixtures; no such coverage is claimed. See `../../native-goal-migration-resume-integration.json`.
