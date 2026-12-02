# Candidate follow-up — December2

The registered remote-trigger cohort is complete without a full workflow pass. Candidate research is separate from those frozen results. The pinned 9B Q5 candidate is now verified in the fast `models/` directory and has passed a short native runtime check. The active production model and settings are restored unchanged. Existing model inventory/results were searched first; GLM-4.7-Flash and Devstral already have recorded failures and are not new candidates.

## Untested Nemotron4B lead

[NVIDIA's model card](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16) describes a3.97B Mamba2/Transformer hybrid compressed from Nemotron Nano9B v2, with up to262K supported context. It lists code/tool-use training data, recommends temperature0.6/top_p0.95for tool calling and enables thinking by default. These publisher claims do not establish our coding/Gitea behavior or Pascal compatibility.

Actual public GGUF metadata, checked December2:

| Publisher | Pinned revision | File | Bytes |
| --- | --- | --- | ---: |
| [NVIDIA](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-GGUF/tree/ba223d14e45525f7fae81db77ea8cabeb2fc6c25) | `ba223d14e45525f7fae81db77ea8cabeb2fc6c25` | `NVIDIA-Nemotron3-Nano-4B-Q4_K_M.gguf` | 2,837,072,864 |
| [llama.cpp maintainers](https://huggingface.co/ggml-org/Nemotron-3-Nano-4B-GGUF/tree/12f6af4d6fcafbfe54f29c4c7e26ccb6f4bea0c2) | `12f6af4d6fcafbfe54f29c4c7e26ccb6f4bea0c2` | `Nemotron-3-Nano-4B-Q8_0.gguf` | 4,233,681,088 |

Both file sizes fit the owner's original roughly8GB-file target. Large-context VRAM, hybrid state memory, all-layer GPU placement, actual backend/template/tool parser behavior and complete issue/fork/commit/PR correctness remain unmeasured on the P100. The2070backup also needs its own measurement. Do not equate advertised context or file size with fit or quality. Before calling Q4versusQ8a matched quantization test, verify common base/tensor/tokenizer lineage across the two publishers.

[NVIDIA's raw metadata](https://huggingface.co/api/models/nvidia/NVIDIA-Nemotron-3-Nano-4B-GGUF?blobs=true) and [maintainer metadata](https://huggingface.co/api/models/ggml-org/Nemotron-3-Nano-4B-GGUF?blobs=true) provide the file sizes. The model card's BF16format is not an instruction to run BF16compute on Pascal; serving candidates here would use the GGUF route after actual runtime qualification.

## Nemotron Nano9B v2 Q5: short runtime passes

[NVIDIA's model card](https://huggingface.co/nvidia/NVIDIA-Nemotron-Nano-9B-v2) describes a Mamba2/Transformer hybrid intended for reasoning, coding and agents, with advertised128K context. This is a different family to the retained Qwen candidates, not a measured improvement here. Its model-specific thinking/template/tool serialization must be qualified rather than assuming Qwen request flags work.

Pinned public quantizer artifact: [bartowski revision](https://huggingface.co/bartowski/nvidia_NVIDIA-Nemotron-Nano-9B-v2-GGUF/tree/b2daccafb3d123ea94653720a0db1f5db9c698ff), file `nvidia_NVIDIA-Nemotron-Nano-9B-v2-Q5_K_M.gguf`, **7,069,805,920 bytes**, SHA256 `09dae3403033e80a411f1f9b03c55712f9ea0c4a4302537027d293f3d9718b3d`. Revision/file/LFS digest were rechecked through the publisher API before download.

The download completed in666.3seconds with exact published size and SHA256 verified. A full-precision conversion intermediate was then [archived with three matching hash passes](https://github.com/SickProdigy/llm-training/blob/main/reports/fullprecision-intermediate-archive.json), retaining the runtime Q6 and all23existing serving models. The candidate was copied from HDD staging into `models/`, independently hash-verified, and added as file24. The fast disk retained102.23GiB free; Docker/config retained106.23GiB.

The [native runtime receipt](../evaluations/2026-11-27-mimo-local-training/nemotron9b-q5-short-runtime.json) passes all57/57GPU layers at98,304loaded context, requestedq4KV and three short structured tool-call/result/history checks using the embedded template with native `/no_think`. Sampled peak GPU is7,790MiB, study RAM1,484,050,432bytes and swap0. All24models, owner files, profiles, staging and independent Hermes-Codex are preserved; production is restored and owned helpers removed. An initial copied snapshot-key error stopped before any service pause or model query; its evidence remains separate.

The separate [39-schema and long-context receipt](../evaluations/2026-11-27-mimo-local-training/nemotron9b-context39-result.json) completes three structured tool/result/history checks with the actual39native schemas (synthetic execution only). Cold12,429input tokens take71.30seconds; cached follow-ups take1.51and1.19seconds. A79,986token synthetic prompt returns all three early/middle/late marker values correctly in498.62seconds. It adds Markdown fences, so the prospectively registered raw-JSON check fails; the frozen score remains failed and the independent correct-value review is recorded separately. Peak GPU remains7,790MiB, study RAM2,154,295,296bytes, zero study swap; restoration/preservation/cleanup pass.

These probes are not representative coding or long-document accuracy tests. The subsequent fresh visible-response coding comparison below tests real Hermes execution and configured MCP access; neither arm completes a contribution. No candidate issue/fork/commit/PR correctness has been established. Its cold long-prompt cost matters; cached follow-ups are a different measurement. No production promotion or training-base choice follows. The [pinned thinking-control adapter](../templates/nemotron9b-thinking-compatibility.md) now passes six native rendering controls and three short tool/history checks. Its separate exact-code summary fails by changing capitalization and punctuation, so that whole registered stage remains failed. Actual Hermes compression remains unqualified; the adapter is not installed in production.

### Pre-load checks completed

Reading only the downloaded GGUF metadata identifies `nemotron_h`,56blocks and the embedded model-specific chat template. Six Python Jinja checks pass: default thinking, the Qwen flag having no effect, `/no_think` closing the thinking prefix, tool definitions, assistant tool-call serialization and tool-result history. These are offline rendering checks, not native llama.cpp parsing or model outcomes. The backend common library contains the `<TOOLCALL>` delimiters; The subsequent short native check above confirms this tool format parses on the retained backend.

The file advertises1,048,576context in metadata while NVIDIA documents128K. This discrepancy does not authorize a larger-context claim or trial; retain the owner's measured98,304target until actual qualification.

## Deprioritize30B for the current GPU-first target

The [quantizer's files](https://huggingface.co/bartowski/nvidia_Nemotron-3-Nano-30B-A3B-GGUF/tree/1fc64d5b160654ec892df2708aa893b0e96e6491) are not the12–14GB one might guess from a30B/Q3label. At revision `1fc64d5b160654ec892df2708aa893b0e96e6491`, Q3_K_M is18,987,122,912bytes and even IQ2_XXS is18,010,755,296bytes. [Metadata](https://huggingface.co/api/models/bartowski/nvidia_Nemotron-3-Nano-30B-A3B-GGUF?blobs=true) therefore rules out treating those files as fully GPU-resident on a16GiB P100 before cache/compute overhead. A partly offloaded run could be a separate slow configuration, but it is not the next GPU-first download. This is a size-based selection decision, not a measured quality failure.

## Next decisions

1. All three frozen arms, independent grading, report review and restoration are complete. Preserve original results and use the separately qualified scoped MCP v2 bridge for future fixtures; two valid global issue searches were denied by the old fixture.
2. Qwen4B's publisher non-thinking general preset failed the registered task; its separate thinking-coding preset remains untested. Do not infer that all publisher settings or all Qwen configurations have been rejected.
3. Short Nemotron compatibility now passes. Synthetic79,986token retrieval and39-schema compatibility are now measured, with a strict-format failure. Next qualify the thinking adapter and actual native Hermes integration, then run a prospectively registered fresh coding/forge task using scoped MCP v2. Record practical timings, meaningful regressions, exact published bytes and truthful completion; do not promote from the synthetic result alone.
4. Do not pick a new training base from model-card claims. Require independent agent evidence before spending more training effort; keep all14reserved benchmark families excluded.

## Fresh coding/forge comparison

The [registered visible-response cohort](../evaluations/2026-11-27-mimo-local-training/localai-visible-response-cohort-registration.json) compares Nemotron with the retained Vibe baseline on fresh matching private upstreams. Both native profiles pass 39-tool discovery, authenticated identity and read checks, query-only global issue search, workspace access and write denial during preflight. A separate representative CodeAct check passes actual terminal/read calls and persistent-kernel state. The coding task remains held out from training and loss evaluation.

Both arms have a 60-turn ceiling, a 45-minute actor deadline, 98,304 context and a 4,096-token output cap. Independent grading requires correct behavior, preserved original tests, a genuine regression, documentation, correct issue/fork/feature-commit/unmerged-PR direction and exact remote bytes. Final claims and documentation still require semantic review. This is a basic workflow comparison, not general reliability evidence. No result is established at registration.

### Completed outcome and test limitations

The [completed comparison](../evaluations/2026-11-27-mimo-local-training/localai-visible-response-comparison.json) finds no workflow pass. Nemotron leaves 33/47 unchanged in 244.18 seconds, repeating literal searches; Vibe leaves 33/47 unchanged in 157.31 seconds, repeatedly attempting web search. Neither edits source, adds tests/docs or attempts a model-driven MCP action. Existing tests pass because source is unchanged. Both final stop statements acknowledge the loop honestly.

Vibe's advertised web tools could not resolve their external providers on the actor's isolated internal network. That is a concrete capability-admission gap and a limitation on a clean comparison of web-enabled agents. Both models had the full exact task, healthy local core tools, corrected native MCP and the same declared project guide. Nemotron's operator-labelled Git commit also supplied wording it adopted as a literal search; its causal effect is unknown and Vibe saw the same metadata. Future source snapshots should retain neutral Git metadata. Do not rewrite these scores or replay the conversations for a better outcome.

All 1,947 frozen input hashes remain unchanged. All 24 models, owner files/profiles and independent Codex are preserved, production is restored, and all owned helpers are removed. Next qualify the advertised external web path in a future isolated setup and test publisher-default Nemotron reasoning separately on a new task. The present evidence does not justify a model promotion or GPU purchase.

The [CPU-only network control](../evaluations/2026-11-27-mimo-local-training/web-network-capability-control.json) reproduces external DNS failure on an internal fixture network and successful DNS/HTTPS (HTTP200 to fixed Python documentation) on a dedicated outbound bridge. All diagnostic helpers/networks are removed and production is unchanged. This isolates a network cause; it does not yet qualify the native web-search provider or authorize rewriting a completed score.

The [actual native web-search admission](../evaluations/2026-11-27-mimo-local-training/native-web-capability.json) now succeeds with the same test profile and pinned Hermes runtime on a dedicated outbound bridge: one real search result in1.13seconds, no model/MCP call, production unchanged. The helper and network were removed. The combined MCP/internal plus outbound topology and native extraction are qualified by the separate admission below. This is a future environment correction, not a revision of the completed Vibe result.

The [combined native admission](../evaluations/2026-11-27-mimo-local-training/combined-web-mcp-admission.json) also passes: the same39schemas, real scoped MCP identity/source/global-search calls, read-only write denial, real web search and web extraction in one actor using an internal MCP network plus a dedicated outbound bridge. The actor is not joined to the production homelab network and has no Docker socket. All helpers/networks are removed. This future topology is qualified for those tested capabilities; optional browser/vault paths and a model-driven workflow remain separate.

### Reasoning-on compatibility and future network lifecycle

The [reasoning-on runtime](../evaluations/2026-11-27-mimo-local-training/nemotron-reasoning-on-result.json) passes all three 39-schema structured tool/result/history checks at 98k/all57GPU. The cold request takes86.95seconds and cached follow-ups5.82and5.69seconds. Main thinking is enabled with an explicit separate response channel and16k output cap. Only validated structured calls, known public sentinel values and numeric usage are retained in the result; reasoning text is not inspected or exported. The earlier auxiliary exact-summary failure remains unchanged. This is not a coding result.

The [owned outbound-network helper](../evaluations/2026-11-27-mimo-local-training/probes/actor_network.py) passes six lifecycle/error controls plus an actual CPU Docker episode: both network modes and labels verified, one actor joined to internal/outbound bridges, fixed public HTTPS read succeeds, and both networks/actor are cleaned. It registers only its own label on an ambiguous create reply and does not retry the creation or adopt a foreign network. It manages lifecycle, not destination filtering. Production is untouched by the CPU check; the GPU probe restores all original services.

### Fresh HTTP-error workflow in progress

A separate held-out family is reserved from both training and loss in [llm-training](https://github.com/SickProdigy/llm-training/blob/main/reports/localai-http-error-prospective.json). Its private operator checker covers71 HTTP-error detail/redaction, malformed-payload, success, transport and request/auth cases. The unchanged baseline passes37; the reference passes71; eight distinct deliberately defective implementations fail. Both baseline and reference preserve83original tests plus two subtests. These are grader controls, not model results. The training software suite passes94tests.

The two fresh private source fixtures use identical40-file source and neutral Git metadata. Both native profiles pass39-tool identity/source/read-only-denial, terminal/scratch/workspace and serialized main/auxiliary request admission, plus actual native web search on the corrected outbound/internal topology. The candidate main uses reasoning enabled with16,384output tokens; compression stays nonthinking/4,096. Vibe retains its nonthinking4,096configuration. Their separately declared samplers make this a practical-configuration comparison.

Before generation, the recorder checks the exact CLI-stripped task, actual39schemas, sampler/output/mode and candidate native open-thinking prefix. Five HTTP controls pass, including persistent retry rejection for wrong task, sampler, prefix and render failure. The first setup launch stopped on an operator snapshot-key whitelist before any actor execution, model request or production pause; its evidence is preserved. The corrected stage has its own1953frozen input hashes and is running serially with independent after-restoration grading. No quality result or promotion is claimed yet.
