# Candidate follow-up — December2

The registered remote-trigger cohort is complete without a full workflow pass. Candidate research is separate from those frozen results. A pinned 9B Q5 candidate has completed download to ignored HDD staging; no serving model or production setting has changed. Existing model inventory/results were searched first; GLM-4.7-Flash and Devstral already have recorded failures and are not new candidates.

## Untested Nemotron4B lead

[NVIDIA's model card](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16) describes a3.97B Mamba2/Transformer hybrid compressed from Nemotron Nano9B v2, with up to262K supported context. It lists code/tool-use training data, recommends temperature0.6/top_p0.95for tool calling and enables thinking by default. These publisher claims do not establish our coding/Gitea behavior or Pascal compatibility.

Actual public GGUF metadata, checked December2:

| Publisher | Pinned revision | File | Bytes |
| --- | --- | --- | ---: |
| [NVIDIA](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-GGUF/tree/ba223d14e45525f7fae81db77ea8cabeb2fc6c25) | `ba223d14e45525f7fae81db77ea8cabeb2fc6c25` | `NVIDIA-Nemotron3-Nano-4B-Q4_K_M.gguf` | 2,837,072,864 |
| [llama.cpp maintainers](https://huggingface.co/ggml-org/Nemotron-3-Nano-4B-GGUF/tree/12f6af4d6fcafbfe54f29c4c7e26ccb6f4bea0c2) | `12f6af4d6fcafbfe54f29c4c7e26ccb6f4bea0c2` | `Nemotron-3-Nano-4B-Q8_0.gguf` | 4,233,681,088 |

Both file sizes fit the owner's original roughly8GB-file target. Large-context VRAM, hybrid state memory, all-layer GPU placement, actual backend/template/tool parser behavior and complete issue/fork/commit/PR correctness remain unmeasured on the P100. The2070backup also needs its own measurement. Do not equate advertised context or file size with fit or quality. Before calling Q4versusQ8a matched quantization test, verify common base/tensor/tokenizer lineage across the two publishers.

[NVIDIA's raw metadata](https://huggingface.co/api/models/nvidia/NVIDIA-Nemotron-3-Nano-4B-GGUF?blobs=true) and [maintainer metadata](https://huggingface.co/api/models/ggml-org/Nemotron-3-Nano-4B-GGUF?blobs=true) provide the file sizes. The model card's BF16format is not an instruction to run BF16compute on Pascal; serving candidates here would use the GGUF route after actual runtime qualification.

## Selected next qualification: Nemotron Nano9B v2 Q5

[NVIDIA's model card](https://huggingface.co/nvidia/NVIDIA-Nemotron-Nano-9B-v2) describes a Mamba2/Transformer hybrid intended for reasoning, coding and agents, with advertised128K context. This is a different family to the retained Qwen candidates, not a measured improvement here. Its model-specific thinking/template/tool serialization must be qualified rather than assuming Qwen request flags work.

Pinned public quantizer artifact: [bartowski revision](https://huggingface.co/bartowski/nvidia_NVIDIA-Nemotron-Nano-9B-v2-GGUF/tree/b2daccafb3d123ea94653720a0db1f5db9c698ff), file `nvidia_NVIDIA-Nemotron-Nano-9B-v2-Q5_K_M.gguf`, **7,069,805,920 bytes**, SHA256 `09dae3403033e80a411f1f9b03c55712f9ea0c4a4302537027d293f3d9718b3d`. Revision/file/LFS digest were rechecked through the publisher API before download.

The fast model filesystem has only approximately1GiB above the100GiB reserve, so this download goes to ignored `llm-training/artifacts/candidate-staging/` on the spacious HDD. The download completed in666.3seconds with exact published size and SHA256 verified, leaving814,806,564,864bytes free on that HDD. This is temporary staging, not a relocation of serving weights. The downloader checks the reserve continuously and verifies exact size and digest. No useful retained GGUFs are removed. Serving-path placement needs a separate storage plan before runtime qualification.

The retained b12723 backend binary contains the `nemotron_h` architecture identifier. This is only preliminary support evidence: model load, CUDA kernels on Pascal, actual cache/state memory at98k, structured tool/result/history and native Hermes behavior remain unqualified. No new GPU trial or production switch has started.

### Pre-load checks completed

Reading only the downloaded GGUF metadata identifies `nemotron_h`,56blocks and the embedded model-specific chat template. Six Python Jinja checks pass: default thinking, the Qwen flag having no effect, `/no_think` closing the thinking prefix, tool definitions, assistant tool-call serialization and tool-result history. These are offline rendering checks, not native llama.cpp parsing or model outcomes. The backend common library contains the `<TOOLCALL>` delimiters; successful native parsing still needs measurement.

The file advertises1,048,576context in metadata while NVIDIA documents128K. This discrepancy does not authorize a larger-context claim or trial; retain the owner's measured98,304target until actual qualification.

To recover fast-disk space, a separate bounded archive job is copying the original-source Qwen4B full-precision conversion intermediate to ignored HDD artifacts. It must compare source and destination hashes before removing only that intermediate's fast-disk copy. Keep a relocation receipt at the old path. The runtime Q6, adapter, source checkpoint and all23main serving GGUFs remain retained. This archive is not a new quantization or a change to any scored trial.

## Deprioritize30B for the current GPU-first target

The [quantizer's files](https://huggingface.co/bartowski/nvidia_Nemotron-3-Nano-30B-A3B-GGUF/tree/1fc64d5b160654ec892df2708aa893b0e96e6491) are not the12–14GB one might guess from a30B/Q3label. At revision `1fc64d5b160654ec892df2708aa893b0e96e6491`, Q3_K_M is18,987,122,912bytes and even IQ2_XXS is18,010,755,296bytes. [Metadata](https://huggingface.co/api/models/bartowski/nvidia_Nemotron-3-Nano-30B-A3B-GGUF?blobs=true) therefore rules out treating those files as fully GPU-resident on a16GiB P100 before cache/compute overhead. A partly offloaded run could be a separate slow configuration, but it is not the next GPU-first download. This is a size-based selection decision, not a measured quality failure.

## Next decisions after the active cohort

1. All three frozen arms, independent grading, report review and restoration are complete. Preserve original results and use the separately qualified scoped MCP v2 bridge for future fixtures; two valid global issue searches were denied by the old fixture.
2. Qwen4B's publisher non-thinking general preset failed the registered task; its separate thinking-coding preset remains untested. Do not infer that all publisher settings or all Qwen configurations have been rejected.
3. If more candidates are still needed, inventory the available backend's Nemotron hybrid/template support, arrange storage while retaining the100GiB floors and useful models, then qualify the selected public9BQ5GGUF with short tool/result/history checks and measured large context before a fresh full workflow. No custom quantization or new training is needed for that first assessment.
4. Do not pick a new training base from model-card claims. Require independent agent evidence before spending more training effort; keep all14reserved benchmark families excluded.
