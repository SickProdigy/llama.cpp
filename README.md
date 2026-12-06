# Local llama.cpp serving

This repository tracks the local configuration, chat templates and client-integration changes used to serve self-hosted models with llama.cpp. Hermes Agent is one supported client. The same OpenAI-compatible endpoint can be used by other chat, coding and application clients.

Model training and customization live in [sickprodigy/llm-training](https://github.com/SickProdigy/llm-training). That project retains the history from `hermes-tool-training` and covers reusable training/evaluation tools, owner workflow preferences and the proposed SickGaming assistant.

**Main target:** a local coding-agent harness with a Codex-like working loop that edits, tests and completes configured Gitea contributions. Use the [milestone board](https://github.com/SickProdigy/llm-training/blob/main/docs/coding-agent-milestones.md) and [community-model/client research](docs/coding-agent-research-20261203.md). Any model family or client can qualify; Qwen, DeepSeek and gpt-oss are preferences, not limits.

On the December 5 matched 64K Hermes/P100 workflow, none of the 28 retained configurations qualified for unattended use or near-250K testing. Stock Qwen3.6 27B IQ3_S had the deepest run, with seven working deliveries and six strict passes in eight sessions. Armand Qwen3.5 9B Agent Q5 delivered the three core changes in 9m 27s across four owner requests. Two of its handoffs omitted original-code failure counts. Original Ornith 9B Q6 and adapted Qwen3.8 27B IQ3_XXS delivered all three changes and accurately reported the tests, but both copied code outside the checkout during recovery. [Model matrix, timings and stopping decisions](evaluations/2026-12-03-hermes-models/catalog-64k/README.md).

MindForge 27B IQ3_S is the leading supervised multi-file coding candidate on the dedicated 16 GiB P100. With a 65,536-token slot and a 512-token reasoning budget per step, it completed two fresh issue-to-PR repairs, recovered from a publication failure in each and updated both original PRs on request. Stock Qwen3.5 9B Q5 is faster on simpler work. [Current 28-configuration comparison at 64K](evaluations/2026-12-03-hermes-models/catalog-64k/README.md) · [Earlier model pass/fail matrix](evaluations/2026-12-03-hermes-models/README.md#model-passfail-matrix) · [Working Hermes profile](hermes-profile/issue-contributions.md) · [Candidate tracker](docs/p100-candidate-tracker.md).

The next 64K test uses the retained stock Qwen3.6-27B on the dedicated P100. The Hermes publisher already verifies the upstream PR head. Two subsequent CPU reviews of a public PR showed that the model can still mislabel or mistype that revision in its final answer. Test a handoff that displays verified forge fields and test totals directly, then grade a fresh coding change on its published head. [Next comparison and GPU service procedure](https://github.com/SickProdigy/llm-training/blob/main/docs/coding-agent-milestones.md#next-bounded-part) · [Scored public handoffs](https://github.com/SickProdigy/llm-training/blob/main/reports/qwen36-grayzone-public-handoff.json).

## Repository layout

| Path | Purpose |
| --- | --- |
| `docker-compose.yml.example` | Portable starting configuration for the model server |
| `docker-compose.yml` | Ignored, machine-specific active configuration |
| `models/` | Ignored local GGUF model files |
| `templates/` | Optional model-specific chat/tool templates |
| [hermes-profile/](hermes-profile/README.md) | Optional Hermes guidance, plugins and compatibility changes |
| [Model breakdown](model-breakdown/README.md) | One page per model with GGUF details, measured results, comparisons and selection rationale |
| [MODEL-OPTIONS.md](MODEL-OPTIONS.md) | Model candidates and hardware/context considerations |
| [evaluations/](evaluations/) | Dated experiments, methods and evidence |
| [Model evaluation history](docs/model-evaluation-history.md) | The detailed comparison tables and former front-page chronology |

## Run the server

Use the existing local Compose file for this installation. For a new installation, copy the example without overwriting an existing configuration:

```sh
cp -n docker-compose.yml.example docker-compose.yml
```

Select the GGUF file, model alias and bind mounts in that local file. Bind-mount sources must be real paths on the Debian Docker host. Workspace edits already visible on Debian do not need another clone or copy.

The current example uses the retained VibeForged Q4 model on a 16 GiB Tesla P100:

```text
-m /models/Qwen3.6-14B-A3B-VibeForged-v2-Q4_K_M.gguf
--alias qwen3.6-14b-a3b-vibeforged-v2-q4_k_m
--jinja
--ctx-size 98304
--parallel 1
--cache-type-k q4_0
--cache-type-v q4_0
--n-predict 512
-ngl 999
```

This records the current deployment example, rather than a general quality ranking. Keep the model's expected chat template and tool format when selecting another model. Image/build, model, quantization and context changes require their own compatibility and memory checks.

```sh
docker compose up -d llama-cpp
docker compose logs --tail 60 llama-cpp
curl http://127.0.0.1:11430/health
curl http://127.0.0.1:11430/v1/models
```

## Connect a client

- On the Docker host, use base URL `http://127.0.0.1:11430/v1`.
- From another machine, use the Debian server's address and port `11430`.
- From a container on the shared `homelab` network, use `http://llama-cpp:11430/v1`.
- Select the configured model alias, and configure the client's context and output-token limits explicitly.

The server exposes `/v1/chat/completions`; `/props` reports the loaded alias and context. Set any client API-key option according to the server's authentication configuration.

Hermes integration is documented separately in [hermes-profile/README.md](hermes-profile/README.md). In this deployment, Hermes uses 98,304 context and a 4,096-token request cap. The server's `--n-predict 512` is its default; a client's explicit request limit can override it. Other clients need their own tested settings.

## Memory and model checks

GPU memory covers weights, context/cache and working buffers. A model file fitting on disk does not prove that its requested context fits on the GPU. Record the actual GPU layer placement, memory use, context, sampler, chat template and tool behavior when comparing configurations. Keep at least 100 GiB free on each participating filesystem and preserve useful models.

GPU fit, a valid tool call, and successful training/export are separate from correct answers or reliable coding. Most detailed results here were measured through Hermes; they do not establish the same behavior in every client.

## Training and experiment history

The [LLM training repository](https://github.com/SickProdigy/llm-training) contains reviewed data rules, resumable fine-tuning, GGUF adapter export and the [SickGaming assistant roadmap](https://github.com/SickProdigy/llm-training/blob/main/docs/sickgaming-assistant-roadmap.md). The original repository/package names remain in historical commits and compatibility interfaces.

For past model comparisons, use the [archived front-page history](docs/model-evaluation-history.md), [model options](MODEL-OPTIONS.md), and the dated [evaluation reports](evaluations/). Keep new detailed run reports in those locations so this page stays focused on setup and integration.
