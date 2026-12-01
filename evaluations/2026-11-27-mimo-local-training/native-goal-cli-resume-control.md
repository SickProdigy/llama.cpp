Actual native CLI unfinished-session resume passes

An isolated copy of the two-turn-budget paused session starts a new native CLI process with --resume and the same session ID. After one status response, /goal resume resets the turn counter. The actual first model request retains the earlier assistant history; one main and one judge response persist done at1/2 with the original goal creation time. All original39 tools plus clarify, full guide and 4096-token caps remain present.

The scripted endpoint must stay stable across restart: native session resume restores saved provider routing, so changing only the fresh profile endpoint did not reroute the session. Early PTY input timing and endpoint failures remain private, preserved as failed controls. No native SDK behavior was changed. All owned containers were removed; no real model, GPU, real forge action or production change occurred. Failed-turn handling and actual CLI public gates remain pending; this is not a model quality result.
