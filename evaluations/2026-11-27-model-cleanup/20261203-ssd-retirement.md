# SSD retirement for the P100 comparison

On December 3 the owner authorized retiring unused files to make room for testing in the SSD model directory. Two files totaling 17,785,572,448 bytes were hashed and removed after checking running container references. Free space after retirement and before the Granite copy was approximately 118 GiB.

| File | Bytes | SHA-256 | Reason |
| --- | ---: | --- | --- |
| MiMo-V2.6-Distill-Qwen-9B-Q8_0.gguf | 9,545,979,424 | `2fad0aa11bb9e7aa491ff12f768954f9dd0a6e7d4ce4a897ca73ec420f3b90ae` | Higher precision provided no demonstrated workflow advantage in the [matched Announcer comparison](../2026-11-27-mimo-local-training/fresh-announcer-comparison.md). Q6 remains available. |
| Ministral-3-14B-Instruct-2512-Q4_K_M.gguf | 8,239,593,024 | `824e0f3373e69b84f2cae46fdcb9bd1ebc6ab3bfc7acc125d818b7b8178cc613` | The older [focused evaluation](../2026-11-19-public-models/investigation.md) missed strict contribution checks. The queued Ministral 8B Instruct remains available. |

The Granite HDD probe was stopped during loading after about 1.68 GB of disk reads. Docker had verified the staging mount. The SSD transfer began after retirement and is subject to verification against the publisher checksum before the new path is used.
