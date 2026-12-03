# Focused Gitea tools for the local Hermes instance

This optional Hermes plugin replaces the model-facing multiplexed Gitea tools
with 15 smaller operations. Mutation arguments are required by JSON Schema:
issue title/body, branch names, exact edit text and PR source/destination.
All operations still use the existing authenticated Gitea MCP transport. There
is no direct HTTP fallback, credential handling, automatic retry or weight tuning.

The PR tool accepts upstream owner/repo and fork owner/repo/branch separately,
checks the actual fork parent and authenticated owner, then constructs the native
`owner:branch` head. The edit tool performs one targeted text replacement on an
existing feature branch. It cannot create another branch or replace an entire
file through a separate content mode. Default-branch edits and writes outside
the configured upstream allowlist are refused. A pre-tool hook rejects direct model calls to the hidden native namespace,
including stale calls from old conversation history. Internal bridge dispatch
still uses the native registry handlers. Disable the plugin to return a profile
to the original native interface. Read results normalize the native
line-JSON representation to bounded readable text and present public Gitea URLs.
Directory reads use the repository tree for empty, `.`, `/` and `./` root paths;
the native directory reader rejects both `.` and an empty path.
ordinary paths are passed through unchanged.

Version 0.1.4 also preserves the MCP reader's `start_line`, `end_line`,
`total_lines` and `truncated` fields. A truncated excerpt with valid line
metadata supplies `next_start_line` so the model can continue the remote read.
No extra fetch or content search happens automatically. This revision needs a
separate model comparison; archived version 0.1.3 results remain unchanged.

## Requirements and configuration

Use this only for the paired `hermes-agent` instance. Native MCP discovery must
remain enabled: the plugin calls its registered handlers even when their toolset
is hidden from the model. The MCP server must expose `repo_read(method: get)`;
adding the read-only canonical `repo_read` name to its existing `GITEA_TOOLS`
allowlist enables this. Do not enable all `repo_write` methods as a substitute.

Copy this directory to `hermes-agent/data/plugins/gitea-focused/`, then merge:

```yaml
plugins:
  enabled:
    - gitea-readable-defaults
    - gitea-focused
  entries:
    gitea-focused:
      settings:
        allowed_upstream_repositories:
          - sickprodigy/nicotineplus-plugins
        public_url: https://gitea.example.com
```

Add the `gitea-focused` toolset to the platform's saved list and suppress the
native `mcp-gitea-hermes` toolset via `agent.disabled_toolsets`. Keep the MCP
server itself enabled. Preserve the other selected tools; an explicit platform
composite can opt into default-off Discord tools, so compare the resulting
schemas with the old surface instead of assuming the tool count stays fixed.
The evaluated profile explicitly suppresses `discord` and `discord_admin` to
preserve the original surface. Update the environment hint's old native tool
names to the focused names; do not leave instructions to send `with_lines` to
`gitea_read_file`, which supplies readable mode itself.

An empty upstream allowlist denies mutations. Configure only the intended test
or working repositories. This is an ordinary tool-level policy, not isolation
against code running with the agent process's credentials.

Restart Hermes after configuration changes. Validate loaded schemas, authenticated
identity, exact fork parent and one readable file before testing mutations.
Deployment status and model results belong to the dated evaluation report.

## Checks

From the repository root:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 hermes-profile/test_gitea_focused.py
```

Tests cover required fields, native payload mapping, personal fork semantics,
fork ownership/parent checks, default-branch protection, exact edits, error
propagation, response serialization, readable text and public links. Real MCP
preflight and model-controlled writes are evaluated separately; mocked transport
checks are not evidence of a successful remote mutation.

Version 0.1.5 also exposes explicit upstream issue/PR prose updates. These tools
require a number, title and body, use the same upstream write allowlist, and do
not expose state changes or merge operations. They support correcting a report
or updating an existing contribution without creating duplicate resources.

For local coding plus MCP publication, see the optional
[selected-workspace publisher](../gitea-workspace/README.md). Its session needs
an actual selected checkout; Gitea tools alone do not create a local project.

Version 0.1.6 resolves 40-character branch names to their actual commit SHA
before root-tree reads and PR preflight. The installed tree endpoint rejects
such branch names even when they exist; 39/41-character controls and actual
commit SHAs work. Resolution uses bounded paginated native branch metadata,
without renaming the branch or changing write authority. Twenty-eight unit
checks cover this profile. The dated native SDK smoke verifies a scoped
40-character branch, two publisher commits and correct upstream PR.

Version 0.1.7 adds an opt-in result format:
`plugins.entries.gitea-focused.settings.explicit_reference_numbers: true`.
Issue results start with `issue_number`, and PR results with `pull_number`,
matching the existing read/update argument names. The public `number`, body,
title, state and other response fields remain; the top-level database `id` is
omitted. Lists normalize every row. A missing/invalid public number produces an
error, never a fallback to a database ID; inspect upstream before repeating a
mutation because its server-side effect may already exist.

The option defaults to false, so existing profiles retain their response format.
It changes neither tool schemas, request arguments, permissions nor native MCP
payloads. Frozen model trials keep their original plugin copies. Native replay
qualification and a separately registered model comparison are required before
claiming improved behavior; this is not deployed to the owner profile.

Version 0.1.8 exposes `workspace_publication_only: true` in the same settings.
It omits `gitea_edit_file` during registration so selected-checkout coding uses
local edits/tests plus `gitea_commit_workspace`. This reproduces the evaluated
workspace-only surface without a private source patch. The default remains
false for profiles that use remote file edits. Remaining schemas and policies
are unchanged; qualify the actual registered tool surface after configuration.

For a selected project where contributions must link a tracked issue, set
`require_linked_issue: true` in this plugin's settings (v0.1.9). The PR
creation tool then requires the upstream issue number, reads that issue
through the configured MCP account, and adds its public link to the PR body.
An existing closing instruction in the supplied description is preserved.
Set `public_url` to the owner-facing forge origin.

Version 0.1.10 resolves both branch tips, checks the feature against its shared upstream history, and rejects empty changes before creating a PR. The workspace-only profile inherits the workspace publisher's regression socket. The focused plugin also accepts an explicit `regression_socket` setting. The matching receipt service must have passed the complete proposed file tree against the current upstream base. Re-run publication and verification after a service restart. A successful response includes `verified_base_sha`, `verified_head_sha` and `changed_paths` from PR verification. If the refs move during creation, the tool returns the existing PR URL for inspection.

Version 0.1.11 gives the agent a recovery step when Gitea returns a missing-issue response during PR creation. It identifies the selected upstream and suggests looking up the ticket, creating one if the user requested tracking and no match exists, and retrying with the returned number. The agent chooses each forge action. Permission and transport errors retain their native messages.
