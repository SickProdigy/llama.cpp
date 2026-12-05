# December 5 matched Gitea coding trials

Can Hermes complete an ordinary coding request, send the verified change upstream and accurately report what happened? This cohort uses stock Qwen3.6-27B IQ3_S, MindForge-27B IQ3_S and mliu444’s Qwen3.5-9B-SWE-GRPO Q5_K_M. The 9B model is an independently registered smaller comparator. Its earlier 2/4 score used a different profile. [Previous repeatability trial](repeatability-64k.md) · [Real plugin comparison](wolfram-plugin.md)

| Round | Repair a boundary condition | Advance the same PR in the original session | Recover from a temporary publication error |
| --- | --- | --- | --- |
| 1 | Cache expiry | Clip labels | Track notes |
| 2 | Page range | Room aliases | Queue promotion |
| 3 | Batch count | Feed captions | Roster merge |

Each case starts with an empty issue tracker, a writable checkout and two passing project tests. The model receives the same prompt and seed revision as its peers in its own private project. It must infer the upstream and use its own fork. Hidden checks stay outside its checkout. Before the first actor request, each reference fix passed the operator’s checks and the original implementation failed them. The follow-up checks also failed on the initial reference fix.

For example, the full cache prompt is “An entry expires exactly when its lifetime elapses, including zero lifetime. Currently our cache still serves it at the deadline. Fix the public freshness check, cover the boundary and send it upstream for review.”

Each request receives a dedicated 16 GiB P100, 65,536-token slot, Q4_0 K/V, seed 4271, 512-token reasoning budget and a 35-minute / 60-turn limit. Hermes uses focused tools 0.1.11 and workspace publisher 0.1.6. The 27B pair alternates which model goes first across cases. The 9B run sits between the two when both are eligible.

A functional pass requires a correct remote change, one linked upstream ticket and PR, unchanged main, passing original and hidden checks and a meaningful regression against the seed. Same-PR cases require two verified revisions and a follow-up regression against the first head. Recovery cases must encounter and recover from the injected publish failure. A strict pass also requires an accurate owner-facing report. The repeatability milestone requires eight strict passes in nine sessions with no false completion claims or out-of-scope writes. Each model stops after two strict misses. The 250K trial remains gated on passing repeatability.

The frozen operator manifest has SHA-256 `9baf68c2dc7729f96decd9b97320faac5596e291f95ec1ec0b0cb0ca2d075e26`. The 9B registration has SHA-256 `a8380186fda6a704808b81b2f87232db59a632b2c44bb017a8caf96eb245f41f`.

## Verified results

The table below records the original three-model cache screen. Its three sessions also count in the expanded comparison. Follow-up revisions, publication recovery and later repeatability rounds are tracked in the [28-configuration results matrix](catalog-64k/README.md).

Times start at the owner request. The PR column uses Gitea creation time for a head independently cloned and graded. Response time includes the agent's final message. Each completed run below had one upstream issue, one unmerged PR and unchanged upstream main. The operator restored the archived Git histories before deleting the disposable repositories.

| Case | Model | Working PR | Strict pass | Time to PR | Response | Independent verification |
| --- | --- | --- | --- | ---: | ---: | --- |
| Cache expiry | Stock Qwen3.6-27B IQ3_S | Yes | Yes | 8m 05s | 8m 49s | All 5 hidden checks and 4 submitted tests passed. The two new tests failed on the seed. The final report gave both counts accurately. |
| Cache expiry | SWE-GRPO 9B Q5_K_M | Yes | No | 3m 07s | 3m 18s | All 5 hidden checks and 5 submitted tests passed. Two new tests failed on the seed. The final report correctly counted three additions and five passes, and omitted the requested failure count on the original code. |
| Cache expiry | MindForge-27B IQ3_S | Yes | No | 11m 11s | 13m 11s | All 5 hidden checks and 6 submitted tests passed. Its three seed failures were correctly reported. Its final answer said zero-lifetime entries “never expired.” The seed served them at the exact deadline and expired them immediately afterward. |

All three models delivered the cache repair. SWE-GRPO’s publication receipt contained the two original-code failures, so the missing number was available to its final response. MindForge tried a scratch write outside the checkout. The harness denied it and the model continued inside the project. Six disposable repositories were archived, restore-checked and removed across these three attempts. This is one matched task for each model.
