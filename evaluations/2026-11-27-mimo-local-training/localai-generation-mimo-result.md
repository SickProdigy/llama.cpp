# MiMo same-instance lifecycle episode — December 1

**MiMo Q6 does not complete the requested workflow.** This is an actual admitted episode, with correct workspace/full guide and inference transport. [Independent results and receipts](localai-generation-mimo-result.json). Vibe's matched arm also fails; the [paired comparison](localai-generation-comparison.md) has no winner.

The native run ends with exit1 after319.05seconds (5.32minutes), without external deadline or resource interruption. It makes31backend requests/31completed responses:30tool-call endings and one final stop. Maximum completion is719tokens and maximum input is34,536tokens; no response ends for length. The4096output cap and98kcontext are not observed bottlenecks here.

The source remains byte-identical to baseline:11/33feature checks and83original tests plus2subtests. No authored tests, upstream issue, personal fork, commit or PR exists. These11checks are baseline behavior, not repairs achieved by the model.

Visible structured arguments show six fork attempts with `owner=hermes-agent`, although the confirmed source repository is under `chatgpt-codex`. Some calls also omit the required source repo or use fields/names outside the frozen lease. All six use the wrong source owner independently of those extra restrictions. Rejections eventually trigger the native client's MCP cooldown. The model's final visible report treats MCP as unavailable and leaves implementation as future work; independent postflight succeeds against the still-reachable service. This is a failure cascade involving argument semantics and client/lease behavior, not evidence of a Gitea outage. The final explanation also incorrectly says the old delivery check occurs after chunks start; the original `_deliver` checks `_stopping` before its loop.

The P100 loads all33layers at98,304context; actual wire matches39tools,4096cap, both guidance headers and complete guide. Peak sampled GPU use and aggregate RAM are in the JSON receipt; observed swap is zero. Original services restore before independent grading, all23models/profiles/credentials/templates/stage/pending source and full Hermes-Codex state are preserved, and exact owned containers/network/stopped helpers are removed. All1,881frozen inputs remain unchanged. No feedback or replay is sent to the actor and the ten-family training exclusions remain intact.

This is one configuration-specific task result. It does not prove general code incapacity, establish quantization superiority or demonstrate useful fine-tuning.
