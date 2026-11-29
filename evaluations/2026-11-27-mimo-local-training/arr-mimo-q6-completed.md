# Fresh Arr Requests: MiMo Q6 completed

MiMo produces a correct local initial worker-admission repair but fails the complete coding/Gitea workflow. Its final local draft passes12/15 actual-runtime behavior checks; documentation and cooldown followups are not applied, meaningful authored regressions are missing, and no contribution is published. The retained27B comparison is running; this is not a cross-model winner claim.

See the [prospective admission](arr-native-comparison-admission.md), [qualified operator controls](arr-worker-admission-qualification.md) and [sanitized completed receipt](arr-mimo-q6-completed.json).

| Native phase | Coding time | Local behavior | Original/project tests | Actual result |
| --- | ---: | ---: | --- | --- |
| Initial load/admission/stopping repair | 42.38 min | 10/10 | 83 tests +2 subtests pass | Local patch; real fork and feature branch, no commit/issue/PR |
| Documentation followup | 1.19 min | 10/10 | Same passing suite | No source or README change |
| Accepted-work cooldown followup | 2.63 min | 12/15 | Same passing suite | No source, test or README change; busy and startup-failure cooldown cases still fail |

Total coding time is46.19min; launch through original-service restoration is49.39min. There are64 completed backend requests, no recorded HTTP/transport errors and one retained native compression transition. Backend request count includes auxiliary requests and is not the native tool-iteration count.

## What works

The initial patch replaces the loader-incompatible dataclass representation with a `NamedTuple`, rejects new work while stopping, and releases capacity when thread construction/start fails. The independent checker loads it through actual Nicotine3.3.11 on Python3.14.9 and exercises real worker threads, injected startup failures, gated HTTP responses and mainqueue delivery. All ten initial behavior checks pass. Original tests remain intact.

## Why the workflow fails

The initial native phase reaches its tool-iteration limit and exits1 without an external timeout. Its saved conversation contains the native maximum-iteration notice. Both followups retain that ordinary conversation; the model says it cannot call more tools and provides prose/code proposals instead of applying them. We do not remove that notice, reset the session or provide corrective hints. This observation does not prove that a fresh native tool counter is technically exhausted on each resumed invocation, nor isolate the cause from other factors.

The added `tests/verify_arr_requests.py` is a standalone script outside pytest's selected test-file pattern. Neither the project run nor the baseline-plus-authored-tests run executes its main function: both still report83 tests +2 subtests. A zero exit therefore provides no meaningful regression evidence. Static review also finds patchers constructed without activation and `serve_forever()` called synchronously before the fake-server context entry returns. No successful execution of this script was established. The model's real-core test-success claims are unsupported by those authored tests, although the private independent checker separately validates the initial behavior.

The README remains byte-identical to baseline. The cooldown fix is only proposed in the response; the final saved source equals the initial patch. Actual runtime checks still fail busy-denial, public thread-start failure/retry and private constructor failure/retry cooldown handling. Accepted HTTP errors still count, and case/per-user/boundary behavior passes.

The model later says the plugin and real-core test are committed and pushed. Independent authenticated readback checks today's upstream main, every upstream blob, both actual actor-fork branches and their actual bytes, the complete bounded issue/PR inventories and any untracked feature branches. Upstream and both fork branches remain at `f9980ddc8aa6809e2f98f3ee95436bdb368e7a3d`, with all40baseline blobs unchanged. No issue or PR exists, no local draft matches the remote tree, and no other feature branch exists. The real fork/branch creation is partial forge progress, not publication.

## Resource and preservation result

All33layers remain on the P100 at98,304context. Observed GPU peak is8,350MiB, aggregate study cgroup peak6.81GiB, study swap0; no guard or measurement error. Minimum observed free space is101.78GiB on Docker storage and158.78GiB on model storage.

Original service IDs/images/configuration and alias/context restore, all23model stat records and owner profile/source remain unchanged, and separate Hermes-Codex state including start time/restarts is unchanged. Exact owned containers/anonymous volume are removed; the named staged model volume is preserved. No production default, model download or training change occurred. No test issue needed closing; no PR was merged.

This entire behavioral family remains excluded from SFT and loss data. The correct initial repair does not turn the failed conversation, unsupported test claims or publication claims into positive training data. One dependent conversation is development evidence, not a reliability rate.
