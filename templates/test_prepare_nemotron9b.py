"""Run with --source pointing to the template extracted from the pinned GGUF."""
import argparse
import unittest
from pathlib import Path

import jinja2
from prepare_nemotron9b import adapt

SOURCE = None


class TemplateCompatibility(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if SOURCE is None:
            raise RuntimeError("Run this test with --source and the pinned GGUF template")
        cls.original = SOURCE.read_bytes()
        cls.adapted = adapt(cls.original)
        env = jinja2.Environment()
        cls.reference = env.from_string(cls.original.decode())
        cls.candidate = env.from_string(cls.adapted.decode())
        cls.tools = [{"type": "function", "function": {
            "name": "lookup", "parameters": {"type": "object"}}}]
        cls.messages = [{"role": "system", "content": "Use available tools."},
                        {"role": "user", "content": "Find Straße and café."}]

    def render(self, template, messages=None, **kwargs):
        return template.render(messages=messages or self.messages,
                               tools=self.tools, add_generation_prompt=True,
                               **kwargs)

    def test_default_remains_byte_identical(self):
        self.assertEqual(self.render(self.reference), self.render(self.candidate))

    def test_true_remains_byte_identical(self):
        self.assertEqual(self.render(self.reference),
                         self.render(self.candidate, enable_thinking=True))

    def test_false_matches_native_no_think_rendering(self):
        native = [dict(self.messages[0], content="Use available tools. /no_think"),
                  self.messages[1]]
        self.assertEqual(self.render(self.reference, native),
                         self.render(self.candidate, enable_thinking=False))
        self.assertTrue(self.render(self.candidate, enable_thinking=False)
                        .endswith("<think></think>"))

    def test_explicit_native_directive_retains_priority(self):
        messages = self.messages + [{"role": "user", "content": "/think Continue."}]
        self.assertEqual(self.render(self.reference, messages),
                         self.render(self.candidate, messages, enable_thinking=False))

    def test_tool_history_remains_byte_identical(self):
        history = self.messages + [
            {"role": "assistant", "content": "", "tool_calls": [
                {"type": "function", "function": {"name": "lookup",
                 "arguments": '{"query":"Straße"}'}}]},
            {"role": "tool", "content": '{"value":"café"}'},
            {"role": "assistant", "content": "café"},
            {"role": "user", "content": "Repeat the value."}]
        self.assertEqual(self.render(self.reference, history),
                         self.render(self.candidate, history))
        native = [dict(history[0], content="Use available tools. /no_think")]+history[1:]
        self.assertEqual(self.render(self.reference, native),
                         self.render(self.candidate, history, enable_thinking=False))

    def test_unreviewed_source_rejected(self):
        with self.assertRaises(ValueError):
            adapt(self.original + b" ")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", required=True, type=Path)
    options, remaining = parser.parse_known_args()
    SOURCE = options.source
    unittest.main(argv=[__file__] + remaining)
