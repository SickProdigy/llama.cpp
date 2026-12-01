# Automatic selected-checkout facts

`checkout_context.py` collects factual metadata from the actual Git root: directory/root, sanitized origin, current branch (null for detached HEAD), tracked-file count and bounded tracked paths. It does not read source contents or untracked files, contact a remote, change Git state, or prescribe a task solution. JSON quoting keeps path text separate from headings. Local/file remotes are omitted; URL credentials, query and fragment are discarded. Paths containing encoded or ambiguous remote credentials are omitted conservatively.

For an isolated profile, collect inside the actor after workspace verification and append `render(collect(Path("/workspace")))` to its existing `agent.environment_hint`. Preserve the existing hint, tool schemas, guide, sampler and output limits. Never modify frozen completed-case profiles. Regenerate for each new checkout; do not copy facts from an unrelated repository. An authenticated forge login is optional and must come from that configured service's actual get_me receipt, never from a Git URL or OS username. The offline wire check supplies no forge login.

Run `python3 -m unittest discover -s evaluations/2026-11-27-mimo-local-training/probes -p test_checkout_context.py -v`. Tests cover credential-bearing HTTP/SSH origins, local remote omission, untracked-file exclusion, bounded paths, unborn branches, Git-root enforcement and invalid identity rejection.

This is an experimental context intervention, not a demonstrated improvement in agent coding. Production configuration remains unchanged. A new independent full code/test/issue/fork/PR case is required to assess model quality.

Offline native qualification passes: actual facts, 40 tracked files, all 39 tools/25 MCP schemas, full guide, both guidance headers and 4096 cap. No model/forge requests or production stops. Both exact stopped test containers removed. See [receipt](../checkout-context-qualification.json). The initial closed-stdin attempt produced no request and is preserved separately.
