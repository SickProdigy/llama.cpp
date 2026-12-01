# Actual native CLI goal-continuation controls

**The regular CLI automatically continues and performs native actions in scripted controls. No real-model improvement is established.** [Detailed receipt](native-goal-cli-continuation-control.json).

A real `hermes chat --cli --in /workspace --accept-hooks` process runs in a pseudo-terminal. The controller submits one `/goal` command, with no subsequent human continuation. A scripted local judge says continue after a partial response. Hermes itself appends the next user-role continuation, retaining the first response in history, and eventually persists done after two native goal turns. The controller reads that state from the actual native SQLite store in a separate parent process, then stops the idle UI; the CLI exits0.

A second fresh control also performs an actual native `write_file` and a native MCP `issue_write` against the scripted local server, then completes. The marker exists and the scripted MCP call is independently counted; both tool results are in subsequent history. No extra human approval or corrective input is submitted. The configured normal approval behavior is not bypassed. No real issue is created.

Interactive mode exposes40tools: every original39tool plus the ordinary `clarify` tool. The first control preserved a failed39-count assertion even though native continuation/done worked; the corrected run strictly verifies that exact40-tool set. This difference must be declared before a future model comparison. Both requests preserve the guide, enforcement headers and4kcap; judge routing is local and separately bounded.

This is not a complete model-runtime qualification. Canonical CLI blocked/budget/failed-turn handling, unfinished-session resume and actual CLI public-gate behavior remain to test. In particular, the installed post-turn hook skips failed turns: a future bridge must detect that authoritative outcome rather than leave an active goal idling until its wall deadline. Never use private oracle/reference tests as runtime goal gates or hints.

Both containers use runc with no GPU request and no network beyond their own loopback. They mount only owned test data, not production profiles or the Docker socket. All exact owned containers are removed. No model, production configuration, driver/framework or training change occurs.

The [qualification script](probes/native-goals/qualify_cli.py) expects an isolated credential-free native profile at `/out/profile`, a neutral Git checkout/guide at `/workspace`, the captured MCP schema fixture copied as `/out/current-mcp-tools.json`, and the baseline-name fixture as `/out/baseline-tool-names.json`. It creates its own scripted localhost endpoints. Private launch/profile receipts preserve the exact tested setup; this is not a standalone replacement for the Hermes app.
