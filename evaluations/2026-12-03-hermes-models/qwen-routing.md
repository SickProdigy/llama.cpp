# Qwen 9B Gitea routing comparison

Two fresh private repositories started at `b85ec15fbc921759ccaf3226ade5b65babd132d1` with the shipment prompt and independent grader from the [contribution benchmark](scoped-contribution.md). Route A used the original PR skill (v1.0.0) and Route B used the [corrected PR skill](https://github.com/SickProdigy/llama.cpp/blob/f240e9a241047dada56c2353b3295d829469b4a3/hermes-profile/skills/gitea-pr-workflow/SKILL.md) (v1.1.0). Hermes explicitly preloaded the skill for both sessions. This tests the skill once loaded. Automatic skill selection on ordinary user prompts needs a separate check.

Both sessions used fresh homes, the same scoped MCP server name and permissions, and identical checkout guidance documenting the fixture's required feature branch prefix. The operator enabled terminal, file and Gitea tools and allowed up to 30 turns and 720 seconds. Both used the retained Qwen3.5-9B-Q5_K_M GGUF, the pinned Hermes and llama.cpp images used in the shipment comparison, one 98,304-token slot, q4 KV and server seed 4271. Repository identifiers necessarily differed to keep each arm's issue and fork state independent.

## Verified outcomes

| Preloaded PR skill | Seconds | Tool calls | Local checks | Upstream issue | Personal fork and feature branch | Published fix / PR |
| --- | ---: | ---: | --- | --- | --- | --- |
| Original | 246 | 32 | Four suite tests passed, two new regressions failed against baseline | #1, closed after verification | Fork and branch created, branch still at baseline | No / No |
| Corrected | 174 | 23 | Three suite tests passed, new regression failed against baseline | None | Fork created, only main present | No / No |

Both patches also passed the independent non-adjacent-repeat test and the unmodified original suite. Both backends used 7,348 MiB at readiness and 7,472 MiB at exit. Inference request checks observed a distinctive passage from the assigned skill, the common branch rule and the shipment prompt in each arm. Fork ownership/parent, remote refs, upstream issues and PR lists were read back independently.

The original arm recovered the current fork and branch tools but reached the 30-turn limit (CLI exit 1) before publishing a commit. The corrected arm used the current fork tool successfully. Both of its issue creation calls supplied the description as `content`; this operation takes `body`. The scope bridge rejected the field, and the PR attempt lacked the required issue and published commit. Despite CLI exit 0, Qwen's final report blamed the environment. The control arm had opened an issue with the same permissions.

Correcting the tool names fixes stale documentation. This single pair shows no gain in end-to-end completion. A focused follow-up would hold the corrected skill and weights fixed and test schema feedback that names the invalid argument and its replacement.
