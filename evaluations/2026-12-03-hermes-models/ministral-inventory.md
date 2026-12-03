# Ministral 8B fit and storage interruption

Ministral 3 8B Instruct Q5_K_M loaded 35 of 35 layers on the P100 with a 98,304-token slot. CUDA KV allocation was 3,672 MiB. At readiness nvidia-smi reported 9,904 MiB used and 6,371 MiB free.

During the trial, available space on the filesystem mounted at /config fell to 106,954,506,240 bytes, below the 100 GiB reserve. The runner was stopped and removed its containers. Hermes produced only its initialization event, so this trial supplies a fit measurement and no coding score. A separate earlier attempt had stopped at storage preflight.

After space was recovered, a fresh matched attempt completed in 69 seconds measured around the CLI, with ten tool calls and a captured checkout. Only the inventory module and its tests changed. The actor reported a defaultdict repair and a new regression, and the terminal recorded three passing tests. The independent suite passed four of four checks, and the authored regression failed against the baseline. The restart reproduced the GPU fit measurement above.
