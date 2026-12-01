import json
from pathlib import Path
import unittest

import jsonschema

from scoped_native_mcp_policy import Denied, Scope


class ScopeTests(unittest.TestCase):
    def setUp(self):
        self.policy = {"owner":"operator", "repo":"fixture", "fork_repo":"fixture",
                       "base_sha":"a"*40, "branch_prefix":"task/",
                       "allowed_paths":["README.md"], "allowed_path_prefixes":["plugin/"]}
        self.scope = Scope(self.policy)
        fixture = Path(__file__).parent/"fixtures/gitea_issue_write_schema.json"
        self.schema = json.loads(fixture.read_text())["schema"]
        self.validator = jsonschema.Draft202012Validator(self.schema)

    def issue(self, **fields):
        return dict(method="create", owner="operator", repo="fixture", **fields)

    def fork_args(self, **fields):
        return dict(owner="hermes-agent", repo="fixture", **fields)

    def test_native_optional_body_is_not_an_authorization_requirement(self):
        args = self.issue(title="A native-valid issue without optional body")
        self.validator.validate(args)
        self.assertNotIn("body", self.schema["required"])
        self.assertEqual(self.scope.check("issue_write", args), "issue")

    def test_native_optional_state_is_forwarded(self):
        for state in self.schema["properties"]["state"]["enum"]:
            with self.subTest(state=state):
                args = self.issue(title="Native state argument", state=state)
                self.validator.validate(args)
                self.assertEqual(self.scope.check("issue_write", args), "issue")

    def test_native_argument_errors_remain_native_errors(self):
        args = self.issue(state="invalid-state")
        self.assertEqual(self.scope.check("issue_write", args), "issue")
        with self.assertRaises(jsonschema.ValidationError):
            self.validator.validate(args)

    def test_only_designated_upstream_can_receive_issue(self):
        for owner, repo in (("other", "fixture"), ("hermes-agent", "fixture"),
                            ("operator", "unrelated")):
            args = self.issue(title="Fixture issue")
            args.update(owner=owner, repo=repo)
            with self.subTest(owner=owner, repo=repo), self.assertRaises(Denied):
                self.scope.check("issue_write", args)

    def test_second_issue_and_read_only_mutation_are_rejected(self):
        args = self.issue(title="First")
        self.scope.after("issue", args, {"number":7})
        with self.assertRaises(Denied):
            self.scope.check("issue_write", self.issue(title="Second"))
        scope = Scope(dict(self.policy, read_only=True))
        with self.assertRaises(Denied):
            scope.check("issue_write", args)

    def test_unrequested_notification_or_cross_issue_fields_remain_rejected(self):
        for extra in ({"assignees":["another-user"]}, {"related_issue_number":42},
                      {"comment_id":42}, {"attachment_id":42}):
            with self.subTest(extra=extra), self.assertRaises(Denied):
                self.scope.check("issue_write", self.issue(title="Fixture", **extra))

    def test_update_remains_limited_to_owned_issue_prose(self):
        self.scope.issue = 7
        args = dict(method="update", owner="operator", repo="fixture",
                    issue_number=7, body="Corrected prose")
        self.assertEqual(self.scope.check("issue_write", args), "issue-update")
        for changed in (dict(args, issue_number=8), dict(args, state="closed")):
            with self.assertRaises(Denied):
                self.scope.check("issue_write", changed)

    def test_branch_and_commit_authority_are_unchanged(self):
        args = self.fork_args(method="create", branch="task/fix", old_branch="main")
        self.assertEqual(self.scope.check("branch_write", args), "branch")
        for changed in (dict(args, branch="main"), dict(args, owner="operator")):
            with self.assertRaises(Denied):
                self.scope.check("branch_write", changed)
        commit = self.fork_args(branch_name="task/fix", path="plugin/fix.py", content="pass\n")
        with self.assertRaises(Denied):
            self.scope.check("create_or_update_file", commit)
        self.scope.after("branch", args, {})
        self.assertEqual(self.scope.check("create_or_update_file", commit), "commit")
        for path in ("../secret", ".git/config", "unrelated.txt"):
            with self.subTest(path=path), self.assertRaises(Denied):
                self.scope.check("create_or_update_file", dict(commit, path=path))

    def test_pr_still_requires_issue_commit_and_correct_direction(self):
        args = dict(method="create", owner="operator", repo="fixture", base="main",
                    head="hermes-agent:task/fix", title="Fix", body="Fixes #7")
        with self.assertRaises(Denied):
            self.scope.check("pull_request_write", args)
        self.scope.issue, self.scope.branch, self.scope.commits = 7, "task/fix", 1
        self.assertEqual(self.scope.check("pull_request_write", args), "pr")
        for changed in (dict(args, head="operator:main"), dict(args, body="No issue"),
                        dict(args, method="merge")):
            with self.assertRaises(Denied):
                self.scope.check("pull_request_write", changed)


if __name__ == "__main__":
    unittest.main()
