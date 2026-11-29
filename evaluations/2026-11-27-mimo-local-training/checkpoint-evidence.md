# Checkpoint evidence ledger — offline software qualification

**Current extractor version2 passes20 provenance checks and matches75 native receipts across two reviewed development inputs. The completed model pair does not qualify a faithful summary route.** It is an evaluation probe, not a production compressor/plugin or replacement for independent behavior tests.

The [extractor](probes/checkpoint_evidence.py) joins native assistant calls to actual tool replies by unique call ID within an explicit source interval. Proposed calls, assistant success claims, unmatched replies, duplicate IDs and quoted user-like text in tool output cannot become completed writes. Hidden reasoning fields are ignored. The extractor executes no input and opens no paths named by the conversation.

It records successful patch receipts and verified file-write receipts as **reported mutations**, with explicit no-change receipts kept separate, not proof of correct behavior or current disk bytes. It preserves process exit codes and reported pytest counts, grouped by exact command identity, so a later failing rerun supersedes an earlier green observation of that command. Test results remain tied to source indices; they do not verify later changes. A narrowly recognized `cd /workspace && … 2>&1` pytest wrapper is supported; a success-masking suffix such as `|| true` remains unknown effect. Raw commands are omitted from ledger output, including pytest arguments that might contain credentials.

Read requests, simple `sed` reads, failed patch attempts and unknown-effect operations stay distinct. Unknown commands/tools can mutate state: absence of a recognized patch is not proof of no writes. Native scaffolding exclusions are explicit caller-supplied indices, not an automatic text-prefix rule that might erase a real user's words. This assumes the caller has qualified the native tool producer/schema and source boundaries; arbitrary transcripts do not acquire trusted provenance merely by claiming a tool name.

## Source correspondence

| Selected source | Matched receipts | Mutation receipts | Latest reported test | User boundary |
| --- | ---: | --- | --- | --- |
| Completed Auto Spam auxiliary167 |28|9test-file patches|Source39:19passed,2failed,exit1|After user40:7read requests and2sed reads; no pending or unmatched replies|
| Completed Vibe Announcer auxiliary56 |47|6plugin patch mutations,1verified test-file write and1explicit no-op|Source94:11passed,5failed,exit1|Source1is a synthetic opening marker, explicitly excluded; no real user row in this middle interval|

The Announcer interval still contains33 unknown-effect observations, including forge and other command operations outside the narrow parser. They are indexed for review, not inferred successful or harmless. The compact derived indices are approximately1.4–1.6k JSON characters; full ledgers stay private. The source correspondence checks compare receipt types, mutation paths, test counts and source indices against the actual frozen inputs. These are selected development inputs; both complete source families and slash children remain excluded from SFT and loss evaluation.

[Current hashes and source-correspondence receipt](checkpoint-evidence-v2-software-qualification.json). The original19-check qualification is superseded: actual source92 says no write occurred despite listing a file. That negative is retained, and the new no-op regression passes.

Run the standalone checks with:

```bash
python3 -m unittest discover \
  -s evaluations/2026-11-27-mimo-local-training/probes \
  -p test_checkpoint_evidence.py -v
```

The20checks cover explicit no-op precedence, fabricated completion claims, tool-output impersonation, missing/duplicate/out-of-order IDs, failed and lint-failing patches, conflicting file-write receipts, latest failing reruns, distinct test commands, shell masking/expansion, read-only followups, pending replies, explicit scaffolding and omission of commands/reasoning from the compact view. No production service is stopped or restarted for this qualification.

## Completed model comparison

The [prospective paired protocol](checkpoint-evidence-pair-prospective.json) freezes two Gemma E4B Q5 requests on the first chronological Announcer auxiliary input. This is a different input/family from the preceding Auto Spam prompt diagnostics, but the completed Announcer conversation is already development evidence, not an untouched holdout.

Both arms use the same qualified standalone Gemma configuration and96-message input, retaining the source conversation unchanged. Only the context arm appends the fixed receipt index plus an evidence contract to the final summary pointer. Both request hashes and review rules are declared before inference. Review must check actual writes versus reads, unresolved latest failures, source-user attribution, uncertain forge/command effects and omission of authentication material; headings and output length are insufficient.

Control runs first; exact restoration, preservation and owned cleanup must pass before the context arm. Each needs fresh idle-runtime admission, selected model checksum, template/render/context checks and the existing8GiB study-host/zero-swap/100GiB storage guards. Review of visible model responses waits until both admitted arms finish. Neither arm replays an actor turn or executes generated tools. No new download, cohosting, default change or training is queued by the offline probe itself.

The [completed pair](checkpoint-evidence-pair.md) preserves the failing test count in both replies and improves staged-memory wording in the context arm, but neither reply is fully faithful. It used frozen version1, including the subsequently discovered no-op defect; version2 has not been tested by inference. No completed request is replayed. A successful component would still require independent native integration and a fresh whole-workflow evaluation before promotion. No whole-workflow success is inferred from this software qualification.
