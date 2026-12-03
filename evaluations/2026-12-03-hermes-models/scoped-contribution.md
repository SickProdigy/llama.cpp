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
