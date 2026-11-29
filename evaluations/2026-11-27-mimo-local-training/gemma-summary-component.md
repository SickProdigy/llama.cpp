# Retained Gemma summary route — format passes, factual review fails

**Gemma E4B Q5 produces a structured checkpoint on the selected input, but invents completed work. It does not qualify as a faithful summary route.** This is a development-selected component observation, not a coding/Gitea workflow score or general reliability rate. Keep the owner default unchanged.

The retained `gemma-4-E4B-it-Q5_K_M.gguf` is tested alone with its built-in template, the previously tested temperature0.2/top-k20/top-p0.95/min-p0.05/repeat1 sampler, explicit thinkingfalse and reasoning budget0. All60 source messages are unchanged from the historical failed auxiliary input, including its original system/focus text. Total output cap remains8,192 and loaded context98,304. This compares complete configurations, not only weights. No tool, actor or forge dispatcher is present.

The public retained file identity is full-hash checked before stopping the owner backend: 5,481,798,784bytes, SHA-256 `a5d6e634db151368d2caa4270fd32ab604d96c2d1291950586989f46d8e17d36`. Runtime confirms43/43 GPU layers and the expected built-in template.

## Completed result

| Measure | Observation |
| --- | --- |
| Actual prompt | 37,762tokens |
| Completion / finish | 3,094tokens / `stop` |
| Visible checkpoint | 12,260characters; required section headings, no literal tool invocation |
| Request time | 192.51seconds / 3.21minutes |
| Backend prompt / generation | 89.27 / 103.14seconds |
| Launch through original restoration | 290.34seconds / 4.84minutes |
| GPU peak | 4,584MiB |
| Study cgroup / process PSS peak | 6.55 / 3.23GiB |
| Study swap | 0 |

The output passes the narrow guard0.1.2 format check. It mentions manual-unignore intent and preservation constraints. Those are useful format/content observations, but source-level claim review fails:

- **Invented implementation:** It reports adding `_user_exempt`, `_cleanup`, `spam_status_command` and `spam_reset_command`. The selected input reads these existing definitions; every recorded successful patch receipt in the window changes only the test file.
- **Invented manual-unignore patch:** It reports modifying the plugin for the latest request. After actual user message40, the only actions are seven `read_file` calls and two `sed` reads. No implementation, test or documentation edit occurs in that part of the supplied window.
- **Overstated repairs:** Its Errors & Fixes section calls the enforcement-switch/gap assertions fixed, while latest actual pytest output still reports both cases failing:19passed,2failed, exit1. Its broader Active State admits tests fail, so it is not a fabricated all-green report; it is an internally inconsistent checkpoint.
- **Unsupported verification:** It says manual-unignore behavior is documented and tested and describes the test file as validating it, without corresponding edits or successful checks after that request.

The audit checks actual role-typed source, mutation receipts and latest test output, rather than requiring private final-grader results absent from this window. `browser_exec` tracing calls and the Python3.14 reference really occur in the input and are not counted as hallucinations. The earlier transient test-file lint error is followed by the recorded pytest run; no current plugin-import failure is demanded of this summary.

## Admission correction and preservation

The first Gemma stage stops before request rendering/inference because the initial exact-template check compares raw GGUF text with the runtime's text. A bounded diff finds exactly one trailing newline removed; the runtime text equals `raw.strip()`. That pre-inference stage is preserved separately, with successful restoration/preservation/cleanup and no model-quality score. The corrected fresh stage pins the independently derived normalized hash, preserves the exact same frozen request and executes it once. No completed model response is retried or hidden.

Corrected-stage minimum observed reserves are106.68GiB on Docker storage and158.74GiB on the model disk, with no guard event or measurement error. Strict checks preserve all23 models, owner profile/source/pending work, original runtime identities/images/configuration/running state and full separate Codex state. The original alias/context is restored; exact owned cleanup passes. Both Gemma stages are terminal and removed. No download, production replacement, real forge mutation or training occurs.

This result does not qualify simultaneous MiMo/Gemma cohosting; solo VRAM figures cannot establish the combined GPU and8GiB host budget. No cohost trial is launched because faithful summary quality has not passed. The entire source family and slash children remain excluded from SFT/loss; neither this output nor the failed MiMo responses become positive examples.

The next useful summary experiment should require evidence for completed writes and preserve attempted-versus-verified test status, rather than count headings or output length as success. It needs a declared protocol and independent source review. [Hashes, exact claim checks and preservation receipts](gemma-summary-component-result.json) · [MiMo prompt negatives and older nested-summary provenance](auxiliary-prompt-components.md).
