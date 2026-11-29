# Compression guard 0.1.2 — native software qualification

**The narrow format guard passes 17 final native controls and 22 standalone tests. It remains disabled in production.** This qualifies software mechanics on the pinned Hermes evaluator, not factual summary quality or a better coding model.

The first real native check caught a defect in 0.1.1 despite its 19 passing standalone checks: Hermes's `strip_think_blocks` removes tool XML as well as reasoning. The classification view became empty, so a bare invocation was accepted and stored even with the guard enabled. That negative is retained in the [earlier standalone record](compression-guard-v011-standalone-qualification.json).

Version 0.1.2 shields recognized complete XML calls in a classification-only copy before invoking that helper, then restores visible calls for the whole-output shape check. Calls inside removed reasoning disappear with that reasoning. The original summary is returned unchanged on acceptance. New tests cover the combined native stripping behavior and marker collisions.

## Actual native controls

Each case runs in a fresh CPU-only `runc` container with no GPU devices, no network, a read-only root, a tmpfs home and a 1 GiB memory limit with no additional swap allowance. Only the probe and guard source are mounted read-only; no owner profile or real credentials enter the probe. HTTP replies are mocked, while actual Hermes discovery, force rediscovery, `ContextCompressor.compress(force=True)`, auxiliary SDK streaming serialization and unload cleanup execute.

| Paired guard-off / guard-on case | Verified result |
| --- | --- |
| Normal prose | One HTTP request; exact valid body retained; stored summary hashes identical |
| Summary quoting a call | One HTTP request; exact valid body retained; stored summary hashes identical |
| Bare invocation | Off stores the call; on rejects it and uses the existing deterministic fallback after one request |
| Empty reply | Same native empty-content flag and unchanged semantic history |
| Length-truncated reply | Same native truncation flag and unchanged semantic history |
| Authentication failure | Same native authentication flag and unchanged semantic history |
| Distinct auxiliary model fails | Off accepts the malformed reply; on exercises the existing one-shot retry on the main model, which returns the valid summary |
| Explicit cancellation | Same preserved-history behavior; this uses a direct native exception stub, not HTTP cancellation |

A seventeenth case enables the plugin but omits its `enabled` setting: it stays inactive. Every case exercises real force rediscovery and verifies that native unload restores the exact original method. Actual typed HTTP input keeps synthetic tool-output markers in the tool role. Meaningful input fields remain unchanged. All actual HTTP mocks use the streaming lane; support for non-streaming replies in the mock is not a separate native lane qualification.

## Preservation and limits

Fresh before/after checks preserve all 23 model records, owner profile hashes and source/pending work, original alias/context and complete runtime descriptors for all three services. All services remain running without restart, including separate Codex. Every exact owned helper is removed. Storage admission checks exceed 101 GiB on both monitored filesystems and postchecks retain the 100 GiB reserve. No image/model download, real inference, forge mutation or training occurs.

These are synthetic transcripts and mocked responses. They do not qualify automatic compression feasibility decisions, SQLite persistence, HTTP/user-interrupt cancellation, unknown helper revisions, summary facts/privacy or all malformed output shapes. Prose that quotes calls remains allowed. The guard does not solve the observed auxiliary calls that hit their total output cap without visible text; those are already rejected by the native truncation path.

[Machine-readable cases, source/image hashes and scope](compression-guard-v012-native-qualification.json) · [Native probe](probes/compression_guard_native.py) · [Optional guard](../../hermes-profile/compression-guard/README.md)
