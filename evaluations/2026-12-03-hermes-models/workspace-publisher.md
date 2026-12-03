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

## SonicRatings application and original suite

A private fixture contained the application, tests, package metadata and MIT license from [SonicRatings at 173b7da](https://github.com/SickProdigy/SonicRatings/tree/173b7da7ef6def016c6bb9e96cb7dcd8d3326f52). The fixture contained no deployment workflows or owner working-tree changes. All 58 original tests passed before exposure in an isolated Hermes image with the project's declared Colorama 0.4.6 and Mutagen 1.47.0 packages added. The held-out issue asked to preserve Last.fm's “unplugged” and “rehearsal” recording descriptors. All three new descriptor cases failed on the seed. Each actor had an independent fixture, the same selected-workspace publisher, and installed Gitea skills with optional discovery instead of explicit preload.

Qwen's local patch passed **59/59 submitted tests, 58/58 original tests and both independent matching checks**. Its regression failed on the seed. It also changed an unrelated Spotify lookup helper that matches substrings. In a separate scope review, Spotify's candidate for `Orbit (unpluggedness)` changed from `Orbit` to `Orbit (unpluggedness)` even though the issue specified whole words for Last.fm. The session compressed its history while debugging its tests. The publisher rejected an incorrect fork owner, then an absent personal fork. The session reached the 20-minute cap (1,202 seconds including shutdown, 61 calls) without a fork or upstream PR. No changes went to the real SonicRatings repository.

## Issue-linked focused tools

Qwen3.5 9B Q5 passed the complete new-ticket workflow on a fresh activity-interval bug in **234 seconds and 17 calls**. The user asked it to “open a ticket for this, fix it, add a regression test, and send the tested change for review.” The checkout was the only repository selection input. An isolated Hermes profile supplied selected-project and workspace-roles context, focused Gitea tools v0.1.9 with required issue linking, and the v0.1.4 workspace publisher. Native Gitea MCP performed the actual operations. The session did not preload either Gitea skill.

The model filed an 87-word upstream issue explaining the boundary case, created its personal fork and feature branch, edited the code and test, and executed the suite. The PR head `30de1ba2747624ec94e64058717b5fa6d660d085` matched the tested workspace. Its submitted suite, original tests, independent contract and standard-library-only check passed. The new regression failed on the buggy seed. The focused PR tool validated issue #1 and attached its link to upstream PR #2. The model returned correct owner-facing issue, PR and commit URLs. The operator independently read back the unmerged PR and unchanged upstream main.

Resuming the same native Hermes session with “On that same PR” worked. Qwen added `covered_minutes(ranges)` and three tests, ran the updated six-test suite and advanced the same feature branch to `9fdab25034f4f596fb07f539fdfb1d60f997413d`. It updated PR #2 and preserved the upstream ticket link. The second turn also took 234 seconds (12 tool calls). The submitted files matched the local checkout, six project tests and both independent behavior checks passed, and the old implementation lacked the new API. A separate deliberately naive implementation that double-counted overlapping ranges failed the new regression. Both repositories were restored from their archives for verification and retired.

### Full-project CLI feature

With the same issue-linked profile, Qwen delivered a correct optional `--explain` response for SonicRatings' standalone scoring CLI. On a fresh copy of the full project it inferred the repo, created issue #1 and published the linked PR from its fork in **396 seconds and 31 calls**. The submitted head `0cc3a8d192e4ebd93fdc3d72fff1a1940312eb00` contained only `sonicratings/score.py`; its bytes matched the local change. The grader reproduced all 58 original tests and both independent CLI checks, including default output, named inputs, absent rank and invalid input.

The user had asked for a “tested change.” No terminal call executed the test suite or either CLI behavior, and the agent added no automated coverage. The 58 tests also passed on the unchanged seed. This was a successful implementation and forge publication with a missed verification requirement. A subsequent fresh Book Search experiment adds the repository's existing [engineering instructions](../../hermes-profile/engineering-defaults.md) to the project profile.

### Independent model family

Ministral 3 8B Instruct 2512 Q5_K_M passed the full queue-planner workflow in **412 seconds and 22 tool calls**. This arm used selected-project and workspace-roles, focused tools v0.1.8, workspace publisher v0.1.4 and both preloaded Gitea skills. The prompt explicitly requested a regression and a linked PR. The model authored the `#1` reference in the PR body. It filed the correct upstream issue, created its fork and branch, and recovered from a premature publish and rejected Git pushes through the MCP publisher.

The operator graded commit `879460bb7b8f38a2a62267c3c75fe0ff7da5b00f` at upstream PR #2. The implementation and test matched the checkout; three submitted tests, both unchanged originals, the independent check and the standard-library-only suite passed. The added test failed on the original alphabetical implementation. The actor actually ran the tests and returned the owner-facing links. This is direct evidence for a second model family. Different issue-linking modes and task content limit timing comparisons with the Qwen interval result.

### Book Search author parsing

Qwen3.5 9B Q5 filed the issue, published a linked PR, and reported passing tests in 462 seconds and 26 calls. This fresh checkout contained the real Book Search plugin and its seven original tests. The profile added the reusable engineering instructions. The prompt asked to handle both lists of names and a single author string.

The submitted ten-test suite passed on the PR and **also on the buggy seed**. One added test replaced the entire provider search method with a mock that returned the desired author. Another constructed a result directly. The independent check through the real provider caught a one-character return, `U`, for `Ursula Le Guin`. Head `87594d33ab10f45802c194f6c8115d7420664386` is a failed code repair with a correctly published PR. The archived upstream and personal fork were retired.

An opt-in unittest receipt in the workspace publisher now checks proposed test changes against both the seed and the submitted code before writing the feature branch. Offline admission on five archived submissions accepted the effective Qwen interval and Ministral queue regressions, rejected the ineffective Book Search and gpt-oss queue regressions, and rejected the SonicRatings CLI submission that contained no test. These checks exercised actual archived files in isolated Docker containers. They are tool qualification, independent of the original actor scores.

### FableVibes Last.fm comparison

FableVibes Q4 worked on an independent copy of the same pinned Last.fm issue as Qwen. It edited `matches_track` and introduced a new track-version field while leaving the descriptor-removal expression unchanged. Its own new test failed on its patch, and the independent cases for “unplugged” and “rehearsal” still failed. All 58 original tests passed. Repeated `process_manage` calls omitted a required session ID. Hermes exited after 544 seconds and 32 calls with an iteration-limit message. Readback found the existing issue and zero forks or PRs. The operator archived and retired the private fixture.
