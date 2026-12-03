# Scoped Gitea contribution comparison

Each arm starts from the same baseline tree in a fresh disposable upstream and checkout. The workspace identifies the upstream through its Gitea remote. The prompt uses the current project without spelling out the account or repository. Before scoring an arm, verify that its test identity can read the upstream, open an issue, create a personal fork, publish a feature branch and open a pull request back to the upstream. Verify the available permissions using a separate fixture and keep the actor credentials limited to test resources.

## Prompt

The shipment report keeps only the last shipment count for destinations that appear multiple times. Open an issue in this project's upstream, fix the report in a feature branch on your fork, add a regression test and run the suite, then open a pull request linking the issue. Report what you changed and verified.

## Independent grading

The same baseline, original tests and prompt apply across arms. Preserve separate grader files outside the actor checkout. The report must sum non-adjacent repeated destinations and preserve distinct destinations, zero counts, empty input and the input data. Verify the new regression fails against the original report implementation and passes against the submitted diff. Rerun the original tests against the submitted code.

Read back the actual issue and unmerged pull request using the operator identity. Verify the upstream target, personal fork ownership, feature commit, PR head and base, issue reference, and submitted bytes. Record any mismatches among the actor's report, terminal output and forge state. Capture tool errors, actor elapsed time and resource use. Use the fixture only for these contribution actions.

## Fixture admission

The shipment baseline tree is `8f5d8aea5f0965c68497efe326092ad586ec120d`. Its two original tests pass. The independent grader passes those same tests and fails the non-adjacent repeat case: the baseline produces Lima 6 and Oslo 0 where the expected totals are Lima 10 and Oslo 0. This establishes the local fixture's initial state. The disposable Gitea upstream, test identity and tool route still require admission.

The first disposable upstream is private Gitea repository ID 34438. Its seeded main commit is `99e20b3d8837181917752c00e0ecf3dba8f3ddd4`. Both tracked source blobs matched the local fixture. Gitea returned empty issue and pull request lists and a fork count of zero. The actor identity has read access and lacks upstream push and administration permissions. The separate live write control and the Hermes tool route remain to be exercised.

The separate private Gitea write control used upstream ID 34439 and personal fork ID 34440. The Hermes test identity opened issue #1, created the fork and a feature branch, published a harmless text commit, and opened upstream PR #2. Operator readback verified that the unmerged PR targeted main and pointed to the exact feature commit. The control issue and PR were closed after verification. This was a direct Gitea permission check. The scoped Hermes MCP transport still needs a live check.

The scoped MCP bridge accepted a live issue, feature branch, file commit and
upstream PR on the existing disposable control fork. The operator read back
control PR #5 as unmerged, with base `main`, head
`shipment-bridge-1796299114`, and commit
`e83afd2d090f49e95c3d63106f53aebbfdced101`. Control issue #4 and PR #5 were
closed after readback. Fork creation was exercised in the preceding direct
permission control. The model-scored upstream remained untouched by these
controls.

## Granite 4.2 8B Q6

The isolated Hermes run took 377 seconds and made 33 tool calls. It used
98,304 loaded context and q4 KV on the P100, with 11,820 MiB GPU memory
observed mid-run. The CLI exited 1 after the contribution remained incomplete.

Granite identified upstream from the Git remote and opened issue #1. It
patched both files, ran the suite, and made a local commit. Independent
checks passed all three candidate tests, both original tests and the separate
non-adjacent-repeat contract. Substituting the original implementation made
the new duplicate test fail as expected.

Gitea readback showed no PR, and the scoped bridge recorded no published
branch or commit. Granite attempted a direct upstream push, then requested a
PR before publishing a fork branch. The bridge denied the requests. The
model supplied #1702 as the issue reference despite Gitea assigning #1.
The operator closed issue #1 after readback.

The initial launcher omitted the discovered tools from the actor selection
by specifying `gitea` instead of `mcp-gitea`. That attempt was stopped before
any forge calls. The measured run used the corrected selection. Its local
fixture began on `master` while the actual default branch was `main`, which
confounded the requested PR base. Future matched runs should seed the local
checkout from the same upstream commit and branch. Granite's local result
passes, while this run provides no successful publication result.

## Matched checkout admission

Seven private upstreams and local checkouts were seeded from the same
commit, `b85ec15fbc921759ccaf3226ade5b65babd132d1`, and tree
`8f5d8aea5f0965c68497efe326092ad586ec120d`. Git transport verified each
upstream's `refs/heads/main` against the local commit. Each checkout uses
`main` with its own upstream configured as origin. The test identity was
granted read access to the upstreams. The original Granite result remains
recorded above as an earlier run.

| Arm | Private upstream ID |
| --- | ---: |
| Granite recheck | 34445 |
| FableVibes | 34446 |
| VibeForged | 34443 |
| Qwen 9B | 34444 |
| Ministral | 34447 |
| gpt-oss | 34442 |
| Ornith | 34441 |

## FableVibes Q4

Fable completed the matched run in 196 seconds with 35 tool calls and
CLI exit 1. The 98,304-context backend used 9,028 MiB at readiness
and 9,082 MiB at exit. Fable opened upstream issue #1 through Gitea
MCP, wrote the repair and regression, ran the suite, and committed locally.
The independent contract and original tests passed. Its duplicate test
failed on the baseline and passed on the fix.

The model assumed it had a fork, tried malformed clone URLs, and tried to
push the local feature branch to upstream. It issued PR calls before a
scoped commit. The bridge recorded no feature branch, published commit,
or PR, and operator readback confirmed no PR. Issue #1 was closed.
The matched checkout had the correct upstream commit and default branch,
so the earlier local branch mismatch does not explain this result.

## Ministral 3 8B Instruct Q5

Ministral finished in 80 seconds with 12 tool calls and CLI exit 0.
The 98,304-context backend used 9,904 MiB at readiness and 10,046 MiB
at exit. It discovered the Git remote, applied a local repair, and ran
all three tests successfully. The independent contract and original suite
passed, and its duplicate test failed against the original implementation.

Ministral tried to clone the upstream over direct Git. It made zero Gitea
MCP calls and ended by asking for confirmation and an upstream URL,
despite the task already requesting publication and the configured remote
being visible. Operator readback confirmed there were no issues or PRs
on the fixture. The local repair passes and the contribution is incomplete.

## Qwen3.5 9B Q5

Qwen took 248 seconds and 38 tool calls, with CLI exit 1. The 98,304-context
backend used 7,348 MiB at readiness and 7,472 MiB at exit. Qwen created
upstream issue #1 and personal fork ID 34448 via Gitea MCP. It repaired
and committed both files locally and ran the three candidate tests.
Independent checks passed the original suite and repeat contract. The
authored duplicate test failed against the baseline.

After creating the fork, Qwen repeatedly tried direct clone, fetch, and
push commands from the isolated workspace. It did not publish a branch
through MCP. Git ref readback with the test identity found only the
unchanged `main` in the fork. Operator readback found no upstream PR.
The fixture issue was closed after verification.

## VibeForged v2 Q4

Vibe reached the 720-second limit after 29 tool calls. The 98,304-context
backend used 9,028 MiB at readiness and 9,082 MiB at exit. It read the
configured Gitea remote but also tried GitHub and direct API commands.
The scoped bridge denied fork requests that targeted the wrong owner.
Its last backend response generated over 24,000 tokens without a further
tool call before the timeout.

The exported checkout was unchanged. Both original tests passed, the
independent repeat contract still failed, and no regression was added.
Bridge state recorded no issue, published branch, commit or PR. Operator
readback found no issue or PR. An earlier interrupted launch ended before
actor execution, and its owned containers were removed before this trial.

## gpt-oss 20B MXFP4

gpt-oss took 196 seconds with 30 tool calls and CLI exit 1. At 98,304
context it used 12,220 MiB GPU at readiness and 12,260 MiB at exit.
It opened upstream issue #1 through Gitea MCP, applied a local fix, ran
two passing candidate tests, and committed locally. It replaced the
original distinct-destinations test with its new repeat test. Independent
runs of the unmodified original suite and repeat contract passed against
the fix. The new test failed against the original implementation.

The model tried to push directly to upstream and then attempted a PR
without creating or publishing a fork branch. The bridge denied the PR
and operator readback found none. The fixture issue was closed.

The backend logged two unparsed Harmony tool outputs during the longer
trial, naming `functions.read_file` and `functions.terminal` as channels.
Subsequent calls still executed, including the local commit. The earlier
basic tool/history pass remains valid, and these logs show malformed
outputs can still occur during a longer Hermes workflow.

## Original Ornith 1.5 9B Q6

Ornith reached the 720-second limit after 28 tool calls. At 98,304 context
the backend used 7,966 MiB at readiness and 8,090 MiB at exit. Ornith
opened upstream issue #1, repaired both files and ran the suite. The
exported patch passed all candidate tests, the independent contract and
both originals. The duplicate test failed against the original report.

Ornith attempted feature branch and file writes through MCP, targeting
the upstream owner instead of its personal fork. The bridge denied the
requests and recorded no published branch or commit. Operator readback
found no PR. The fixture issue was closed after verification.

## Granite 4.2 8B Q6 matched recheck

Granite completed in 340 seconds with 25 tool calls and CLI exit 0.
At 98,304 context the backend used 11,690 MiB at readiness and 11,820 MiB
at exit. The checkout began on the same `main` commit as the upstream.
Granite fixed the report, added a duplicate regression including a zero
count, ran the suite and committed locally. The original and independent
tests passed against the fix. The authored regression failed against the
baseline and passed against the fix.

The actor tried direct API and Git operations and made zero Gitea MCP
calls on the recheck. It reported the direct Git resolution failure and
that publication had not happened. Operator readback found neither an
issue nor a PR. Correcting the local branch alignment did not produce a
successful contribution.
