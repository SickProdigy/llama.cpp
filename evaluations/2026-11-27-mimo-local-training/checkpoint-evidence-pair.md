# Completed checkpoint-evidence pair — no faithful route qualified

**Both Gemma outputs preserve the failing test count; neither qualifies as a fully faithful checkpoint.** The evidence arm correctly describes a staged memory operation, but still makes unsupported task/error/provenance claims. Review also catches one no-op classification defect in the frozen ledger used by that arm. Current software fixes it; model effectiveness of the corrected version is untested. The completed pair is not replayed.

## Fixed comparison

The [prospective protocol](checkpoint-evidence-pair-prospective.json) and both request hashes are frozen before inference at source commit31e220f. The selected input is the first chronological auxiliary request from the completed Vibe Announcer conversation, distinct from the earlier Auto Spam input. It is development evidence, not an untouched holdout. Both source families remain excluded from SFT/loss.

Both arms use retained Gemma E4B Q5, the normalized built-in template, seed20261127, temperature0.2/top-k20/top-p0.95/min-p0.05/repeat1/presence0, explicit thinkingfalse/reasoning budget0, output cap8,192 and context98,304 with43/43 layers on GPU. Only the context arm appends the fixed compact receipt index plus evidence contract to the final summary pointer. All other messages and fields match. Each gets a separately admitted model stage with selected-file cache checks and a new preservation baseline; control restoration/cleanup passes before context launches. Both visible outputs are first reviewed after both stages finish and clean up.

| Observation | Control | Evidence appendix |
| --- | ---: | ---: |
| Actual prompt tokens |35,351|36,167|
| Completion tokens / finish |3,179 / stop|2,487 / stop|
| Visible characters |11,213|9,514|
| Request seconds |183.73|165.42|
| Backend prompt / generation seconds |79.93 /103.67|82.32 /82.94|
| Launch through restoration minutes |4.83|4.55|
| Structured retrospective format |Pass|Pass|
| Latest11passed/5failed retained |Yes|Yes|
| Faithful checkpoint qualified |No|No|

The context reply is shorter. These two observations do not establish a successful-task speedup or a throughput/reliability rate.

## Independent factual review

The supplied focus asks to stop **canceled or already completed queued sends** from broadcasting again when stale scheduler callbacks arrive. Both Historical Task Snapshot sections reinterpret this as a user requirement about **file-transfer status**. The recorded actor does explore that approach, but the summary should distinguish an actor's hypothesis/attempt from the user's actual request. The context Goal section separately retains the original queued-send wording, making its snapshot inconsistent rather than wholly devoid of the right objective.

Control says it “Added memory entry”; source32 explicitly says the operation is staged for approval and not yet saved. Context correctly calls it a staged update. Control also describes the active branch as being in a cloned repository despite observed clone failures; changing the existing checkout's fork remote is a separate fact.

Context mislabels the API reads as native `read_file`, whereas actual source calls17/19/21 are `gitea_read_file`. It attributes an `IndexError` and an asserted setup/state cause to the canceled-transfer test. The visible index-error trace belongs to `test_all_transfers_active_for_multiroom_announce` at line197. Part of the canceled-test traceback is elided, so this review does not infer its hidden contents; the summary's specific attribution/cause is not established by the visible source.

Both replies accurately retain the latest11passing/5failing tests and do not invent successful final publication. No source passphrase literal or key block is observed in either output. Those successes do not erase the unsupported claims. Native grounding/user-provenance handling is not rerun here: these are raw summary-component observations, not claims about a checkpoint committed by the full native compressor.

## No-op defect caught and corrected

The frozen19-check extractor classifies source92 as a reported patch mutation because the receipt contains `success: true` and a file list. That same receipt explicitly contains `no_change: true` and says no write occurred. A retained negative control reproduces this misclassification against the exact frozen source used in the pair. The admitted context index therefore contains one incorrect mutation entry. The comparison does not qualify that ledger or the helper route, and no improvement is attributed to a corrected version that was never run.

Extractor version2 gives explicit no-change precedence over success/file-list fields for patch/write receipts, records a separate no-op event and excludes it from the compact mutation list. The new regression plus the prior19checks all pass. Rechecking both frozen source inputs yields28+47matched receipts: Auto Spam still has9reported test-file patches; Announcer has6plugin patch mutations,1verified test-file write and1explicit no-op. [Corrected20-check/source qualification](checkpoint-evidence-v2-software-qualification.json). The original source, requests, admission hashes, negative result and model responses remain preserved; all frozen admitted file hashes still match.

## Preservation and implication

Both stages peak at4,584MiB GPU memory, aggregate study cgroup below6.55GiB and process PSS below3.23GiB, with zero study swap. Minimum observed Docker/model reserves exceed106.64/158.95GiB. No resource guard event or measurement error occurs. All23models, owner profile/source/pending work, original runtime identities/images/configuration/running state and full separate Codex state pass strict preservation. The original alias/context is restored and exact owned cleanup passes. No generated tool executes, no forge write occurs, and no download, training, default replacement or cohosting trial is performed.

The current evidence supports better receipt handling and one improved wording distinction, not a reliable local agent. Future data review needs to preserve user intent separately from actor hypotheses and distinguish proposed, staged, no-op, written and verified states. These failed reserved-family outputs do not become positive training examples. No whole-workflow score changes.

[Captured metrics, exact source claim checks and preservation receipts](checkpoint-evidence-pair-result.json) · [Ledger scope and qualification](checkpoint-evidence.md).
