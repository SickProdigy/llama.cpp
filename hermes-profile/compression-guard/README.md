# Experimental compression guard

This source is disabled by default and has not been deployed or native-qualified.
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
rejected rather than patched speculatively. The patch is process-local; remove
the plugin setting and restart the process to disable it. Isolated qualification
can restore the original method with `uninstall_guard`.

Run the standalone behavior and wrapper checks without model/framework imports:

```bash
python3 -m unittest discover -s hermes-profile -p test_compression_guard.py -v
```

Before enabling in any new model experiment, finish the unchanged main-budget
comparison. Then exercise the actual pinned plugin loader, compressor, auxiliary
HTTP handling and existing failure/fallback paths in a separate CPU-only control.
Check a normal summary, a bare invocation, a genuine summary quoting calls,
existing provider/length/cancellation errors, and preserved user/tool provenance.
Use an isolated profile and record actual call counts; wrapper unit tests are
not native fallback qualification. A later inference comparison needs its own
registered protocol and independent behavior/publication/documentation review.
Do not install this into the running benchmark or production profile.
