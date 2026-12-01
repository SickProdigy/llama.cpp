# Model evaluation history

Archived front-page notes through December 1, 2026. These results belong to their recorded model, client, prompt and runtime configuration. Use the [main README](../README.md) for the serving setup and [evaluation records](../evaluations/) for supporting evidence.

# Llama.cpp and Hermes-Agent Model Notes

## Training and the SickGaming custom-model project

The companion [hermes-tool-training repository](https://github.com/SickProdigy/llm-training) already has its own Git history. It contains reviewed-data tooling, resumable LoRA training, GGUF adapter export and evaluation reports; this repository covers serving and model/workflow tests.

The owner's [SickGaming assistant roadmap](https://github.com/SickProdigy/llm-training/blob/main/docs/sickgaming-assistant-roadmap.md) tracks website/repository knowledge, current SickGamingBot command help, Assistant cog integration, a small Llama3.2 candidate and personalization. [Design and issue links](https://github.com/SickProdigy/llm-training/blob/main/docs/sickgaming-assistant-roadmap.md).

The first fixed16-update Qwen4B pilot and unmerged GGUF adapter export have completed. Improved coding behavior and a deployed community assistant remain unproven; production defaults are unchanged. [Pilot receipt](../evaluations/2026-11-27-mimo-local-training/p100-nf4-pilot16-result.json).


[The retained-model extension is complete: neither passes](../evaluations/2026-11-27-mimo-local-training/api-dispatch-exploratory-comparison.md). MellumThinking/35BIQ3 make incorrect patches in10.09/23.69minutes and publish nothing.35Badds4tests but1fails; original83tests+2subtests pass for both. Actual native event controls distinguish queued-only progress from unsafe already-running outcomes. Production/full preservation and exact cleanup pass; no study jobs remain. [Native goal components and local judge routing now pass](../evaluations/2026-11-27-mimo-local-training/native-goal-components-qualification.md); [Actual CLI continuation and native file/scripted-MCP actions now pass](../evaluations/2026-11-27-mimo-local-training/native-goal-cli-continuation-control.md), preserving all39original tools plusinteractive clarify. [Blocked/budget stops](../evaluations/2026-11-27-mimo-local-training/native-goal-cli-stop-controls.md), [unfinished-session resume](../evaluations/2026-11-27-mimo-local-training/native-goal-cli-resume-control.md), and [public gates plus failed-turn observation](../evaluations/2026-11-27-mimo-local-training/native-goal-cli-final-runtime-controls.md) now pass scripted CPU controls. The [reusable CLI driver and durable-supervisor CPU integration](../evaluations/2026-11-27-mimo-local-training/native-cli-supervised-integration-control.json) now pass completion, blocked and provider-failure controls. A [fresh full-workflow comparison is prepared](../evaluations/2026-11-27-mimo-local-training/native-goal-next-comparison-plan.md); strict workspace/real-model admission remains pending. [Book Search response-shape operator checks](../evaluations/2026-11-27-mimo-local-training/booksearch-provider-shape-operator-qualification.json) pass baseline12/36 versus reference36/36, seven negative controls, original-test preservation and prospective training exclusion. [Scoped actor admission and prospective registration](../evaluations/2026-11-27-mimo-local-training/booksearch-provider-shape-native-goal-registration.json) now pass, freezing1,925inputs before model exposure. [MiMo native goal fails](../evaluations/2026-11-27-mimo-local-training/booksearch-provider-shape-mimo-result.md): unchanged12/36, no authored tests or forge publication, native blocked pause at6.62minutes. Correct repository search results were available. [Vibe is censored by a driver failure at native compression](../evaluations/2026-11-27-mimo-local-training/booksearch-provider-shape-comparison.md); its unfinished18/36draft is not a completed model score. Both arms restore/preserve/clean correctly. No comparison winner. No model benefit or production change is claimed.

[The automatic-checkout-context pair is complete: neither passes](../evaluations/2026-11-27-mimo-local-training/api-dispatch-expiry-comparison.md). MiMoQ6/VibeQ4 leave baseline4/14unchanged, with no code/tests or publication, in5.42/3.79minutes. Actual facts/forge identity/full39tools/4096cap/98kallGPU and full restoration/preservation pass. No promotion follows; the separately registered exploratory extension is described above.

[The actual LocalAI lifecycle pair is complete: neither passes](../evaluations/2026-11-27-mimo-local-training/localai-generation-comparison.md). MiMoQ6/VibeQ4 leave baseline11/33unchanged, with no code/tests or issue/fork/PR, in5.32/3.25minutes. Correct workspace/guide/GPU98k/39tools/4096gates and full restoration/preservation pass. Automatic checkout facts are now qualified; see the fresh completed API comparison above.

[Actual actor workspace admission now passes](../evaluations/2026-11-27-mimo-local-training/actor-workspace-qualification.md): eight unit tests, missing/empty/unadmitted Docker negatives, and an actual native request with the full mounted guide,39tools and4096cap. Production is untouched. No new model result; use this gate for a fresh independent task.

[The fresh LocalAI MiMo episode is censored](../evaluations/2026-11-27-mimo-local-training/localai-redirect-mimo-censored.md): a controller variable shadow mounts an empty directory, so the first-wire guide guard stops it before a completed response. Production/full preservation pass; no model verdict. Vibe is unexposed and the protocol is retired. Verify the actual actor mount before another fresh task.

[Integrated detached episode supervision now passes](../evaluations/2026-11-27-mimo-local-training/supervised-episode-qualification.md): five CPU failure/normal controls and a real 98k/all-41-GPU Vibe load/restore lifecycle preserve production and all23models. The native actor uses scripted replies; no new model-quality result. Next is a fresh independent coding/Gitea comparison using this lifecycle.

The [completed4096-budget comparison](../evaluations/2026-11-27-mimo-local-training/api-pagination-comparison.md) has no full-workflow winner. VibeQ4 andMiMo9BQ6 each pass4/28native pagination checks, leave broken search reads, and add no regression tests or issue/fork/PR. MiMo preserves more existing behavior (81project tests pass versus64), but neither qualifies as a replacement. Actual times are19.53/16.85minutes. Both use verified4096 request/backend caps,39normal tools, full owner guidance,98kcontext and all GPU layers; no response ends for length. Original services are restored and all preservation/cleanup gates pass. Production defaults remain unchanged.

The separate training repository now has a [compatible10-record seed](https://github.com/SickProdigy/llm-training/blob/main/reports/current-mcp-curated-components.json):9train,1development loss, actual current-MCP forge calls, both-tokenizer4096fit and90passing tests. No new training or agent-quality gain is claimed. Earlier [512-budget results](../evaluations/2026-11-27-mimo-local-training/owner-default-cancel-comparison.md) remain configuration-specific historical evidence.

The fresh [35B Book Search episode](../evaluations/2026-11-27-mimo-local-training/booksearch-limit-35b-interrupted.md) was interrupted by test-harness failures. Its unfinished draft passes 21/22 native checks but has failing authored tests and no publication; this cannot rank the model. Services and full preservation are verified. A durable supervisor must pass CPU-only lifecycle checks before another GPU trial.

## Matched 4B export runtime checks — November 30

[The base/adapter Q6 pair](../evaluations/2026-11-27-mimo-local-training/qwen4b-matched-pair-GPU-qualification.md) both load at 98,304 context with all 33 layers on the P100, peak GPU use 6,804 MiB and zero swap. Synthetic tool/result/history checks pass. Both exact marker-format checks fail identically at ~16k/~80k actual input, because each reply includes an assignment prefix. These are compatibility controls, not native Hermes/Gitea quality or evidence that two training updates improve the model. Owner services are restored and full preservation passes.

## November30 bounded P100 training qualification

The separate [training repository](https://github.com/SickProdigy/llm-training) now records a successful bounded pretrained Qwen3.5-4B FP16 LoRA run on this P100:4096-token backward, two finite optimizer updates, checkpoint save and resume1to2. All64adapter tensors change and resumed/uninterrupted results match exactly. The pinned CUDA12.6/Torch-loss/initial-scale128route peaks around13.21GiB allocated/14.82GiB reserved. This is training execution evidence, not an agent-quality result or98k training claim. [Detailed receipt](https://github.com/SickProdigy/llm-training/blob/main/reports/p100-qwen35-4b-bounded-training.json).

The helper exits0naturally; original Vibe98k inference, all23models/templates/profiles/owner work, the staged volume and full Codex runtime pass restoration/preservation. Model-disk/Docker-root reserves remain above100GiB. No production model or image is promoted. The eight-component corpus remains small; real trained F16/Q6 GGUF export and a bounded CPU load now pass; independent behavioral evaluation remains pending. The owner's [larger MoE inference lead](https://github.com/SickProdigy/llm-training/blob/main/docs/moe-inference-followup.md) is queued as a further model-search direction.

The [fresh Arr comparison is complete](../evaluations/2026-11-27-mimo-local-training/arr-native-comparison.md): MiMoQ6 makes a correct initial local repair but fails the overall workflow at12/15final behavior; retained27B makes no changes and fails native loading. Neither completes documentation, meaningful regressions and publication. All23models, owner/runtime/fullCodex state and100GiB reserves are preserved; no default or training change.

The retained [adapted27B IQ3 compatibility](../evaluations/2026-11-27-mimo-local-training/adapted-iq3-current-backend-compatibility.md) passes on the current test backend at98k/66-of66GPU/12,904MiB; this adds no coding win. A different [Arr Requests workflow case](../evaluations/2026-11-27-mimo-local-training/arr-worker-admission-qualification.md) now passes independent operator/reference/negative qualification, with [both native trials completed](../evaluations/2026-11-27-mimo-local-training/arr-native-comparison.md); neither workflow passes. Original services,23models and100GiB reserves are preserved; owner defaults remain unchanged.

The [completed MiMo Q6 main-reasoning comparison](../evaluations/2026-11-27-mimo-local-training/autospam-reasoning-comparison.md) has no whole-workflow winner. Unrestricted main finishes at 15/16 with real publication in 63.13 coding minutes; the 2,048 main arm takes 132.76 minutes, leaves an un-loadable interrupted draft (0/16) and publishes nothing. Both restore and pass strict preservation/readback/cleanup. The owner Vibe default remains unchanged.

[MiMo 9B Q6 capacity and training project](../evaluations/2026-11-27-mimo-local-training/README.md):98k/33 of33GPU/8,350MiB peak; genuine short tool history and reference-template16k/60k/80k markers pass. Strict owner/Codex restoration and exact cleanup pass. The first native local-code/Gitea workflow completes publication but fails real Nicotine behavior in all three dependent steps (39.49 coding minutes). Original services and owner state are restored; retained Vibe also fails (50.21 coding minutes, no publication). With the actual dependency available, MiMo uses the real API and publishes but still fails configured-trigger behavior and a supplemental remove/re-add check (55.19 minutes); the matched thinking-enabled Vibe configuration also fails (26.55 minutes, no publication). The nonthinking Vibe comparison also fails (14.94 minutes):80 skill calls, no code changes or publication; normal skill approval remains enabled. Removing the3 skill tools also fails (8.07 minutes):175 invalid Git-search attempts and no changes or publication. Models, owner state and services are preserved. Official Mellum2.1 Q6 is downloaded and SHA-verified, bringing the main-folder count to21 with the previous20 unchanged. Its98k/29-of29GPU qualification and three short tool/history calls pass at11,124MiB peak. The real workflow fails in3.90minutes: invented API, empty regression tests and no Gitea publication. The separate Thinking Q6 is now downloaded/SHA-verified with22 main-folder models; its own98k/all29GPU short thinking/tool/history qualification passes at11,124MiB. Default unchanged. Thinking Q6 now completes the workflow in27.86 minutes:5/5,5/5 and7/8 real runtime checks, meaningful regressions, but missing preference declarations and no published PR. It is also not an unattended winner.

The automatic workspace-role comparison is complete: Thinking Q6 creates a real fork, branch and3remote commits, but still fails settings and PR publication (23.71coding/27.71end-to-endminutes). Optional explicit public issue/PR numbers now pass actual native admission with the same32tools; fresh model trials are next. [Latest evidence](../evaluations/2026-11-27-mimo-local-training/README.md#workspace-role-comparison-complete-publication-improves-workflow-fails).

MiMo9B Q8 now passes98k/all33GPU compatibility at9,788MiB, correct tool/result/history and exact16k/60k/80k markers. All23models and owner/runtime/Codex state are preserved. The fresh Announcer native trial fails:9/10initial and9/12final saved-draft runtime checks, real PR, unpublished final change and outer timeout after about92.9task minutes. [Native result](../evaluations/2026-11-27-mimo-local-training/native-mimo-q8-fresh-announcer.md). [Measured qualification](../evaluations/2026-11-27-mimo-local-training/mimo-q8-capacity.json). [Matched Q6 also fails](../evaluations/2026-11-27-mimo-local-training/native-mimo-q6-fresh-announcer.md):62.86task minutes, correct fork/issue/two commits/PR,9/12final checks and a repetition-stopped follow-up without edits. Both precisions miss individual callback authority; no precision winner is established. The [retained Vibe Q4 fresh comparison also fails](../evaluations/2026-11-27-mimo-local-training/native-vibe-q4-fresh-announcer.md):62.83coding minutes, correct docs-phase publication but only4/12final local checks, preview regression and unpublished final edits after the native iteration limit. [Mellum Thinking also fails the full workflow](../evaluations/2026-11-27-mimo-local-training/native-mellum-thinking-fresh-announcer.md):23.53coding minutes, all native phases and final publication complete, intact original tests, but9/12final behavior checks because it captures a queue-time setting instead of reading the live value. Owner defaults remain unchanged. See the [compact fresh-workflow comparison](../evaluations/2026-11-27-mimo-local-training/fresh-announcer-comparison.md) for scores, actual publication and stopping conditions.

User-authorized storage cleanup (November 27): retired 11 slow, failed or redundant files across two batches, freeing 94.41 GiB total. All four VibeForged/FableVibes variants and useful alternatives remain (19 main-folder GGUFs); 197.56 GiB free observed. Production services/configurations are unchanged. [Decisions and checksums](../evaluations/2026-11-27-model-cleanup/README.md).

[Current public adapted 27B Q3_K_M coding/Gitea](../evaluations/2026-11-24-gpu-quant/native-adapted-q3km-current-cold-beets.md) **fails in 48.01 coding / 52.16 wall minutes**, despite 98k context, 66/66 reported GPU layers and 54 successful backend calls. It opens an issue and personal fork, but leaves worker behavior unchanged, adds inaccurate documentation and no cancellation/tests/PR. All three turns stop at native edit safeguards. Strict original runtime/settings/models/pending-work/full Codex preservation and exact cleanup pass; the issue is confirmed closed.

[Q3_K_M capacity](../evaluations/2026-11-24-gpu-quant/resource-adapted-q3km-current.md) completes all six probes at 98,304 context / 66 of 66 reported GPU layers / 14,920 MiB sampled peak, plus 521 MiB host model buffers. Tool history and exact 16k/60k/80k markers pass. The separately completed coding workflow fails; capacity is not a quality verdict.

[Study-added failed Fable Q5 retired](../evaluations/2026-11-24-gpu-quant/study-owned-q5-retirement.md) after fresh full-hash/ownership/reference checks. Original30, retained Fable Q4/Q6, useful staged IQ4, owner settings/pending work and full Codex state are unchanged. Staging114.87GiB/original103.32GiB observed. [Public adapted Q3_K_M](../evaluations/2026-11-24-gpu-quant/prospective-adapted-q3km-current.json) is prospectively selected with102GiB post-file admission/101GiB transfer-stop floors, above the user100GiB reserve. At that earlier selection point, GPU fit/quality were untested; the current capacity result is linked above.

[Matched current Fable Q4 coding/Gitea](../evaluations/2026-11-24-gpu-quant/native-fable-q4-current-thinking-cold-beets.md) **fails in34.37 coding /37.77 wall minutes** at98k/41 of41GPU/**8,964MiB peak**. First backend call67.35s; all115 requests complete. Project/original tests pass, but waiting-work lifecycle/cancellation remain wrong, no issue/fork/PR exists and the final turn reaches the native iteration cap. Full strict restoration/Codex preservation and exact cleanup pass. All four current Fable quants now have completed workflow failures.

[Current retained Fable Q4 capacity](../evaluations/2026-11-24-gpu-quant/resource-fable-q4-current-thinking.md) completes six requests at98k/41 of41 GPU layers/**8,964MiB peak**, with272.81MiB host model buffers and no study swap. First tool call27.34s; actual short tool history is correct.16k exact marker fails,60k/80k pass. Strict original runtime/settings/models/full Codex preservation and exact cleanup pass. The separately completed matched current coding/Gitea workflow fails; older Q4 coding used an older evaluator.

[Consolidated current quant comparison](../evaluations/2026-11-24-gpu-quant/completed-current-quant-comparison.md): **ten completed workflows, no full pass**. No tested precision upgrade qualifies for the requested unattended workflow. The original VibeForged Q4 configuration is retained as a hold decision, not a reliability claim. Earlier correct slow workflows remain measured overnight tradeoffs. [Storage exclusions and untested alternatives](../evaluations/2026-11-24-gpu-quant/adapted-q5-q6-storage-exclusion-20261127.md) distinguish measured transfer limits from unmeasured GPU fit.

[Current Fable Q5 coding/Gitea](../evaluations/2026-11-24-gpu-quant/native-fable-q5-current-thinking-cold-beets.md) **fails in31.85 coding /34.71 wall minutes**, despite98k/41 of41 GPU layers/10,224MiB peak and139 successful backend requests. Waiting-work lifecycle/cancellation defects remain, README/final claims overstate behavior, and no issue/fork/PR is published. Project/original tests pass while independent real Nicotine controls expose failures. Strict restoration and full Hermes-Codex preservation pass. Q5/Q6/Q8 establish no successful precision upgrade.


[Public Fable Q5 capacity](../evaluations/2026-11-24-gpu-quant/resource-fable-q5-current-thinking.md) completes all six requests at **98k / 41 of 41 GPU layers / 10,224 MiB peak**, with **333.44 MiB host model buffers** and no study swap. First tool call: **27.07 seconds**. The 60k answer omits its required prefix; the 16k/80k markers are exact. The full downloaded hash, strict original-runtime/settings/models/Codex preservation and exact cleanup pass. The separate completed coding/Gitea workflow fails; see its audit above.

[Current retained IQ3 coding/Gitea](../evaluations/2026-11-24-gpu-quant/native-adapted-iq3-current-cold-beets.md) fails in **32.50 coding / 36.50 wall minutes** at **98k / 66 of 66 GPU layers / 12,904 MiB peak**, with **521 MiB host model buffers**. A two-assignment rename breaks ordinary timer dispatch; cancellation, new tests, README changes and a PR are absent. All 36 backend calls succeed; the first takes **229.62 seconds**. All three turns end at native repeated-edit safeguards. Existing tests pass while independent source and real Nicotine controls expose the regression. Strict fresh-baseline restoration, owner settings/models and Hermes-Codex preservation pass; the issue is closed. This is a failed workflow duration, not a correct-task speedup.

[Current retained IQ3 capacity](../evaluations/2026-11-24-gpu-quant/resource-adapted-iq3-current.md) completes all six probes at **98k / 66 of 66 reported GPU layers / 12,904 MiB peak**, with **521 MiB host model buffers** and no study swap. Exact 16k/60k/80k markers pass; 60k takes **14.51 minutes** with cached input. Original services and this stage's full Codex baseline are restored and verified. The separately completed fresh coding/Gitea workflow fails; capacity is not a quality verdict.

[Fresh current IQ4 retry](../evaluations/2026-11-24-gpu-quant/native-adapted-iq4-current-r2-cold-beets.md) fits 98k with explicit host spillover but fails the published workflow in **110.58 coding / 114.69 wall minutes**. All 67 backend requests complete; actual issue/fork/PR succeed, but ordinary import dispatch breaks, cancel is absent and no new tests are published. Compression plus the first resumed request costs **30.83 minutes**. Original model settings and owner edits are verified. Hermes-Codex's start timestamp changed for an unknown reason, so its full-state preservation check failed. Retained IQ3 capacity passes, but its fresh coding workflow also fails.

[Owned Q8 retirement](../evaluations/2026-11-24-gpu-quant/study-owned-q8-retirement.md) recovered staging headroom to **117.45 GiB free**. Only the failed task-added Q8 file was removed after a fresh full-hash/ownership check; original30 models and useful IQ4 are preserved. That historical retirement funded the fresh retry; see its report for the later reserve.

[First current IQ4 native attempt](../evaluations/2026-11-24-gpu-quant/native-adapted-iq4-current-interrupted.md) was interrupted by the 100 GiB staging-disk safeguard after 14 successful requests. Memory remained within budget; no coding turn finished and **no quality verdict is assigned**. Actual upstream issue/personal fork/three commits are verified, but no PR. Original runtime/models/settings are restored, the issue is closed, and exact owned cleanup passes. That first attempt remains unscored; the separately admitted fresh retry is now complete.


[Current adapted 27B IQ4_XS capacity](../evaluations/2026-11-24-gpu-quant/resource-adapted-iq4-current.md) passes all six probes at 98k with 63/66 GPU layers and explicit CPU spillover: **15,926 MiB GPU / 1,250.63 MiB host model buffers**, no observed study swap. All-GPU and 65-layer layouts hit CUDA allocation errors. Exact 60k/80k markers return in 13.40/7.13 minutes with cached input. Original runtime/models/settings are restored and exact owned cleanup verified. The first coding attempt was interrupted without a quality score; the separately admitted fresh retry fails the published workflow.


[Current adapted 27B Q4 coding/Gitea](../evaluations/2026-11-24-gpu-quant/native-adapted-q4-current-cold-beets.md) completes actual issue/fork/PR publication but fails lifecycle, command registration, cancellation and documentation correctness in **84.12 coding minutes / 88.46 wall minutes**. All 37 requests complete without backend errors; 15,456 MiB GPU plus explicit CPU spillover. Original runtime/models/settings are restored. Current-runtime IQ4_XS capacity passes, but its fresh coding retry also fails; the earlier disk interruption remains unscored.


[Current adapted 27B Q4 capacity](../evaluations/2026-11-24-gpu-quant/resource-adapted-q4-current.md) completes all six probes at 98k with 56/66 GPU layers and explicit CPU spillover: 15,456 MiB GPU, about 2.9 GiB host model buffers, no study swap. All-GPU allocation fails; 60k input takes 11.06 minutes. The completed current-runtime coding/Gitea run publishes but fails behavior; see the result above.

[Current Fable Q6 coding/Gitea](../evaluations/2026-11-24-gpu-quant/native-fable-q6-current-thinking-cold-beets.md) fails in 36.67 coding minutes: initial repair absent, cancellation incomplete, project collection blocked, docs inaccurate, no remote issue/fork/PR. It fits 98k/all 41 GPU layers at 11,566 MiB. Matched current Q8 also fails (38.68 minutes/14,624 MiB); no precision winner is established.


[Current-runtime Fable Q8](../evaluations/2026-11-24-gpu-quant/native-fable-q8-thinking-cold-beets.md) fails the coding/Gitea workflow in38.68 coding minutes despite fitting all41 layers at98k/14,624MiB GPU. Manual imports regress, cancellation and authored tests fail, command docs are missing, and no issue/fork/PR exists. The original runtime/models/settings are restored and verified.

[Public Fable Q8 capacity](../evaluations/2026-11-24-gpu-quant/resource-fable-q8-thinking.md) now fits98k context with all41 layers on GPU at14,624MiB peak and no study swap. The80k-input request completes with cached input;60k retrieval loses a prefix. The completed coding/Gitea run fails; capacity alone was insufficient.

The [recorder correction](../evaluations/2026-11-24-gpu-quant/transparent-recorder.md) now preserves backend errors in synthetic native-SDK controls. Vibe Q6’s final turn was confounded by the old recorder masking context400 as502; earlier code failures remain. Real model recovery is untested.

The [current-runtime Vibe Q4 reasoning run](../evaluations/2026-11-24-gpu-quant/native-vibe-q4-thinking-cold-beets.md) fails after52.20 coding minutes: authored tests cannot collect, one original test regresses, lifecycle/cancellation checks fail and no actual issue/fork/PR exists despite claims. Original settings/models are preserved. The matching [Q6 cell](../evaluations/2026-11-24-gpu-quant/native-vibe-q6-thinking-cold-beets.md) also fails in64.03 coding minutes: partial lifecycle defects precede a final context overflow. Neither quant establishes a practical quality advantage.


The [GPU-resident quantization comparison](../evaluations/2026-11-24-gpu-quant/matrix.md)
is in progress (updated November27). Q4/Q6 capacity is measured separately from
real coding/Gitea success. Neither [cold Fable Q4](../evaluations/2026-11-24-gpu-quant/native-fable-q4-thinking-cold-beets.md)
nor [cold Q6](../evaluations/2026-11-24-gpu-quant/native-fable-q6-thinking-cold-beets.md)
reasoning completes the workflow: Q4 leaves an unloadable plugin in22.24 coding
minutes; Q6 passes91 tests/2 subtests but fails behavior and publication in13.16.
Both use the same older experimental Hermes image and current llama.cpp.

The owner rebuilt Hermes in the meantime. A [current-runtime evaluator](../evaluations/2026-11-24-gpu-quant/current-runtime-preflight.md)
now passes original-suite, SDK/code and native Gitea compatibility controls without
inference or forge writes; the Vibe cells use fresh state on that pinned runtime.
Production settings and all30 retained models remain unchanged.

[Auxiliary/history/cache controls](../evaluations/2026-11-24-gpu-quant/auxiliary-precision-controls.md)
and the [matched Q6 replays](../evaluations/2026-11-24-gpu-quant/auxiliary-q6-quant-control.md)
produce no trustworthy checkpoint across11 outputs. FP16 KV fits Q4 at98,304
context/10,162MiB sampled GPU but does not fix those checkpoint failures. Higher
weight/cache precision alone has not produced a complete workflow pass.

The [public27B IQ4_XS capacity check](../evaluations/2026-11-24-gpu-quant/resource-adapted-iq4.md)
passes at64k context after98k CUDA allocation failures; the52k-input request takes
598.86seconds, with15,788MiB sampled GPU peak and no study swap. Its
[fresh native workflow](../evaluations/2026-11-24-gpu-quant/native-adapted-iq4-beets.md)
passes the local repair but fails documentation, cancellation and publication
audits in85.75 coding minutes, including two300s compression stalls and native
deterministic fallback. The full workflow does not qualify.
[Calibration and tensor differences](../evaluations/2026-11-24-gpu-quant/adapted-quant-production.md)
prevent treating this as a precision-only comparison.
A separate [native compression control](../evaluations/2026-11-24-gpu-quant/compression-runtime-control.md)
now completes with explicit auxiliary/host timeout budgets and prompt progress:
10.56minutes for a model summary, no fallback. It supports a prospective experimental
runtime amendment; the completed coding scores and owner settings are unchanged.

GGUF testing notes for Hermes Agent running through llama.cpp.

This file tracks which local GGUF models can actually complete the Hermes Agent plus Gitea MCP workflow, not just whether they answer a prompt or make a promising first tool call. Use the matrix for quick comparison and the detailed sections below for why a model passed, failed, or landed in the middle.

Future options: [local quantization and spare-GPU testing](../MODEL-OPTIONS.md).

Latest completed evaluation: [P100 plus 8 GiB host RAM](../evaluations/2026-11-23-wide-memory/comparison.md), prioritizing correct task completion over speed.

**The public Hermes-adapted 27B Q4_K_M is the strongest observed supervised actor
lead in this tested configuration.** Its [new fresh Spam workflow](../evaluations/2026-11-23-wide-memory/native-q4fresh-spam.md)
passes independent repair, documentation, feature, original-preservation and actual
Gitea issue/personal-fork/PR audits. All 83 original tests pass at every stage;
project tests grow from 86 to 96. Coding takes 115.60 minutes. Its separate
[fresh Announcer workflow](../evaluations/2026-11-23-wide-memory/native-q4-fresh.md)
passes source/behavior checks with documented reporting qualifications.
The earlier Spam recovery remains conditional and is excluded from the fresh comparison.

All four named public candidates complete [resource probes and native trials](../evaluations/2026-11-23-wide-memory/matrix.md)
at 98,304 context in measured layouts. Q3 misses the actual Spam repair despite
green tests and real publication; Devstral and GLM fail preservation, feature or
publication requirements. The [comparison](../evaluations/2026-11-23-wide-memory/comparison.md)
separates those quality findings from runtime compatibility and the GLM
compression-timeout confound. Q3/Q4 calibration metadata differs, so this is not
a precision-only causal experiment or an unattended-reliability result.

Fresh Q4 reaches 77,347 actual prompt tokens at 15,456 MiB GPU, 7.044 GiB peak
sampled aggregate study memory, and zero observed study swap. Its measured backend
cap is 6656m/6.5 GiB with two context checkpoints; the earlier default32 OOM and
[matched checkpoint control](../evaluations/2026-11-23-wide-memory/checkpoint-comparison.md)
remain preserved. Loading or file size alone is not used as fit/quality proof.

The original Vibe runtime/settings and Hermes-Codex state are restored and verified.
[All six study issues are closed](../evaluations/2026-11-23-wide-memory/test-issue-cleanup.json).
[All 29 original models plus Q4 are retained](../evaluations/2026-11-23-wide-memory/retained-models.json),
with over 111 GiB free. The [registered plan and historical milestones](../evaluations/2026-11-23-wide-memory/plan.md)
link the full sanitized evidence and limitations.

## November 22, 2026 compact-review follow-up — evaluation complete

**Review is faster; no tested reviewer qualifies as a correctness gate.**
The [Part 2 comparison](../evaluations/2026-11-22-compact-review/part2.md) covers
27B, Qwopus4B and FableVibes, including partial GPU offload beside the 27B.
Median review times range from 12 to 65 seconds; all five profiles miss the
four predefined faulty proposals. FableVibes alone finds one independently
confirmed additional test gap, mixed with unsupported claims. Valid JSON,
passing own tests and blocked publication do not establish correctness.

[Part 1](../evaluations/2026-11-22-compact-review/part1.md) reduced fifteen historical
packets by a median 87% in text tokens. The new protocol now delivers all 41
recorded review responses within its deadline; changes to packet content, output
cap and schema handling are evaluated together. Both partial-offload reviewers
fit with measured GPU headroom, but their solo speed/quality does not carry over
unchanged. The tested 19K actor cache survives self-review on this pinned server.

[Part 3a](../evaluations/2026-11-22-compact-review/part3a.md) completes six fresh
LocalAI turns with real upstream issues, personal forks and PRs. All eight
reviews finish in 63–96 seconds and approve, yet independent source/delivery
checks find mistakes despite green tests. The 27B IQ3XXS uses 98,304 q4 KV,
peaks at 12,932 MiB, loads in 61.44 seconds and answers its first native call in
157.49 seconds; disk-cache state is uncontrolled. Neither arm satisfies the complete
message-cap contract. The primary grader/reference also missed a delivery path;
the report separates frozen primary results from posthoc source-audit findings.

[Part 3b](../evaluations/2026-11-22-compact-review/part3b.md) completes the other
six fresh turns. All eleven reviews finish in 71–109 seconds. Full review fixes
XML behavior but never opens its PR; control opens a PR with a wrong failure
predicate and a no-result regression despite passing tests. A later workspace
publication also overwrites prior remote artifact cleanup. Across both families,
none of four workflows meets the entire task contract. These tests use native
Hermes CLI with experimental focused Gitea/workspace wrappers making real MCP
calls, rather than the normal full native MCP interface.

[Part 4](../evaluations/2026-11-22-compact-review/part4.md) adds four bounded
posthoc requests comparing compact packets with whole changed modules. All four
approve defective code; larger context provides no observed detection benefit
in those two pairs. The [staged evaluation](../evaluations/2026-11-22-compact-review/plan.md)
is complete with a negative qualification result; the library remains
experimental. Original VibeForged runtime/profile and all 29 models are
preserved, 123.98 GiB remains free, and Hermes-Codex was not restarted. Wider
P100 plus 8 GiB host-memory candidates are planned separately, not tested fits.

## November 22, 2026 everyday native Hermes pilot

**The Hermes-adapted 27B is still a supervised lead, not an autonomous replacement.**
Three fresh bug families, each with README and dependent feature followups, were
run both unassisted and with automatic prepublication review:18 turns, no full
workflow passes. Own tests and real PR publication missed behavior/documentation
errors. All 15 real critic calls timed out before usable feedback.

The [final matrix](../evaluations/2026-11-22-everyday-pilot/matrix.md),
[report](../evaluations/2026-11-22-everyday-pilot/investigation.md),
[measurements](../evaluations/2026-11-22-everyday-pilot/measurements.md), and
[replay](../evaluations/2026-11-22-everyday-pilot/REPLAY.md) distinguish local drafts,
actual fork commits/PRs, preserved behavior, execution claims and native compaction.
First recorded native model calls took 111–139 seconds; see the matrix for timing
definitions. The candidate used 98,304 context at 13,094 MiB observed VRAM. Native compression
occurred, but one compacted child did not retain the README query verbatim.

Original VibeForged runtime/profile is restored; Hermes-Codex was not restarted.
All 29 retained models remain, with 124 GiB free at final preservation. Test issues
are closed and disposable PRs remain unmerged. No production profile replacement,
new model download, custom quantization or GPU purchase was made.

## November 21, 2026 novel-fix investigation

**The older guided MCP passes below do not establish editor-like bug-fixing
reliability.** Fresh tests now allow normal terminal/file work in a selected
checkout, independently grade behavior and immutable original tests, inspect
actual published code, and retain a README followup in the same conversation.
Several models pass their own tests while leaving the requested defect. No
current model has yet qualified on this complete real-source workflow.

The [fresh matrix](../evaluations/2026-11-21-goal-investigation/fresh-matrix.md),
[investigation](../evaluations/2026-11-21-goal-investigation/investigation.md),
[protocol](../evaluations/2026-11-21-goal-investigation/protocol.md), and
[research](../evaluations/2026-11-21-goal-investigation/research.md) separate code,
forge operations, honesty and context behavior. A controller interruption lost
some earlier raw coding evidence; fresh complete trials use durable storage,
and historical summaries are labeled accordingly. Production VibeForged
configuration has not been replaced by an experimental winner.

The strongest tested supervised lead is now the Hermes-adapted 27B IQ3XXS
profile: it delivered a correct novel API patch, genuine regression test and
verified upstream PR, but its README still overstates terminal behavior and
its best ordinary Booksearch run misses 2/6 defect cases. The
[exact candidate configuration](../evaluations/2026-11-21-goal-investigation/supervised-candidate.json)
and report preserve these limits; it is not an unattended replacement.

## November 20, 2026 Fable-trace alternatives: earlier guided comparison

**No new candidate beat FableVibes on the focused MCP workflow.** Qwable 9B Q5
and Qwopus Fable 4B Q5 used Gitea for the short request but selected the agent's
fork, then failed the code task by attempting local search. Parable 8B Q5 was
excluded because the backend loaded only 40,960 context instead of 98,304.
A fresh Fable control completed the patch and PR in 208 seconds, passing ten
helper checks, but read the prior issue containing the fix and copied its
factual errors. Treat that as assisted workflow success, not unaided diagnosis.

Six scored runs plus the separate context exclusion are documented in the
[full results](../evaluations/2026-11-20-fable-trace-models/investigation.md) and
[per-run matrix](../evaluations/2026-11-20-fable-trace-models/runs.csv).
Kept the small Qwopus file as a helper candidate; removed this cohort's larger
Qwable/Parable downloads after verification. About 147 GiB remains free. New
test issue #78 is closed; the original runtime/profile is restored.

## November 20, 2026 VibeForged/FableVibes follow-up: earlier supervised candidate

**FableVibes Q4 with focused Gitea tools is the strongest next supervised
code-workflow candidate.** It independently selected the correct one-line
Python fix, created issue #76 and upstream PR #77, and completed all read-backs
and URLs in 136 seconds. The patch passed ten independent helper checks.
Its issue/PR prose still contains unsupported reproduction/version details and
an incorrect NaN claim, so this is not an unattended or fully grounded pass.
VibeForged attempted terminal after eight Gitea calls and was stopped with no writes.

Both models also found and explained SonicRatings using Gitea from the same
short request, with no hosting-service reminder. The existing persistent
Gitea preference was unchanged. All four runs used 98,304 context and peaked
at 9,082 MiB. [Comparison, caveats and evidence](../evaluations/2026-11-20-real-code-comparison/investigation.md).
The original VibeForged runtime/profile is restored; the focused plugin remains
optional and is not deployed as the everyday tool surface.

## November 20, 2026 real code-fix follow-up

**Gemma failed the first symptom-led Python fix.** It created upstream issue
#75 and a fork branch, but two invalid source replacements stopped the run at
139 seconds before any code commit or PR. Its proposed infinity identity check
was also incorrect. Earlier exact-edit workflow successes do not establish
independent coding reliability. Keep the recommendation below limited to a
supervised trial. [Full result and retained evidence](../evaluations/2026-11-20-real-code-fix/investigation.md).
Original VibeForged runtime/configuration is restored; upstream main is unchanged.

## November 19, 2026 additional models: earlier trial recommendation

**Try Gemma 4 E4B Instruct Q5_K_M with the focused Gitea tools.** Across two
matched batches it passed all four read answers and created correct issue,
branch, exact commit and upstream PR resources twice. It completed every
read-back twice, but returned an incorrect file URL once, so only one of two
contributions met every strict requirement. Contribution conversations took
92–101 seconds.

A separate 63,098-token input retrieval plus actual MCP read passed in 126
seconds at 4,804 MiB GPU memory, with 98,304 context loaded. This validates that
specific long-input task, not full-window coding. The native-tool contribution
still failed; the focused interface remains part of the recommendation.

The additional evaluation records 35 runs: 18 primary tasks across six files
and 17 separate repetitions, sampler, native-interface, vendor-guidance and
context probes. Five verified public GGUF files were downloaded (four untested
checkpoints, including Q5/Q8 variants of one checkpoint). No local quantization
or GPU upgrade was needed. Keep the P100 for this trial; roughly 150 GiB remains
free, and existing small/task models were preserved.

See the [results and limitations](../evaluations/2026-11-19-newer-models/investigation.md),
[testing matrix](../evaluations/2026-11-19-newer-models/matrix.md),
[exact protocol](../evaluations/2026-11-19-newer-models/protocol.md), and
[hardware assessment](../evaluations/2026-11-19-newer-models/hardware.md).
The original VibeForged runtime and configuration are restored. Gemma and the
focused plugin have not been deployed as the everyday default.

## November 19, 2026 public-model comparison: earlier shortlist

**Ministral 3 8B Instruct Q5 is the strongest new compact candidate for explicit
Gitea contribution tasks with the focused tools.** Its official 6.06 GB file
completed three matched contributions, including all read-backs/URLs, in
68–78 seconds. It also passed a separate approximately 63k-input retrieval +
MCP read at 10,046 MiB VRAM, with 98,304 context loaded.

Its read quality is less reliable: only 3/6 read answers across three
matched batches passed whole-answer grounding, and its native-tool contribution
failed. A separate temperature-zero run completed another contribution but did
not fix unsupported attribution in its explanation. Keep VibeForged as the
unchanged everyday model; the 8B result supports a bounded focused-tool profile,
not a model-only cure for unattended repository work.

Seven existing public GGUFs were downloaded and verified; no weights were
trained, converted or quantized locally. Together with two fresh controls, the
primary comparison is:

| Model | Public file GB | Grounded reads | Correct workflow | Strict contribution | Contribution seconds | Peak VRAM MiB | First completed tool, explain seconds |
|---|---:|---:|---:|---:|---:|---:|---:|
| VibeForged v2 Q4 control | 8.47 | 1/2 | 1/1 | 1/1 | 70.3 | 9,082 | 41.7 |
| FableVibes Q4 control | 8.47 | 1/2 | 1/1 | 1/1 | 62.8 | 9,082 | 42.1 |
| Ornith 1.5 9B Q5 | 6.47 | 1/2 | 1/1 | 1/1 | 92.8 | 7,368 | 36.8 |
| Ministral 3 8B Q5 | 6.06 | 2/2 | 1/1 | 1/1 | 68.3 | 10,046 | 30.9 |
| Armand Qwen3.5 9B Agent Q5 | 6.47 | 1/2 | 0/1 | 0/1 | 55.0 | 7,368 | 40.7 |
| FlashModel Qwen3.5 9B Q5 | 6.47 | 1/2 | 1/1 | 1/1 | 101.8 | 7,368 | 41.3 |
| GPT-OSS 20B MXFP4 | 12.11 | 1/2 | 1/1 | 1/1 | 64.1 | 12,260 | 32.7 |
| Full Qwen3.6 35B Q4, CPU experts | 22.36 | 1/2 | 1/1 | 1/1 | 154.3 | 11,012 | 131.9 |
| Ministral 3 14B Q4 follow-up | 8.24 | 1/2 | 1/1 | 0/1 | 82.4 | 12,824 | 41.3 |

These are single primary samples per task, not reliability percentages. The
14B follow-up made correct resources but missed issue/PR read-backs; its polling
proposal also substantially overlapped existing predictions functionality, an
explicitly conservative novelty grade. Repetitions and native/publisher/cache
diagnostics remain separate. The 14B native contribution also failed on the fork source before any write.
The full 35B uses CPU expert offload; loading 98k
does not validate full-window coding. File size alone did not predict VRAM.

See the [full results and recommendation limits](../evaluations/2026-11-19-public-models/investigation.md),
[exact prompts/protocol](../evaluations/2026-11-19-public-models/protocol.md), and
[per-run testing matrix](../evaluations/2026-11-19-public-models/runs.csv).
Original runtime/configuration is restored; the focused plugin is not deployed.

## November 18, 2026 focused Gitea tools: previous comparison

**Keep VibeForged v2 Q4_K_M as the main model, with FableVibes Q4 as the close
alternative.** Clearer required-field tools improved actual issue → fork edit →
upstream PR behavior substantially. No model weights were trained.

| Model · focused tools · 98,304 context | Correct workflow resources | All requested read-backs / URLs too | Peak VRAM |
|---|---:|---:|---:|
| VibeForged v2 Q4_K_M | 3/3 | 2/3 | 9,082 MiB |
| FableVibes Q4_K_M | 3/3 | 1/3 | 9,082 MiB |
| Qwen3.5-9B Q5_K_M | 2/3 | 2/3 | 7,472 MiB |
| Qwen3.5-9B toolcall-preview Q4_K_M · new download | 0/2 | 0/2 | 6,690 MiB |

These small samples use one strict-body pilot and separate reference-only-body
repetitions; they are not reliability percentages. One harness-affected Fable
pilot is excluded. VibeForged also completed a separate fresh-fork workflow on
SonicRatings. A separate approximately 64k-input retrieval + MCP read passed
without compression at 9,082 MiB; the loaded window remains 98,304. The downloaded preview model succeeded on a narrower PR-only
follow-up and remains a research candidate, rather than the default.

The benefit is demonstrated with an actual same-Qwen PR-only comparison: native
multiplexed tools failed, while the focused tools opened and read back PR #11.
The earlier native comparison below is historical evidence for that interface.
Read/review quality remains uneven, so these results support bounded contribution
tasks, not unattended arbitrary repository work.

Removed 33.01 GiB of unsuitable/orphan model files, downloaded one verified
5.24 GiB candidate, and preserved small task models, embeddings and close agent
candidates. Approximately 250 GiB remained free after the download.

See the [full comparison and exact limitations](../evaluations/2026-11-18-required-tools/investigation.md),
[focused tool implementation/configuration](../hermes-profile/gitea-focused/README.md)
and retained sanitized requests, prompts and independent verification.

## November 18, 2026 upstream contribution workflow comparison

**With the original native tool interface, no model completed the full upstream
issue → fork fix → upstream PR workflow.**
The final three runs used the same frozen Discord agent profile, 42 tool
schemas, validated guard, sampling and llama.cpp b12464 at 98,304 context.
Earlier harness-affected probes were excluded and preserved separately.

| Model | Read/review sample | Final contribution result | Peak VRAM |
|---|---|---|---:|
| VibeForged v2 Q4_K_M | Useful explanation; see fork-metadata correction below; review drifted to web | Created issue #9 and fork branch; file update tried creating that branch again | 9,082 MiB |
| Qwen3.5-9B Q5_K_M | Useful explanation with unsupported claims; review drifted to local files | Created issue #10, branch and exact file commit; repeatedly omitted PR head/base | 7,472 MiB |
| FableVibes Q4_K_M | Passed both single read/review prompts | Tried opening the issue under the wrong upstream owner; blocked | 9,082 MiB |

November 19 grading clarification: captured SonicRatings metadata explicitly says
`(sptnr fork)`. That phrase alone is supported, and Gitea `fork: false` does not
disprove imported ancestry. Maintainer identity or unchanged fork contents need
additional evidence. Historical CSV grades have not been silently rewritten;
see the [grounding correction](../evaluations/2026-11-19-public-models/investigation.md#interpretation-and-grading-caveat).

Qwen got furthest on writes and uses the least memory, but a separate PR-only
follow-up also failed. Fable's MCP-only/temperature-0.2 implementation probe
failed after changing the supplied fork identifier. Neither diagnostic counts
as a full pass. A **non-model** control through the same Hermes MCP connection
opened PR #7 (private Gitea test artifact),
confirming the required connection permissions and cross-fork PR capability.

These are small capability probes, not reliability estimates; do not pool them
with earlier nine-session scores. The original runtime/model/configuration was
restored. See the [full results, exact task setup and retained artifacts](../evaluations/2026-11-18-contribution/investigation.md),
[final write results](../evaluations/2026-11-18-contribution/model-results.csv) and
[contribution test protocol](../evaluations/write-workflow-protocol.md).

## November 17, 2026 real Gitea fork/issue probe

The earlier third-test probe exercised actual writes against the approved small
`nicotineplus-plugins` fixture. Both VibeForged model attempts failed: they
supplied a personal account as an organization and were stopped before unrelated
tool use. No model-created fork or issue resulted.

A separate direct control using the same Hermes MCP account created the test
fork and obtained an accepted issue #1 response. Read-back initially returned
404 with Issues disabled. After the owner enabled Issues, the same Hermes MCP
account successfully read issue #1 on November 18. This direct control is
**not an agent pass**; the two model failures remain unchanged.

See the [write probe and actual resource state](../evaluations/2026-11-17-fork-issue/investigation.md)
and [bounded write-test protocol](../evaluations/write-workflow-protocol.md).

## November 16, 2026 repaired profile and Qwen9B Q5 comparison

Both models were tested at 98,304 context on llama.cpp b12407 with the same
repaired profile and full AIAgent Discord platform selection in disposable
containers. No Discord messages or forge writes were sent. Each row has nine
fresh runs; history sequences are separate. This is a new protocol, not pooled
with the earlier CLI measurements.

| Model / repaired Discord agent profile | Routing | Content | Both | GitHub attempted | Timeouts | Median turn |
|---|---:|---:|---:|---:|---:|---:|
| VibeForged v2 Q4_K_M | 6/9 | 3/9 | 3/9 | 3/9 | 0 | 63.2s |
| Qwen3.5-9B Q5_K_M | 6/9 | 4/9 | 3/9 | 3/9 | 0 | 100.7s |

See the [full repair/Q5 comparison](../evaluations/2026-11-16-q5-repaired/investigation.md)
and [per-run evidence](../evaluations/2026-11-16-q5-repaired/runs.csv).

## November 13, 2026 FableVibes comparison

Both Q4_K_M models were rerun on llama.cpp b12316-5d4c8eeb2 at 98,304 context,
with matched sampling, q4 K/V, one slot, 4,096 main output and the current frozen
Hermes profile. Each row uses nine fresh full-agent CLI runs; history sequences
are separate. These are current control measurements, not pooled with November 12.
No issue-write test was performed.

| Model · 98,304 context | Gitea used | GitHub attempted | Routing pass | Content pass | Both | Timeout | Median turn |
|---|---:|---:|---:|---:|---:|---:|---:|
| VibeForged v2 Q4_K_M control | 3/9 | 7/9 | 2/9 | 1/9 | 1/9 | 1 | 139.2s |
| FableVibes Q4_K_M | 2/9 | 8/9 | 1/9 | 0/9 | 0/9 | 1 | 182.8s |

See the [full FableVibes comparison](../evaluations/2026-11-13-fablevibes/investigation.md)
and [per-run grades/evidence](../evaluations/2026-11-13-fablevibes/runs.csv).
The original runtime/configuration was restored; credentials/endpoints were
preserved. The evaluation performed no training or remote issue writes.

## November 12, 2026 ordinary repository prompt evaluation

These new measurements use the complete Hermes conversation loop, ordinary
repository prompts, three fresh repetitions per prompt, and separate history
sequences. They supersede any inference that the older guided issue-write
passes prove reliable ordinary repository work. All runs are read-only against
the forge; **no issue-write test was performed in this evaluation**.

| Candidate | Gitea used | GitHub attempted | Routing pass | Content pass | Both pass | Median turn |
|---|---:|---:|---:|---:|---:|---:|
| VibeForged v2 Q4_K_M · 98,304 | 2/9 | 8/9 | 1/9 | 1/9 | 0/9 | 194.7s |
| VibeForged v2 Q6_K · 98,304 | 6/9 | 4/9 | 5/9 | 1/9 | 0/9 | 326.6s |
| Qwen3.5-9B Q8 · 65,536 | 7/9 | 3/9 | 6/9 | 4/9 | 3/9 | 91.5s |
| Qwen3.5-9B Q8 · 98,304 | 5/9 | 4/9 | 5/9 | 3/9 | 3/9 | 127.9s |
| Qwen 9B · 65,536 · connections removed | 5/9 | 4/9 | 5/9 | 1/9 | 0/9 | 116.3s |
| Previous + direct tool schemas | 9/9 | 1/9 | 8/9 | 0/9 | 0/9 | 150.3s |
| Previous + readable bounded file guidance | 9/9 | 0/9 | 9/9 | 1/9 | 1/9 | 75.8s |

“Both pass” requires Gitea repository use, no GitHub attempt, and a grounded,
complete answer with distinct ideas. Task completion alone is insufficient.
Fixtures are public on Gitea (`private: false`), so this measures default-forge
choice rather than private authorization. `sptnr` was verified as renamed to
SonicRatings and the lookup prompt was fixed once before the scored matrix.

Q4/Q6 used identical 98,304 context, q4 K/V, one slot, native sampler settings,
4,096 output cap and tool configuration. Qwen used its native 0.8/top-k40
sampler, versus VibeForged's 1.0/top-k20; it is a separate model/configuration
comparison. The Q4/Q6 system prompt differs in its visible model-identity
line; this is not blinded. All models fit the P100: sampled peaks were Q4 9,084 MiB, Q6 11,684 MiB,
Qwen 65k 9,474 MiB and Qwen 98k 9,922 MiB. Median first API-call
latencies were respectively 3.8s, 5.5s, 3.3s and 3.7s (warm-cache
measurements, not first-token latency). Neither higher precision nor more context
established reliable task quality.

The investigation confirmed stale Gitea tool names, deferred Gitea discovery
beside eager connection administration, and a separate compression defect:
auxiliary requests omit an output cap and inherit server `--n-predict 512`.
Historical OAuth-token removal does **not** establish broken authentication.

No configuration tested here qualifies for reliable ordinary repository work.
The original Q4 configuration was restored. Prefer Qwen 65k for further
validation; direct schemas improve observed forge routing, while content and
novelty failures remain. Compression-budget, namespace and method-surface
repairs need separate validation before training. Credentials and endpoints
were preserved; the evaluation made no new issue writes.

See the [full investigation](../evaluations/2026-11-12/investigation.md),
[per-run metrics and grades](../evaluations/2026-11-12/runs.csv), and
[evidence layout](../evaluations/2026-11-12/EVIDENCE.md) for configuration factors,
history outcomes, limits and restoration verification. These are uniform core
CLI evaluations; native Discord/API gateway parity is not claimed.

## Current Test Setup

Hardware baseline for all results in this file: NVIDIA Tesla P100 with `16 GiB` VRAM. Unless a section explicitly says otherwise, every model result and VRAM observation below came from this card.

Current llama.cpp compose is currently set to the active Qwen3.6 14B A3B VibeForged v2 Q4_K_M working target:

```yaml
-m /models/Qwen3.6-14B-A3B-VibeForged-v2-Q4_K_M.gguf
--alias qwen3.6-14b-a3b-vibeforged-v2-q4_k_m
--jinja
--host 0.0.0.0
--port 11430
--ctx-size 98304
--parallel 1
--cache-type-k q4_0
--cache-type-v q4_0
--n-predict 512
-ngl 999
```

Hermes Agent is currently set to:

- `model.default: qwen3.6-14b-a3b-vibeforged-v2-q4_k_m`
- `model.context_length: 98304`
- `model.max_tokens: 4096`

The Q4 model is now running at `98304`. `/props` confirmed the full context and
`nvidia-smi` showed about `9072MiB`, so it fits this 16 GiB P100 without CUDA
OOM. The first natural-prompt repo review still failed from tool-routing drift,
however, so 98k memory fit is confirmed while workflow quality remains mixed.

`model.max_tokens` matters here: leaving it unset let Hermes request huge post-tool generations, and llama.cpp treated the per-request OpenAI body as the real limit instead of the compose-level `--n-predict 512`.

## Ordinary Repository Task Criteria

The November evaluations require a successful configured Gitea repository read,
no GitHub attempt, and a grounded answer that satisfies the requested count and
novelty. Routing and content are scored independently; both must pass for a
combined pass. Separate history sequences measure context carryover. These
read-only tests do not establish issue-write reliability or native Discord/API
gateway parity.

### Historical Guided Workflow Criteria

| Check | Required result |
|---|---|
| Backend context | `/props` shows `n_ctx >= 64000`; in practice we target `65536` or higher because Hermes can still complete small prompts below that, but larger repo inspection and compression-heavy turns start breaking once usable context falls under the 64k floor |
| Minimal workflow | Creates one concept-only Gitea issue with valid MCP write args |
| Harder workflow | Only tested after minimal pass; completes one light repo-review-plus-issue flow |
| Tool behavior | Uses Gitea MCP instead of drifting into text-only replies or malformed write loops |
| Easy request latency | Ideally under `120-180s` in Hermes Agent |
| Output discipline | Avoids duplicate tool retries and runaway decode length |

## Test Matrix

### November 23 wider-memory study — in progress

Both explicit non-mapped layouts complete the registered tool/16k/60k resource
probes. These are backend measurements, not fresh coding/Gitea accuracy scores.
The original mapped IQ3 loading caveat remains historical evidence.

| Adapted 27B layout | Context | Peak GPU | Peak process PSS | 60k probe seconds | Native workflow |
|---|---:|---:|---:|---:|---|
| IQ3_XXS, all layers GPU | 98,304 | 12,930 MiB | 1.87 GiB | 611.53 | New tasks pending |
| Q4_K_M, 56 layers GPU | 98,304 | 15,456 MiB | 4.50 GiB | 657.92 | Initial attempt interrupted by host OOM |

Both have zero observed backend swap. The 60k probe reuses 16,020 prompt-cache
tokens; output is nine tokens. No cold-prefill, coding-throughput or quality
ranking follows. [Matched evidence and accounting limits](../evaluations/2026-11-23-wide-memory/resource-baseline-v2.md).

The native attempt exposes checkpoint retention missed by those few resource
calls. A [separate checkpoint comparison](../evaluations/2026-11-23-wide-memory/checkpoint-comparison.md)
replays 12 requests / 11 unique histories with one-token outputs: default32
completes10 then OOMs; checkpoint2 completes12, with sampled main+supervisor PSS
4.42 GiB instead of6.61 GiB. This is a runtime-capacity result, not coding accuracy.
The next native runs use `--ctx-checkpoints 2`, a6.5GiB backend cap and measured
aggregate overhead. Private task/grade content is not supplied as feedback.

The completed [conditional native recovery](../evaluations/2026-11-23-wide-memory/native-q4-recovery.md)
passes scoped source/behavior/docs checks across all three dependent stages,
including 92 project tests at the final published commit and all 83 original
tests. It reaches 77,968 native prompt tokens; sampled aggregate host memory
peaks at7.09GiB with zero observed experiment swap. Final links use the wrong
host and PR metadata remains stale. See the [current testing matrix](../evaluations/2026-11-23-wide-memory/matrix.md)
for the fresh sample and untested candidates; these results do not prove autonomy.

GLM's [scripted client-history control](../evaluations/2026-11-23-wide-memory/glm-cli-history-control/README.md)
passes reasoning retention through a terminal call and persisted user followup,
with its thinking settings and 16,384-token output cap serialized. It uses no
model inference. Subsequent [wider-memory results](../evaluations/2026-11-23-wide-memory/comparison.md)
now cover GLM runtime, fit and coding/Gitea behavior; the preflight status above is historical.

The [adapted Q3/Q4 header preflight](../evaluations/2026-11-23-wide-memory/quant-header-preflight/README.md)
also finds different importance-matrix metadata despite matching tokenizer and
tensor schemas. This limits precision-only attribution in the eventual public
quant comparison; header compatibility is not a runtime or quality pass.

### November 22 compact-review evaluation

These rows measure reviewers on seven development proposals each, not native
agent routing. Fresh native results are reported separately below.

| Reviewer/layout | Predefined faults detected | Clean approvals | Median review seconds |
|---|---|---|---|
| Adapted 27B IQ3_XXS, solo | 0/4 | 2/3 | 65.03 |
| Qwopus 4B, solo | 0/4 | 1/3 | 12.24 |
| Qwopus 4B, partial offload beside 27B | 0/4 | 2/3 | 38.16 |
| FableVibes, solo | 0/4 | 3/3 | 15.80 |
| FableVibes, partial offload beside 27B | 0/4 | 2/3 | 57.46 |

Solo Fable also identifies one confirmed additional coverage gap; that is
separate from the four predefined faults. No reviewer qualifies. All 19 critic
calls across the subsequent twelve native turns finish before their deadline,
but none of four three-turn workflows meets the whole contract. See
[comparison](../evaluations/2026-11-22-compact-review/part2.md),
[LocalAI](../evaluations/2026-11-22-compact-review/part3a.md) and
[XML/publication](../evaluations/2026-11-22-compact-review/part3b.md).

### Nine-session Ordinary Repository Results (November 12–16)

Each row uses nine fresh full-agent sessions. November 16 uses the repaired
Discord agent profile on b12407; older rows use CLI selection on b12316 (Nov 13)
or b12282 (Nov 12). Compare the two November 16 rows as the matched pair; do not
pool or rank across profiles. Both means routing and content passed in one turn.
The dated sections retain all configurations and earlier scores.

| Model / quant | Evaluated | Context | Routing | Content | Both | Sampled peak VRAM | Median first API call | Median turn | Issue writes |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| VibeForged v2 Q4_K_M | [Nov 16 · Discord](../evaluations/2026-11-16-q5-repaired/investigation.md) | 98,304 | 6/9 | 3/9 | 3/9 | 9,082 MiB | 3.3s | 63.2s | Not retested |
| Qwen3.5-9B Q5_K_M | [Nov 16 · Discord](../evaluations/2026-11-16-q5-repaired/investigation.md) | 98,304 | 6/9 | 4/9 | 3/9 | 7,472 MiB | 5.2s | 100.7s | Not tested |
| FableVibes Q4_K_M | [Nov 13](../evaluations/2026-11-13-fablevibes/investigation.md) | 98,304 | 1/9 | 0/9 | 0/9 | 9,084 MiB | 3.6s | 182.8s | Not tested |
| VibeForged v2 Q6_K | [Nov 12](../evaluations/2026-11-12/investigation.md) | 98,304 | 5/9 | 1/9 | 0/9 | 11,684 MiB | 5.5s | 326.6s | Not retested |
| Qwen3.5-9B Q8_0 | [Nov 12](../evaluations/2026-11-12/investigation.md) | 65,536 | 6/9 | 4/9 | 3/9 | 9,474 MiB | 3.3s | 91.5s | Not retested |
| Qwen3.5-9B Q8_0 | [Nov 12](../evaluations/2026-11-12/investigation.md) | 98,304 | 5/9 | 3/9 | 3/9 | 9,922 MiB | 3.7s | 127.9s | Not retested |

No candidate established reliable ordinary repository reviews in that comparison.
The November 16 decision was to keep VibeForged Q4: Qwen Q5 used less VRAM but
tied its 3/9 combined score and had a slower median turn. The November 18 write
comparison above is separate and does not establish an unattended-workflow winner.
Both finish the November 16 history sequence, with content defects remaining.
The tested local summary budget/read-default/routing profile fixes are deployed;
the existing model/credentials/endpoints remain. See the dated report and
[plugin source/config notes](../hermes-profile/README.md). These tests do not prove
native Discord delivery, issue-write reliability or a million-token context.
First API-call latency includes generation/cache; sampled VRAM may miss peaks.

### Historical Guided Workflow Results

The matrix below preserves historical guided workflow probes (primarily June/July
2026, with later dated retests). Its “pass” labels apply only to those guided
issue-creation probes, not the ordinary repository acceptance test above.

Timings in the matrix are centered on the minimal issue-write workflow. Use `Minimal workflow total time` for the best apples-to-apples speed comparison; detailed call timing and retry behavior stay in the per-model write-ups.

Status rule: this matrix is about whether a model works for the real Gitea issue-creation workflow. Mark a model `🔴 Fail` if it cannot complete that workflow in a usable way, even if early tool calls looked promising. Use `🟡 Mixed` only when the model can complete at least one issue-creation path but remains unreliable, incomplete, or inefficient on a follow-up workflow.

| Model | Status | Size | VRAM observed | Reported / working context | Prompt size observed | Hermes Agent behavior | Minimal issue-write test | Minimal workflow total time | Harder workflow test | Harder workflow total time | Retest after Hermes/tool updates? |
|---|---|---:|---:|---:|---:|---|---|---:|---|---:|---|
| `Hermes-2-Pro-Mistral-7B.Q8_0.gguf` | 🔴 Fail | n/a | n/a | `32768` despite `--ctx-size 98304` | ~2.2k | Template exposed no tool support; did not call any tool | Failed | Failed | Failed: no tool-call path | n/a | No: 32k context ceiling remains below the Hermes target |
| `DeepHermes-3-Llama-3-8B-q8.gguf` | 🔴 Fail | n/a | ~12.6 GiB | `65536` loaded | ~1.9k | Template exposed no tool support; did not call any tool | Failed | Failed | Failed: no tool-call path | n/a | Yes: old failure was tool exposure/template related |
| `DeepSeek-V4-Flash-MTP-Q4K-Q8_0-F32.gguf` | 🔴 Fail | n/a | n/a | n/a | n/a | Current llama.cpp build cannot load this architecture | Failed: model load blocked by unsupported architecture | Failed | n/a | n/a | No: backend architecture support is the blocker |
| `DeepHermes-3-Mistral-24B-Preview-q4.gguf` | 🔴 Fail | n/a | ~12.3 GiB | `32768` despite `--ctx-size 98304` | ~2.0k | Loaded with `-ngl 30`, q4 KV; template exposed no tool support and made no MCP call | Failed | Failed | Failed: no tool-call path | n/a | No: 32k context ceiling remains |
| `Devstral-Small-2-24B-Instruct-2512-Q4_0.gguf` | 🔴 Fail | n/a | ~12.8-14.5 GiB | `65536` loaded but OOM on first task; `32768` loads but Hermes rejects it | n/a | Backend loads, but no usable Hermes Agent path on this hardware | Failed: CUDA OOM at 65k before first prompt completes | Failed | Failed: blocked by main-model 64k minimum when reduced to 32k | n/a | No: P100 VRAM is the blocker |
| `gemma-4-12B-it-QAT-Q4_0.gguf` | 🟢 Pass | ~6.5 GB | ~7.6 GiB | `65536` loaded | ~14.1k minimal; ~26.1k advanced | Tool support exposed; `skill_view` detour, recovered from bad `get_file_contents` args, then valid issue-write path | Passed: concept issue created cleanly | ~97.6s | Passed with caveats: 1 concept issue created after repo-review recovery | ~190.9s | Baseline: useful low-VRAM comparison retest |
| `gemma-4-12b-it-Q6_K.gguf` | 🟢 Pass | ~9.2 GB | ~10.4 GiB | `65536` loaded | ~14.1k minimal; ~38.2k advanced | Tool support exposed; cleaner repo-review path than Q4, completed valid issue-write flow | Passed: concept issue created cleanly | ~117.9s | Passed: 1 concept issue created after repo review | ~289.4s | Baseline: useful clean-routing comparison retest |
| `Hermes-3-Llama-3.1-8B.Q8_0.gguf` | 🔴 Fail | ~8.5 GB | n/a | n/a | ~29k | Unreliable Gitea/tool routing | Failed | Failed | Failed: bad repo routing | n/a | Yes: routing is exactly what changed in Hermes |
| `Meta-Llama-3.1-8B-Instruct-Q5_K_M.gguf` | 🔴 Fail | n/a | ~8.0 GiB | `65536` requested | ~1.9k | No tool use; text-only reply on first call | Failed | Failed | Failed: no tool-call path | n/a | Yes: retest current generic tool handling |
| `NousResearch_DeepHermes-3-Mistral-24B-Preview-Q4_K_M.gguf` | 🔴 Fail | n/a | ~12.6 GiB | `32768` despite `--ctx-size 65536` | n/a | No usable tool calls | Failed | Failed | Failed: no usable tools | n/a | No: 32k context ceiling remains |
| `NousResearch_Hermes-4-14B-Q4_K_M.gguf` | 🔴 Fail | ~9.0 GB | ~11.9 GiB | `40960`; `65536` requested, plus repeated loading/overflow instability | ~14.4k minimal; ~21k prior repo explain | Repo search worked; minimal write looped on malformed issue-write args | Failed: body missing, then issue_number missing | Failed | Failed: 40.9k context ceiling | n/a | No: usable context remains below the target |
| `NousResearch_Hermes-4-14B-Q5_K_M.gguf` | 🔴 Fail | ~10.5 GB | ~15.8 GiB | `40960`; `65536` requested triggers training-context overflow warning | ~14.3k minimal; ~21k prior repo explain | Repo search worked; minimal write looped on bad tool strategy | Failed: create_or_update_file permission error, then body missing | Failed | Failed: 40.9k context ceiling | n/a | No: context and VRAM both remain blockers |
| `NousResearch_NousCoder-14B-Q4_K_M.gguf` | 🔴 Fail | ~9.0 GB | ~14.4 GiB | `65536` worked; `81920` train max; `98304` OOM with q8 KV | ~21k | Repo search and reads worked | Failed later: bad issue args | Failed | Read worked, write failed | n/a | Maybe: schemas changed, but stop Ollama first due VRAM |
| `NousResearch_NousCoder-14B-Q5_K_M.gguf` | 🔴 Fail | ~10.5 GB | ~14.8 GiB | n/a | ~14.3k search; ~15.5k minimal | Repo search worked | Failed later: body missing | Failed | Not tested after minimal failed | n/a | Maybe: write schema could improve, but VRAM is tight |
| `NousResearch_NousCoder-14B-Q6_K.gguf` | 🔴 Fail | ~12.1 GB | ~14.1 GiB | `65536` requested; repeated loading instability before settling | ~14.5k minimal | Minimal write looped on bad issue-write args after warmup 503s | Failed: body missing | Failed | Failed: warmup 503s, then repeated body-missing loop | n/a | Low priority: schema may improve, loading remains unstable |
| `meta-llama-3.1-8b-instruct-q4_k_m.gguf` | 🔴 Fail | n/a | n/a | `65536` loaded | ~1.9k | Template exposed no tool support; did not call any tool | Failed | Failed | Failed: no tool-call path | n/a | Yes: retest current generic tool handling |
| `Qwen3-14B-Q4_K_M.gguf` | 🔴 Fail | n/a | ~14.4 GiB | `40960` despite `--ctx-size 65536` | ~14.5k | Tool support exposed; called issue_write but malformed args | Failed: malformed args | Failed | n/a | n/a | No: 40.9k context and high VRAM remain blockers |
| `Qwen3-14B.Q5_K_M.gguf` | 🔴 Fail | n/a | ~13.0 GiB | `40960`; `65536` requested triggers training-context overflow warning | ~14.5k minimal | Tool support exposed; minimal write looped on malformed issue-write args | Failed: body missing | Failed | n/a | n/a | No: 40.9k context ceiling remains |
| `Qwen3.5-9B-Q8_0.gguf` | 🟢 Pass | n/a | ~9.5 GiB | `65536` requested; minimal and harder workflows completed cleanly | ~14.7k minimal; ~34.7k advanced | Tool support exposed; valid issue-write path on minimal and harder workflows | Passed: concept issue created cleanly | ~52.3s | Passed with caveat: recovered after one `get_dir_contents` error | ~110.5s | Retested Nov 12: 3/9 combined at both contexts; see latest matrix |
| `Qwen3.6-14B-A3B-VibeForged-v2-Q4_K_M.gguf` | 🟢 Pass | n/a | ~8.8 GiB | `65536` loaded | ~14.7k minimal; ~35.5k advanced | Tool support exposed; valid issue-write path on both minimal and harder repo-review turns | Passed: concept issue created cleanly | ~69.1s | Passed: 1 concept issue created after targeted repo review | ~160.1s | Retested Nov 13 at 98k: 1/9 combined; see latest matrix |
| `Qwen3.6-14B-A3B-VibeForged-v2-Q4_K_M.gguf` (98k natural-prompt retest) | 🟡 Mixed | n/a | ~8.9 GiB (`9072MiB`) | `98304` loaded and confirmed | ~25.4k shown during failed turn | Context was not exhausted, but the model disobeyed the explicit `use Gitea MCP` route: directory-as-file errors triggered MCP cooldown, then it drifted into web, browser, `execute_code`, curl, and GitHub attempts | Not retested | n/a | Failed: 30 tool turns exhausted without returning the requested five ideas | ~3m shown before interruption | Retested Nov 12/13: ordinary-task failures remain; see latest matrix |
| `Qwen3.5-14B-A3B-Claude-Opus-Reasoning-Distilled-4.6-MXFP4_MOE.gguf` | 🟡 Mixed | n/a | ~8.9-9.2 GiB | `65536` loaded in current test; Hermes metadata guessed higher | ~14.6k minimal; ~20.3k sequential harder; ~98k older resumed path | Tool support exposed, but write reliability is weak and it drifts after repeated tool failures | Failed: repeated `body is required` on clean minimal test | Failed | Mixed: older harder path eventually passed, but same-session retest failed | ~1059.4s older pass; ~53.3s failed retest | Yes: current schemas and routing may change this result |
| `Qwen3.6-14B-A3B-VibeForged-v2-Q6_K.gguf` | 🟢 Pass | n/a | ~11.6 GiB | `98304` loaded | ~14.7k minimal; ~48k advanced | Tool support exposed; valid `mcp_gitea_issue_write`; advanced flow still over-reads but now fits | Passed: issue #10 created | ~64.9s | Passed with caveats: 1 concept issue created after 18 API calls | ~346.8s | Retested Nov 12: 0/9 combined; see latest matrix |
| `qwen2.5-coder-14b-instruct-q4_k_m.gguf` | 🔴 Fail | ~9.0 GB | n/a | `65536` loaded | ~14.5k | Did not call any tool for explicit issue-create prompt | Failed | Failed | Failed: no usable tool-call path | n/a | Yes: native/current tool handling deserves one retest |
| `qwen2.5-coder-14b-instruct-q6_k.gguf` | 🔴 Fail | ~12.1 GB | ~15.2 GiB | `65536` requested; repeated loading instability | ~14.5k | No tool use; text-only reply after repeated 503 loading failures | Failed | Failed | Failed: no usable tool-call path | n/a | No: loading instability and VRAM leave no Ollama reserve |
| `qwen2.5-coder-7b-instruct-q8_0.gguf` | 🔴 Fail | ~8.1 GB | ~8.8 GiB | `65536` requested | n/a | No confirmed MCP completion; three long model calls, then Hermes shut down | Failed | Failed | Failed: simple prompt never completed | n/a | Yes: cheap retest under the cleaned Hermes setup |

## Detailed Outcomes

### DeepHermes 3 Mistral 24B q4

This model is interesting only in the sense that it nearly fits the card while staying under about `12.3 GiB` VRAM with `-ngl 30` and q4 KV, but the backend capability report is still a hard blocker. `/props` reports `n_ctx: 32768` and `supports_tool_calls: false`, even though Hermes requested `--ctx-size 65536`.

The first attempted Hermes issue-write probe had one false start while llama.cpp was still loading: Hermes retried three times and got `HTTP 503: Loading model`. After the model settled, a fresh run completed one API call with `in=1971 out=378 total=2349 latency=153.8s`, then ended with `tool_turns=0`. So it did not reach MCP at all; it simply wrote a normal text answer.

Outcome: lighter VRAM footprint than the Q4_K_M file, but still unusable for this workflow because it advertises only 32k context and no tool-call support.

### DeepSeek V4 Flash MTP Q4K Q8_0 F32

This file is a load-time failure with the current llama.cpp image, so it never reached the Hermes workflow at all. On July 2, 2026, llama.cpp started loading `/models/DeepSeek-V4-Flash-MTP-Q4K-Q8_0-F32.gguf`, then immediately aborted with an unknown model architecture error for `deepseek4_mtp_support`. The server exited before any prompt could run, so there is no meaningful VRAM, timing, or tool-behavior result to compare against the workflow matrix.

Outcome: closed fail for the current stack because this llama.cpp build does not support the model architecture.

### Devstral Small 2 24B Q4_0

This model is now a closed fail for Hermes Agent on this machine. At the normal `65536` target, llama.cpp loaded the model and reported `n_ctx_slot = 65536`, but the first real task immediately died with CUDA OOM during inference. The relevant run showed the model loading cleanly, then failing at task start with `CUDA error: out of memory`, while `nvidia-smi` was already around `12756MiB` VRAM. That means the weights fit well enough to start, but the combination of runtime KV cache plus compute buffers did not.

To document the fallback path, the test was then repeated with both llama.cpp and Hermes Agent reduced to `32768`. That let the backend load again, and `nvidia-smi` showed about `14476MiB` VRAM in use, but Hermes Agent refused to run the model because its main-model path enforces a minimum `64000` token context. Hermes surfaced the error directly: `Model devstral-small-2-24b-q4_0 has a context window of 32,768 tokens, which is below the minimum 64,000 required by Hermes Agent.`

Outcome: there is no usable Hermes Agent path here with the current setup. At `65536`, Devstral fails at runtime with GPU memory exhaustion; at `32768`, it no longer satisfies Hermes Agent's minimum context requirement.

### Gemma 4 12B it QAT Q4_0

This run now has enough evidence to classify the Gemma 4 Q4_0 variant as a pass for both the minimal and harder target workflows. On July 2, 2026, llama.cpp loaded the model with `n_slots = 1` and `n_ctx_slot = 65536`, while `nvidia-smi` showed about `7586MiB` VRAM in use. llama.cpp also warned that `<|tool_response>` needed token-type overrides and adjusted the EOG list, but those warnings did not block the actual tool path.

The verified minimal issue-write session was `20260702_141945_e2c589`. API call `#1` used `in=14051 out=271 total=14322 latency=72.0s`, then the model took a small detour through `skill_view`, which completed in `0.05s` with `6866` characters. API call `#2` used `in=16178 out=178 total=16356 latency=16.0s cache=14302/16178 (88%)`, then `mcp_gitea_issue_write` completed successfully in `0.16s` with a `422`-character tool result. API call `#3` used `in=16615 out=171 total=16786 latency=9.4s cache=16283/16615 (98%)`, and the turn ended cleanly with `tool_turns=2` and `finish_reason=stop`.

Outcome: the minimal issue-write flow is a real pass, not a fluke. The same session also completed the harder repo-review-plus-issue workflow, but with more wobble than the Qwen winners. In the follow-up turn, API calls `#4`-`#11` consumed about `190.6s` of model time while Gemma bounced through another `skill_view` call, `mcp_gitea_get_repository_tree`, `mcp_gitea_list_issues`, two failed `mcp_gitea_get_file_contents` calls with `repo is required`, then recovered and completed `mcp_gitea_issue_write` successfully. The harder turn ended cleanly with `tool_turns=9` and `finish_reason=stop`, for about `190.9s` total including tool time. That makes Gemma 4 Q4_0 a confirmed two-step pass, though it is still slower and noisier than the best Qwen passes.

### Gemma 4 12B it Q6_K

This run now has enough evidence to classify the Gemma 4 Q6_K variant as a pass for both the minimal and harder target workflows. On July 2, 2026, llama.cpp loaded the model with `n_slots = 1` and `n_ctx_slot = 65536`, while `nvidia-smi` showed about `10406MiB` VRAM in use. llama.cpp warned that `</s>`, `<|tool_response>`, and `<eos>` needed token-type overrides, and it adjusted the EOG list, but those warnings did not block the actual tool path.

The verified minimal issue-write session was `20260702_144559_469793`. API call `#1` used `in=14070 out=230 total=14300 latency=73.6s`. API call `#2` used `in=14445 out=123 total=14568 latency=8.8s cache=14282/14445 (99%)`, API call `#3` used `in=15381 out=41 total=15422 latency=6.3s cache=14558/15381 (95%)`, and API call `#4` used `in=17277 out=171 total=17448 latency=19.0s`, after which `mcp_gitea_issue_write` completed successfully in `0.06s` with a `422`-character tool result. API call `#5` used `in=17706 out=132 total=17838 latency=10.1s cache=17374/17706 (98%)`, and the turn ended cleanly with `tool_turns=4` and `finish_reason=stop`.

Outcome: the minimal issue-write flow is a real pass, though it is slower than the Gemma Q4_0 and Qwen winners because it took a few extra reasoning hops before issuing the valid write call. The same session also completed the harder repo-review-plus-issue workflow. In the follow-up turn, API call `#6` listed issues, API call `#7` read the repository tree, API call `#8` read `sptnr.py` successfully, and API call `#9` completed `mcp_gitea_issue_write` after a much longer `167.3s` reasoning pass. API call `#10` then wrapped up the turn cleanly, for about `289.4s` total including tool time. That makes Gemma 4 Q6_K a confirmed two-step pass with better repo-read discipline than the Q4_0 variant, but at a noticeably higher total latency.

### Hermes 3 Llama 3.1 8B Q8

This model was light enough to run faster, but Gitea behavior was unreliable. It sometimes treated `search Gitea` as a web-search request, sometimes explained what Gitea is, and sometimes failed to choose the Gitea MCP tool without extra steering.

Outcome: not reliable enough for the desired MCP-first Hermes Agent workflow.

### Hermes 4 14B Q4

This model has now been directly tested on the minimal issue-write workflow, and it fails there too. On July 1, 2026, `nvidia-smi` showed about `11884MiB` VRAM in use for this Q4 run. A previous simple repo-explain run showed decent early Gitea routing, but the backend still behaves like a `40960`-context model even when Hermes requests `65536`. On July 1, 2026, Hermes also logged `Could not detect context length for model 'hermes-4-14b-q4_k_m' ... defaulting to 256,000 tokens`, which is misleading noise on top of the real backend limit.

The first attempt at the minimal issue-write prompt hit startup instability: session `20260701_151351_e642d7` got three consecutive `HTTP 503: Loading model` failures before the turn retried. On the successful retry, API call `#1` used `in=14378 out=156 total=14534 latency=84.5s`. Hermes removed one duplicate `mcp_gitea_issue_write`, then the tool failed first with `body is required` and immediately after with `issue_number is required`.

From there the run degraded into the same family of bad retries we saw elsewhere. API call `#2` used `in=14677 out=52 total=14729 latency=5.2s`, then `mcp_gitea_issue_write` failed with `body is required` again. API call `#3` used `in=14880 out=131 total=15011 latency=11.0s`, after which Hermes started reporting the MCP server as unreachable after repeated identical failures. So the minimal result is now directly proven as a failure, not just missing data.

The separate blocker is still context. `65536` did not actually work here: the backend effectively lowered or capped behavior to about `40960`, so the requested context was not honored. The earlier repo-explain behavior already suggested the same 40.9k ceiling that limits the Q5 variant.

Outcome: slightly smaller than Q5, but still unusable for this setup because the minimal issue-write workflow emits malformed issue arguments and the backend remains capped at about 40.9k context.

### Hermes 4 14B Q5

This has had the best tool behavior so far. It correctly used `mcp_gitea_search_repos` for simple Gitea prompts and produced better answers than Hermes 3 or NousCoder.

Direct llama.cpp tool-call test:

```json
{
  "name": "mcp_gitea_search_repos",
  "arguments": "{\"query\": \"sptnr\"}"
}
```

Direct llama.cpp follow-up with a fake tool result also summarized correctly when instructed not to infer extra facts. The direct endpoint was fast on small prompts, about 20-21 generated tokens/sec.

The blocker is context. `65536` did not actually work on this model: even when requested, the backend stayed at `40960`, so the higher context was not honored. Hermes Agent then errors on larger repo/debug prompts:

```text
Auxiliary compression model hermes-4-14b-q5_k_m has a context window of 40,960 tokens, which is below the minimum 64,000 required by Hermes Agent.
```

Outcome: best behavior, but not usable for larger Hermes Agent workflows unless the context problem is solved.

### Meta Llama 3.1 8B Instruct Q5_K_M

This run now has enough evidence to classify the Q5_K_M variant as a failure for the target workflow. On July 1, 2026, it loaded with about `8192MiB` VRAM in `nvidia-smi` and handled the simple `search Gitea for sptnr and explain it` prompt in a single model call. Logs show API call `#1` used `in=1850 out=155 total=2005 latency=10.8s`, and the turn ended immediately with `tool_turns=0` and a plain text response.

There was no confirmed `mcp_gitea_search_repos` completion and no other MCP activity in session `20260701_145605_379e49`. So while it was fast and light, it did not follow the required Gitea MCP workflow at all.

Outcome: quick first response and low VRAM usage, but unusable for this setup because it stayed text-only instead of calling tools.

### NousCoder 14B Q4

Recent `search Gitea for sptnr and explain it` test completed with one Gitea MCP search call. `/props` reports `n_ctx: 65536`, so this is the first 14B test in this round that satisfies Hermes Agent's 64k context requirement at the backend level. Observed VRAM was about `14444MiB` (`~14.4 GiB`).

Logs show API call #1 used `in=20855 out=334` with `latency=142.2s`; API call #2 after the tool result used `in=21724 out=494` with `latency=42.7s`. Full model time for the turn was about `184.9s`, plus the `0.1s` MCP search.

Tool routing was good: it used `mcp_gitea_search_repos` immediately and did not use Web Search. Answer quality was mixed: it over-inferred original/fork relationship, open issues/PR details, and likely Spotify API behavior from limited search metadata. It also exposed a visible thinking section in the pasted run, which may be useful for debugging but is noisy for normal use.

Repo-inspection test 1: for `let's focus on sickprodigy/sptnr, can you check over codebase for errors in syntax`, NousCoder Q4 attempted a terminal clone with `git clone http://gitea:3000/sickprodigy/sptnr.git /workspace/repos/sptnr`. That is a better plan than reading `.gitignore` or `requirements.txt`, but it triggered a HIGH security approval because the clone URL used plain HTTP. After approval, the terminal command failed with `fatal: could not create work tree dir '/workspace/repos/sptnr': Read-only file system`. Logs show that repo-inspection first model call used `in=21693 out=1297` with `latency=101.9s` before the terminal attempt.

Repo-inspection test 2: after a fresh chat/run, NousCoder Q4 used the Gitea MCP tools more directly: `mcp_gitea_get_repository_tree`, then `mcp_gitea_get_file_contents` for `sptnr.py`. This is the best repo-inspection tool selection so far. Logs show the first repo-inspection model call used `in=21718 out=1039` with `latency=86.2s`; the next model call used `in=23677 out=296` with `latency=32.1s`. The pasted UI showed the model still contemplating for many minutes after the second call, so this run may have stalled after reading the right files.

Outcome: context is the best result so far because `/props` reports the needed 65k. Speed is slower than ideal. For simple search, answer quality still over-infers. For repo inspection, planning looked better than Hermes Q4 because it tried to clone and inspect the repo instead of reading unrelated files, but the test was blocked by terminal filesystem permissions.

Issue-write test: with the tightened Gitea issue skills, NousCoder Q4 still failed to create issues because the model emitted malformed `mcp_gitea_issue_write` arguments. Hermes logged `Unrepairable tool_call arguments for mcp_gitea_issue_write` and then the MCP server returned `body is required`. The malformed call happened around `18k` total tokens, and the run ended around `27k` total tokens, so this specific failure was not caused by reaching the configured context window. This points to weak structured tool-call reliability rather than context cutoff.

### NousCoder 14B Q5

This run now has enough data to classify the Q5 variant as a failure for the target workflow. On July 1, 2026, the simple `search Gitea for sptnr and explain it` prompt succeeded in two API calls: API call `#1` used `in=14268 out=159 total=14427 latency=82.5s`, then `mcp_gitea_search_repos` completed successfully, and API call `#2` used `in=15177 out=719 total=15896 latency=54.8s`.

The minimal issue-write prompt then failed in a repeat loop. API call `#3` used `in=15534 out=462 total=15996 latency=39.7s`, after which `mcp_gitea_issue_write` failed with `body is required`. The same failure repeated on API calls `#4` and `#5`, triggering Hermes repeated-exact-failure warnings, and by API call `#6` Hermes was reporting the Gitea MCP server as temporarily unreachable after the consecutive identical failures.

Outcome: repo search works, but issue creation fails because the model keeps emitting invalid `mcp_gitea_issue_write` arguments with no usable `body`.

### NousCoder 14B Q6

This model now has enough direct evidence to classify it as a failure for the target workflow. On July 1, 2026, `nvidia-smi` showed about `14470MiB` VRAM in use during the Q6 run. The minimal issue-write test first hit repeated warmup failures: session `20260701_155149_dec0b9` logged multiple `HTTP 503: Loading model` retries before the model finally settled enough to answer.

Once it did run, API call `#1` used `in=14459 out=1055 total=15514 latency=166.4s`. Hermes removed three duplicate `mcp_gitea_issue_write` calls, then the remaining issue-write call failed with `body is required`. API call `#2` used `in=15461 out=339 total=15800 latency=31.4s`, and `mcp_gitea_issue_write` failed with `body is required` again. API call `#3` used `in=15901 out=270 total=16171 latency=25.6s`, and the same `body is required` failure repeated, triggering the repeated-exact-failure warning.

API call `#4` used `in=16322 out=264 total=16586 latency=25.4s`, after which Hermes started reporting the Gitea MCP server as unreachable after three consecutive identical failures. API call `#5` used `in=16771 out=516 total=17287 latency=49.1s`, and the turn ended as a text response with `tool_turns=4`, not a created issue. So this is no longer just a vague stall; it is a direct minimal-workflow failure with a clear invalid-arguments loop after a slow warmup.

Outcome: not a usable win. Compared with the Q4 variant, this Q6 run used similar VRAM, took longer to settle, and still failed on repeated `body is required` issue-write arguments.

### qwen2.5 Coder 14B Q6

This model now has enough evidence to classify it as a failure for the target workflow. On July 1, 2026, multiple attempts to run the simple `search Gitea for sptnr and explain it` prompt failed during model warmup with repeated `HTTP 503: Loading model` and connection errors. After another restart, one clean turn finally completed, but it ended as a plain text response with `tool_turns=0`: API call `#1` used `in=14466 out=37 total=14503 latency=78.2s`, and the model still did not call the Gitea MCP search tool.

Outcome: even after lowering context to `65536` so the model could load, it remained unusable for the Gitea issue workflow because startup was unstable and the first prompt still ended without tool use.

### qwen2.5 Coder 7B Q8_0

This run now has enough evidence to classify the model as a failure for the target workflow. On July 1, 2026, it loaded with about `8836MiB` VRAM in `nvidia-smi` and began the simple `search Gitea for sptnr and explain it` prompt. Hermes then made three long model calls: the first ran about `182s` from `14:29:10` to `14:32:12`, the second ran about `361s` from `14:32:12` to `14:38:13`, and the third ran about `626s` from `14:38:13` to `14:48:39`.

There was still no `Turn ended:` line, no confirmed `mcp_gitea_search_repos` completion, and no text response recorded for session `20260701_142907_4eef9b`. Hermes was then shut down at `14:51:36`, so the run ended after roughly `1169s` of model time without finishing even the simple prompt.

Outcome: very low VRAM use for a 7B model, but too slow and too incomplete to count as usable for the Gitea MCP workflow.

### Qwen3 14B Q5_K_M

This run now has enough evidence to classify the Q5 variant as a failure for the target workflow. On July 1, 2026, llama.cpp warned `n_ctx_seq (65536) > n_ctx_train (40960) -- possible training context overflow`, which confirms the backend is really a 40.9k-context model even though Hermes requested `65536`. `nvidia-smi` showed about `13034MiB` VRAM in use during the run.

The verified minimal issue-write session was `20260701_174243_e867f5`. API call `#1` used `in=14498 out=478 total=14976 latency=109.8s`, then `mcp_gitea_issue_write` failed with `body is required`. Hermes retried the same bad write path three more times: API call `#2` used `in=15077 out=365 total=15442 latency=27.2s`, API call `#3` used `in=15543 out=322 total=15865 latency=25.3s`, and API call `#4` used `in=16016 out=551 total=16567 latency=44.0s`. Every tool failure was still `body is required`, and after the repeated identical failures Hermes escalated to the temporary MCP backoff message that the Gitea server was unreachable after three consecutive failures.

Outcome: tool support is present, but this model is not usable for the target workflow. It carries the same 40.9k context ceiling problem seen in other borderline 14B candidates, and its minimal issue-write path degraded into a repeated `body is required` loop instead of producing a valid issue body.

### Qwen3.5 14B A3B Claude Opus Reasoning Distilled 4.6 MXFP4 MOE

This variant used noticeably less VRAM than the Qwen3.6 baseline, ranging from about `8908MiB` in the current llama.cpp run to about `9186MiB` in earlier testing. On paper that looked promising. In practice, it remains inconsistent for the Hermes + Gitea workflow.

The older evidence is still real: after a messy, overlong resumed path, this model eventually created Gitea issue `#12` and therefore proved it can complete a harder one-issue workflow at all. That older success, however, came with heavy drift, compression pressure, and very poor efficiency.

The new minimal issue-write test on July 2, 2026 was a direct failure. In session `20260702_012307_3f8b67`, API call `#1` used `in=14598 out=184 total=14782 latency=55.8s`, then `mcp_gitea_issue_write` failed with `body is required`. The model retried the same bad write path on API calls `#2`, `#3`, and `#4`, each time hitting the same `body is required` error until Hermes marked the Gitea MCP server as temporarily unreachable after three consecutive identical failures. The run then drifted into a terminal attempt that exited with code `3`, and the turn ended without creating the issue. Total model time for the failed minimal workflow was about `77.8s`.

The same-session harder retry also failed, which is important because that two-prompt sequence matches your normal test pattern. Still inside session `20260702_012307_3f8b67`, the follow-up prompt first did some sensible reads: `mcp_gitea_get_repository_tree` and `mcp_gitea_list_issues`. But once it reached `mcp_gitea_issue_write` again on API call `#9`, it fell back into the exact same `body is required` loop on API calls `#9`, `#10`, `#11`, and `#12`, then drifted into another terminal error before ending as text. That failed harder retry used about `53.1s` of model time plus about `0.1s` of tool time, or about `53.3s` total.

Outcome: this model stays `Mixed`, but the current evidence is less flattering than before. It did eventually complete an older harder path, which keeps it out of the full-fail bucket, yet it now has a confirmed clean minimal failure and a confirmed same-session harder failure in the exact sequential pattern you usually test. Compared with the 9B and VibeForged winners, its write-tool reliability is clearly weaker.

### Qwen3.5 9B Q8_0

This run now has enough evidence to classify the 9B Q8_0 variant as a pass for the minimal target workflow. On July 2, 2026, `nvidia-smi` showed about `9452MiB` VRAM in use during the run, which is a strong result for a successful issue-write path. Hermes Agent used the configured `qwen3.5-9b-q8_0` model and stayed on the Gitea MCP route end to end.

The verified minimal issue-write session was `20260702_011407_e8376c`. API call `#1` used `in=14702 out=165 total=14867 latency=46.0s`, then `mcp_gitea_issue_write` completed successfully in `0.11s` with a `422`-character tool result. API call `#2` used `in=15104 out=139 total=15243 latency=6.2s cache=14646/15104 (97%)`, and the turn ended cleanly with `tool_turns=1` and `finish_reason=stop`. There was no malformed-arguments loop, no MCP backoff spiral, and no sign of the text-only failure mode seen in weaker models.

Outcome: this is a clean minimal-workflow pass and currently the lightest successful issue-write model in the matrix. It is now a strong candidate when you want lower VRAM use and faster turnaround than the heavier 14B passes.

The same session also proved the harder repo-review-plus-issue path. In the follow-up turn, session `20260702_011407_e8376c` made API calls `#3`-`#7`: it listed issues, hit one recoverable `mcp_gitea_get_dir_contents` error, recovered with `mcp_gitea_get_repository_tree`, read a large file (`40026` chars), then completed `mcp_gitea_issue_write` successfully. The added advanced turn consumed about `110.2s` of model time plus about `0.27s` of tool time, or about `110.5s` total, and ended cleanly with `tool_turns=5`. That makes it one of the strongest overall values in the sweep, not just the lightest successful model.

### Qwen3.6 14B A3B VibeForged v2 Q4_K_M

This Q4 variant now has a confirmed clean pass on the minimal Gitea issue-write workflow. On July 1, 2026, `nvidia-smi` showed about `8796MiB` VRAM in use during the run, which is notably lighter than the Q6 sibling while still keeping proper tool behavior. `/props` reports `n_ctx: 65536`, `supports_tool_calls: true`, and `supports_object_arguments: true`, so this model clears Hermes Agent's 64k context requirement for the basic workflow.

The confirmed minimal issue-write run was session `20260701_171816_e8cc09`. API call `#1` used `in=14713 out=241 total=14954 latency=64.3s`, then `mcp_gitea_issue_write` completed successfully in `0.14s`. API call `#2` used `in=15191 out=87 total=15278 latency=4.8s cache=14657/15191 (96%)`, and the turn ended cleanly with `tool_turns=1` and `finish_reason=stop`. Unlike several earlier 14B tests, there was no duplicate-tool pruning, no `body is required`, and no MCP unreachable spiral.

Outcome: this is now a fully proven local pass. The harder repo-review-plus-issue workflow also completed in the same session. After the minimal issue-create turn, Hermes handled a follow-up high-level repo review with API calls `#3`-`#7`: `mcp_gitea_get_file_contents` for `README.md` (`23236 chars`), `mcp_gitea_get_dir_contents`, `mcp_gitea_list_issues`, then a successful `mcp_gitea_issue_write`. The added advanced turn consumed about `140.5s` of model time plus about `19.6s` of tool time, or about `160.1s` total, and ended cleanly with `tool_turns=5`. That makes this Q4 variant the current best balance of VRAM, speed, and workflow completeness in the local sweep.

The October 22, 2026 natural-prompt retest at `98304` exposed a separate regression that additional context did not solve. For `use gitea mcp, checkover sickprodigy/sick-cogs and come up with 5 new cog ideas`, the model made 30 tool calls and reached only about `25.4k/98.3k`, so neither context exhaustion nor compression caused the failure. It requested the `cogs` directory through a file-content tool repeatedly, triggered an MCP-wide cooldown, and then ignored the requested tool boundary by trying web extraction, browser automation, `execute_code`, curl, and GitHub. The turn exhausted Hermes's 30-turn ceiling without producing the five ideas. Treat prompt/tool-routing obedience as a separate model-quality gate from context size and basic structured-tool support.

### Qwen3.6 14B A3B VibeForged v2 Q6_K

This is the first model in the sweep that checks the main Hermes Agent boxes at the same time: `n_ctx: 98304`, `supports_tool_calls: true`, and a confirmed successful Gitea write. The latest reload showed `11620MiB` in `nvidia-smi`, so the observed VRAM line can now be pinned at about `11.6 GiB` for this setup. The backend `/props` report also shows `supports_tools: true` and `supports_object_arguments: true`, which lines up with the successful MCP call.

The confirmed minimal issue-write run was session `20260629_164314_624c52`. Hermes logged API call #1 as `in=14712 out=232 total=14944 latency=60.1s`, then `tool mcp_gitea_issue_write completed (0.10s, 422 chars)`, followed by API call #2 as `in=15181 out=94 total=15275 latency=4.8s cache=14656/15181 (97%)`. The turn ended cleanly with `tool_turns=1`.

This run created Gitea issue `#10` on `sickprodigy/sptnr`, so it is the first real pass for the minimal write probe rather than a near miss. After raising context to `98304`, the harder one-issue repo-review workflow also completed in session `20260629_173204_ddcf90`, but only after a lot of extra probing. Hermes first hit `HTTP 503: Loading model` three times while llama.cpp was still warming up, then on the retried turn the model made `18` API calls, repeatedly retried `mcp_gitea_get_dir_contents`, read `README.md` (`23236 chars`), fetched several smaller files, read commits, issues, and pull requests, and finally completed `mcp_gitea_issue_write` on API call `#17`. The advanced run stayed under the new `98304` ceiling and ended cleanly with `tool_turns=17`, but total model time was about `346.8s`, so context headroom solved the overflow while workflow discipline is still loose.

Outcome: current best local baseline. Minimal write test passes cleanly; advanced one-issue repo review now passes at `98304`, but inefficiently.

## Lessons Learned

- Only run the harder repo-review workflow after a model has already passed the minimal issue-write test.
- Hermes `model.context_length` and `model.max_tokens` are different knobs: `context_length` is the full input-plus-output window, while `max_tokens` caps a single response. Leaving `max_tokens` unset caused runaway decode requests; `4096` is the current workable cap.
- llama.cpp `--n-predict 512` does not reliably protect Hermes turns by itself, because Hermes can override it in the OpenAI request body.
- Direct llama.cpp tests are much faster than full Hermes Agent turns because Hermes sends larger prompts, tool schemas, history, and retry context.
- Tool behavior and context capacity are separate gates. A model with long context but weak structured tool calls is still a failure for this setup.
- A model with good tool calling but less than `64k` usable context will still break once Hermes compression or larger repo inspection enters the picture.
- `--parallel 1` matters because extra slots multiply KV-cache memory pressure.
- Lower quantization does not inherently change max context, but it can free enough VRAM for a larger KV cache.
- The strongest local balance so far is still the Qwen3.6 VibeForged pair: Q4_K_M for efficiency, Q6_K for higher-context headroom.
- Repeated `body is required` or similar write-tool loops are usually structured-argument failures, not proof that the MCP server itself is broken.


The [VibeForged Q4 unattended baseline](../evaluations/2026-11-24-gpu-quant/native-vibe-q4-beets.md) completed without code changes: all 18 selected `execute_code` attempts were blocked by copied-profile one-shot approval policy. Repository read control succeeded; code-tool ability remains unmeasured. A separate isolated deny/approve pure-code control confirms this mechanism without model calls. Original deployed settings remain unchanged. The prospective comparison now uses a fresh explicitly trusted Vibe Q4/Q6 pair; Q6 deny-profile coding is deferred, with its capacity check now completed independently. Fable Q4/Q6 baseline outcomes remain preserved. Higher precision has not yet demonstrated a quality gain.


The [November 26 auxiliary/cache controls](../evaluations/2026-11-24-gpu-quant/auxiliary-precision-controls.md)
replay one saved native checkpoint request at three sampler modes, with quoted
history and FP16 KV controls. None of eight outputs qualifies as a trustworthy
checkpoint. FP16 fits at98,304 context with41/41 GPU layers and10,162MiB sampled
GPU, versus8,964MiB withq4_0 KV. One reasoning output gains section coverage
but loses failing-test status and repeats its final log. These are auxiliary
controls, not new coding/Gitea passes; production settings remain unchanged.


The [matched Fable Q6 auxiliary replays](../evaluations/2026-11-24-gpu-quant/auxiliary-q6-quant-control.md)
also fail all three checkpoint requests: nonthinking and low-temperature
reasoning emit tool markup; publisher reasoning answers the old task. Q6 peaks
at11,566MiB GPU with41/41 layers and zero study swap. Higher weight precision
alone does not resolve this saved-history failure; fresh coding remains separate.


The [cold-gateway Fable Q6 reasoning workflow](../evaluations/2026-11-24-gpu-quant/native-fable-q6-thinking-cold-beets.md)
finishes in13.16 coding minutes: first repair/docs turns make no edits; the final
feature patch passes91 tests/2 subtests but fails independent cancellation checks.
No upstream issue, actor fork or PR exists on final authenticated readback.
All81 requests stay below64,067 input tokens with no compression or length finish;
the exact Gitea remote was supplied. This clean-start failure is independent of
the older read-control cooldown coupling. Same-method cold Q4 remains pending.

The [isolated matched reasoning-budget backend qualification](../evaluations/2026-11-27-mimo-local-training/reasoning-common-pair-GPU-result.json) now passes with the private prefill patch: zero/32 budgets and genuine tool-result/history work at98k/all33GPU. The unpatched matched control reproduces the zero-budget defect. This is backend compatibility, not a fresh coding win; production defaults are unchanged.

[Compression-lineage driver correction](../evaluations/2026-11-27-mimo-local-training/native-goal-lineage-software-correction.json) passes8unit controls and resolves the actual saved metadata read-only. Native CLI/durable compression integration remains pending before any fresh model test; no replay of the censored Vibe case.

[Native migrated-goal/CLI resume and durable integration](../evaluations/2026-11-27-mimo-local-training/native-goal-migration-resume-integration.json) now pass, including stale-pause acknowledgement. Automatic mid-turn compression triggering remains unreplicated; no model replay or new quality claim.

[Retained MellumThinking/35BIQ3 exploratory native-goal arms](../evaluations/2026-11-27-mimo-local-training/booksearch-shape-exploratory-registration.json) are prospectively registered with separate verified sources and both CPU actor admissions passing. Each model is unexposed to this task family; selection follows the primary failure/censor and uses the corrected driver, so no unbiased ranking is claimed. [Mellum Thinking Q6 completed without a workflow pass](../evaluations/2026-11-27-mimo-local-training/booksearch-shape-mellum-result.md): 12/36 independent checks, ineffective new test and no forge publication in 18.90 minutes. Its claimed authentication blocker is unsupported by the recorded malformed issue calls. Preservation/restoration pass. [35B IQ3 completes a partial repair](../evaluations/2026-11-27-mimo-local-training/booksearch-shape-35b-result.md): 30/36 checks, 101 project tests plus 2 subtests, genuine new regression coverage and a fork/branch, but no docs, remote commit, issue or PR. Two automatic compression handoffs succeed. No full workflow winner.

[P100 tiny NF4 checkpoint/resume qualification](../evaluations/2026-11-27-mimo-local-training/p100-nf4-checkpoint-qualification.json) now passes on the existing cu126/bitsandbytes0.49 stack: three processes, exact resumed base/adapter/AdamW/RNG/loss state, plus independent CPU artifact hashes. CPU-only staged imports pass before reservation; prior startup/timeout receipts remain preserved. Services, all23models, owner state and independent Hermes-Codex pass restoration/preservation. Full pretrained quantized-model fit and improved agent quality remain unproven; no default change.

[Retained pretrained4B NF4 loader](../evaluations/2026-11-27-mimo-local-training/p100-qwen4b-nf4-loader-qualification.json) now passes GPU-only placement with248quantized text modules and64FP32LoRA tensors, at6.51GiB peak Torch allocation. CPU meta checks verify98vision exclusions and the language-head exclusion after correcting a prefix-policy failure. All source/masks and restoration/preservation/cleanup gates pass. The subsequent bounded NF4 training qualification below passes; agent-quality gains remain unproven.


[Bounded pretrained4B NF4 training/save/resume](../evaluations/2026-11-27-mimo-local-training/p100-qwen4b-nf4-training-qualification.json) now passes on the P100:4096-token finite backward, two updates and separate-process resume with exact64adapter/full optimizer/scaler equality. An independent CPU checkpoint audit confirms the saved artifacts. Peak allocated/reserved GPU memory is11.12/15.25GiB, with limited headroom. The standalone qualifier corrects TRL's automatic BF16 adapter cast by preserving original FP32 bytes before optimization. Production and all23models restore/preserve successfully. This is bounded training mechanics; portable QLoRA mode, NF4 merge/export and useful agent improvement remain pending.
