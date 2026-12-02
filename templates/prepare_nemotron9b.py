"""Adapt one pinned public Nemotron template to honor the client thinking flag.

The original template comes from the pinned GGUF, not this repository. This
changes its initial mode only; explicit native prompt directives retain priority.
Native llama.cpp rendering must still be qualified before using the output.
"""
import argparse
import hashlib
import json
from pathlib import Path

SOURCE_SHA256 = "b7a3a520a4bc1beae6a25d615f9215580df8eea926f488256c2bef74039433c0"
ORIGINAL = "namespace(enable_thinking=true)"
ADAPTED = (
    "namespace(enable_thinking="
    "enable_thinking if enable_thinking is defined else true)"
)


def adapt(source: bytes) -> bytes:
    if hashlib.sha256(source).hexdigest() != SOURCE_SHA256:
        raise ValueError("Template differs from the reviewed Nemotron 9B v2 source")
    text = source.decode("utf-8")
    if text.count(ORIGINAL) != 1:
        raise ValueError("Expected one initial thinking-mode declaration")
    return text.replace(ORIGINAL, ADAPTED, 1).encode("utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    output = adapt(args.source.read_bytes())
    with args.output.open("xb") as stream:
        stream.write(output)
    print(json.dumps({"source_sha256": SOURCE_SHA256,
                      "output_sha256": hashlib.sha256(output).hexdigest(),
                      "native_runtime_qualified": False}))


if __name__ == "__main__":
    main()
