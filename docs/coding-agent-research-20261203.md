# Research: local coding agents and Gitea

Research checked December 3, 2026. Main target and pass gates: [coding-agent milestones](https://github.com/SickProdigy/llm-training/blob/main/docs/coding-agent-milestones.md). Preferred families do not restrict candidate selection. This is source-based research, not a new local benchmark result or an assertion of Codex-level quality.

Latest [P100 synthesis and issue tracker](p100-candidate-tracker.md) adds original Ornith, retained Ministral and hardware-specific/community counterevidence. It supersedes the ordering below; preserve these source notes as research.

## What the evidence supports

A Gitea-specific fine-tune is not established by the sources checked. The stronger lead is a software-engineering model paired with a compatible agent client, local development tools and Gitea MCP. Our previous actual issue/fork/PR actions show that integration is possible, while independent correctness failures show why publication alone cannot select the model. No source below establishes this complete workflow on our P100, quantization and agent setup.

## Community and specialist checkpoint leads

| Lead | Evidence and limits | Next action |
| --- | --- | --- |
| [Lego-X/SWE-Lego-Qwen3-8B](https://huggingface.co/Lego-X/SWE-Lego-Qwen3-8B) | Research-team coding-agent SFT checkpoint. The [project](https://github.com/LegoX/SWE-Lego) reports 42.2% SWE-bench Verified Pass@1 for 8B and supplies OpenHands-based inference/evaluation and data/training scripts. Verifier selection over sixteen attempts is a separate result and cost. Neither score measures Gitea, our GGUF or P100. | Strong new research lead. Verify original checkpoint revision, actual tokenizer/template/action contract, license and GGUF availability or controlled conversion. Admit with the training-aligned harness before attributing Hermes failures to weights. No download or fit measurement yet. |
| [OpenHands/openhands-lm-7b-v0.1](https://huggingface.co/OpenHands/openhands-lm-7b-v0.1) | Older smaller agent-model release. Its card explicitly identifies the 7B variant but repeats 32B marketing/performance text; do not assign the 32B 37.2% score to 7B. [Community GGUFs](https://huggingface.co/mradermacher/openhands-lm-7b-v0.1-GGUF) exist, including Q6. | Lower-priority matched-harness baseline. Verify exact parent/config, artifact bytes/hash and context behavior rather than assuming card prose establishes lineage or quality. No download or local qualification yet. |
| Retained VibeForged/FableVibes | Existing practical controls; recorded successes and failures remain configuration/task-specific. Their provenance has not been fully audited. | Reuse weights and preserved evidence; compare on fresh tasks only. |
| Retained gpt-oss 20B | Preferred-family reference with earlier tool/parser failures; no evidence here that those failures are fixed. | New backend/parser/tool-history admission before quality testing; do not redownload. |
| Official Granite 4.2 / NVIDIA / other families | Useful alternatives outside the preferred families. Granite 8B Q6 is hash-verified in HDD staging but unqualified for agent work. | Rank by admission evidence and distinct test question, not family loyalty or model-card claims. |

## Alternate routes to the desired workflow

Hermes remains primary. The following are deferred research options; see [fallback evidence and issues](harness-alternatives.md). Resolve Hermes model/template/settings/context/tool issues first; an alternate harness comparison requires a documented reason.

**Continue:** its [llama.cpp provider guide](https://docs.continue.dev/customize/model-providers/more/llamacpp) documents a local endpoint. Its [agent setup](https://docs.continue.dev/ide-extensions/agent/model-setup) describes system-message XML tools; its [MCP guide](https://docs.continue.dev/customize/deep-dives/mcp) connects external tools. This suggests a useful comparison with native function calling, not guaranteed better reliability. Pin client version and inspect actual requests: the documented format may differ from another release. Treat it as an optional alternate tool interface; editor installation is not a target milestone. Confirm actual Gitea actions if this route is selected.

**Cline:** an editor-oriented candidate supporting custom endpoints through its [OpenAI-compatible provider](https://docs.cline.bot/provider-config/openai-compatible). Its [project](https://github.com/cline/cline) documents MCP integration. This is documented capability, not a locally tested combination. Qualify the chosen client build, tool format, context behavior and resource cost before recommending it. Its editor interface is optional.

**OpenHands:** use the SWE-Lego project's matching client as an experimental route for its checkpoint. Its published vLLM/training environment is not our Pascal/P100 recipe; port inference through a separately qualified llama.cpp endpoint rather than copying GPU framework commands. Success in that client can qualify directly if the harness usability and Gitea milestones pass; no editor handoff is required.

**Gitea MCP:** the [upstream module documentation](https://pkg.go.dev/gitea.com/gitea/gitea-mcp) explicitly covers repositories, issues and PRs with MCP clients and describes scope/tool filtering. Our installed schema/version must be checked independently; published capabilities do not grant fixture permissions or qualify production upgrades. Reuse the configured service and verify selected upstream/authenticated fork roles.

**Gitea-triggered jobs:** Gitea's [Enterprise Agents documentation](https://docs.gitea.com/enterprise/features/agents/) describes a runner/agent workflow and built-in Gitea MCP. This is a documented product route, not evidence that the owner's community installation has the feature or that a local model succeeds. Keep as an optional issue-driven alternative, not a dependency of our interactive harness route.

## Research conclusion and immediate priorities

Compare complete model/client configurations before spending more on retraining. First test retained weights and admitted configurations in Hermes. Later, if a Hermes limitation is documented, investigate a different harness or training-aligned action format; add SWE-Lego only after provenance/artifact and memory admission. Keep all useful historical evidence, quantify unsuccessful attempts and retain source revisions. Strong benchmark claims on larger hardware or another harness remain leads rather than P100 results. No new weights, extensions, services or training were installed by this research update.
