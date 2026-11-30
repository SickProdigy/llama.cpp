# Actual CLI prompt-policy controls

Hermes auto-selects execution guidance and tool-use enforcement using model-name substrings. The owner model name includes `qwen`; the completed Vibe/35B test aliases do not. Actual first requests confirm both blocks absent there; MiMo receives only execution guidance. Therefore those trials are configuration-specific outcomes, not faithful owner-default controls. No causal claim that guidance would fix their failures is established.

`qualify_cli.py` launches the real Hermes CLI against a local scripted HTTP API. It proves that opaque/auto omits both headers, explicit true adds both independently of the alias, and explicit false suppresses both even for a qwen-containing alias. There is one synthetic API request per control and no real inference or forge action. The tested config uses a small terminal/deferred-tool catalog; full coding/Gitea profile admission remains separate.

Run in an isolated no-network/no-GPU read-only helper with `/tmp` tmpfs and writable `/out` for logs. Use2GiB helper memory; a768MiB attempt reported OOM despite individual controls exiting0 and was rejected. An earlier temporary-directory teardown race was corrected; temporary homes live only in container-owned tmpfs and disappear with exact helper cleanup. [Clean actual receipt and owner/wire audit](../../model-guidance-alias-audit.json).

Future baseline admission must pin the two config switches, actual model alias, source image/code and all other intended settings. Owner/evaluator prompt-builder/gate sources match here, but initializer hashes differ: do not infer full production-code parity. Preserve the original scored inputs and results; do not rerun exposed conversations for a better score. No production setting has changed.
