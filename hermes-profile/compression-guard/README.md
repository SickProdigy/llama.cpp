# Experimental compression guard

This source is disabled by default and has not been deployed. Version 0.1.2 has
passed narrow native software qualification on the pinned evaluator image.
It addresses a measured failure: a no-tools compression call returned a bare
tool invocation, and native code accepted it into the next compaction reference.

The guard wraps only `ContextCompressor._call_summary_llm`. Normal summaries and
the role-typed input messages pass through unchanged. A response consisting only
of XML/function-call syntax or a JSON tool invocation raises a payload-free
`RuntimeError` subclass before native code marks that response healthy. The
existing compressor then owns any fallback, cooldown or provider retry. The
guard itself issues no extra calls, dispatches no tools and logs no content.
Genuine summaries may quote tool-call XML/JSON; those are accepted. This format
check does not establish factual correctness, completeness or privacy.

Activation requires an explicit `enabled: true` plugin setting and the recorded
exact compressor source hash. A replaced summary method or different source is
rejected rather than patched speculatively. Version 0.1.1 registers a supported
native unload callback and rolls back installation if cleanup registration
fails. Normal unload restores the original method when our wrapper still owns
it. A later extension's wrapper is never overwritten; restart the process to
remove any nested wrappers. Isolated qualification can restore our current
wrapper with `uninstall_guard`. Version 0.1.0 required process restart for unload.

Run the standalone behavior and wrapper checks without model/framework imports:

```bash
python3 -m unittest discover -s hermes-profile -p test_compression_guard.py -v
```

The [native qualification](../../evaluations/2026-11-27-mimo-local-training/compression-guard-native-qualification.md)
passes 17 final controls and 22 standalone checks. Actual discovery, force
rediscovery, streaming auxiliary SDK handling, `compress(force=True)` and unload
execute with synthetic history and mocked replies. Normal and quoted summaries
have identical stored hashes with the guard off/on. A bare invocation instead
uses the existing deterministic fallback after one request; a distinct auxiliary
model can still trigger the existing one-shot main-model retry. Empty, length,
authentication and direct cancellation semantics are preserved.

The earlier 0.1.1 native check failed despite its 19 standalone checks: the native
reasoning helper also removes tool XML, hiding the bare call from classification.
Version 0.1.2 shields complete call blocks in a temporary classification copy,
then restores visible calls after stripping. Reasoning blocks disappear from
that copy; accepted output is returned unchanged. The negative evidence is retained.

The [probe](../../evaluations/2026-11-27-mimo-local-training/probes/compression_guard_native.py)
does not qualify automatic feasibility selection, SQLite persistence, HTTP/user
cancellation or actual model summary accuracy. It does not solve auxiliary
truncation. The completed main-budget comparison is unchanged. Any new inference
comparison needs a declared protocol and independent behavior/publication/docs
review. Keep production settings unchanged unless separately deploying a
qualified profile.
