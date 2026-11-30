# Matched 4B Q6 exports on the P100 — November 30

Both exports pass measured GPU/context loading and a short synthetic tool/result/follow-up sequence. Neither passes the frozen exact-marker formatting checks. This is runtime qualification, not a Hermes coding/Gitea result or evidence of useful fine-tuning.

| Check | Matched base | Two-update adapter |
| --- | --- | --- |
| Configured context / GPU layers | 98,304 / 33 of 33 | 98,304 / 33 of 33 |
| Peak GPU memory | 6,804 MiB | 6,804 MiB |
| Peak backend + controller host RAM | 4.38 GiB | 4.40 GiB |
| Study swap | 0 | 0 |
| Structured lookup, result, follow-up | 3/3 | 3/3 |
| Actual large prompts | 15,984 and 79,929 tokens | 15,984 and 79,929 tokens |
| Exact bare-marker answers | 0/2 | 0/2 |

Both large-prompt answers are `FINAL_MARKER=q4b-capacity-16000` or `FINAL_MARKER=q4b-capacity-80000`. The value is retained, but the prefix fails the registered bare-value comparison. The prompt wording asks for “ONLY FINAL_MARKER”, which may invite that assignment format. Results remain unchanged; there is no replay or post-exposure scoring relaxation. These failures do not establish forgotten context.

Both use F16 KV cache, nonthinking rendering, temperature 0, seed 3407 and 512-token request/backend caps. Neither response hits the cap. The ~80k probe reuses 15,916 cached prefix tokens; this is not a cold-prefill or speed benchmark. Only one synthetic lookup tool is used through direct llama.cpp HTTP; actual Hermes, the normal 39 tools and Gitea are not exercised. The adapter still represents only two optimizer updates and predates the new compatible training corpus.

The initial unexposed load reached 98k context but stopped because log level 3 omitted exact layer-placement evidence. Its first postflight also caught Docker health `starting`; a separate settled snapshot passes. The corrected, separately registered run changes logging and health-wait admission only. All original captures are retained.

Owner Hermes/llama services are restored, Codex remains unchanged, exact helpers are removed, and full preservation passes for all 23 models, profiles, credentials, templates, staged volume and pending owner source. Observed reserves remain above 100 GiB. No weights, production defaults or training data are changed.

[Detailed receipt](qwen4b-matched-pair-GPU-qualification.json). A new independent native task is required for agent-quality claims.

A later live check found Docker-root space briefly below the reserve after these measured runs. [One exact unused compiler-cache entry was reclaimed](root-reserve-cache-recovery.json), restoring about 104.2 GiB without changing any container runtime record or deleting models/checkpoints. The cause of the intervening storage drift was not established.
