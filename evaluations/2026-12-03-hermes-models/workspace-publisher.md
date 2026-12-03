# Publishing a tested local checkout from Hermes

## Existing upstream issue

Qwen3.5 9B Q5_K_M completed a fresh settings-reader repair in **252 seconds and 24 tool calls**. The actor found the upstream issue from its Git remote, used the personal Gitea fork, ran the suite, published its local changes with `gitea_commit_workspace`, and opened upstream PR #2 linking issue #1. The operator cloned the PR head `63bd8cd21a67ff8b7d075877d4aaccf2eee974a6`. Its two changed files matched the local checkout byte for byte, and upstream main still pointed to seed `f574669f103e338ebfee84c40baa0591c34992bc`.

The reader had dropped settings whose values contained another equals sign. On the submitted commit, the three project tests, two original tests and two independent contract tests passed, including repeated equals signs, whitespace, iterator input, duplicate keys and ignored lines. The model's new regression failed on the buggy seed. The suite also passed with site packages disabled. One reporting defect remained. The issue reference and PR number were correct, but the final PR link used the internal Docker host and port.

The user prompt was:

> Please fix the settings reader bug reported in this project's upstream tracker. Add a regression test, run the suite, and send the fix back to upstream in a pull request from a feature branch in your fork. Link the issue and tell me what you verified.

### Conditions

- The run used the P100, b12921, one 65,536-token slot, q4 K/V, seed 4271, six CPU threads and automatic layer placement. With the everyday server loaded, combined readiness was 15,368 MiB. The session had a 60-turn or 20-minute cap after loading.
- An isolated Hermes gateway used the same image as the owner's deployment and the same two Gitea skills, explicitly preloaded. The model saw native terminal, file, Gitea MCP and the [workspace publisher](../../hermes-profile/gitea-workspace/README.md). The profile supplied a reusable instruction to infer upstream from the checkout and use the publisher for tested changes when available. Its writable scope covered the implementation and tests in the selected clean checkout.
- Both live MCP endpoints advertised 25 tools and authenticated as the same Gitea actor. The everyday endpoint restricted `repo_read` to listing repositories. The evaluation connection also exposed `repo_read(method=get)`, which the publisher needs to verify the personal fork's parent. An initial profile-isolation attempt exited before inference with zero model tokens. It was retired and a dedicated gateway ran the scored session.
- The agent initially guessed a repository and later attempted unauthenticated Git access. It recovered through the checkout remote and configured MCP without operator hints. The publisher verified the uploaded blobs before the model opened the PR. The operator privately archived the restored Git bundles and forge records and removed the disposable fixture family.

The [earlier native-only Qwen trial](release-index.md) published an empty feature branch on a different bug. The new task, tool surface, prompt context and turn budget differ, so this result establishes feasibility for the recorded setup. It does not isolate the size of the publisher's effect. The next checks cover opening the upstream issue, a fresh repair and a dependent follow-up on the same PR.

## Opening a new issue

On the separate queue-planner task, gpt-oss 20B MXFP4 had the same publisher available. It found the actual upstream, opened an accurately titled issue with an empty body, fixed first-seen ordering, recovered from two local test errors and ran the suite. Its three tests passed on the edited checkout **and the buggy seed**. The added example's first-seen order was already alphabetical. The operator's two independent checks did detect the seed bug and passed on the local fix.

The agent attempted branch creation before establishing its personal fork. Repeated missing-repository errors triggered the MCP client's temporary backoff, which also rejected its subsequent fork call. It reported that it had not opened a PR and suggested missing authentication. Authenticated issue creation succeeded on that same connection. Readback showed one upstream issue, zero forks and zero PRs after 240 seconds and 21 calls. The publisher was never invoked. The operator archived and retired the fixture.

Qwen3.5 9B Q5 then worked on a fresh build-artifact manifest bug with an initially empty tracker. In **216 seconds and 18 calls** it filed a detailed upstream issue, fixed grouping across repeated and interleaved jobs, added two effective regressions, ran four project tests and published upstream PR #2. Independent checks on head `bdcfd10e31a8d65db3a03f5bba805290f9a8f256` passed. Both added tests failed on the seed. Its final report supplied the actual issue and PR numbers using the web hostname. The PR body omitted the issue reference. The preregistered follow-up required a linked PR, so this arm ended at its first turn and the operator archived both repositories. This is a verified code contribution with a missed tracking requirement.

For the next issue-backed comparison the optional [focused Gitea integration](../../hermes-profile/gitea-focused/README.md) can require a real upstream issue number when the model opens a PR and attach the verified public link. This is a harness change. It neither writes the fix nor supplies a regression. The dedicated profile leaves the production configuration alone.
