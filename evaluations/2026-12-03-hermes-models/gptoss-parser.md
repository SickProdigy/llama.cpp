# gpt-oss 20B parser and P100 probe

The retained MXFP4 model passed the two-turn synthetic tool probe with the b12723 patched backend. It emitted a structured fixture lookup with the expected argument and returned the exact result code in the next reply without repeating the call.

The P100 loaded 25 of 25 layers and allocated a 98,304-token slot with two CUDA KV buffers of 648 and 5.06 MiB. GPU usage at readiness was 12,220 MiB with 4,055 MiB free. Backend readiness took about 153 seconds. This establishes the basic tool-history path. The historical malformed recipient/channel case and fresh Hermes coding remain open.

A fresh matched Hermes inventory run completed in 99 seconds with 11 tool calls and exit zero. The exported checkout passed all four independent checks. The new regression failed against the baseline, and terminal output verified the final claim of three passing project tests. The initial coding launcher stopped before model exposure. The successful attempt used a detached runner and a durable log.
