# Nemotron 9B v2 client thinking control

The pinned public GGUF template uses native prompt directives to choose thinking
mode. It ignores the `enable_thinking` keyword sent by Hermes main and auxiliary
requests. A false keyword therefore does not establish non-thinking operation.

`prepare_nemotron9b.py` generates a candidate template from the original embedded
template. Its source SHA256 must be
`b7a3a520a4bc1beae6a25d615f9215580df8eea926f488256c2bef74039433c0`.
Only the initial mode declaration changes: the client keyword supplies the
default when present. Existing native directives still take priority. Tool,
result and history serialization are preserved. The output file must not exist.

Source: the embedded `tokenizer.chat_template` in the
[pinned Bartowski GGUF](https://huggingface.co/bartowski/nvidia_NVIDIA-Nemotron-Nano-9B-v2-GGUF/tree/b2daccafb3d123ea94653720a0db1f5db9c698ff).
The original template and generated derivative retain the upstream model terms;
see [NVIDIA's model card](https://huggingface.co/nvidia/NVIDIA-Nemotron-Nano-9B-v2).
The original template and model weights are not committed here.

Using an extracted copy of that embedded template:

```sh
python templates/prepare_nemotron9b.py --source /chosen/embedded-chat-template.jinja --output /chosen/new-nemotron9b.jinja
python templates/test_prepare_nemotron9b.py --source /chosen/embedded-chat-template.jinja -v
```

The tests require Jinja2. Six checks using the actual pinned template pass:
unchanged default, unchanged true mode, false mode matching native no-thinking
rendering, explicit directive priority, unchanged tool/result history, and
rejection of a changed source. These are Python rendering checks only. The
generated candidate now passes [six native rendering controls and three short
tool/history inference checks](../evaluations/2026-11-27-mimo-local-training/nemotron-thinking-native-result.json)
at98k/all57GPU. The separate no-tools exact-code summary test fails because the
model capitalizes the code and adds punctuation. The whole registered stage
therefore remains failed; this is a model output-fidelity limitation, not a failure
of the keyword-to-prefix control. No actual Hermes compression or coding/forge
workflow has been qualified, and the candidate is not installed in production.

Before a Hermes trial, qualify actual native client main/compression requests
and account for the failed exact-summary check. Inspect actual rendered prefixes; a configuration flag
alone is insufficient. Preserve earlier results under the original template.
