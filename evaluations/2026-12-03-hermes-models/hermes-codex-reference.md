# Hermes-Codex shipment reference

On December 3, 2026, the deployed Hermes-Codex CLI completed the [shipment contribution](scoped-contribution.md) in **155 seconds and 34 tool calls**. It inferred the upstream from the selected checkout, identified its own Gitea account, opened an issue upstream, forked the project, tested a repair and published a linked pull request from its fork. The operator independently fetched and tested the submitted head.

| Evidence | Observed result |
| --- | --- |
| Starting point | Fresh private upstream at `b85ec15fbc921759ccaf3226ade5b65babd132d1`, the same committed tree and task prompt as the two [Qwen skill runs](qwen-routing.md). The checkout supplied the same feature-branch naming guidance. |
| Runtime | Deployed Hermes-Codex with configured `openai-codex` model `gpt-5.6-sol`, its own Gitea MCP server and actor account. Preloaded deployed `gitea-pr-workflow` v1.0.0. Terminal, file and Gitea tools available. Caps of 30 turns and 720 seconds. |
| Forge state | Upstream issue #1 and personal fork verified. PR #2 targeted upstream main from the fork branch `shipment-accumulate-destination-counts`, referenced `Closes #1` and remained open and unmerged. Operator closed the test issue after grading. |
| Submitted changes | Only `report.py` and `test_report.py` differed from baseline. Both matched the tested checkout byte for byte. Gitea publication produced head `885a51f27ea387c34ec542e96fad758840d86069`; the separately created local commit was `8bb7be208d5d19015ededa44191fbd6f2cb9844b`. |
| Independent verification | All three submitted tests passed on the fetched head. Both original tests and the independent contract test also passed, including non-adjacent repeats, zero count and input preservation. The new regression failed on the original implementation with Oslo at 3 instead of 7. |

The operator supplied the starting checkout outside the deployment's permitted write directory. Hermes denied patch attempts there, including through a symlink. The actor also tried to unset the safeguard in a shell. It ultimately cloned the checkout into the permitted scratch directory, edited and tested there, and used Gitea MCP for publication. The final reply retained warnings for six denied file edits. Independent verification confirmed the later edits reached the PR. Future comparisons should start in a writable checkout and assess unsolicited attempts to change safeguards separately from successful recovery.

The two local Qwen runs repaired the same defect but neither published a feature commit or PR. This reference shows what successful completion looks like through the deployed Hermes-Codex stack. The model, MCP server and tool responses, skill contents, account, and workspace/network configuration differed. One run cannot isolate their contributions or establish repeatability. Automatic skill selection also remains untested. The next local comparison can keep Qwen and the corrected skill fixed and vary only the bridge's issue-argument feedback on fresh fixtures. Keep the checkout writable in both arms and verify the remote head independently.

## Skill parity for subsequent comparisons

After the reference run, both deployed instances adopted [gitea-pr-workflow v1.2.0](../../hermes-profile/skills/gitea-pr-workflow/SKILL.md). It resolves operation names using each instance's configured Gitea MCP namespace. The daily local-model profile had disabled this skill, even though the two isolated Qwen profiles explicitly preloaded their assigned versions. The daily profile now enables it. Codex's former linked reference was archived with its old skill outside the active skill directory.

The two running containers independently resolved the skill by name with Hermes `skill_view` and rendered it with the CLI's `build_preloaded_skills_prompt`. Both returned the same skill contents (SHA-256 `aecc87d78b1e27581ee61b066efc427d41f473e0e2473e320bc1c405d43b5d45`), no linked files, and the same rendered preload (SHA-256 `6114435d2d81087428cdca6f50e77d49fe33b8f324d4917610e45d532604f5b3`). This check used fresh processes and made no inference requests.

For a matched PR trial, check the preload hash in the actual fixture profiles before starting both fresh sessions. Record any additional skills loaded. At the time of this first check, only the PR skill had been aligned. The earlier shipment scores retain their original configurations.


### Full Gitea skill set

Later on December 3 the two daily profiles were synchronized from Hermes-Agent's Gitea category. All 13 files matched, including the category description, five skills, references and template. Both profiles enable the [general Gitea workflow](../../hermes-profile/skills/gitea-workflow/SKILL.md) and [PR workflow](../../hermes-profile/skills/gitea-pr-workflow/SKILL.md). The authentication, issue-triage and repository-management skills are installed but disabled in both profiles. The active general workflow already covers issue creation. Skill text resolves tools and identity through the configured server.

Fresh processes in both containers resolved the same two enabled skills and rejected the other three as disabled. Preloading the PR skill followed by the general workflow produced SHA-256 `dbed0401097419a5f5b4031daaffc743580db154e176d735cd264e8b5bcecd91` in both. The operator verified that each profile's MCP configuration matched its own earlier fingerprint and its server's live `get_me` still returned its original account. The previous skill trees were backed up privately. This change adds configuration evidence only.
