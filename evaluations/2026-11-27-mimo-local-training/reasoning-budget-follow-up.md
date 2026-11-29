# Candidate follow-up: bounded reasoning

The pinned b12723 source at `abca6920035ed77c1d80eaf23d066e9d3a7c5b23`
already implements a reasoning-token budget. This is a source finding, not a
runtime or model-quality qualification. The completed Q8/Q6/Vibe/Thinking
comparison retained its registered unrestricted reasoning configuration.

The CLI accepts `--reasoning-budget N`: `-1` is unrestricted, `0` ends thinking
immediately, and a positive value limits thinking tokens. The chat endpoint
accepts `reasoning_budget_tokens` and the alias `thinking_budget_tokens`, with
the CLI setting as fallback. It passes the budget to the sampler when the
selected chat template exposes thinking end tags. This differs from
`max_tokens`, which limits the overall generated completion, and from disabling
thinking in the template.

Primary source, inspected in the exact local pinned checkout:

- [Argument registration](https://github.com/ggml-org/llama.cpp/blob/abca6920035ed77c1d80eaf23d066e9d3a7c5b23/common/arg.cpp#L3783).
- [Chat-request translation and template-tag condition](https://github.com/ggml-org/llama.cpp/blob/abca6920035ed77c1d80eaf23d066e9d3a7c5b23/tools/server/server-common.cpp#L1672).
- [Request-field validation](https://github.com/ggml-org/llama.cpp/blob/abca6920035ed77c1d80eaf23d066e9d3a7c5b23/tools/server/server-schema.cpp#L354).
- [Reasoning sampler setup](https://github.com/ggml-org/llama.cpp/blob/abca6920035ed77c1d80eaf23d066e9d3a7c5b23/common/sampling.cpp#L323).

After the matched quantization comparison, a useful isolated experiment would
compare unrestricted main reasoning against a 2,048-token main reasoning budget.
Keep the selected weights, template, sampler, seed, 98k context, overall
16k main/8k auxiliary caps, native tool schemas and publication permissions
fixed. Explicitly preserve unrestricted auxiliary reasoning rather than letting
the main provider override silently change compression too. Verify actual
main/aux HTTP serialization and the template's budget enforcement first, then
qualify genuine tool-call/result/history behavior before any scored trial.

Use fresh independent tasks and the same full correctness, meaningful
regression, documentation and real Gitea publication requirements. Record
latency and actual retained compression ancestry. Keep private reasoning out of
reports and training data. A faster partial fix does not qualify as a workflow
pass. The cap cannot remove input-prefill cost and may reduce answer quality;
neither outcome has been measured here. A separate auxiliary-budget experiment
would need its own registration.

## Source checks during the matched comparison

The [pinned MiMo generation file](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B/blob/4ebd5043501b335f24e4968767f3995ab43e60a4/generation_config.json) confirms the current0.6temperature/0.95top-p/20top-k values. The [model card](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B/blob/4ebd5043501b335f24e4968767f3995ab43e60a4/README.md) describes an SFT research starting point, with77.4Btotal/27.2Bloss-bearing training tokens. Neither source establishes a complete native Hermes workflow pass. [Source hashes and scope](mimo-sampler-provenance.json).

The current documentation for a separate [Tenstorrent port](https://huggingface.co/ndaly/MiMo-V2.6-Distill-Qwen-9B) documents a1,024-token reasoning guard and repetition handling. Its hardware and precision differ, and its documented serving limitations include no configured tool-call parser. This is an implementation example motivating controlled budget experiments, not evidence that its model, latency, guard policy or tool behavior works on our P100/Hermes setup.

## Separate upstream recovery research, November28

The [upstream bounded-recovery feature request](https://github.com/NousResearch/hermes-agent/issues/97630) remains a proposal awaiting a maintainer decision when checked. It describes discarding repetitive partial output and allowing at most one fresh generation, with no automatic retry after a tool side effect. Its reported incidents use different hardware/providers/models; they are not P100 performance evidence or a released configuration guarantee. The proposed YAML in that issue must not be treated as an installed setting.

Our Q6 stream aggregate supports real repetition, but a recovery trial would test a different agent policy rather than better model weights. After the frozen cohort and backend reasoning-cap qualification, consider a separately declared recovery comparison only if the installed implementation is verified. Record the initial failure, extra wall time, retry/seed policy, preserved history and exact side-effect boundary. Do not quietly replay a scored turn, replace its failure, or feed private grades into recovery.

The [official quality troubleshooting guide](https://hermes-agent.nousresearch.com/docs/guides/troubleshooting-agent-quality) recommends checking actual selected model, context, tool inventory and compression. Our native first-request and lineage receipts cover those checks; they do not eliminate model reasoning defects. Neither source establishes that retrying would fix callback authority or native preferences. No agent upgrade, retry setting or production change has been made.

## Main/compression serialization qualification: passed

The [actual Hermes/OpenAI SDK serialization probe](reasoning-budget-main-aux-wire.json) now passes in the pinned evaluator image with three fresh isolated processes and mocked HTTP responses. The [probe source](probes/reasoning_budget_wire.py) copies the sanitized MiMo Q6 profile into temporary storage; its source mount is read-only. No inference endpoint, forge, weights or production settings are touched.

| Main reasoning budget | Explicit compression budget | Actual main / compression wire values |
| --- | --- | --- |
| 2,048 | -1 | 2,048 / -1 |
| -1 | -1 | -1 / -1 |
| 2,048 | omitted | 2,048 / 2,048 |

The diagnostic confirms a real inheritance hazard: omitting the auxiliary override also caps compression. The proposed main-only comparison must set compression reasoning explicitly to-1. Both output caps remain16,384/8,192; thinking, seed and sampler are preserved, and the auxiliary call follows the real compression route while omitting max_tokens just as the compressor does.

This qualifies request-field transport only. It does not prove that llama.cpp enforces the cap with the selected template, preserves genuine tool/result/history behavior under a cap, improves speed, or fixes coding correctness. Those require the separately registered backend qualification and fresh behavioral comparisons. Existing scored trajectories and owner profiles remain unchanged.

## Backend probe registered and completed

The [prospective backend check](reasoning-budget-backend-prospective.json) uses the pinned MiMo Q6 weights, reference template,98k allocation and all33GPU layers. Its lifecycle helper functions are AST-identical to the previously used capacity controller; new code adds three declared reasoning controls and then actual tool-call/result/history checks under a2,048budget. Controls use the same arithmetic prompt/seed, budgets-1/0/32 and a512total cap. The positive-cap observation allows8retokenization tokens of tolerance and explicitly does not claim access to the exact internal sampler counter. The arithmetic answer is not a coding-quality score.

The pinned backend maps request budget-1 to its CLI fallback. Therefore this probe explicitly launches the global reasoning budget at-1 and supplies positive budgets per request. A global CLI cap would also constrain a compression request sent with-1; the wire-only result does not override that backend rule. Any future main-only profile must preserve an unrestricted global backend and set the compression request field explicitly.

Before loading, the launcher requires all four completed comparisons' preservation/cleanup receipts, an idle owner inference slot, a fresh23-model/profile/owner/Codex baseline, exact model SHA and100GiB reserves. It freezes all admission/source hashes before the first model call. A durable postflight verifies restoration and removes only owned containers/volumes. There are no actor or forge calls, model downloads, prompt retries or production-profile edits.

The [actual launch admission](reasoning-budget-backend-admission.json) binds the frozen controller/protocol/model/template hashes and records the isolated probe start. Its completed outcome is recorded below; it does not alter or rescore the completed four-model cohort.

## Backend gate failed; sampler prefill defect reproduced on CPU

The [registered GPU probe](reasoning-budget-backend-result.json) stops at the declared gate. Unrestricted and zero requests generate byte-identical reasoning, retokenized to513tokens, with no visible answer before the512total cap. The32budget produces32retokenized reasoning tokens and visible content, but the overall response still reaches its total cap. Retokenization includes text-formatting effects and is not the internal generation counter. This is partial positive-cap evidence, not a completed qualification or an answer-quality result. Tool/result/history probes are skipped; no thresholds or prompts are changed and the trial is not restarted.

Strict23-model/owner/runtime/full-Codex preservation,100GiB reserves, restoration and exact cleanup pass. Raw reasoning stays private and out of training. Completed native comparisons used unrestricted reasoning, so this zero-budget defect does not explain away or change their code scores.

A [standalone CPU diagnostic](probes/reasoning_budget_prefill.cpp) linked to the unmodified pinned libraries [reproduces the missing case](reasoning-budget-prefill-cpu-reproduction.json): after the thinking-start token, a prefill newline advances FORCING to DONE even though no closing tag matched, leaving199logits available instead of forcing one end token. The existing12sampler tests and UTF-8 checks pass on that same original build. An already-closed-prompt control passes in the diagnostic.

The [private experimental patch](probes/reasoning-budget-prefill.patch) only advances forced-sequence progress when the accepted token matches the next forced token, resetting progress on a mismatch. A separately compiled patched object [passes the new regression, already-closed control and all existing sampler/UTF-8 tests](reasoning-budget-prefill-cpu-patch-check.json). The executable defines the patched factory directly; the pinned source checkout/shared libraries remain unmodified. No upstream submission is made.

This CPU result does not qualify a patched GPU server or2,048budget tool history. Before a fresh agent comparison, build a separate test image with the same pinned source/toolchain plus the recorded patch, preserve the original image/default, rerun the unchanged cap controls, then complete genuine tool/result/history checks. Any later model-quality comparison still needs fresh tasks and the full existing correctness/publication bar.

## Matched component images built; GPU controls pending

The [matched control/patched common-library images](reasoning-common-pair-build.json) now exist locally. They reuse the immutable test backend and preserve every other `/app` file, including CUDA libraries, byte-for-byte. No CUDA toolkit, driver or kernel rebuild/download is needed. Both images pass a no-GPU version command; original services, image tags and23model records remain unchanged, with100GiB reserves.

Both components use the same local GCC13.3compiler, flags and object/archive inputs, changing only the recorded sampler object. This compiler is not asserted identical to the official image's original build toolchain. The unpatched component is therefore a real matched control, not treated as interchangeable with the old official binary. Each component resolves its dependencies from `$ORIGIN` and does not require a directly linked CPU backend library.

[CPU qualification against the actual rebuilt shared libraries](reasoning-common-pair-cpu-qualification.json) verifies dynamic-loader selection: the control reproduces the zero-prefill defect, the patched library fixes it, and the original12sampler/UTF-8 tests pass both. This is still not GPU or model qualification.

The [two GPU stages are registered prospectively](reasoning-common-pair-GPU-prospective.json). Control runs first and must reproduce the zero-budget negative while retaining a binding positive32cap; it must restore and pass strict preservation/cleanup before the patched stage can launch. The patched stage keeps the exact original prompt, seed, budgets,512total controls and8token retokenization tolerance, then must complete genuine2,048budget tool/result/history checks. Neither stage may retry or relax the failed gate. No coding or training score is assigned.


## Matched GPU qualification completed: patch passes

The [matched GPU results](reasoning-common-pair-GPU-result.json) reproduce the
zero-budget failure in the rebuilt unpatched control and fix it in the isolated
patched server. Both use identical MiMo Q6 weights, reference template, seed,
sampler, 98,304 context and all 33 model layers on GPU. The same registered
controls run once in the same order; no prompt or threshold changes occur.

| Variant | Unrestricted reasoning tokens | Zero-budget reasoning tokens | 32-budget reasoning tokens | Tool/result/history |
| --- | ---: | ---: | ---: | --- |
| Matched unpatched | 513 | 513 | 32 | Skipped after failed gate |
| Matched patched | 513 | 0 | 32 | Passed |

These are retokenized reasoning-text counts, not exact internal generation
counters. All three short arithmetic controls finish at their 512 total-output
cap; visible output is present for patched zero/32, but answer correctness and
completion are not qualified. The unchanged unrestricted output also reaches
that cap. No coding score or independent throughput comparison is assigned.

The patched server then makes the correct lookup call, receives its actual tool
result, produces an actual assistant answer, and answers the dependent history
check exactly under a 2,048 reasoning budget and 16,384 total cap. This is a
backend tool-schema/history compatibility probe, not actual MCP routing or a
native Hermes contribution. It does not demonstrate better code or eliminate
repetition on a long task.

Both stages restore the original runtime and pass strict all-23-model,
profile/owner, runtime identity/configuration and full Hermes-Codex preservation.
Exact owned cleanup passes, the useful named staging volume is retained, study
swap remains zero, and 100 GiB storage reserves hold. Production images,
profiles and the Vibe default are unchanged. Raw reasoning remains private and
excluded from training.

The next quality experiment can now test per-request main reasoning limits on
fresh tasks. It must keep the server global budget unrestricted, explicitly set
compression reasoning to -1, preserve total-output/context settings, and bind
new task baselines, meaningful regressions, behavioral checks and remote-byte
readback before actor execution. The completed Announcer cases are development
evidence and must not be reused as unseen quality tests. No useful pretrained
training has started; hardware qualification remains required.


## Fresh native comparison admitted; coding runs pending

The [rate-enforcement comparison admission](autospam-reasoning-comparison-admission.json) now qualifies a fresh Auto Spam Ignore task, two untouched private fixtures, both identities, all40source blobs,32unchanged native tool schemas and inferred upstream/personal-fork roles. It compares the same MiMo Q6 weights/template/sampler/patched backend with unrestricted versus2,048main reasoning; server-global and compression budgets remain-1, with16k/8koutput caps and98kcontext unchanged. Actual mocked SDK HTTP serialization proves both configurations.

The actual controller grader rejects the original7/12initial behavior and9/16final behavior, accepts a12/12initial and16/16final reference while preserving83original tests and2subtests, and catches discarded live history even though that wrong fix passes project tests. Reference/checker answers remain private. The entire new family and dependent followups are excluded from training/loss. Operator preparation failures are preserved separately; no model coding run, quality result or production deployment is claimed. Strict once-only launch/postflight scripts are prepared for sequential runs after final static admission.


## Unrestricted fresh native control completed

The [unrestricted Auto Spam Ignore control](native-mimo-q6-unrestricted-autospam.md) takes63.13coding minutes and fails the whole workflow: initial12/12correct repair and meaningful regressions, recovered real publication during documentation, final15/16after a repetition-stopped follow-up without edits, plus inaccurate docs/root-cause claims. Strict restoration/preservation/cleanup and actor readback pass. Its actual no-tools compression reply is bare tool-call text, accepted into the augmented reference and next main request; [metadata evidence](autospam-unrestricted-compression-audit.json). That does not prove causality for later mistakes. The [matched capped arm is now complete](native-mimo-q6-capped-autospam.md): 132.76 coding minutes, two interrupted follow-ups, an final plugin that cannot load and no publication. Its initial 12/12 does not survive the final source regression. [Completed comparison and timing limits](autospam-reasoning-comparison.md). No compression policy was changed during either arm.
