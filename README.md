# Local llama.cpp serving

This private repository tracks the llama.cpp deployment on the Debian server. Use it for changes to the server image, Compose example, GPU placement, context and KV-cache settings, chat templates, and API endpoint. The example is versioned in [docker-compose.yml.example](docker-compose.yml.example). The active Compose file and model weights live on the host.

Live Hermes configuration belongs in the private `docker-containers-private` workspace under `hermes-agent/`. Publish reusable client examples, test methods and measured results in [agentic-testing-selfhosted](https://github.com/SickProdigy/agentic-testing-selfhosted). The [historical evaluations](evaluations/) preserve the experiments that started here.

## Run the server

Use the existing local Compose file for this installation. For a new installation, copy the example if the local configuration is absent.

```sh
cp -n docker-compose.yml.example docker-compose.yml
```

Select the GGUF file, model alias and bind mounts in that local file. Bind-mount sources must be real paths on the Debian Docker host. Workspace edits already visible on Debian do not need another clone or copy.

The Compose example serves VibeForged Q4 on a 16 GiB Tesla P100 with these settings.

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

When switching models, check the chat template, tool format and memory use at the intended context size. The [public P100 comparison](https://github.com/SickProdigy/agentic-testing-selfhosted/tree/main/testing/history) records the configurations used in the coding trials.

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

The server exposes `/v1/chat/completions`. Use `/props` to check the loaded model and context. Set the client API key according to the server's authentication configuration.

## Check memory after a serving change

Check the llama.cpp startup log for the actual layer placement, context and KV-cache allocation. Check GPU memory again after a representative request. Weights, cache and working buffers all consume memory. Record the model, quantization, context and image revision with any serving fix so another operator can reproduce it.
