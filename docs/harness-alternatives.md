# Deferred harness alternatives

December 3, 2026 owner direction: **Hermes Agent is primary**. First evaluate suitable models, templates, settings and Gitea/context integration on the P100. Research alternatives now, but activate a comparison later if documented Hermes/P100 limitations or unsuccessful planned candidates justify it. No automatic switch or installation. The target is working behavior, not editor embedding.

Issue IDs below belong to configured Gitea, `sickprodigy/llama.cpp`; they are not GitHub mirror numbers.

| Issue | Alternative | Evidence / uncertainty |
| --- | --- | --- |
| #7 | Pi + llama.cpp | Strongest new hardware-adjacent harness lead. A [firsthand setup](https://github.com/rolfhelder/local-agent-pi-llama-cpp-16gb) reports a Windows RTX4090 Laptop 16GB configuration and small read/edit/test success, but also failed larger tasks. Its 96k Qwen27B profile explicitly sends three FFN groups to CPU; it is not fully GPU-resident. [Another maintainer guide](https://github.com/Danmoreng/local-qwen3-coder-env/blob/main/docs/qwen3.8-27b-pi-windows.md) describes a16GB NVIDIA/Pi route with different quantization and GPU details. Neither demonstrates P100 or complete Gitea contributions. |
| #8 | OpenCode | [Provider docs](https://opencode.ai/docs/providers/) and [MCP docs](https://opencode.ai/docs/mcp-servers/) establish configurable endpoints/MCP, not successful P100 coding. This is a lower-confidence capability lead until a reproducible firsthand local16GB task report is identified. |
| Existing #2 | OpenHands with SWE-Lego | Training-aligned research route already tracked with the model. The [project](https://github.com/LegoX/SWE-Lego) provides inference/evaluation scripts; its published results do not qualify Pascal, our quantization or Gitea. Keep later fallback sequencing explicit; no duplicate issue. |

Pi's [upstream philosophy](https://github.com/earendil-works/pi/tree/main/packages/coding-agent) states MCP is not built into its minimal core. Any Gitea MCP extension/bridge must be selected, pinned and tested; shell/git ability alone does not satisfy the requested forge workflow. Do not assume that a minimal prompt automatically improves correctness.

Continue/Cline remain source-documented options in the [research notes](coding-agent-research-20261203.md), without priority over Hermes or an editor requirement. New framework issues should add a distinct testable question and credible evidence rather than expanding a generic list.

## Admission if fallback is activated

Record the specific Hermes limitation and attempted model/configuration remedies. Reuse a retained weight artifact where possible, freeze equivalent fresh tasks and pin the alternate harness/provider/template/MCP integration. Verify project/account discovery, local edits/tests, actual upstream issue/personal fork/commit/unmergedPR, truthful report, cancellation and session continuation. Record native tool formats and context overhead; more tools can change memory and model behavior.

Measure actual P100 VRAM/layers, host buffers/RAM, context/cache and elapsed time; other16GB cards are capacity leads, not Pascal speed proxies. Preserve production, credentials, scored exclusions and100GiB floors. No reproduction of another person's huge-model recipe is required: a smaller retained model can isolate the harness question. Keep unsuccessful/interrupted attempts and assistance visible, update the issue with sanitized report/commit references and compare against the Hermes baseline before choosing a different harness.
