"""Future-only native global issue search admission with fail-closed result isolation.

Historical bridges keep importing scoped_native_mcp_policy. Global issue search
has optional owner and no repository argument in the actual native schema. Allow
that read without inventing a required repo; reveal only this lease's upstream
issue/PR after independently identifying the repository in each native result.
"""
from urllib.parse import urlsplit
from scoped_native_mcp_policy import Scope as PreviousScope, Denied


class Scope(PreviousScope):
    def check(self, name, args):
        if name == "search_issues":
            if args.get("owner") not in (None, "", self.p["owner"], "hermes-agent"):
                raise Denied("Issue-search owner outside this evaluation lease")
            return "read"
        return super().check(name, args)

    def filter(self, name, value, args=None):
        if name != "search_issues":
            return super().filter(name, value, args)
        if isinstance(value, list):
            return [item for row in value
                    if (item := self.filter(name, row, args)) is not None]
        if not isinstance(value, dict):
            return None
        if "error" in value:
            return {"error": value["error"]}
        # The actual native tool emits a repository full-name string. Missing,
        # conflicting or future unqualified shapes must not reveal issue prose.
        if value.get("repository") != self.p["owner"] + "/" + self.p["repo"]:
            return None
        path = urlsplit(str(value.get("html_url", ""))).path
        is_pr = (args or {}).get("type") == "pulls" or "/pulls/" in path
        number = self.pr if is_pr else self.issue
        if number is None or value.get("number") != number:
            return None
        return dict(value)
