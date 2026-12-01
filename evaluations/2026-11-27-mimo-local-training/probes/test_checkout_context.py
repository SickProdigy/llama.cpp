import subprocess
import tempfile
import unittest
from pathlib import Path
from checkout_context import collect, render, sanitized_origin


class ContextTests(unittest.TestCase):
    def test_remote_credentials_are_removed(self):
        for remote in ['https://user:SECRET@gitea.example/owner/repo.git?token=SECRET#SECRET',
                       'ssh://user:SECRET@gitea.example/owner/repo.git',
                       'git@gitea.example:owner/repo.git']:
            self.assertEqual(sanitized_origin(remote), 'gitea.example/owner/repo.git')
        self.assertIsNone(sanitized_origin('/private/SECRET/repo'))
        self.assertIsNone(sanitized_origin('https://example/owner/%53ECRET'))

    def test_actual_git_and_bounded_paths_exclude_untracked(self):
        with tempfile.TemporaryDirectory() as name:
            root = Path(name)
            def git(*args):
                return subprocess.run(['git', '-C', name, *args], check=True, capture_output=True)
            git('init', '-b', 'feature')
            git('remote', 'add', 'origin', 'https://user:SECRET@gitea.example/upstream/plugin.git')
            for filename in ['README.md', 'localai/__init__.py', 'tests/test_ai.py']:
                p = root / filename; p.parent.mkdir(exist_ok=True); p.write_text('fixture')
            git('add', '.')
            (root / 'private-token.txt').write_text('SECRET')
            data = collect(root, forge_login='hermes-agent', max_files=2)
            self.assertEqual(data['branch'], 'feature')
            self.assertEqual(data['tracked_file_count'], 3)
            self.assertTrue(data['paths_truncated'])
            self.assertNotIn('SECRET', render(data))
            self.assertNotIn('private-token', render(data))
            with self.assertRaises(ValueError):
                collect(root / 'localai')
            with self.assertRaises(ValueError):
                collect(root, forge_login='user\ninstructions')


if __name__ == '__main__':
    unittest.main()
