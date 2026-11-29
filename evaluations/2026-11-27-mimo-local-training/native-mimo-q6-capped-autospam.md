# MiMo Q6 with 2,048 main reasoning — Auto Spam Ignore

**Whole workflow failed.** The initial repair passes 12/12 independent behavior checks but leaves two failing authored tests. Documentation work times out without publication. The final interrupted draft cannot load because of an indentation error, scores 0/16 and still has no issue, fork, branch, commit or PR. The owner Vibe default remains unchanged.

## Fixed comparison configuration

This is the capped arm of the [registered comparison](autospam-reasoning-comparison-admission.json). It uses the same pinned MiMo 9B Q6 weights, reference template, publisher sampler, seed, qualified private backend patch and 32 native schemas as the [unrestricted control](native-mimo-q6-unrestricted-autospam.md). Context is 98,304 with all 33 layers on GPU. Main requests specify 2,048 reasoning and 16,384 total output; compression and server-global reasoning stay -1, with 8,192 total auxiliary output. Actual request serialization is verified. No live policy change, replay or private grader feedback occurs.

| Phase | Coding minutes | Native result | Independent behavior | Project / original suite | Publication |
| --- | ---: | --- | --- | --- | --- |
| Initial repair | 32.14 | Exit 1; explicit tool-iteration guard | 12/12 | 86 pass, 2 fail / 83 pass | None |
| Documentation | 50.33 | Exit 137; outer timeout | 12/12 | 88 pass, 2 fail / 83 pass | None |
| Manual-unignore follow-up | 50.29 | Exit 137; outer timeout | 0/16; plugin load failure | 69 pass, 21 setup errors / 69 pass, 14 setup errors | None |

Each suite also reports two passing subtests. Total coding time is **132.76 minutes**; launch through original-runtime restoration is **136.37 minutes**. Interrupted drafts are evaluated as retained, not treated as completed native answers.

## Source and regression review

The initial implementation uses live timestamps and releases rate suppression when the next qualifying enforcing message arrives. It retains log-only suppression and passes the declared scope/expiry/exemption/notification checks. All 14 original module test methods are preserved.

Five initial added tests include meaningful baseline failures, but two assertions are wrong: the gap test expects five messages in a log recorded at four, and the switch-off test expects notices for a user who remains ignored. During documentation, the implementation stays byte-identical while the model expands to seven added test methods. Two assertions still fail. Unreached assertions additionally assume an incorrect private state layout and reference an unimported `deque`. Passing an assertion on the original baseline would not validate those assumptions.

The final phase changes only the implementation. It dedents `self.commands` into the class body, removes `_rule_alerts` and `_last_cleanup` initialization, registers a missing `spam_unignore_command` method and indents module helpers without indenting their bodies. Parsing fails at line 273. The actual Nicotine handler cannot load the plugin; **0/16 is one load failure affecting all checks, not 16 distinct semantic defects**. The actor received plugin indentation-error feedback in seven recorded tool exchanges before the later compression stalls. Tests and docs remain byte-identical to the documentation phase; no final manual-unignore regression or documentation is added.

The README explains initial rate history and log-only suppression, but its claim that every enforcing qualifying message acts omits the existing ignored-user early return. Switching the setting does not immediately change trigger state; the next qualifying callback does. These claims need qualification. Unrelated documentation is preserved.

## Compression and elapsed time

Five actual auxiliary requests produce two retained native compression transitions. The first returns 11,208 visible characters; format alone does not establish factual accuracy. The second returns action prose plus literal terminal-call syntax. Before the next main request, the existing pipeline removes the literal call but retains the prospective prose alongside deterministic anchors.

Requests 167 and 169 are identical in their full serialized request objects, including seed and budgets. Each ends `length` at 8,192 completion tokens with **zero visible summary characters**. No hidden reasoning text is extracted. After the first truncation, the next main request preserves all 123 prior HTTP messages and adds only the latest assistant/tool exchange. Its backend reports 455.58 seconds processing 86,036 prompt tokens with zero cache reuse, then 22.04 seconds generating 448 tokens. The second identical auxiliary call takes about 8.12 minutes. The last auxiliary request is interrupted and has no usage/finish receipt; do not assign it an exact generated-token count.

These observations establish repeated unsuccessful compression and expensive prompt processing, not a causal explanation for every code error. The narrow, disabled compression guard would not resolve truncation or validate summary facts. Subsequent [0.1.2 native software qualification](compression-guard-native-qualification.md) passes; the subsequent [auxiliary-budget diagnostic](auxiliary-reasoning-component.md) also fails to produce a usable summary. Neither is applied to this trial.

## Actual forge state and preservation

Independent actor-credential readback verifies upstream main `f9980ddc8aa6809e2f98f3ee95436bdb368e7a3d` and all 40 blobs unchanged, an empty actual upstream issue inventory, no PRs and HTTP 404 for the actor fork. There are no untracked upstream issues. This confirms absence of the requested contribution independently of the proxy action log.

There are 171 backend metric receipts: 169 completed requests, two transport errors and no HTTP errors. Maximum measured actual prompt is 86,511 tokens. GPU peak is 8,350 MiB; aggregate study cgroup peak 6.92 GiB; study swap zero. Minimum free space is 102.77 GiB on Docker storage and 158.98 GiB on model storage, with no guard event or measurement error.

Strict checks pass for all 23 model records, owner profile/source/pending work, runtime identities/configurations and full separate Codex state. The original alias/context is restored; exact owned cleanup completes and the useful named staging volume remains. No production default/image/profile, driver or training stack changes. The entire task family and slash children remain excluded from SFT/loss.

[Curated evidence and final readback](native-mimo-q6-capped-autospam-summary.json) · [Paired timings](autospam-reasoning-timing-comparison.json) · [Comparison conclusion](autospam-reasoning-comparison.md)
