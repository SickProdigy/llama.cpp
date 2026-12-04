# Hermes profile for issue-backed Gitea contributions

For supervised multi-file changes, the [MindForge profile](#mindforge-on-a-dedicated-16-gib-p100) passed two fresh repairs and their dependent PR updates within the per-request budget. A faster checkpoint for simpler work is `Qwen3.5-9B-Q5_K_M.gguf` (6,577,841,376 bytes). On the activity-interval task it created the upstream ticket and personal fork, ran the regression, published a linked PR and updated the same PR on a resumed turn. [Timing, PR heads and independent checks](../evaluations/2026-12-03-hermes-models/workspace-publisher.md#issue-linked-focused-tools).

## Select the project once

Use a separate Hermes gateway and profile for a clean writable checkout, preserving its real Git origin. The tested gateway owned its own profile directory. Set its terminal cwd and `HERMES_WRITE_SAFE_ROOT` to the selected project root. Set the allowed upstream to the parent repository, the baseline to the output of `git rev-parse HEAD` at selection, and the publishable paths to the source and tests in scope. The model receives the repository and account context on each turn. The user can then ask for a fix or say “on that same PR” without supplying repository coordinates again.

Copy the four repository plugins into that profile's `plugins/` directory. Keep the authenticated native MCP connection under its configured server key `mcp-gitea-hermes`. It needs `repo_read(method=get)` as well as the branch, file, issue, PR and identity operations. The evaluation reused the existing same-account connection that exposes this read method. A live read during preflight confirmed the ordinary server only exposed `repo_read(method=list_my_repos)` at the time of the test.

Use the following settings in the selected profile. Substitute the checkout path, full baseline SHA, public web origin, allowed upstream and source paths. Retain the profile's connection details.

```yaml
model:
  context_length: 65536
terminal:
  backend: local
  cwd: /workspace
agent:
  environment_hint: >-
    You are working in the selected project. Use its checkout for code and tests
    and the configured Gitea tools for upstream changes. For requested
    contributions, use the personal fork and a nondefault branch. After running
    tests, publish the local changes with gitea_commit_workspace and open the PR
    against upstream. Check the returned URLs and report what actually landed.
tools:
  tool_search:
    enabled: "off"
plugins:
  enabled: [selected-project, workspace-roles, gitea-focused, gitea-workspace]
  entries:
    selected-project:
      settings:
        workspace_root: /workspace
    workspace-roles:
      settings:
        workspace_root: /workspace
        public_url: &web https://forge.example.com
    gitea-focused:
      settings:
        public_url: *web
        allowed_upstream_repositories: &upstreams [owner/project]
        workspace_publication_only: true
        explicit_reference_numbers: true
        require_linked_issue: true
    gitea-workspace:
      settings:
        public_url: *web
        workspace_root: /workspace
        baseline_ref: FULL_STARTING_COMMIT_SHA
        allowed_upstream_repositories: *upstreams
        allowed_paths: [intervals.py, test_intervals.py]
        explicit_object_ids: true
```

For a package layout, directory scopes such as `allowed_path_prefixes: [sonicratings/, tests/]` permit new source and test files under those directories. Use exact scopes appropriate to each selected project.

For the checked Python workflow, run the regression service for the frozen baseline and set `plugins.entries.gitea-workspace.settings.regression_socket` to its socket path inside Hermes. The service runs the proposed tests on both the original and edited code before publication. For additive changes, configure the existing public functions whose call forms should be preserved. Include the [engineering defaults](engineering-defaults.md) in the project environment hint. [Regression service setup](gitea-workspace/README.md#require-a-regression-before-publishing-a-python-repair)

## MindForge on a dedicated 16 GiB P100

Use the locally converted `MindForge-27B-IQ3_S.gguf`, a read-only weights mount, and the corresponding model alias in the selected Hermes session. The following llama-server arguments reproduce the bounded journal configuration. Set `/weights` to the mounted GGUF directory.

```sh
llama-server -m /weights/MindForge-27B-IQ3_S.gguf --alias MindForge-27B-IQ3_S.gguf \
  --ctx-size 65536 --parallel 1 --jinja -ngl auto --fit on --fit-target 768 \
  --fit-ctx 65536 --flash-attn on -ctk q4_0 -ctv q4_0 -t 6 --seed 4271 \
  --reasoning-budget 512
```

Both Hermes and llama.cpp used 65,536 context. Keep the Gitea MCP profile and account selected for the project. Time to the actual unmerged PR and time to the final chat response can differ when the CLI disconnects or the gateway continues verifying a change. [Multi-file timings and independently tested PRs](../evaluations/2026-12-03-hermes-models/multifile-supervised.md)

## Start and resume work

Point the isolated gateway at the llama.cpp slot serving the Q5 checkpoint. The validated server used one 65,536-token slot, q4 K/V, seed 4271, six CPU threads and automatic layer placement. The model-facing toolsets used on the successful run were:

```text
terminal,file,skills,gitea-focused,gitea-workspace
```

Select these toolsets in the project session (`hermes chat -t terminal,file,skills,gitea-focused,gitea-workspace --in /workspace`). The plugins use the authenticated Gitea MCP transport internally. Ordinary user prompts can omit the forge name and tool calls. To continue work later in the CLI, use `hermes chat --resume SESSION_ID` with the same selected checkout, profile, toolsets and model connection.

For a follow-up on an existing PR, use the workspace publisher v0.1.6 or later. The agent can recover the verified upstream PR number and head from the resumed conversation, edit locally, run tests and publish to the feature branch named by that PR. Human review and merging stay with the owner. [PR update tool](gitea-workspace/README.md#continue-work-on-an-open-pr)

On the shared P100 the everyday server occupied 9,082 MiB before the trial. Qwen's isolated server placed 29 of 33 layers on GPU, with 4,983 MiB of CUDA model tensors, 1,280 MiB of CPU-mapped tensors and no observed swap. Combined GPU use at readiness was 15,368 MiB. The elapsed times on this profile include agent work after model loading.

A second option, Ministral 3 8B Instruct 2512 Q5_K_M, completed a queue repair in 6m 52s. Its tested profile used focused tools v0.1.8, the same workspace publisher and both Gitea skills preloaded. At 65,536 context it placed 25 of 35 layers on GPU with the everyday server loaded. The 234-second Qwen repair and 234-second dependent follow-up used different tasks, so the timings describe observed runs.

The independent grading used unmerged test PRs. The verified configuration supports supervised use on the demonstrated task; the repeatability results are tracked on the [milestone board](https://github.com/SickProdigy/llm-training/blob/main/docs/coding-agent-milestones.md).
