# Testing the issue-linked Hermes profile on fresh projects

These trials use Qwen3.5 9B Q5_K_M, a 65,536-token llama.cpp slot on the P100, selected-project and workspace-roles context, focused Gitea tools v0.1.9, and workspace publisher v0.1.5. The project profile includes the reusable engineering instructions. The publisher asks an [isolated unittest service](../../hermes-profile/gitea-workspace/README.md#require-a-regression-before-publishing-a-python-repair) to grade the baseline, proposed tests on the baseline and the final suite before uploading files. The model receives no private grader or reference solution. At each PR the operator independently clones the head, checks the exact files and runs the original and held-out tests.

The prospective repeatability target is eight full successes in nine fresh sessions over three project families, including a dependent follow-up and error recovery. Two strict failures rule out that score for a given configuration. We count real code and forge successes separately from unreliable tests or an inaccurate final report. Each fixture starts private with zero issues, and the operator archives and removes the run-owned repositories after grading.

## Book Search publication year

> Book Search drops publication years when Open Library sends four ASCII digits as a string. Accept that format after trimming whitespace, keep current integer years, and leave other strings unknown. Please track this upstream, fix it, and send the tested change for review. Give me the links.

On the actual Book Search provider and seven original tests, Qwen filed a substantive 65-word issue, created a personal fork and feature branch, executed the suite and opened linked PR #2. The two changed files matched the workspace. The model returned the correct issue, commit and PR links. Its independently cloned commit `3834072a42b6a7389f436505708ff5a7447e58e6` passed the 12 submitted tests, all seven original tests and an independent provider-level check covering integers, trimmed ASCII digits, empty input, malformed strings and non-ASCII digits. Elapsed time was **632 seconds and 32 tool calls**, after loading.

The receipt correctly found that five new tests errored on the old code. All five called a new private helper that the old code did not define. In a separate negative control, the operator kept the helper but restored the old provider behavior. All 12 model tests passed while the independent provider check failed. The final answer also claimed seven new tests; the diff contains five. The submitted feature and forge workflow worked, but this misses the strict repeatability standard for a regression that catches the reported bug and accurate reporting.

## SonicRatings multi-artist credits

On a private copy of SonicRatings, Qwen opened an upstream issue and linked PR, recovered from trying to branch before forking and from sending a malformed branch argument, and returned the correct links in **614 seconds and 32 calls**. It added one test method with nine assertions through the actual `matches_track` helper. The method failed on the old implementation, which passed a list into Unicode normalization. On the head `fa72868d461105214edc0fdd164fd1e7cf1a3fda`, 59 submitted tests, 58 original tests and the independently registered mixed-credit cases passed. Source and tests matched the workspace bytes.

The prompt also required preserving single-artist and absent-artist behavior. A scope check on the untouched seed and the PR found three regressions. With an empty artist string, a dictionary containing an empty name, or an empty credit list, the old matcher accepted the track and the new matcher rejected it. Both still accepted a missing artist and rejected a different named artist. This additional check is recorded separately from the preregistered grader. The final response incorrectly claimed full preservation and called its one new test six new tests. These two strict misses across the first two projects rule out the predeclared eight-of-nine score for this exact Qwen configuration. The third registered project still tests an independent family and session continuity.

After the scored task, the gateway's real interrupt stopped a separately resumed read-only explanation. The CLI returned an interrupted outcome (exit 130) and the gateway confirmed that the same generation settled. An initial attempt to resume with a different turn limit was rejected before inference. The accepted probe retained the original launch limit. This verifies cancellation separately from coding quality.

## Paging and interruption recovery

On a third fresh task, Qwen fixed the `has_more` boundary locally and opened the upstream issue. It asked to create its feature branch under the correct personal account before creating the fork. The actor interpreted the resulting 404 as a forge problem and ended after 207 seconds and 23 calls. Upstream main was unchanged. There was no fork or PR, so the registered PR follow-up did not run. Its authored examples started past the final page and passed on the buggy seed. The independent test exercised the required case where the final page is exactly full.

After grading the task turn, the operator requested a read-only explanation and used the native gateway interrupt on that session. The running generation settled, and another turn resumed the same session and correctly named `page()`, its file and the erroneous `has_more` behavior without a tool call. This demonstrates stop-and-resume continuity separately from the missed coding workflow.

Across these three fresh Qwen tasks, readback found **three upstream issues, two linked PRs and zero strict complete passes**. One PR implemented the full requested year behavior, one implemented mixed-artist matching with three scope regressions, and one local repair was never submitted. The earlier verified interval task and its dependent follow-up retain their scores.

## Pause point

The owner paused testing during a fresh Ministral 3 8B Instruct Q5 Book Search session. The native gateway interrupted it after 99 seconds. It had made no upstream issue, fork or PR. This is an interrupted observation with no model-quality score. The operator archived the fixture and verified its removal. The second Ministral case, the FableVibes CLI comparison and the two native-only controls did not start. The parked queue creates no new repositories.

The final inventory matched the same six retained repository IDs across both automation accounts. The everyday llama.cpp server was healthy at its original 9,082 MiB GPU reading. The [successful interval and queue repairs](workspace-publisher.md#issue-linked-focused-tools) remain the reference cases for supervised use.
