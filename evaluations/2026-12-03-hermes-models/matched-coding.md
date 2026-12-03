# Matched coding trials on Book Search and SonicRatings

Each model receives the same prompt, source tree, original tests and isolated Hermes configuration for a given project. The Book Search case compares stock Qwen3.5 9B Q5_K_M, VibeForged v2 14B A3B Q4_K_M and Ministral 3 8B Instruct 2512 Q5_K_M. The SonicRatings case compares Qwen and Ministral. The five sessions are independent. A single matched result is evidence on that task, with repeatability assessed separately.

| Project | User request |
| --- | --- |
| Book Search | Book Search drops the entire search when Open Library returns a stray null or string among valid work records. Skip individual non-object records and keep valid books in their original order with the normal result limit. Track this upstream and send me the tested fix for review. |
| SonicRatings | SonicRatings misses Last.fm matches for titles imported from filenames: Blue__Moon should match Blue Moon. Treat underscore runs as word separators in Last.fm title matching while keeping different words and recording versions distinct. Keep artist matching and other providers unchanged. Track this upstream and send me the tested fix for review. |

Book Search contains the real plugin and seven original tests. SonicRatings contains the application and 58 original tests, with its declared dependencies available. Before model exposure, the original suites passed, independently written checks reproduced both defects, and separate positive controls passed those checks. Every model starts with an empty tracker and a clean writable checkout. It must infer the upstream, create a substantive issue, use its personal fork and feature branch, run meaningful regression tests and deliver an unmerged upstream PR with accurate links. The operator independently checks the submitted head and regression, including unchanged behavior and scope. Fixtures are archived and removed after grading.

The profile uses selected-project and workspace-roles, focused Gitea tools v0.1.9 with issue linking and the workspace publisher v0.1.5 with offline regression checks. Gitea skills are installed without explicit preload. Runs use the same llama.cpp build, one 65,536-token slot, Q4_0 K/V, seed 4271, automatic layer placement, and a limit of 60 turns or 20 minutes after loading. Each candidate runs on the P100 alongside the idle everyday server. This comparison measures coding and publication. The configured slot sets a ceiling on the conversation length. Testing recall and tool use with a nearly full context is a separate experiment.

## Local repairs and upstream delivery

| Model | Project | Local code and tests | Upstream outcome | Full workflow | CLI time |
| --- | --- | --- | --- | --- | --- |
| Qwen3.5 9B Q5 | Book Search | Fix passed the independent case and seven original tests. Both new tests failed on a mocked JSON response. | No issue, fork or PR. | Fail | 20m 00s, timeout |
| VibeForged v2 14B A3B Q4 | Book Search | All 14 tests and the independent case passed. Four new tests reproduced the original parser crash on the seed. | Created its fork and feature branch. Direct Git publication failed. No upstream issue or PR. | Fail | 19m 03s, iteration limit |
| Ministral 3 8B Instruct Q5 | Book Search | The local fix passed the independent case. Its new regression failed to import. | Substantive upstream issue, fork and linked PR. The PR contained zero changed files and pointed at the original commit. Hermes reported the fix as complete. | Fail | 17m 57s |
| Ministral 3 8B Instruct Q5 | SonicRatings | All 58 original tests passed. The new assertions caught the underscore symptom on the seed. The fix changed artist matching and lost an equivalent live-title match. | No issue, fork or PR. | Fail | 8m 23s |
| Qwen3.5 9B Q5 | SonicRatings | Fixed all held-out title examples locally, but changed artist matching. Its added test files were outside the project's test discovery directory. | Upstream issue, fork and linked PR. The checked publisher rejected the proposed files. The PR head stayed at the original commit with zero changed files. | Fail | 20m 03s, timeout including shutdown |

The five sessions yielded two linked PRs and zero reviewable patches. Both PR heads equaled their upstream base. In each case the local checkout contained unsubmitted work, which explains how checking only the checkout or the PR URL would have overstated the result. Gitea issue #10 tracks verifying the head, base and actual changes before the focused PR tool reports success. VibeForged remains a coding candidate based on its verified Book Search regression. Qwen and Ministral retain their [earlier individual issue-to-PR passes](workspace-publisher.md). No candidate advanced to the nine-run repeatability stage.

## Observed context and GPU placement

| Model and trial | Largest input in a single request (tokens) | Layers on GPU | CPU-mapped weights (GiB) | Total GPU at readiness (MiB) | Peak backend cgroup memory (GiB) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Qwen, Book Search | 50,525 | 29/33 | 1.25 | 15,368 | 5.18 |
| Qwen, SonicRatings | 55,535 | 29/33 | 1.25 | 15,368 | 7.16 |
| VibeForged, Book Search | 55,630 | 41/41 | 2.53 | 15,520 | 9.36 |
| Ministral, Book Search | 27,316 | 25/35 | 1.79 | 15,484 | 3.43 |
| Ministral, SonicRatings | 23,191 | 25/35 | 1.79 | 15,484 | 7.15 |

The idle everyday server occupied 9,082 MiB throughout setup. GPU totals include that server. CPU-mapped weights are sums reported by llama.cpp, including expert buffers for VibeForged. Cgroup peaks include file cache and runtime memory. Qwen on SonicRatings had 348 KiB of swap at exit. The other four runs reported zero. The request lengths include the evolving conversation and tool output. A targeted long-context test still needs to plant relevant project information early and verify that a later edit or tool call uses it correctly.

All five private upstreams and three personal forks were archived, checked for restoration and removed. Authenticated readback returned 404 for each. Both accounts ended with their original repository IDs.
