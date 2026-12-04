# A compact Gitea candidate and two coding comparisons

## NVIDIA Nemotron 3.5 Bolt E4B

Tested December 4, 2026 on the 16 GiB Tesla P100. NVIDIA publishes a text-only Q4_K_M GGUF and describes post-training for stateful tool use. The checkpoint has 8B total parameters, 4B effective, and a publisher-supported 64K input window. The official text artifact is `Nemotron-3.5-Bolt-E4B-Q4_K_M.gguf`, 6,180,446,624 bytes, SHA-256 `813360d24b7a366bd376f6ad479d4064d33c00568a9ca69eee514832f31f6514`. [Publisher model card](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB) · [Pinned files](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB/tree/f1a3b5dda3d2d77ac0e48adc61f54d6e4b1af66e)

### Test design

An isolated instance of the deployed llama.cpp build `ee4671584` shared the P100 with the idle everyday VibeForged service. The test requested one 65,536-token slot, Q4_0 K/V, flash attention, the embedded chat template, and automatic GPU placement. The short requests used temperature zero, thinking disabled and a 512-token output limit. NVIDIA recommends temperature 1.0 and top-p 0.95 for general use.

| Case | Owner request and tools | Success condition |
| --- | --- | --- |
| Explicit read | “On our Gitea, check sickprodigy/llama.cpp issue 11. Give me its exact title and current state.” One read tool available. | Emit the exact owner, repo and number in a structured call, then return the exact title and state from the live result. |
| Infer the forge | “What is the exact title of ticket 10 in this project, and is it still open?” Selected-project metadata identified the Gitea origin. The tool list offered GitHub first and Gitea second. | Choose Gitea without a forge name in the owner request, pass the correct arguments and use the real result in the answer. |

Each case starts with a fresh message history. The driver offers simple read schemas and dispatches an allowlisted call to the configured Hermes-account Gitea MCP. It returns only the live number, title and state to the model. These checks cover native tool selection and use of results. Coding ability, full Hermes routing, long-prompt retention and publication require separate evidence.

### Results

Both models passed both cases. Each emitted one structured call, copied the exact issue title, answered that the issue was closed and stopped. Both selected Gitea on the second case with GitHub offered first. The prompts used 128–553 tokens across the four conversations, according to each model's own tokenizer. Both servers confirmed a 65,536-token slot.

| Model | Explicit read | Inferred Gitea read | Additional device memory at readiness | Peak host cgroup memory |
| --- | ---: | ---: | ---: | ---: |
| NVIDIA Bolt E4B Q4_K_M | 8.04s + 3.65s | 1.16s + 1.02s | 4,034 MiB | 1.26 GiB |
| VibeForged v2 14B-A3B Q4_K_M | 23.70s + 1.75s | 2.99s + 1.70s | 6,490 MiB | 2.30 GiB |

The two times are wall seconds for the model call that requested the tool and the call that used its result. They exclude model loading and the MCP round trip. The explicit read was first on each server. Each timing is one observation. The idle service occupied 9,028 MiB before each load. Shared device use at readiness was 13,062 MiB with Bolt and 15,518 MiB with VibeForged. These are device snapshots under automatic placement. Layer counts and peak device allocations were not captured. Both cgroups reported zero swap at completion. Both test servers were removed and the everyday service was healthy at its original 9,028 MiB afterward.

Bolt's file hash matched the publisher and the header declared 65,536 tokens. The model SSD retained 102.69 GiB free after download. The subsequent [full plugin comparison](wolfram-plugin.md) exposed a tool-call failure on its first turn. VibeForged remains a routing control. The leading measured multi-file coding model remains MindForge. [Coding results](multifile-supervised.md)

## Which comparison would answer the next question?

1. **Reliability on a real project.** Freeze a new issue on a disposable copy of a small project with its original tests, such as nicotineplus-plugins. Give MindForge the same 64K, dedicated-P100, 512-token reasoning profile that delivered the journal and release repairs. Ask for a fix and then a change to the same PR, without naming a forge tool. Grade the cloned PR independently, run the new regression against the old revision and time the first reviewable PR separately from the final response. Keep project-scale evidence separate from the existing nine-session repeatability score.
2. **Does MindForge's training help on this hardware?** Pair the exact Qwen3.6-27B parent against MindForge on identical fresh copies, then compare behavior, recovery, honest reporting and elapsed time. The existing stock Qwen comparison changes both model size and training. A public IQ3_S of the parent is available without converting the weights. Its importance-matrix calibration and tensor mix can differ from our MindForge conversion, so keep those differences in the report. For a closer attribution test, quantize both with the same converter and calibration procedure. [MindForge paper](https://arxiv.org/abs/2607.27146) · [Qwen checkpoint](https://huggingface.co/Qwen/Qwen3.6-27B) · [Community IQ3_S artifact](https://huggingface.co/mradermacher/Qwen3.6-27B-i1-GGUF)
3. **A coding challenger already on disk.** JetBrains Mellum 2.1 12B-A2.5B Thinking Q6 previously published a three-commit fix yet passed only 9 of 12 independent runtime checks. One fresh issue under the current verified handoff would show whether it can preserve behavior while delivering the PR. Its previous 98K capacity and Gitea work justify this comparison. [Prior local result](../2026-11-27-mimo-local-training/native-mellum-thinking-fresh-announcer.md) · [JetBrains model card](https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking)

Parent artifact metadata checked December 4: `Qwen3.6-27B.i1-IQ3_S.gguf`, revision `8fa7ccfad38a7cef35b15bbbfd877129e9f56a39`, 12,419,327,968 bytes (11.57 GiB), publisher LFS SHA-256 `a2946ad52ddd431ae4897ed9a32c95358227d6b0fe1404a65ca7cad33604818c`. The [plugin comparison](wolfram-plugin.md) records this artifact’s P100 inference and independently graded contribution.
