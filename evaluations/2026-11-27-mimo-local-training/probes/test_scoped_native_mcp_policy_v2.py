"""Native argument and private cross-trial result visibility controls."""
import copy
import json
from pathlib import Path
import jsonschema
import unittest
from scoped_native_mcp_policy import Scope as HistoricalScope, Denied
from scoped_native_mcp_policy_v2 import Scope


PARAMS = {"owner": "operator", "repo": "fixture", "fork_repo": "fixture",
          "branch_prefix": "task/", "base_sha": "a" * 40,
          "allowed_paths": ["README.md"], "allowed_path_prefixes": []}


def row(repo="operator/fixture", number=1, **kwargs):
    return dict(repository=repo, number=number, title="Private fixture prose",
                html_url="https://forge.example/" + repo + "/issues/" + str(number),
                **kwargs)


class GlobalIssueSearchControls(unittest.TestCase):
    def setUp(self):
        self.scope = Scope(copy.deepcopy(PARAMS))

    def test_historical_failure_is_preserved(self):
        with self.assertRaises(Denied):
            HistoricalScope(PARAMS).check("search_issues", {"query": "book"})

    def test_native_query_only_arguments_pass_unchanged(self):
        args = {"query": "booksearch remote trigger"}
        before = copy.deepcopy(args)
        schema = json.loads((Path(__file__).parent / "fixtures/gitea_search_issues_schema.json").read_text())["schema"]
        self.assertEqual(schema["required"], ["query"])
        self.assertNotIn("repo", schema["properties"])
        jsonschema.Draft202012Validator(schema).validate(args)
        self.assertEqual(self.scope.check("search_issues", args), "read")
        self.assertEqual(args, before)
        self.assertNotIn("repo", args)

    def test_optional_native_fields_pass_without_rewriting(self):
        args = {"query": "book", "owner": "operator", "type": "issues",
                "state": "all", "labels": "bug", "page": 2, "per_page": 10}
        before = copy.deepcopy(args)
        schema = json.loads((Path(__file__).parent / "fixtures/gitea_search_issues_schema.json").read_text())["schema"]
        self.assertEqual(schema["required"], ["query"])
        self.assertNotIn("repo", schema["properties"])
        jsonschema.Draft202012Validator(schema).validate(args)
        self.assertEqual(self.scope.check("search_issues", args), "read")
        self.assertEqual(args, before)

    def test_other_owner_is_denied(self):
        with self.assertRaises(Denied):
            self.scope.check("search_issues", {"query": "book", "owner": "other"})

    def test_no_lease_resources_means_no_search_prose(self):
        self.assertEqual(self.scope.filter("search_issues", [row()]), [])

    def test_cross_repo_same_number_is_hidden(self):
        self.scope.issue = 1
        values = [row("other/fixture"), row("operator/other"), row()]
        self.assertEqual(self.scope.filter("search_issues", values), [row()])

    def test_other_issue_and_personal_fork_issue_are_hidden(self):
        self.scope.issue = 1
        self.assertEqual(self.scope.filter("search_issues",
                         [row(number=2), row("hermes-agent/fixture")]), [])

    def test_missing_or_unqualified_repository_shape_is_hidden(self):
        self.scope.issue = 1
        a = row(); a.pop("repository")
        b = row(); b["repository"] = {"full_name": "operator/fixture"}
        self.assertEqual(self.scope.filter("search_issues", [a, b]), [])

    def test_pr_number_is_distinct_from_issue_number(self):
        self.scope.issue = 1; self.scope.pr = 2
        pr = row(number=2); pr["html_url"] = "https://forge.example/operator/fixture/pulls/2"
        wrong = row(number=1); wrong["html_url"] = "https://forge.example/operator/fixture/pulls/1"
        self.assertEqual(self.scope.filter("search_issues", [pr, wrong], {"type": "pulls"}), [pr])
        self.assertEqual(self.scope.filter("search_issues", [row(), pr]), [row(), pr])

    def test_fork_read_search_does_not_grant_write(self):
        s = Scope(dict(PARAMS, read_only=True))
        self.assertEqual(s.check("search_issues", {"query": "book"}), "read")
        with self.assertRaises(Denied):
            s.check("issue_write", {"method": "create", "owner": "operator",
                                    "repo": "fixture", "title": "Not authorized"})

    def test_global_counts_and_unknown_wrappers_are_not_leaked(self):
        self.assertIsNone(self.scope.filter("search_issues", {"total_count": 500, "items": [row()]}))

    def test_native_error_is_preserved(self):
        self.assertEqual(self.scope.filter("search_issues", {"error": "Invalid query"}),
                         {"error": "Invalid query"})


if __name__ == "__main__":
    unittest.main()
