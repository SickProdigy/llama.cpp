# Durable exec lifecycle qualification — December 1

Follow-up: [the integrated detached episode lifecycle now passes CPU controls and real P100 restoration](supervised-episode-qualification.md). The component-only scope below records the earlier stage.

CPU-only controls pass. This repairs a tested supervision component; it does not establish a better model or qualify the complete GPU experiment controller. [Machine-readable receipt and source hashes](durable-exec-qualification.json).

The new [exec primitive](probes/durable_exec.py) reserves a journal before mutation, records the exact container, exec and command identity before starting, and observes that same exec after client loss. It never resubmits the command after an ambiguous start. Stdin and combined output use durable actor-mounted files; the journal remains outside the actor. The original absolute deadline and persisted resource-stop reason survive observer replacement.

Ten unit tests pass, including duplicate/ambiguous start handling, identity checks, deadline preservation, stop-reason recovery, terminal receipt preservation and actual subprocess exit/signal codes. Run:

```sh
python3 -m unittest discover -s evaluations/2026-11-27-mimo-local-training/probes -p test_durable_exec.py -v
```

Actual Docker controls on the final source pass normal completion, observer SIGTERM and same-exec reconnection, absolute-deadline stop, and an injected resource-guard stop. Every fixture command executes once. A detached trusted supervisor also receives SIGTERM while its actor exec is confirmed running; its cleanup removes its actors and restores an exact stand-in service ID/image. This does not test restoration of the actual production GPU services.

A separate actual Hermes CLI control passes through the same wrapper and stdin path. A scripted loopback API returns one structured terminal call, receives the actual terminal result, then returns ACK. The observer is terminated during the first request; the same exec finishes with exit 0, exactly two native requests and one terminal marker execution. The wire includes all 39 tools, 25 raw MCP schemas, both guidance headers and max_tokens=4096. The actor has no Docker socket, no GPU, network access only to its own loopback, and no real forge endpoint. Synthetic API replies are plumbing evidence, not model behavior or training data.

Four exact stopped trusted workers were archived and removed with their own anonymous volumes; all fake actors and stand-ins were removed. No prune, image build, model download, model inference, forge action or training occurred. Production container identities, configuration signatures, start times and restart counts remain unchanged. Full CPU before/after snapshots also preserve profiles/credentials, 23 main models, templates, stage volume and pending owner source. Final observed reserves exceed 100 GiB on both filesystems.

Next: integrate this primitive into the detached full GPU experiment supervisor, retain resource sampling and finally-based service restoration, and qualify that complete lifecycle before a new independent model task. Do not replay the interrupted Book Search episode.
