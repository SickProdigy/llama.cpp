---
name: gitea-pr-workflow
description: "Review and publish pull requests for checkouts hosted on the configured Gitea service."
version: 1.2.0
author: local
license: MIT
metadata:
  hermes:
    tags: [gitea, pull-requests, code-review, mcp, git]
    related_skills: [gitea-auth, gitea-repo-management, gitea-issues]
---

# Gitea Pull Request Workflow

Use this skill when the user asks about Gitea pull requests, PR diffs, reviews, PR creation, branch publishing, or merge context.

## Read-Only First

Prefer read operations for PR inspection. Create branches, update files, fork repositories, or open PRs only when the user explicitly asks and the matching write tools are available.

## Common PR Tools

The names below are operations on the configured Gitea MCP server. Discover its tools and inspect their advertised schemas for the active server prefix and arguments.

- `list_pull_requests`
- `pull_request_read`
- `pull_request_write`
- `pull_request_review_write` for requested PR reviews when available
- `branch_write`
- `create_or_update_file`
- `repo_write`

## Workflow

For a known repo:

1. Use `list_pull_requests` to list PRs.
2. Use `pull_request_read` for metadata.
3. Use `pull_request_read` with method `get_diff` if code changes are needed.
4. Inspect relevant files in the selected checkout for context.
5. Summarize title, branch/base, state, author, changed areas, and any obvious risks.

## Fork-Based PR Creation

For a contribution on the configured Gitea host, use the checkout's Git remotes to identify the upstream owner and repository. If origin is a fork, resolve its parent before opening the upstream issue or PR. Use local tools to edit and test the checkout and the configured Gitea MCP server to publish. A request to contribute via a fork authorizes the necessary fork, branch and file writes.

1. When an issue is requested, use `issue_write` with method `create` on upstream. Keep the returned issue number.
2. Identify the signed-in account with `get_me`. Use its existing fork after verifying the parent, or call `repo_write` with method `fork` on upstream. Use the returned fork owner and repository for subsequent branch and file writes.
3. Look up the upstream default branch. On the fork, call `branch_write` with method `create`, the feature branch in `branch`, and its starting branch in `old_branch`.
4. Publish the tested files on the fork using `create_or_update_file` with `branch_name` set to the feature branch. For existing files, read their blob SHAs on that branch with the advertised file-read tool. Supply literal file text, the matching SHAs and a commit message. Use the files array to commit related changes together.
5. Call `pull_request_write` with method `create` on upstream. Set `head` to `fork-owner:feature-branch`, `base` to the upstream target branch and link the actual issue in the body. Verify the PR head, base and changed files against the tested diff before reporting its URL. For requested follow-up edits, use the same PR branch and refresh the file SHAs.

Resolve tool names against the configured Gitea server's advertised schemas. When remote publication fails, report the last verified remote state and preserve the local patch.
