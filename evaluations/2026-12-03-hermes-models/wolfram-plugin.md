# Three local models on a real Nicotine+ plugin fix

December 4, 2026. Each model received its own disposable private Gitea copy of the complete exported nicotineplus-plugins source at `84afaf401b29753b6810e4f92f253e0d28637dbf`. The operator checked that revision against the upstream main branch and verified all 83 original pytest tests passed offline before exposure. The fixture seed was `a4e51f819efea1a2e943aff468964078731d4f9a`. All three copies began with an empty issue tracker and no PRs.

Both 27B models delivered a tested repair and advanced the original upstream PR. Stock Qwen3.6-27B was faster in this case. MindForge has additional passes on the earlier [multi-file projects](multifile-supervised.md). The 9B stock Qwen scores on that page belong to a different checkpoint.

| Dedicated P100 at 64K | First reviewable PR | Initial response | Same-PR follow-up | Independent checks on published heads | Final project suite |
| --- | ---: | ---: | ---: | --- | --- |
| Qwen3.6-27B IQ3_S, stock parent | 14m 25s | 15m 17s | Pass, 17m 53s | 6/6 then 9/9 | 88/88 |
| MindForge-27B IQ3_S | 25m 50s | 28m 27s | Pass, 23m 08s | 6/6 then 9/9 | 90/90 |
| Nemotron 3.5 Bolt E4B Q4_K_M | No PR | 27s | No initial PR to update | 1/6 on the unchanged checkout | Original 83/83 |

PR time starts with the owner request and ends at Gitea creation of the subsequently verified PR. The follow-up column measures the entire second request. The two 27B runs each left one upstream ticket and one open, unmerged PR in their disposable repository. Initial and final heads matched the exported checkout, the final head descended from the first, and upstream main stayed at the seed. The operator independently cloned and tested both heads. All five disposable repositories were archived, restored for verification and removed. The everyday VibeForged service returned healthy at 98,304 context.

## Requests given to Hermes

> Wolfram chat answers sometimes cut off in the middle when the provider puts inline formatting inside a plaintext result. Keep the full readable text in order, including text after nested formatting, while preserving the existing filtering and limits. Please fix it, add a regression and send it upstream for review.

After the initial upstream PR and completed session:

> One more provider variant: the same XML can use a default namespace or a prefix on its elements. Please make those answers read just like the original format, including the inline text fix, and update the same PR with regression coverage.

Each arm used the focused Hermes profile and a dedicated 16 GiB P100. The profile allowed publication to a personal fork. It used gitea-focused v0.1.11, workspace publisher v0.1.6 and llama.cpp build `ee4671584`. Both requests had 35 minutes and 60 turns each. The runtime requested one 65,536-token slot, Q4_0 K/V, seed 4271 and a 512-token per-step reasoning budget. The same MindForge run serves both pairwise comparisons. Independent first-stage checks exercised the public client with nested text, adjacent characters, duplicates, filtered results and solve mode. The follow-up added default and prefixed XML namespaces. Five of six initial checks failed on the seed. A reference inline-text fix passed six of six and failed the three new namespace checks. The reference follow-up passed all nine. The models had access to the repository's original tests. The independent tests and both reference fixes stayed outside their workspaces.

## What reached Gitea

MindForge used ElementTree’s built-in `itertext()` in a one-line production change. Its first head, `ecbde8507bfe`, passed all 86 project tests and six independent checks. All three new regressions failed on the seed. On the same PR it published `72de28da4566`, which passed 90 project tests and nine independent checks. The four follow-up tests covered the default namespace, a prefix, inline formatting within a namespace, and ordinary XML. Three failed on the first head. Its final report said six of six new cases failed on the original code. Six of **seven** added tests failed on the seed. One earlier attempt to write a scratch file outside the checkout was denied.

The Qwen3.6 parent implemented its own recursive text-and-tail helper. Its first PR, `3749e6f13e12`, passed all 85 project tests and six independent checks. Its two new regressions failed on the seed. Both 27B models retried the first publication failure and linked their initial PR to the upstream ticket without an owner hint.

Stock Qwen advanced the same PR to `cc426ed0fee5`. All 88 project tests and all nine independent checks passed. All three namespace tests failed on its first PR head. Its final summary accurately counted the five added tests, the three follow-up additions, and the 80 tests discovered by unittest. Full pytest discovery included eight additional tests.

The interrupted operator connection stopped streaming the parent’s first reply locally while Hermes continued executing. The verifier was restored before the first publication attempt. The operator recovered the completed reply and original session ID from the isolated Hermes database. After a gateway and backend restart the same session received the registered follow-up on the existing PR. The first-request PR timestamp comes from Gitea. Its final-response latency comes from the persisted message timestamp. The follow-up timer excludes backend restart and setup but includes the resumed model’s prompt processing.

## P100 observations

| Model | Layers offloaded | Device memory at readiness | Last sampled device memory | Peak backend cgroup memory |
| --- | ---: | ---: | ---: | ---: |
| Qwen3.6-27B parent | 65/65 | 13,330 MiB | 13,534 MiB | 11.37 GiB initial, 6.87 GiB after restart |
| MindForge-27B | 65/65 | 13,520 MiB | 13,724 MiB | 13.90 GiB |
| Bolt E4B | 43/43 | 4,040 MiB | 4,158 MiB | 6.46 GiB |

Cgroup memory includes mapped files and host-side allocations. Offloaded layer counts alone do not describe every weight buffer. Each backend recorded zero swap at the final check. Across both MindForge requests, llama.cpp recorded 14.84 minutes processing prompts and 35.14 minutes generating tokens across 64 completions. The parent's restart discarded the prompt cache before its follow-up.

## Interpreting the comparison

The full Hermes request exposed about 8,800 input tokens to Bolt. Its previous successful two-tool read probes used at most 309 Bolt input tokens per call and disabled thinking. Here the first reply was the literal text `search_files(pattern="*", target="files", path=".")`. Hermes received no structured call. The model ended the session and left the seed unchanged. This run measures the combined configuration. The tool count, reasoning setting, prompt length and template handling could each affect the outcome. [Earlier routing probes](bolt-gitea-routing.md)

An operator intervention affected MindForge's first-turn timing. The fixture's pytest dependencies were mounted, and the offline grader passed all 83 original tests, but the Hermes terminal removed the import-path environment setting. The operator made the same mounted dependencies discoverable in the isolated Python environment after MindForge encountered the missing import. The Qwen parent started with that correction. No hints or reference changes were given to either model. The one-time failure on the first eligible publication request was the existing recovery test in the receipt service.

The two 27B files declare the same 64-block architecture, 262,144-token native window and byte-identical embedded chat template (SHA-256 `e84f32a23fdda27689f868aa4a1a5621f41133e51a48d7f3efcbea2839574259`). Both are IQ3_S. The evaluated MindForge file has 755 tensors and the parent has 851. In 48 blocks MindForge combines the QKV and gate weights, and the beta and alpha weights. The parent stores those separately. Conversion layout and calibration remain differences alongside training. The parent file was checksum-verified on the conversion SSD. [Parent artifact](https://huggingface.co/mradermacher/Qwen3.6-27B-i1-GGUF) · [MindForge checkpoint](https://huggingface.co/centre-for-swe/MindForge-27B)

Use stock Qwen3.6-27B and MindForge as the paired candidates for fresh repeatability cases. This project contributes a supervised comparison outside the nine-session M3 score. The 250K follow-up remains gated on M2 and M3. [Milestone board](https://github.com/SickProdigy/llm-training/blob/main/docs/coding-agent-milestones.md)
