# Retained27B current-backend compatibility

**The retained Hermes-adapted27B IQ3_XXS passes the short compatibility gate on the current patched test backend at98,304context and66/66reported GPU layers. This is not a new coding or Gitea success.** The November27 long-marker/capacity qualification already passed; those expensive probes are not repeated.

The exact retained file is11,637,692,064bytes, SHA-256 `390a54c26ed8fc42a558f073e5745b7c0c1922086bbcc07e2e6357a7b527c345`. Full identity is checked before the owner services stop. The bounded local header confirms65Qwen3.5blocks and the expected9,004-byte built-in template. The measured nonthinking sampler remains temperature0.8/top-p1/top-k0/min-p0/repeat1/presence0, seed20261127. Each compatibility response is capped at256tokens; server-global/request reasoning budgets are-1 and template thinking is explicitly false.

| Probe | Actual input | Request seconds | Result |
| --- | ---: | ---: | --- |
| Genuine lookup call |293|19.70|Exactly `lookup_record(name=memory-probe)` |
| Actual tool result completion |356|3.91|Actual returned assistant record retained, no extra call |
| Dependent user followup |412|1.88|Exactly `tool-history-capacity-ok`, no extra call |

The synthetic record is attached to the model's actual call ID. No assistant answer is fabricated, hidden reasoning extracted or tool/forge operation dispatched. These calls do not qualify the full32-tool native interface, real MCP routing, long-output coding or compaction.

The isolated backend image is `0e1f933a1ef201b95bf118fa66aca3448ea6c53e53f331f6701871056c2b2b32`, with q4K/V, one slot, ubatch64, batch512, two cache checkpoints,512MiB cache RAM, load mode`none` and fit off. GPU peak is12,904MiB; aggregate study cgroup peak6.52GiB, process PSS1.73GiB and study swap zero. Minimum Docker/model reserves exceed106.61/158.95GiB. No guard event or measurement error occurs.

Strict preservation passes for all23models, owner profile/source/pending work, exact runtime identities/images/configuration/running state and full separate Codex state. Original Vibe alias/context is restored and exact owned cleanup passes. No download, quantization, framework upgrade, training or default replacement occurs.

The [older long capacity evidence](../2026-11-24-gpu-quant/resource-adapted-iq3-current.md) and [later failed Beets workflow](../2026-11-24-gpu-quant/native-adapted-iq3-current-cold-beets.md) remain relevant. An older correct supervised API repair does not erase that failure. A different local-edit/Gitea case now has independently qualified operator controls, but no new native quality trial is admitted yet. [New case qualification](arr-worker-admission-qualification.md) · [Metrics/hashes/preservation](adapted-iq3-current-backend-compatibility.json).
