---
name: gitea-workflow
description: Use for repository, issue, pull-request, branch, release, and file work on the user's configured Gitea service. Prefer the configured Gitea MCP tools and never substitute GitHub, web, browser, curl, or code execution when the user requests Gitea MCP.
version: 2.0.0
author: local
license: MIT
metadata:
  hermes:
    tags: [gitea, repositories, issues, pull-requests, mcp, homelab]
---

# Gitea Workflow

Gitea is the source of truth for the user's repositories, whether public or private. Use the
configured Gitea MCP tools for forge metadata and remote repository reads.
Match the request to the smallest useful workflow and stop once enough evidence
exists to answer it.

## Routing

- For text files request `with_lines: true` and a finite `start_line`/`end_line` range (start with lines 1-160). This returns readable source; raw API JSON can instead contain base64.

- If the user supplies `owner/repo`, use it directly. Do not rediscover it with
  repeated searches.
- If only a repo name is supplied, call `search_repos` once and use
  the exact returned owner, name, default branch, and URL.
- Use `get_dir_contents` for directories and `get_file_contents` for files.
  Include `owner`, `repo`, `ref`, and `path`; use the discovered default branch.
- Start codebase discovery with a bounded root directory listing. Do not request
  a full recursive repository tree unless the task genuinely needs it.
- Read only the small set of files needed for the answer. README, `info.json`,
  dependency metadata, and a cog's own README are usually enough for concept or
  feature-idea work.
- Use issue and PR tools only when the request needs issue/PR information. Do
  not query them as generic repository-discovery fallbacks.

## Explicit MCP Requests

When the user says to use Gitea MCP, stay on Gitea MCP. Do not fall back to:

- GitHub tools or GitHub URLs
- Web Search or Web Extract
- browser automation
- terminal `curl` or direct HTTP calls
- `execute_code` or Python API clients
- cloning or probing an assumed local checkout

If MCP cannot complete the request, report the exact blocker. A tool-argument
error or Hermes cooldown is not network unreachability.

## Failure Discipline

- Correct a file-versus-directory or other argument mistake once with the
  appropriate tool. Never repeat the same rejected call unchanged.
- If Hermes reports that the MCP server is paused after rejected calls, stop
  issuing MCP calls until the cooldown expires. Do not route around the pause
  through unrelated tools.
- Treat large or spilled tool results as evidence to narrow the next read, not
  as a reason to fetch the same repository broadly through another interface.
- If the requested answer can be produced from successful results already in
  context, answer instead of continuing discovery.

## Writes

Perform a Gitea write only when the user explicitly requests that mutation.
Before an issue create call, include top-level `method`, `owner`, `repo`,
`title`, and a non-empty string `body`. Make one corrected retry for malformed
arguments, then stop and report the exact error. Never replace a failed issue
write with local issue files, a branch, a push, or browser automation.

Repository-specific skills may add stricter branch, release, permission, and
testing rules. Those rules supplement this transport workflow; they do not
authorize additional writes.
