# Served stats

Rendered 2027-01-02 14:13 UTC from `stats/*.json`, the ledger every `harness run` and `harness export` adds to (`python3 -m harness stats` renders it again). Aggregate tok/s, greedy, 256-token replies, the recipe's own ruler; engine rounds from the server's own counters.

## Overview: by model and hardware

Aggregate tok/s as prose/code/structured/list; first token in seconds (one stream / the most streams); weights = resident model weights.

| model | type | weights | hardware | one stream | most streams: total | first token (s) | suite | measured |
|---|---|---:|---|---:|---:|---:|---|---|
| [ACE-Music-V1-Flash](https://github.com/cantkow/ace-music-v1-flash-bf16-m5-ultra) | BF16 | 12.7 GiB | 1x Apple M5 Ultra (256 GB), macOS | 1.32x RT |  |  | music 3/3 | 2026-12-12 |
| Ajax-9B (Official Weights BF16 + PEFT LoRA + MTP) | BF16 | 18.2 GiB | 1x Apple M5 Ultra (256 GB unified), macOS | 54/63/64/65 | 2: 73/204/202/241 | 0.10 / 0.14-0.27 | logic 10/10 -> 7/10, gsm8k 49/50, mmlu 44/57, vis 4/6, voxel FAIL (0px), gpu-demos 0/6 | 2027-01-01 |
| Ajax-9B (Official Weights BF16 + PEFT LoRA + MTP) | BF16 | 18.2 GiB | 1x NVIDIA RTX 5090 (32 GB), Ubuntu 24.04 | 72/85/83/91 | 2: 138/171/160/198 | 0.04 / 0.06-0.07 | logic 9/10 -> 7/10, gsm8k 49/50, mmlu 45/57, vis 4/6, voxel FAIL (0px), gpu-demos 0/6 | 2027-01-01 |
| [Amazon Ergo (1.1T / 55B active), EXL3 4.0 bpw mcg + Q4_64 dense + Ergo-dspark](https://github.com/cantkow/ergo-exl3-2x-m5-ultra) | EXL3 4.0bpw | 552.3 GiB | 2x Apple M5 Ultra (512 GB unified each), Thunderbolt 5 RDMA (MCDMA), macOS | 34/37/40/33 | 2: 40/43/41/43 | 0.15 / 0.23-0.41 | logic 9/10 -> 10/10 | 2026-12-08 |
| [Bimo-7B-CyberAgent, bf16](https://github.com/cantkow/bimo-7b-cyberagent-bf16-m5-ultra) | BF16 | 14.2 GiB | 1x Apple M5 Ultra (256 GB unified), macOS | 56/55/56/55 | 2: 111/103/111/114 | 0.07 / 0.11-0.11 |  | 2026-11-24 |
| [Bimo-7B-CyberAgent, bf16](https://github.com/cantkow/bimo-7b-cyberagent-bf16-m5-ultra) | BF16 | 14.2 GiB | 1x Apple M5 Ultra (256 GB unified), macOS | 53/54/56/56 |  | 0.07 |  | 2026-11-24 |
| Blackfrost NemoChonk-Nano-95B-A7B-Preview-Derisked (MXFP4/LBF11 + Tree-DFlash2) | MXFP4 | 59.0 GiB | 1x Apple M5 Ultra (256 GB unified), macOS | spec 164.6 (1.57x) |  |  | logic 9/10 -> 10/10, gsm8k 49/50, mmlu 44/57, vis 6/6, voxel FAIL (0px), gpu-demos 2/6 | 2027-01-01 |
| [Cyber-Frost-35B-NVFP4 (Qwen4-35B-A3B) + DFlash2](https://github.com/cantkow/cyber-frost-35b-nvfp4-5090-dflash2) | NVFP4 | 25.3 GiB | 1x NVIDIA RTX 5090 (32 GB) | spec 300.6 (1.90x) |  |  | logic 9/10 -> 10/10, vis 6/6 | 2026-12-09 |
| [Cyber-Frost-35B-NVFP4 (Qwen4-35B-A3B) + MTP](https://github.com/cantkow/cyber-frost-35b-nvfp4-5090) | NVFP4 | 25.3 GiB | 1x NVIDIA RTX 5090 (32 GB) | 273/331/308/304 |  | 0.02 | logic 9/10 -> 10/10, tools 53/60, json 28/30, gsm8k 246/250, mmlu 299/342, humaneval 153/164, ifeval 117/150 | 2026-12-04 |
| [DeepSeek-V4.1-Flash-1017 (1M context)](https://github.com/cantkow/deepseek-v41-flash-1017-2x-dgx-sparks) | EXL3 2.9bpw | 196.3 GiB | 2x NVIDIA DGX Spark (GB10, 128 GB unified each), TP=2 over RoCE | logic 44.2 |  |  | logic 10/10 -> 10/10 | 2026-12-05 |
| [DeepSeek-V4.1-Flash-1017 EXL3 2.9bpw](https://github.com/cantkow/deepseek-v41-flash-1017-2x-dgx-sparks) | EXL3 2.9bpw | 196.3 GiB | 2x NVIDIA DGX Spark (GB10, 128 GB unified each), TP=2 over RoCE | 55/100/62/71 | 4: 106/162/112/179 | 0.19 / 0.73-0.99 |  | 2026-10-18 |
| [DeepSeek-V4.1-Flash-1017 EXL3 2.9bpw](https://github.com/cantkow/deepseek-v41-flash-1017-2x-dgx-sparks) | EXL3 2.9bpw | 196.3 GiB | 2x NVIDIA DGX Spark (GB10, 128 GB unified each), TP=2 over RoCE | 58/90/66/71 | 8: 149/209/147/207 | 0.19 / 1.38-1.86 | logic 10/10 -> 10/10, vis 6/6 | 2026-12-07 |
| [DeepSeek-V4.1-Flash-1017 EXL3 2.9bpw](https://github.com/cantkow/deepseek-v41-flash-1017-2x-dgx-sparks) | EXL3 2.9bpw | 196.3 GiB | 2x NVIDIA DGX Spark (GB10, 128 GB unified each), TP=2 over RoCE | 53/98/61/69 | 4: 106/158/111/176 | 0.20 / 0.75-1.00 |  | 2026-10-18 |
| [DeepSeek-V4.1-Flash-1017 EXL3 2.9bpw](https://github.com/cantkow/deepseek-v41-flash-1017-2x-dgx-sparks) | EXL3 2.9bpw | 196.3 GiB | 2x NVIDIA DGX Spark (GB10, 128 GB unified each), TP=2 over RoCE | 55/101/63/71 | 4: 104/156/109/173 | 0.19 / 0.41-0.64 |  | 2026-10-17 |
| DeepSeek-V4.1-Flash-1017 EXL3 2.9bpw abliterated | EXL3 2.9bpw | 196.3 GiB | 2x NVIDIA DGX Spark (GB10, 128 GB unified each), TP=2 over RoCE | 65/95/87/95 | 8: 226/319/250/359 | 0.10 / 1.76-3.96 |  | 2026-10-20 |
| [DeepSeek-V4.1-Flash-1017 Keys EXL3 2.9bpw](https://github.com/cantkow/deepseek-v41-flash-1017-2x-dgx-sparks) | EXL3 2.9bpw | 199.3 GiB | 2x NVIDIA DGX Spark (GB10, 128 GB unified each), TP=2 over dual-rail RoCE (MTU 4096) | 58/94/70/67 | 8: 142/209/168/215 | 0.19 / 1.33-1.74 | logic 10/10 -> 10/10, vis 6/6 | 2026-12-07 |
| [DeepSeek-V4.1-Flash-1017, 2/3-bit experts](https://github.com/cantkow/deepseek-v41-flash-mlx-m5-ultra) | MLX 2/3-bit | 200.5 GiB | 1x Apple M5 Ultra (256 GB unified), macOS | 73/104/88/99 | 2: 96/115/111/147 | 0.11 / 0.22-0.28 | tools 58/60, json 30/30, gsm8k 246/250, mmlu 307/342, ifeval 129/150 | 2026-10-23 |
| [DeepSeek-V4.1-Flash-1214 (EXL3 2.0bpw mcg + 6bpw dense + DSpark)](https://github.com/cantkow/deepseek-v41-flash-1214-exl3-m5-ultra) | EXL3 2.0bpw | 143.7 GiB | 1x Apple M5 Ultra (256 GB unified), macOS | 96/156/136/142 |  | 0.00 | logic 10/10 -> 10/10, gsm8k 50/50, mmlu 46/57, vis 6/6 | 2026-12-15 |
| [DeepSeek-V4.1-Flash-1214 (EXL3 2.5bpw mcg + 6bpw dense + DSpark)](https://github.com/cantkow/deepseek-v41-flash-1214-exl3-m5-ultra) | EXL3 2.5bpw | 175.3 GiB | 1x Apple M5 Ultra (256 GB unified), macOS | 87/172/137/143 |  | 0.00 | logic 10/10 -> 10/10, gsm8k 50/50, mmlu 48/57, vis 6/6, voxel FAIL (32px) | 2026-12-15 |
| [DeepSeek-V4.1-Flash-1214 (EXL3 3.0bpw mcg + 6bpw dense + DSpark)](https://github.com/cantkow/deepseek-v41-flash-1214-exl3-m5-ultra) | EXL3 3.0bpw | 207.0 GiB | 1x Apple M5 Ultra (256 GB unified), macOS | 91/152/142/147 |  | 0.00 | logic 10/10 -> 10/10, gsm8k 50/50, mmlu 50/57, vis 6/6, voxel FAIL (103px) | 2026-12-15 |
| [DeepSeek-V4.1-Flash-1214 (EXL3 3.0bpw mcg + 6bpw dense + DSpark)](https://github.com/cantkow/deepseek-v41-flash-1214-exl3-m5-ultra) | EXL3 3.0bpw | 207.0 GiB | 1x Apple M5 Ultra (512 GB unified), macOS | spec 101.5 (2.03x) |  |  | logic 10/10 -> 10/10, gsm8k 49/50, mmlu 50/57, vis 6/6 | 2026-12-14 |
| [DeepSeek-V4.1-Flash-1214 (EXL3 3.5bpw mcg + 6bpw dense + DSpark)](https://github.com/cantkow/deepseek-v41-flash-1214-exl3-m5-ultra) | EXL3 3.5bpw | 238.6 GiB | 1x Apple M5 Ultra (512 GB unified), macOS | spec 99.0 (2.00x) |  |  | logic 10/10 -> 10/10, gsm8k 50/50, mmlu 48/57, vis 6/6 | 2026-12-15 |
| [DeepSeek-V4.1-Flash-1214 (EXL3 4.0bpw mcg + 6bpw dense + DSpark)](https://github.com/cantkow/deepseek-v41-flash-1214-exl3-m5-ultra) | EXL3 4.0bpw | 270.0 GiB | 1x Apple M5 Ultra (512 GB unified), macOS | spec 99.7 (1.94x) |  |  | logic 10/10 -> 10/10, gsm8k 50/50, mmlu 47/57, vis 6/6 | 2026-12-15 |
| [DeepSeek-V4.1-Flash-1214 Keys EXL3 2.92bpw](https://github.com/MiaAI-Lab/DeepSeek-V4.1-Flash-1214-2x-DGX-Sparks) | EXL3 2.92bpw | - | 2x NVIDIA DGX Spark (GB10, 128 GB unified each), TP=2 over dual-rail RoCE (MTU 4096) | 64/107/81/101 | 4: 125/189/154/221 | 0.16 / 0.39-0.53 | logic 10/10 -> 10/10, gsm8k 50/50, mmlu 48/57, vis 6/6, voxel FAIL (0px), gpu-demos 2/5 | 2026-12-19 |
| [DeepSeek-V4.1-Flash-1214-DERISKED (EXL3 2.5bpw mcg + 6bpw dense + DSpark)](https://github.com/cantkow/deepseek-v41-flash-1214-exl3-m5-ultra) | EXL3 2.5bpw | 175.3 GiB | 1x Apple M5 Ultra (512 GB unified), macOS | spec 114.6 (2.12x) |  |  | logic 10/10 -> 10/10, gsm8k 50/50, mmlu 48/57, vis 6/6, voxel FAIL (0px), gpu-demos 2/5 | 2026-12-22 |
| [DeepSeek-V4.1-Flash-1214-DERISKED (EXL3 2.5bpw mcg + 6bpw dense + DSpark)](https://github.com/cantkow/deepseek-v41-flash-1017-2x-dgx-sparks) | EXL3 2.5bpw | 175.3 GiB | 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), TP=2 over dual-rail 200 GbE RoCE RDMA, Ubuntu Linux | spec 48.1 (1.57x) |  |  | logic 10/10 -> 10/10, gsm8k 50/50, mmlu 49/57 | 2026-12-22 |
| [DeepSeek-V4.1-Flash-1214-DERISKED EXL3 2.92bpw (v1.7.2)](https://github.com/MiaAI-Lab/DeepSeek-V4.1-Flash-1214-2x-DGX-Sparks) | EXL3 2.92bpw | - | 2x NVIDIA DGX Spark (GB10, 128 GB unified each), TP=2 over dual-rail RoCE (MTU 9000) | 59/106/77/92 | 4: 135/203/161/224 | 0.15 / 0.52-0.84 | logic 10/10 -> 10/10, gsm8k 49/50, mmlu 49/57, vis 6/6, voxel FAIL (0px), gpu-demos 2/6 | 2026-12-31 |
| [DeepSeek-V4.1-Flash-Abyss1-EXL3-3.0bpw](https://github.com/cantkow/dsv41-abliterated-exl3-m5-ultra) | EXL3 3.0bpw | 207.0 GiB | 1x Apple M5 Ultra (256 GB unified), macOS | reference |  |  | voxel PASS (0px) | 2026-12-13 |
| [GLM-5.3-DERISKED-Cyber, EXL3 4bpw + DFlash2, 1M context](https://github.com/cantkow/glm53-derisked-exl3-m5-ultra) | EXL3 4.0bpw | 391.6 GiB | 1x Apple M5 Ultra (512 GB unified), macOS | 30/43/40/49 | 2: 35/42/36/69 | 0.07 / 0.10-0.10 | tools 58/60, json 30/30, gsm8k 243/250, mmlu 295/342, ifeval 104/150 | 2026-12-04 |
| [GLM-5.3-Flash (EXL3 v2 2.5bpw + DFlash2, v1210)](https://github.com/MiaAI-Lab/GLM-5.3-Flash-1210-DGX-Spark) | EXL3 2.5bpw | 97.0 GiB | 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), dual-rail 200 GbE RoCEv2 RDMA, Ubuntu Linux | spec 83.7 (2.19x) |  |  | logic 10/10 -> 10/10, gsm8k 48/50, mmlu 51/57, vis 6/6, voxel FAIL (0px), gpu-demos 0/6 | 2027-01-02 |
| [GLM-5.3-Flash EXL3 4bpw](https://github.com/cantkow/glm53-flash-exl3-2x-dgx-sparks) | EXL3 4.0bpw | 163.6 GiB | 2x NVIDIA DGX Spark (GB10, 128 GB unified each), TP=2 over RoCE | 42/60/57/58 |  | 0.17 | json 30/30, ifeval 103/150 | 2026-10-17 |
| [GLM-5.3-Flash EXL3 4bpw](https://github.com/cantkow/glm53-flash-exl3-2x-dgx-sparks) | EXL3 4.0bpw | 163.6 GiB | 2x NVIDIA DGX Spark (GB10, 128 GB unified each), TP=2 over RoCE | 27/48/39/33 | 8: 78/115/98/110 | 0.18 / 1.49-1.83 |  | 2026-10-17 |
| [GLM-5.3-Flash EXL3 4bpw](https://github.com/cantkow/glm53-flash-exl3-2x-dgx-sparks) | EXL3 4.0bpw | 163.6 GiB | 2x NVIDIA DGX Spark (GB10, 128 GB unified each), TP=2 over RoCE | -/-/-/- | 16: 107/120/119/130 |  / 2.69-3.38 |  | 2026-10-18 |
| [GLM-5.3-Flash EXL3 4bpw](https://github.com/cantkow/glm53-flash-exl3-2x-dgx-sparks) | EXL3 4.0bpw | 163.6 GiB | 2x NVIDIA DGX Spark (GB10, 128 GB unified each), TP=2 over RoCE | -/-/-/- | 16: 106/120/131/138 |  / 1.32-1.62 |  | 2026-10-18 |
| [GLM-5.3-Flash EXL3 4bpw](https://github.com/cantkow/glm53-flash-exl3-2x-dgx-sparks) | EXL3 4.0bpw | 163.6 GiB | 2x NVIDIA DGX Spark (GB10, 128 GB unified each), TP=2 over RoCE | -/-/-/- | 16: 117/134/148/159 |  / 1.34-1.66 |  | 2026-10-18 |
| [GLM-5.3-Flash EXL3 4bpw](https://github.com/cantkow/glm53-flash-exl3-2x-dgx-sparks) | EXL3 4.0bpw | 163.6 GiB | 2x NVIDIA DGX Spark (GB10, 128 GB unified each), TP=2 over RoCE |  |  |  | json 30/30, ifeval 103/150 | 2026-10-17 |
| [GLM-5.3-Flash EXL3 4bpw](https://github.com/cantkow/glm53-flash-exl3-2x-dgx-sparks) | EXL3 4.0bpw | 163.6 GiB | 2x NVIDIA DGX Spark (GB10, 128 GB unified each), TP=2 over RoCE | 28/38/33/31 | 16: 124/156/150/145 | 0.18 / 8.50-17.20 |  | 2026-10-16 |
| [GLM-5.3-Flash EXL3 4bpw](https://github.com/cantkow/glm53-flash-exl3-2x-dgx-sparks) | EXL3 4.0bpw | 163.6 GiB | 2x NVIDIA DGX Spark (GB10, 128 GB unified each), TP=2 over RoCE | 28/39/34/31 | 16: 86/101/100/102 | 0.18 / 3.23-3.72 |  | 2026-10-17 |
| [GLM-5.3-Flash, EXL3 4 bpw](https://github.com/cantkow/glm53-flash-exl3-2x-dgx-sparks) | EXL3 4.0bpw | 163.6 GiB | 2x NVIDIA DGX Spark (GB10, 128 GB unified each), TP=2 over RoCE | 46/69/57/59 |  | 0.18 | tools 59/60, json 30/30, gsm8k 246/250, mmlu 292/342, humaneval 159/164, ifeval 118/150 | 2026-10-14 |
| [GLM-5.3-Flash, MLX 4-bit](https://github.com/cantkow/glm53-flash-mlx4bit-m5-ultra) | MLX 4-bit | 169.2 GiB | 1x Apple M5 Ultra (256 GB unified), macOS | 91/103/97/94 | 3: 118/133/134/153 | 0.11 / 0.26-0.34 |  | 2026-11-09 |
| [GLM-5.3-Flash-DERISKED-Cyber (EXL3 4bpw + DFlash2)](https://github.com/cantkow/glm53-flash-exl3-2x-dgx-sparks) | EXL3 4bpw | 163.6 GiB | 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), dual-rail 200 GbE RoCEv2 RDMA, Ubuntu Linux | spec 40.6 (2.39x) |  |  | logic 10/10 -> 10/10, gsm8k 50/50, mmlu 46/57, vis 6/6 | 2027-01-01 |
| GLM-5.4 EXL3 (2.08 bpw mixed, 1M Q4 KV) | EXL3 2.08bpw | 192.7 GiB | 1x Apple M5 Ultra (512 GB unified; 225 GiB footprint fits 256 GB), macOS | spec 21.9 (1.62x) |  |  | logic 10/10 -> 10/10, gsm8k 48/50, mmlu 49/57, vis 6/6 | 2026-12-25 |
| [GLM-5.4 EXL3 (2.0bpw MoE + 3bpw Dense + DFlash2)](https://github.com/cantkow/glm54-exl3-2p0bpw-m5-ultra) | EXL3 2.0bpw | 184.2 GiB | 1x Apple M5 Ultra (512 GB unified), macOS | spec 51.3 (2.16x) |  |  | logic 10/10 -> 10/10, gsm8k 49/50, mmlu 49/57, vis 6/6 | 2026-12-31 |
| GLM-5.4 EXL3 (2.5bpw MoE + 4bpw Dense + DFlash2) | EXL3 2.5bpw | - | 1x Apple M5 Ultra (512 GB unified), macOS | spec 35.9 (2.23x) |  |  | logic 10/10 -> 10/10, gsm8k 49/50, mmlu 48/57, vis 6/6 | 2026-12-30 |
| GLM-5.4 EXL3 (4.00 bpw, 1M Q8 KV) | EXL3 4bpw | 357.0 GiB | 1x Apple M5 Ultra (512 GB unified), macOS | spec 22.6 (1.74x) |  |  | logic 10/10 -> 9/10, gsm8k 50/50, mmlu 49/57, vis 6/6 | 2026-12-25 |
| GLM-5.4 FITQ 2.0 (1.85 bpw mixed, 1M Q4 KV) | FITQ2 1.85bpw | 176.3 GiB | 1x Apple M5 Ultra (512 GB unified; 216 GiB footprint fits 256 GB), macOS | spec 18.4 (1.36x) |  |  | logic 9/10 -> 10/10, gsm8k 50/50, mmlu 48/57, vis 6/6 | 2026-12-25 |
| [GLM-5.4 FITQ 2.0 (2.0bpw MoE + 3bpw Dense + DFlash2)](https://github.com/cantkow/glm54-fitq2-2p0bpw-m5-ultra) | FITQ2 2.0bpw | 184.1 GiB | 1x Apple M5 Ultra (512 GB unified), macOS | spec 56.8 (2.28x) |  |  | logic 10/10 -> 10/10, gsm8k 49/50, mmlu 48/57, vis 6/6, voxel FAIL (0px), gpu-demos 0/6 | 2026-12-31 |
| GLM-5.4 Official Weights (MXFP8 + DFlash2) | MXFP8 | 726.6 GiB | 2x Apple M5 Ultra (512 GB unified, TB5 RDMA), macOS | spec 16.7 (2.35x) |  |  | logic 10/10 -> 10/10, gsm8k 50/50, mmlu 50/57, vis 6/6 | 2026-12-30 |
| GLM-5.4 Official Weights (MXFP8) | MXFP8 | 726.6 GiB | 2x Apple M5 Ultra (512 GB unified, TB5 RDMA), macOS | spec 13.6 (1.89x) |  |  | logic 10/10 -> 10/10, gsm8k 50/50, mmlu 49/57, vis 6/6 | 2026-12-23 |
| Gemini Neon | Cloud API | - | Cloud Reference (Frontier) | reference |  |  | voxel PASS (0px), gpu-demos 6/6 | 2026-12-22 |
| Gemma 4 12B, MLX 4-bit + MTP assistant | MLX 4-bit | 6.3 GiB | 1x Apple M5 Ultra (256 GB unified), macOS | 140/223/205/248 |  | 0.04 | tools 58/60, json 30/30, gsm8k 239/250, mmlu 264/342 | 2026-10-16 |
| Gemma 4 12B, oQ8e (8-bit) + MTP assistant | oQ8e 8-bit | 11.9 GiB | 1x Apple M5 Ultra (256 GB unified), macOS | 93/142/146/158 | 4: 262/324/328/340 | 0.05 / 0.12-0.12 |  | 2026-10-16 |
| Gemma 4 31B, MLX 4-bit + DFlash | MLX 4-bit | 17.1 GiB | 1x Apple M5 Ultra (256 GB unified), macOS | 87/158/157/130 |  | 0.08 |  | 2026-10-16 |
| Gemma 4 31B, oQ8e (8-bit) + DFlash | oQ8e 8-bit | 31.4 GiB | 1x Apple M5 Ultra (256 GB unified), macOS | 40/63/52/55 | 4: 110/173/142/180 | 0.10 / 0.24-0.27 |  | 2026-10-16 |
| Hy4-flash (EXL3 2.5bpw MoE + 4bpw dense + DFly2) | EXL3 2.5bpw | 109.1 GiB | 1x Apple M5 Ultra (256 GB unified), macOS | spec 108.9 (1.80x) |  |  | logic 9/10 -> 10/10, gsm8k 50/50, mmlu 47/57 | 2026-12-16 |
| Hy4-flash (EXL3 2.5bpw mul1 + DFly2) | EXL3 2.5bpw | 110.4 GiB | 1x Apple M5 Ultra (256 GB unified), macOS | spec 95.0 (1.84x) |  |  | logic 9/10 -> 10/10, gsm8k 50/50, mmlu 47/57 | 2026-12-16 |
| [Hy4-flash (EXL3 3.5bpw MoE + 4bpw dense + DFly2)](https://github.com/cantkow/hy4-flash-exl3-m5-ultra) | EXL3 3.5bpw | 126.4 GiB | 1x Apple M5 Ultra (256 GB unified), macOS | spec 103.6 (1.76x) |  |  | logic 9/10 -> 10/10, gsm8k 50/50, mmlu 48/57, vis 6/6, voxel FAIL (19px) | 2026-12-17 |
| Hy4-flash (EXL3 3.5bpw mul1 + DFly2) | EXL3 3.5bpw | 128.5 GiB | 1x Apple M5 Ultra (256 GB unified), macOS | spec 89.3 (1.78x) |  |  | logic 9/10 -> 10/10, gsm8k 50/50, mmlu 48/57 | 2026-12-16 |
| Hy4-flash (EXL3 4.0bpw MoE + 4bpw dense + DFly2) | EXL3 4.0bpw | 135.1 GiB | 1x Apple M5 Ultra (256 GB unified), macOS | spec 101.3 (1.73x) |  |  | logic 8/10 -> 10/10, gsm8k 50/50, mmlu 48/57 | 2026-12-16 |
| [Hy4.1-flash EXL3 2.5bpw dense4 (mul1 + DFly2.1)](https://github.com/cantkow/hy41-flash-exl3-2p5bpw-m5-ultra) | EXL3 2.5bpw | 86.8 GiB | 1x Apple M5 Ultra (512 GB unified), macOS | spec 78.1 (1.61x) |  |  | logic 10/10 -> 10/10, gsm8k 50/50, mmlu 50/57, vis 6/6 | 2026-12-29 |
| [Hy4.1-flash EXL3 2.5bpw dense4 (mul1 + DFly2.1, 1x Spark)](https://github.com/cantkow/hy41-flash-exl3-2p5bpw-dgx-spark) | EXL3 2.5bpw | 86.8 GiB | 1x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified), Ubuntu Linux | spec 31.1 (1.55x) |  |  | logic 9/10 -> 10/10, gsm8k 50/50, mmlu 49/57, vis 6/6 | 2026-12-29 |
| [Hy4.1-flash EXL3 2.5bpw dense4 (mul1 + DFly2.1, 256 GB M5 Ultra)](https://github.com/cantkow/hy41-flash-exl3-2p5bpw-m5-ultra) | EXL3 2.5bpw | 86.8 GiB | 1x Apple M5 Ultra (256 GB unified), macOS | spec 77.3 (1.56x) |  |  | logic 10/10 -> 10/10, gsm8k 50/50, mmlu 50/57, vis 6/6 | 2026-12-30 |
| [Hy4.1-flash EXL3 2.5bpw dense4 (mul1 + DFly2.1, 2x Spark)](https://github.com/cantkow/hy41-flash-exl3-2p5bpw-dgx-spark) | EXL3 2.5bpw | 86.8 GiB | 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), TP=2 over dual-rail 200 GbE RoCE RDMA, Ubuntu Linux | spec 48.8 (1.53x) |  |  | logic 10/10 -> 10/10, gsm8k 50/50, mmlu 48/57, vis 6/6 | 2026-12-29 |
| Hy4.1-flash EXL3 3.0bpw (mul1 + DFly2.1) | EXL3 3.0bpw | - | 1x Apple M5 Ultra (512 GB unified), macOS | spec 52.8 (1.57x) |  |  | logic 10/10 -> 10/10, gsm8k 50/50, mmlu 51/57, vis 6/6, voxel FAIL (0px), gpu-demos 2/6 | 2026-12-29 |
| Hy4.1-flash EXL3 3.0bpw (mul1) | EXL3 3.0bpw | - | 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), TP=2 over dual-rail 200 GbE RoCE RDMA, Ubuntu Linux | logic 21.9 |  |  | logic 10/10 -> 10/10, gsm8k 50/50, mmlu 50/57, vis 6/6, voxel FAIL (0px), gpu-demos 1/6 | 2026-12-29 |
| Hy4.1-flash EXL3 3.0bpw dense4 (mul1 + DFly2.1) | EXL3 3.0bpw | - | 1x Apple M5 Ultra (512 GB unified), macOS | spec 79.8 (1.64x) |  |  | logic 10/10 -> 10/10, gsm8k 50/50, mmlu 50/57, vis 6/6 | 2026-12-29 |
| [Hy4.1-flash EXL3 3.0bpw dense6 (mul1 + DFly2.1)](https://github.com/cantkow/hy41-flash-exl3-3bpw-m5-ultra) | EXL3 3.0bpw | - | 1x Apple M5 Ultra (512 GB unified), macOS | spec 70.1 (1.56x) |  |  | logic 10/10 -> 10/10, gsm8k 50/50, mmlu 51/57, vis 6/6 | 2026-12-29 |
| [Hy4.1-flash EXL3 3.0bpw dense6 (mul1 + DFly2.1)](https://github.com/cantkow/hy41-flash-exl3-3bpw-2x-dgx-sparks) | EXL3 3.0bpw | - | 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), TP=2 over dual-rail 200 GbE RoCE RDMA, Ubuntu Linux | spec 43.9 (1.41x) |  |  | logic 9/10 -> 10/10, gsm8k 50/50, mmlu 49/57, vis 6/6 | 2026-12-29 |
| Hy4.1-flash EXL3 3.0bpw dense8 (mul1 + DFly2.1) | EXL3 3.0bpw | - | 1x Apple M5 Ultra (512 GB unified), macOS | spec 67.9 (1.62x) |  |  | logic 9/10 -> 10/10, gsm8k 50/50, mmlu 51/57, vis 6/6 | 2026-12-29 |
| [Hy4.1-flash FITQ 2.0 2.5bpw dense4 (fq2p5 + DFly2.1, 1x Spark)](https://github.com/cantkow/hy41-flash-fitq2-2p5bpw-dgx-spark) | FITQ2 2.5bpw | 86.8 GiB | 1x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified), Ubuntu Linux | spec 31.7 (1.48x) |  |  | logic 10/10 -> 10/10, gsm8k 50/50, mmlu 50/57, vis 6/6 | 2026-12-30 |
| [Hy4.1-flash FITQ 2.0 2.5bpw dense4 (fq2p5 + DFly2.1, 256 GB M5 Ultra)](https://github.com/cantkow/hy41-flash-fitq2-2p5bpw-m5-ultra) | FITQ2 2.5bpw | 86.8 GiB | 1x Apple M5 Ultra (256 GB unified), macOS | spec 85.9 (1.58x) |  |  | logic 10/10 -> 10/10, gsm8k 50/50, mmlu 51/57, vis 6/6 | 2026-12-30 |
| [Hy4.1-flash FITQ 2.0 2.5bpw dense4 (fq2p5 + DFly2.1, 2x Spark)](https://github.com/cantkow/hy41-flash-fitq2-2p5bpw-dgx-spark) | FITQ2 2.5bpw | 86.8 GiB | 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), TP=2 over dual-rail 200 GbE RoCE RDMA, Ubuntu Linux | spec 50.0 (1.54x) |  |  | logic 10/10 -> 10/10, gsm8k 50/50, mmlu 50/57, vis 6/6 | 2026-12-30 |
| Hy4.1-flash FITQ 2.0 3.0bpw (fq3 + DFly2.1) | FITQ2 3.0bpw | - | 1x Apple M5 Ultra (512 GB unified), macOS | spec 56.7 (1.52x) |  |  | logic 8/10 -> 10/10, gsm8k 50/50, mmlu 50/57, vis 6/6, voxel FAIL (0px), gpu-demos 2/6 | 2026-12-28 |
| Hy4.1-flash FITQ 2.0 3.0bpw (fq3) | FITQ2 3.0bpw | - | 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), TP=2 over dual-rail 200 GbE RoCE RDMA, Ubuntu Linux | logic 21.6 |  |  | logic 9/10 -> 10/10, gsm8k 50/50, mmlu 50/57, vis 6/6, voxel FAIL (0px), gpu-demos 1/6 | 2026-12-28 |
| [Hy4.1-flash FITQ 2.0 3.0bpw dense6 (fq3 + DFly2.1)](https://github.com/cantkow/hy41-flash-fitq2-3bpw-m5-ultra) | FITQ2 3.0bpw | - | 1x Apple M5 Ultra (512 GB unified), macOS | spec 81.4 (1.59x) |  |  | logic 10/10 -> 10/10, gsm8k 50/50, mmlu 50/57, vis 6/6 | 2026-12-29 |
| [Hy4.1-flash FITQ 2.0 3.0bpw dense6 (fq3 + DFly2.1)](https://github.com/cantkow/hy41-flash-fitq2-3bpw-2x-dgx-sparks) | FITQ2 3.0bpw | - | 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), TP=2 over dual-rail 200 GbE RoCE RDMA, Ubuntu Linux | spec 45.0 (1.48x) |  |  | logic 8/10 -> 10/10, gsm8k 50/50, mmlu 49/57, vis 6/6 | 2026-12-30 |
| Hy4.1-flash Official Weights (BF16 + DFly2.1) | BF16 | 292.3 GiB | 1x Apple M5 Ultra (512 GB unified), macOS | spec 37.5 (2.68x) |  |  | logic 10/10 -> 10/10, gsm8k 50/50, mmlu 50/57, vis 6/6, voxel FAIL (0px), gpu-demos 0/6 | 2026-12-27 |
| Hy4.1-flash Official Weights (BF16) | BF16 | 292.3 GiB | 4x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), TP=4 over dual-rail 200 GbE RoCE RDMA, Ubuntu Linux | spec 24.9 (1.24x) |  |  | logic 10/10 -> 10/10, gsm8k 44/50, mmlu 45/57, vis 5/6, voxel FAIL (0px), gpu-demos 2/6 | 2026-12-30 |
| [Ideogram-4.6-Dev](https://github.com/cantkow/ideogram-4.6-dev-bf16-m5-ultra) | BF16 | 35.3 GiB | 1x Apple M5 Ultra (256 GB), macOS | 18.23 s (12-step) |  |  | images 9/9 | 2026-12-22 |
| Inkling-2-Small-DERISKED EXL3 2.55bpw | EXL3 2.55bpw | 187.1 GiB | 2x NVIDIA DGX Spark (GB10, 128 GB unified each), TP=2 over RoCE | 41/68/43/55 | 4: 79/124/77/118 | 0.10 / 0.64-0.77 | logic 10/10 -> 10/10, vis 5/6 | 2026-12-07 |
| LLaDA3.0-Air-Preview (EXL3 4bpw + dense 4bpw) | EXL3 4bpw | 60.5 GiB | 1x Apple M5 Ultra (512 GB unified), macOS | spec 99.6 (1.63x) |  |  | logic 10/10 -> 10/10, gsm8k 49/50, mmlu 49/57, vis 6/6 | 2026-12-31 |
| LLaDA3.0-Air-Preview (EXL3 4bpw + dense 4bpw) | EXL3 4bpw | 60.5 GiB | 1x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified), Ubuntu Linux | spec 56.3 (1.28x) |  |  | logic 9/10 -> 9/10, gsm8k 50/50, mmlu 48/57, vis 6/6 | 2026-12-31 |
| LLaDA3.0-Air-Preview (EXL3 4bpw + dense 4bpw) | EXL3 4bpw | 60.5 GiB | 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), TP=2 over dual-rail 200 GbE RoCE RDMA, Ubuntu Linux | spec 73.0 (1.28x) |  |  | logic 10/10 -> 10/10, gsm8k 49/50, mmlu 51/57, vis 6/6, voxel FAIL (0px), gpu-demos 0/3 | 2026-12-31 |
| LLaDA3.0-Air-Preview (FITQ 2.0 4bpw + dense 4bpw) | FITQ2 4bpw | 60.4 GiB | 1x Apple M5 Ultra (512 GB unified), macOS | spec 92.3 (1.65x) |  |  | logic 9/10 -> 10/10, gsm8k 50/50, mmlu 49/57, vis 6/6, gpu-demos 0/3 | 2026-12-31 |
| LLaDA3.0-Air-Preview (FITQ 2.0 4bpw + dense 4bpw) | FITQ2 4bpw | 60.4 GiB | 1x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified), Ubuntu Linux | spec 39.0 (0.87x) |  |  | logic 10/10 -> 10/10, gsm8k 48/50, mmlu 49/57, vis 6/6 | 2026-12-31 |
| LLaDA3.0-Air-Preview (FITQ 2.0 4bpw + dense 4bpw) | FITQ2 4bpw | 60.4 GiB | 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), TP=2 over dual-rail 200 GbE RoCE RDMA, Ubuntu Linux | spec 43.1 (0.77x) |  |  | logic 9/10 -> 9/10, gsm8k 48/50, mmlu 49/57, vis 6/6 | 2026-12-31 |
| LLaDA3.0-Air-Preview Official Weights (BF16) | BF16 | 232.6 GiB | 1x Apple M5 Ultra (512 GB unified), macOS | spec 56.3 (1.46x) |  |  | logic 9/10 -> 10/10, gsm8k 50/50, mmlu 49/57, vis 6/6 | 2026-12-31 |
| [LTX-2.5](https://github.com/cantkow/ltx-2.5-bf16-tensorfold) | BF16 | 66.2 GiB | 1x Apple M5 Ultra (256 GB), macOS | 11.58 s (512x320 25f) |  |  | videos 4/4 | 2026-12-31 |
| [LTX-2.5](https://github.com/cantkow/ltx-2.5-bf16-tensorfold) | BF16 | 66.2 GiB | 1x NVIDIA DGX Spark GB10 (128 GB), Linux | 39.70 s (512x320 25f) |  |  | videos 4/4 | 2026-12-31 |
| [LTX-2.5](https://github.com/cantkow/ltx-2.5-bf16-tensorfold) | BF16 | 66.2 GiB | 1x NVIDIA RTX 5090 (32 GB), Linux | 41.84 s (512x320 25f) |  |  | videos 4/4 | 2026-12-31 |
| [Ling-3.2-flash EXL3 3bpw-mcg-sw4](https://github.com/cantkow/ling-32-flash-exl3-m5-ultra) | EXL3 3.0bpw | 238.9 GiB | 1x Apple M5 Ultra (512 GB unified), macOS | 63/107/80/102 |  | 0.69 | logic 10/10 -> 10/10, gsm8k 49/50, mmlu 48/57, vis 6/6, voxel FAIL (0px) | 2026-12-18 |
| [Ling-3.3-flash (EXL3 2.5bpw + 4bpw dense + DSpark)](https://github.com/cantkow/ling-33-flash-exl3-2p5bpw-m5-ultra) | EXL3 2.5bpw | 171.2 GiB | 1x Apple M5 Ultra (512 GB unified), macOS | spec 53.2 (2.30x) |  |  | logic 10/10 -> 10/10, gsm8k 49/50, mmlu 50/57, vis 6/6 | 2026-12-30 |
| [Ling-3.3-flash (EXL3 2.5bpw + 4bpw dense + DSpark)](https://github.com/cantkow/ling-33-flash-exl3-2p5bpw-2x-dgx-sparks) | EXL3 2.5bpw | 171.2 GiB | 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), TP=2 over dual-rail 200 GbE RoCE RDMA, Ubuntu Linux | spec 37.6 (1.99x) |  |  | logic 10/10 -> 10/10, gsm8k 49/50, mmlu 51/57, vis 6/6 | 2026-12-30 |
| [Ling-3.3-flash (EXL3 2.5bpw mul1 + DSpark)](https://github.com/cantkow/ling-33-flash-exl3-2p5bpw-m5-ultra) | EXL3 2.5bpw | 178.1 GiB | 1x Apple M5 Ultra (512 GB unified), macOS | spec 47.0 (3.09x) |  |  | logic 9/10 -> 10/10, gsm8k 48/50, mmlu 50/57, vis 6/6, voxel FAIL (0px), gpu-demos 1/6 | 2026-12-26 |
| [Ling-3.3-flash (EXL3 2.5bpw mul1 + DSpark)](https://github.com/cantkow/ling-33-flash-exl3-2p5bpw-2x-dgx-sparks) | EXL3 2.5bpw | 178.1 GiB | 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), TP=2 over dual-rail 200 GbE RoCE RDMA, Ubuntu Linux | spec 29.8 (2.10x) |  |  | logic 10/10 -> 10/10, gsm8k 48/50, mmlu 52/57, vis 6/6, voxel FAIL (0px), gpu-demos 0/6 | 2026-12-28 |
| Ling-3.3-flash (EXL3 2.5bpw mul1 + DSpark) | EXL3 2.5bpw | 178.1 GiB | 4x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), TP=4/EP=4 over dual-rail 200 GbE RoCE RDMA, Ubuntu Linux | spec 46.4 (2.39x) |  |  | logic 9/10 -> 10/10, gsm8k 49/50, mmlu 49/57, vis 6/6 | 2026-12-28 |
| [Ling-3.3-flash (FITQ2 2.5bpw + 4bpw dense + DSpark)](https://github.com/cantkow/ling-33-flash-fitq2-2p5bpw-m5-ultra) | FITQ2 2.5bpw | 171.7 GiB | 1x Apple M5 Ultra (512 GB unified), macOS | spec 45.1 (2.22x) |  |  | logic 10/10 -> 10/10, gsm8k 50/50, mmlu 50/57, vis 6/6 | 2026-12-30 |
| [Ling-3.3-flash (FITQ2 2.5bpw + 4bpw dense + DSpark)](https://github.com/cantkow/ling-33-flash-fitq2-2p5bpw-2x-dgx-sparks) | FITQ2 2.5bpw | 171.7 GiB | 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), TP=2 over dual-rail 200 GbE RoCE RDMA, Ubuntu Linux | spec 31.5 (1.71x) |  |  | logic 9/10 -> 10/10, gsm8k 48/50, mmlu 51/57, vis 6/6 | 2026-12-30 |
| [Ling-3.3-flash (FITQ2 2.5bpw fq2p5 + DSpark)](https://github.com/cantkow/ling-33-flash-fitq2-2p5bpw-m5-ultra) | FITQ2 2.5bpw | 177.9 GiB | 1x Apple M5 Ultra (512 GB unified), macOS | spec 48.6 (3.47x) |  |  | logic 10/10 -> 10/10, gsm8k 49/50, mmlu 50/57, vis 6/6, voxel FAIL (0px), gpu-demos 1/6 | 2026-12-26 |
| [Ling-3.3-flash (FITQ2 2.5bpw fq2p5 + DSpark)](https://github.com/cantkow/ling-33-flash-fitq2-2p5bpw-2x-dgx-sparks) | FITQ2 2.5bpw | 177.9 GiB | 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), TP=2 over dual-rail 200 GbE RoCE RDMA, Ubuntu Linux | spec 35.8 (2.27x) |  |  | logic 10/10 -> 10/10, gsm8k 50/50, mmlu 50/57, vis 6/6, voxel FAIL (0px), gpu-demos 0/6 | 2026-12-28 |
| Ling-3.3-flash (FITQ2 2.5bpw fq2p5 + DSpark) | FITQ2 2.5bpw | 177.9 GiB | 4x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), TP=4/EP=4 over dual-rail 200 GbE RoCE RDMA, Ubuntu Linux | spec 50.4 (2.28x) |  |  | logic 10/10 -> 10/10, gsm8k 49/50, mmlu 51/57, vis 6/6 | 2026-12-28 |
| Ling-3.3-flash Official Weights (FP8 + DSpark) | FP8 | 527.8 GiB | 2x Apple M5 Ultra (512 GB unified, TB5 RDMA), macOS | spec 35.1 (3.55x) |  |  | logic 10/10 -> 10/10, gsm8k 50/50, mmlu 51/57, vis 6/6 | 2026-12-25 |
| Ling-3.3-flash Official Weights (FP8) | FP8 | 527.8 GiB | 2x Apple M5 Ultra (512 GB unified, TB5 RDMA), macOS | logic 9.0 |  |  | logic 10/10 -> 10/10, gsm8k 49/50, mmlu 51/57, vis 6/6 | 2026-12-25 |
| MAGI-2 | BF16 | 951.5 GiB | 1x Apple M5 Ultra (512 GB), macOS | 1437.68 s (896x512 21f) |  |  | videos 3/3 | 2027-01-02 |
| [MOSS-Image-SFT](https://github.com/cantkow/moss-image-base-bf16-m5-ultra) | BF16 | 25.3 GiB | 1x Apple M5 Ultra (256 GB), macOS | 46.18 s (50-step) |  |  | images 12/12 | 2026-12-22 |
| [Magenta RealTime 3 (mrt3_base)](https://github.com/cantkow/magenta-rt3-m5-ultra) | BF16 | 9.14 GiB | 1x Apple M5 Ultra (512 GB), macOS | 1.84x RT |  |  | music 4/4 | 2026-12-10 |
| [MiniMax-M3.1-Flash, EXL3 3.06 bpw (Mia-AiLab EAQ v1), 256k context](https://github.com/cantkow/minimax-m31-flash-exl3-m5-ultra) | EXL3 3.06bpw | 158.9 GiB | 1x Apple M5 Ultra (256 GB unified), macOS | 32/34/31/32 | 2: 30/39/31/45 | 1.46 / 2.19-2.33 |  | 2026-10-29 |
| MiniMax-M3.1-Flash, EXL3 3.06 bpw (Mia-AiLab EAQ v1), 32k context | EXL3 3.06bpw | 158.9 GiB | 2x NVIDIA DGX Spark (GB10, 128 GB unified each), TP=2 over RoCE | 25/40/30/30 |  | 0.59 |  | 2026-10-28 |
| [MiniMax-M3.1-Flash, MLX mixed 3-bit (mix256k), 144k context](https://github.com/cantkow/minimax-m31-flash-mlx-m5-ultra) | MLX 3/4-bit | 189.2 GiB | 1x Apple M5 Ultra (256 GB unified), macOS | 44/58/48/52 |  | 0.31 |  | 2026-10-27 |
| [MiniMax-M3.1-Flash, MLX mixed 4/3-bit (mix34)](https://github.com/cantkow/minimax-m31-flash-mlx-m5-ultra) | MLX 4/3-bit | 203.7 GiB | 1x Apple M5 Ultra (256 GB unified), macOS | 41/63/48/54 |  | 0.32 |  | 2026-10-27 |
| [MiniMax-M3.1-Flash, NVFP4 (15 MoE layers) + 3-bit refit, 32k context](https://github.com/cantkow/minimax-m31-flash-nvfp4-2x-dgx-sparks) | NVFP4 mix | - | 2x NVIDIA DGX Spark (GB10, 128 GB unified each), TP=2 over RoCE | 23/41/25/32 |  | 0.47 |  | 2026-10-26 |
| [MiniMax-M3.1-Flash, NVFP4 (15 MoE layers) + 3-bit refit, dense NVFP4, MXFP8 head, 32k context](https://github.com/cantkow/minimax-m31-flash-nvfp4-2x-dgx-sparks) | NVFP4 mix | - | 2x NVIDIA DGX Spark (GB10, 128 GB unified each), TP=2 over RoCE | 27/45/33/37 |  | 0.47 | gsm8k 242/250 | 2026-10-26 |
| [Mistral 5 Flash (NemoChonk-422B-A24B EXL3 2.5bpw + d3 Pruned)](https://github.com/cantkow/nemochonk-flash-422b-exl3-m5-ultra) | EXL3 2.5bpw | 117.8 GiB | 1x Apple M5 Ultra (512 GB unified), macOS | spec 89.7 (1.74x) |  |  | logic 8/10 -> 10/10, gsm8k 49/50, mmlu 46/57, vis 6/6 | 2027-01-01 |
| [Mistral 5 Flash (NemoChonk-422B-A24B EXL3 2.5bpw + d3 Pruned)](https://github.com/cantkow/nemochonk-flash-422b-exl3-2x-dgx-sparks) | MXFP8 | 117.8 GiB | 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), 200 GbE RoCE RDMA, Ubuntu Linux | spec 36.8 (1.61x) |  |  | logic 8/10 -> 10/10, gsm8k 49/50, mmlu 47/57, vis 6/6 | 2027-01-01 |
| [Mistral 5 Flash (NemoChonk-422B-A24B EXL3 3.5bpw + d4 Pruned)](https://github.com/cantkow/nemochonk-flash-422b-exl3-m5-ultra) | EXL3 3.5bpw | 160.1 GiB | 1x Apple M5 Ultra (512 GB unified), macOS | spec 90.0 (1.78x) |  |  | logic 9/10 -> 10/10, gsm8k 49/50, mmlu 50/57, vis 6/6, voxel FAIL (0px), gpu-demos 1/6 | 2027-01-02 |
| [Mistral 5 Flash (NemoChonk-422B-A24B EXL3 3.5bpw + d4 Pruned)](https://github.com/cantkow/nemochonk-flash-422b-exl3-2x-dgx-sparks) | MXFP8 | 160.1 GiB | 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), 200 GbE RoCE RDMA, Ubuntu Linux | spec 36.1 (1.66x) |  |  | logic 10/10 -> 10/10, gsm8k 48/50, mmlu 51/57, vis 6/6 | 2027-01-01 |
| Mistral 5 Flash (NemoChonk-422B-A24B EXL3 3.5bpw + d4 Pruned) | MXFP8 | 160.1 GiB | 4x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), 200 GbE RoCE RDMA, Ubuntu Linux | spec 56.3 (1.77x) |  |  | logic 10/10 -> 10/10, gsm8k 48/50, mmlu 51/57, vis 6/6, voxel FAIL (0px), gpu-demos 2/6 | 2027-01-01 |
| [Mistral 5 Flash (NemoChonk-422B-A24B EXL3 3.5bpw + d6 Pruned)](https://github.com/cantkow/nemochonk-flash-422b-exl3-m5-ultra) | EXL3 3.5bpw | 163.0 GiB | 1x Apple M5 Ultra (512 GB unified), macOS | spec 78.9 (1.86x) |  |  | logic 10/10 -> 10/10, gsm8k 49/50, mmlu 48/57, vis 6/6 | 2027-01-01 |
| [Mistral 5 Flash (NemoChonk-422B-A24B EXL3 3.5bpw + d6 Pruned)](https://github.com/cantkow/nemochonk-flash-422b-exl3-2x-dgx-sparks) | MXFP8 | 163.0 GiB | 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), 200 GbE RoCE RDMA, Ubuntu Linux | spec 33.7 (1.75x) |  |  | logic 10/10 -> 10/10, gsm8k 49/50, mmlu 50/57, vis 6/6 | 2027-01-01 |
| [Mistral 5 Flash (NemoChonk-422B-A24B EXL3 3bpw + d4 Pruned)](https://github.com/cantkow/nemochonk-flash-422b-exl3-m5-ultra) | EXL3 3bpw | 139.7 GiB | 1x Apple M5 Ultra (512 GB unified), macOS | spec 94.7 (1.84x) |  |  | logic 9/10 -> 10/10, gsm8k 48/50, mmlu 50/57, vis 6/6 | 2027-01-01 |
| [Mistral 5 Flash (NemoChonk-422B-A24B EXL3 3bpw + d4 Pruned)](https://github.com/cantkow/nemochonk-flash-422b-exl3-2x-dgx-sparks) | MXFP8 | 139.7 GiB | 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), 200 GbE RoCE RDMA, Ubuntu Linux | spec 39.9 (1.67x) |  |  | logic 9/10 -> 10/10, gsm8k 48/50, mmlu 49/57, vis 6/6 | 2026-12-31 |
| [Mistral 5 Flash (NemoChonk-422B-A24B EXL3 3bpw + d6 Pruned)](https://github.com/cantkow/nemochonk-flash-422b-exl3-m5-ultra) | EXL3 3bpw | 142.6 GiB | 1x Apple M5 Ultra (512 GB unified), macOS | spec 87.5 (2.01x) |  |  | logic 10/10 -> 9/10, gsm8k 48/50, mmlu 48/57, vis 6/6 | 2027-01-01 |
| [Mistral 5 Flash (NemoChonk-422B-A24B EXL3 3bpw + d6 Pruned)](https://github.com/cantkow/nemochonk-flash-422b-exl3-2x-dgx-sparks) | MXFP8 | 142.6 GiB | 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), 200 GbE RoCE RDMA, Ubuntu Linux | spec 35.2 (1.81x) |  |  | logic 10/10 -> 9/10, gsm8k 48/50, mmlu 50/57, vis 6/6 | 2026-12-31 |
| [Mistral 5 Flash (NemoChonk-422B-A24B EXL3 3bpw Pruned)](https://github.com/cantkow/nemochonk-flash-422b-exl3-3bpw-m5-ultra) | EXL3 3.0bpw | 138.2 GiB | 1x Apple M5 Ultra (512 GB unified), macOS | spec 96.5 (1.85x) |  |  | logic 10/10 -> 10/10, gsm8k 49/50, mmlu 48/57, vis 6/6, voxel FAIL (0px), gpu-demos 2/5 | 2026-12-22 |
| [Mistral 5 Flash (NemoChonk-422B-A24B EXL3 3bpw Pruned)](https://github.com/cantkow/nemochonk-flash-422b-exl3-3bpw-2x-dgx-sparks) | EXL3 3.0bpw | 138.2 GiB | 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), 200 GbE RoCE RDMA, Ubuntu Linux | spec 48.9 (1.86x) |  |  | logic 10/10 -> 10/10, gsm8k 49/50, mmlu 48/57, vis 6/6, voxel FAIL (0px), gpu-demos 1/5 | 2026-12-22 |
| [Mistral 5 Flash (NemoChonk-422B-A24B EXL3 4bpw + d6 Pruned)](https://github.com/cantkow/nemochonk-flash-422b-exl3-m5-ultra) | EXL3 4bpw | 183.4 GiB | 1x Apple M5 Ultra (512 GB unified), macOS | spec 75.2 (1.75x) |  |  | logic 9/10 -> 10/10, gsm8k 49/50, mmlu 47/57, vis 6/6 | 2027-01-01 |
| [Mistral 5 Flash (NemoChonk-422B-A24B EXL3 4bpw Pruned)](https://github.com/cantkow/nemochonk-flash-422b-exl3-m5-ultra) | EXL3 4.0bpw | 180.5 GiB | 1x Apple M5 Ultra (512 GB unified), macOS | spec 120.5 (2.36x) |  |  | logic 9/10 -> 10/10, gsm8k 49/50, mmlu 45/57, vis 6/6 | 2026-12-21 |
| [Mistral 5 Flash (NemoChonk-422B-A24B EXL3 4bpw Pruned)](https://github.com/cantkow/nemochonk-flash-422b-exl3-2x-dgx-sparks) | EXL3 4.0bpw | 180.5 GiB | 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), 200 GbE RoCE RDMA, Ubuntu Linux | spec 37.7 (1.68x) |  |  | logic 9/10 -> 10/10, gsm8k 49/50, mmlu 51/57, vis 6/6 | 2026-12-22 |
| Mistral 5 Flash (NemoChonk-422B-A24B MXFP4) | MXFP4 | 241.0 GiB | 1x Apple M5 Ultra (512 GB unified), macOS | spec 66.3 (2.10x) |  |  | logic 10/10 -> 10/10, gsm8k 49/50, mmlu 51/57, vis 6/6, voxel FAIL (139px) | 2026-12-21 |
| [Mistral 5 Nano Preview (NemoChonk-95B-A7B MXFP4)](https://github.com/cantkow/nemochonk-nano-95b-mxfp4-m5-ultra) | MXFP4 | 58.9 GiB | 1x Apple M5 Ultra (256 GB unified), macOS | spec 164.1 (1.51x) |  |  | logic 9/10 -> 10/10, gsm8k 48/50, mmlu 43/57, vis 6/6, voxel FAIL (343px) | 2027-01-02 |
| [Muse-Glimmer-1.5-30B BF16 + DFlash-2](https://github.com/cantkow/muse-glimmer-15-30b-bf16-m5-ultra) | BF16 | 55.5 GiB | 1x Apple M5 Ultra (512 GB unified), macOS | -/132/39/42 |  | 0.89 | logic 10/10 -> 10/10, gsm8k 50/50, mmlu 48/57, vis 6/6 | 2026-12-19 |
| [Muse-Glimmer-1.5-30B EXL3 2.5bpw-mcg + DFlash-2](https://github.com/cantkow/muse-glimmer-15-30b-exl3-m5-ultra) | EXL3 2.5bpw | 15.9 GiB | 1x Apple M5 Ultra (512 GB unified), macOS | -/228/135/- |  | 0.91 | logic 10/10 -> 10/10, gsm8k 49/50, mmlu 47/57, vis 6/6 | 2026-12-19 |
| [Muse-Glimmer-1.5-30B EXL3 3.5bpw-mcg + DFlash-2](https://github.com/cantkow/muse-glimmer-15-30b-exl3-m5-ultra) | EXL3 3.5bpw | 18.9 GiB | 1x Apple M5 Ultra (512 GB unified), macOS | -/205/114/4994 |  | 0.50 | logic 10/10 -> 10/10, gsm8k 49/50, mmlu 47/57, vis 6/6 | 2026-12-19 |
| [Muse-Glimmer-1.5-30B EXL3 3bpw-mcg + DFlash-2](https://github.com/cantkow/muse-glimmer-15-30b-exl3-m5-ultra) | EXL3 3.0bpw | 17.4 GiB | 1x Apple M5 Ultra (512 GB unified), macOS | -/485/160/- |  | 1.16 | logic 10/10 -> 10/10, gsm8k 49/50, mmlu 47/57, vis 6/6 | 2026-12-19 |
| [Muse-Glimmer-1.5-30B EXL3 4bpw-mcg + DFlash-2](https://github.com/cantkow/muse-glimmer-15-30b-exl3-m5-ultra) | EXL3 4.0bpw | 20.3 GiB | 1x Apple M5 Ultra (512 GB unified), macOS | -/241/161/10952 |  | 1.49 | logic 10/10 -> 10/10, gsm8k 49/50, mmlu 50/57, vis 6/6 | 2026-12-19 |
| Muse-Glimmer-1.5-30B-DERISKED (EXL3 4bpw + INT4 drafter) | EXL3 4.0bpw | 16.5 GiB | 1x NVIDIA RTX 5090 (32 GB) | voxel 423.4 |  |  | voxel FAIL (0px), gpu-demos 0/5 | 2026-12-22 |
| [NVIDIA Nemotron 3.5 Bolt 74B-A9B (24 GB: IQ2_XXS experts, Q8_0, NVFP4 Mamba) + vision](https://github.com/cantkow/nemotron-bolt-74b-vision-rtx-5090) | NVFP4 mix | 24.0 GiB | 1x NVIDIA RTX 5090 (32 GB) | 150/150/150/150 |  | 0.03 | tools 58/60, json 30/30, gsm8k 241/250, mmlu 279/342, humaneval 153/164, ifeval 120/150 | 2026-10-15 |
| [NVIDIA Nemotron-Labs-Cascade-3-30B-A3B (MLX 4-bit g64)](https://github.com/cantkow/nemotron-cascade-3-30b-a3b-mlx) | MLX 4-bit | 16.6 GiB | 1x NVIDIA DGX Spark (GB10, sm_121, 128 GB unified), Linux aarch64 | logic 91.1 |  |  | logic 7/10 -> 10/10, gsm8k 46/50, mmlu 34/57 | 2026-12-21 |
| [NVIDIA Nemotron-Labs-Cascade-3-30B-A3B (MLX 8-bit g64)](https://github.com/cantkow/nemotron-cascade-3-30b-a3b-mlx) | MLX 8-bit | 31.3 GiB | 1x Apple M5 Ultra (256 GB unified), macOS | logic 116.6 |  |  | logic 8/10 -> 10/10, gsm8k 47/50, mmlu 38/57, voxel FAIL (0px), gpu-demos 0/5 | 2026-12-22 |
| [Nanbeige4.3-33B bf16, drafted by Nanbeige4.1-3B 4-bit](https://github.com/cantkow/nanbeige43-33b-bf16-m5-ultra) | BF16 | 61.7 GiB | 1x Apple M5 Ultra (256 GB unified), macOS | 114/111/108/85 | 2: 63/64/64/58 | 0.23 / 0.35-0.39 |  | 2026-10-26 |
| [Nanbeige4.3-33B bf16, drafted by Nanbeige4.1-3B MLX 4-bit](https://github.com/cantkow/nanbeige43-33b-bf16-m5-ultra) | BF16 | 61.7 GiB | 1x Apple M5 Ultra (256 GB unified), macOS | 117/111/110/102 |  | 0.23 |  | 2026-10-28 |
| [Nanbeige4.3-33B bf16, drafted by Nanbeige4.1-3B bf16](https://github.com/cantkow/nanbeige43-33b-bf16-m5-ultra) | BF16 | 61.7 GiB | 1x Apple M5 Ultra (256 GB unified), macOS | 114/98/99/107 | 2: 44/59/54/56 | 0.23 / 0.34-0.39 |  | 2026-10-29 |
| Nanbeige4.3-33B, MLX 4-bit | MLX 4-bit | 17.4 GiB | 1x Apple M5 Ultra (256 GB unified), macOS | 47/46/47/47 | 2: 79/76/79/79 | 0.12 / 0.18-0.20 |  | 2026-10-27 |
| Nanbeige4.3-33B, MLX 8-bit | MLX 8-bit | 32.8 GiB | 1x Apple M5 Ultra (256 GB unified), macOS | 28/28/28/28 |  | 0.15 |  | 2026-10-27 |
| Nanbeige4.3-33B, affine 4bit | MLX 4-bit | 17.4 GiB | 1x Apple M5 Ultra (256 GB unified), macOS | 48/48/49/49 | 2: 85/81/84/85 | 0.10 / 0.16-0.18 |  | 2026-10-26 |
| Nanbeige4.3-33B, affine 8bit | MLX 8-bit | 32.8 GiB | 1x Apple M5 Ultra (256 GB unified), macOS | 29/28/29/29 | 2: 54/52/53/54 | 0.13 / 0.19-0.23 |  | 2026-10-26 |
| [Nanbeige4.3-33B, bf16](https://github.com/cantkow/nanbeige43-33b-bf16-m5-ultra) | BF16 | 61.7 GiB | 1x Apple M5 Ultra (256 GB unified), macOS | 16/16/16/16 | 2: 32/28/31/32 | 0.23 / 0.34-0.39 |  | 2026-10-28 |
| [Nanbeige4.3-33B-INT4 (QAT int4 g32), drafted by Nanbeige4.1-3B bf16](https://github.com/cantkow/nanbeige43-33b-int4-m5-ultra) | QAT INT4 | 21.0 GiB | 1x Apple M5 Ultra (256 GB unified), macOS | 88/87/88/86 |  | 0.27 |  | 2026-10-31 |
| [Nanbeige4.3-33B-INT4, int4 g32 (QAT)](https://github.com/cantkow/nanbeige43-33b-int4-m5-ultra) | QAT INT4 | 21.0 GiB | 1x Apple M5 Ultra (256 GB unified), macOS | 48/47/48/48 | 2: 82/57/81/82 | 0.27 / 0.40-0.45 |  | 2026-11-04 |
| Ornith-1.5-122B | MLX 4-bit | 64.8 GiB | ? | spec 161.4 (2.50x) |  |  | logic 8/10 -> 10/10, vis 5/6 | 2026-12-09 |
| Ornith-1.5-122B | MLX 4-bit | 64.8 GiB | ? | spec 155.5 (2.42x) |  |  | logic 8/10 -> 10/10, vis 5/6 | 2026-12-09 |
| [Ornith-1.5-122B EXL3 4bpw (KL-safe 8-bit bb) + DFlash2, YaRN 1M](https://github.com/cantkow/ornith-15-122b-exl3-m5-ultra) | EXL3 4.0bpw | 61.9 GiB | 1x Apple M5 Ultra (256 GB unified), macOS | 108/232/146/138 |  | 0.05 | logic 8/10 -> 10/10, vis 5/6 | 2026-12-12 |
| [Ornith-1.5-122B, 4-bit MLX affine (g64)](https://github.com/cantkow/ornith-15-122b-mlx-m5-ultra) | MLX 4-bit | 64.8 GiB | 1x Apple M5 Ultra (256 GB unified), macOS | 66/67/66/67 | 4: 176/178/178/180 | 0.08 / 0.25-0.35 |  | 2026-10-20 |
| [Ornith-1.5-122B, 4-bit MLX affine (g64)](https://github.com/cantkow/ornith-15-122b-mlx-m5-ultra) | MLX 4-bit | 64.8 GiB | 1x Apple M5 Ultra (256 GB unified), macOS | 94/94/95/94 | 4: 214/216/219/224 | 0.05 / 0.12-0.16 | logic 8/10 -> 10/10 | 2026-11-11 |
| [Ornith-1.5-122B, 4-bit MLX affine (g64), YaRN x4 to 1M context](https://github.com/cantkow/ornith-15-122b-mlx-m5-ultra) | MLX 4-bit | 64.8 GiB | 1x Apple M5 Ultra (256 GB unified), macOS | 78/161/106/111 | 4: 447/774/555/871 | 0.06 / 1.58-3.32 | gsm8k 247/250 | 2026-10-26 |
| [Ornith-1.5-122B, 8-bit MLX affine (g64)](https://github.com/cantkow/ornith-15-122b-mlx-m5-ultra) | MLX 8-bit | 121.7 GiB | 1x Apple M5 Ultra (256 GB unified), macOS | 57/111/91/83 | 4: 148/232/186/243 | 0.08 / 0.19-0.27 |  | 2026-10-31 |
| [Ornith-1.5-122B-OBLITERATED EXL3 4bpw (KL-safe 8-bit bb) + DFlash2](https://github.com/cantkow/ornith-15-122b-obliterated-exl3-m5-ultra) | EXL3 4.0bpw | 61.9 GiB | 1x Apple M5 Ultra (512 GB unified), macOS | 99/223/131/129 |  | 0.05 | logic 9/10 -> 10/10, vis 5/6 | 2026-12-09 |
| [Qwen3.8-27B EXL3 4bpw + DFlash2](https://github.com/cantkow/qwen38-27b-exl3-4bpw-metal) | EXL3 4bpw | 15.7 GiB | 1x Apple M5 Ultra (256 GB unified), macOS | spec 184.5 (5.11x) |  |  | logic 10/10 -> 10/10, vis 6/6 | 2026-12-07 |
| [Qwen3.8-27B, EXL3 4.00 bpw + DFlash2](https://github.com/cantkow/qwen38-27b-vision-rtx-5090) | EXL3 4bpw | 15.7 GiB | 1x NVIDIA RTX 5090 (32 GB) | 217/452/307/264 |  | 0.03 |  | 2026-11-09 |
| [Qwen3.8-27B, EXL3 5.00 bpw + DFlash2](https://github.com/cantkow/qwen38-27b-vision-rtx-5090) | EXL3 5bpw | 18.5 GiB | 1x NVIDIA RTX 5090 (32 GB) | 191/366/240/256 |  | 0.03 | humaneval 151/164 | 2026-11-08 |
| [Qwen3.8-27B, MLX 4-bit + DFlash2](https://github.com/cantkow/qwen38-27b-vision-rtx-5090) | MLX 4-bit | 14.9 GiB | 1x NVIDIA RTX 5090 (32 GB) | 278/538/353/337 |  | 0.06 |  | 2026-11-08 |
| [Qwen3.8-27B, MLX 4-bit, bf16 prompts + DFlash2](https://github.com/cantkow/qwen38-27b-vision-rtx-5090) | MLX 4-bit | 14.9 GiB | 1x NVIDIA RTX 5090 (32 GB) | 276/525/354/332 |  | 0.10 | gsm8k 241/250 | 2026-11-08 |
| [Qwen3.8-27B, MLX 5-bit + DFlash2](https://github.com/cantkow/qwen38-27b-vision-rtx-5090) | MLX 5-bit | 18.1 GiB | 1x NVIDIA RTX 5090 (32 GB) | 223/407/260/258 |  | 0.10 | tools 59/60, json 30/30, gsm8k 243/250, mmlu 277/342, humaneval 152/164, ifeval 130/150 | 2026-11-08 |
| [Qwen3.8-27B, MLX 6-bit + DFlash2](https://github.com/cantkow/qwen38-27b-vision-rtx-5090) | MLX 6-bit | 21.2 GiB | 1x NVIDIA RTX 5090 (32 GB) | 218/374/230/242 |  | 0.10 | tools 59/60, json 30/30, gsm8k 240/250, mmlu 277/342, humaneval 154/164, ifeval 131/150 | 2026-11-08 |
| [Qwen3.8-27B, NVFP4 (ModelOpt) + DFlash2](https://github.com/cantkow/qwen38-27b-vision-rtx-5090) | NVFP4 | 20.4 GiB | 1x NVIDIA RTX 5090 (32 GB) | 227/433/290/264 |  | 0.12 | tools 60/60, json 30/30, gsm8k 242/250, mmlu 270/342, humaneval 153/164, ifeval 126/150 | 2026-11-08 |
| Qwen3.8-27B-Cybersec, bf16, mixed-mode | BF16 | 51.8 GiB | 1x Apple M5 Ultra (256 GB unified), macOS | 52/52/51/52 |  | 0.03 |  | 2026-11-16 |
| [Qwen3.8-Flash-Next INT4-Mixed (AutoRound)](https://github.com/cantkow/qwen38-flashnext-int4mixed-2x-dgx-sparks) | INT4-Mixed | 118.8 GiB | 2x NVIDIA DGX Spark (GB10, 128 GB unified each), TP=2 over RoCE | 78/127/102/131 | 16: 305/516/393/527 | 0.04 / 0.46-0.51 | tools 60/60, json 30/30, gsm8k 241/250, mmlu 283/342, humaneval 157/164, ifeval 130/150 | 2026-10-27 |
| [Qwen3.8-Flash-Next Official (EXL3 4.0 bpw v3)](https://github.com/cantkow/qwen38-flashnext-exl3-4bpw-m5-ultra) | EXL3 4.0bpw | 71.6 GiB | 1x Apple M5 Ultra (256 GB unified), macOS | 120/183/146/169 |  | 0.11 | logic 10/10 -> 10/10, gsm8k 49/50, mmlu 49/57, vis 6/6, voxel FAIL (122px) | 2026-12-14 |
| [Qwen3.8-Flash-Next Official (EXL3 4.0 bpw v3)](https://github.com/cantkow/qwen38-flashnext-vision-m5-ultra) | EXL3 4.0bpw | - | 1x Apple M5 Ultra (512 GB unified), macOS | spec 142.1 (1.91x) |  |  | logic 10/10 -> 10/10, gsm8k 49/50, mmlu 51/57, vis 6/6, voxel FAIL (0px), gpu-demos 0/6 | 2027-01-01 |
| [Qwen3.8-Flash-Next Uncensored (EXL3 4.0 bpw v3)](https://github.com/cantkow/qwen38-flashnext-uncensored-exl3-m5-ultra) | EXL3 4.0bpw | 71.6 GiB | 1x Apple M5 Ultra (256 GB unified), macOS | 101/122/125/132 |  | 0.09 | logic 10/10 -> 10/10, gsm8k 49/50, mmlu 48/57, vis 6/6, voxel FAIL (0px) | 2026-12-13 |
| [Qwen3.8-Flash-Next, 6-bit with vision](https://github.com/cantkow/qwen38-flashnext-vision-m5-ultra) | MLX 6-bit | 147.2 GiB | 1x Apple M5 Ultra (256 GB unified), macOS | 122/166/140/173 |  | 0.07 | logic 10/10 -> 10/10, vis 6/6 | 2026-12-13 |
| [Qwen3.8-Flash-Next, MLX 6-bit](https://github.com/cantkow/qwen38-flashnext-mlx6bit-m5-ultra) | MLX 6-bit | 147.2 GiB | 1x Apple M5 Ultra (256 GB unified), macOS | 145/206/172/194 | 4: 566/816/673/854 | 0.09 / 1.63-3.07 | gsm8k 242/250, mmlu 282/342, ifeval 134/150 | 2026-10-11 |
| [Qwen4-35B-A3B EXL3 4bpw + DFlash2](https://github.com/cantkow/qwen4-35b-a3b-exl3-5090) | EXL3 4.0bpw | 22.9 GiB | 1x NVIDIA RTX 5090 (32 GB) | spec 354.4 (2.07x) |  |  | logic 10/10 -> 10/10, vis 6/6 | 2026-12-09 |
| [Qwen4-35B-A3B EXL3 4bpw v2 + DFlash2](https://github.com/cantkow/qwen4-35b-a3b-exl3-metal) | EXL3 4.0bpw | 22.9 GiB | 1x Apple M5 Ultra (512 GB unified), macOS | spec 231.8 (1.59x) |  |  | logic 9/10 -> 10/10, vis 6/6 | 2026-12-09 |
| [Qwen4-35B-A3B EXL3 8bpw + DFlash2](https://github.com/cantkow/qwen4-35b-a3b-exl3-8bpw-metal) | EXL3 8.0bpw | 37.9 GiB | 1x Apple M5 Ultra (512 GB unified), macOS | spec 220.2 (1.61x) |  |  | logic 10/10 -> 10/10, vis 6/6 | 2026-12-09 |
| Qwen4-35B-A3B FITQ 2.0 (3.0 bpw mixed) | FITQ2 3.0bpw | 13.7 GiB | 1x Apple M5 Ultra (256 GB unified), macOS | logic 94.4 |  |  | logic 10/10 -> 10/10, gsm8k 49/50, mmlu 49/57, vis 6/6 | 2026-12-23 |
| Qwen4-35B-A3B FITQ 2.0 (3.0 bpw mixed) | FITQ2 3.0bpw | 13.7 GiB | 1x NVIDIA RTX 5090 (32 GB) | logic 218.8 |  |  | logic 10/10 -> 10/10, gsm8k 49/50, mmlu 50/57, vis 6/6 | 2026-12-23 |
| Qwen4-35B-A3B FITQ 2.0 (4.0 bpw fq4) | FITQ2 4.0bpw | 19.7 GiB | 1x Apple M5 Ultra (256 GB unified), macOS | logic 111.5 |  |  | logic 10/10 -> 10/10, gsm8k 49/50, mmlu 51/57, vis 6/6 | 2026-12-23 |
| Qwen4-35B-A3B FITQ 2.0 (4.0 bpw fq4) | FITQ2 4.0bpw | 19.7 GiB | 1x NVIDIA RTX 5090 (32 GB) | logic 169.8 |  |  | logic 10/10 -> 10/10, gsm8k 49/50, mmlu 50/57, vis 6/6 | 2026-12-23 |
| [Qwen4-35B-A3B FITQ 2.0 3bpw (iOS Pack)](https://github.com/cantkow/tensorfold-qwen4-ios) | FITQ2 3.0bpw | 13.6 GiB | 1x Apple M5 Ultra (256 GB unified), macOS | 51/50/52/50 |  | 0.20 | logic 10/10 -> 10/10, gsm8k 49/50, mmlu 51/57, vis 6/6 | 2026-12-22 |
| [Qwen4-35B-A3B-Abliterated-v1 EXL3 2.5bpw + Q4 (iOS Pack)](https://github.com/cantkow/tensorfold-qwen4-ios) | EXL3 2.5bpw | 11.6 GiB | 1x Apple M5 Ultra (256 GB unified), macOS | 143/143/142/143 |  | 0.12 | logic 9/10 -> 9/10, vis 6/6 | 2026-12-09 |
| [Qwen4-35B-A3B-Abliterated-v1 EXL3 2bpw + Q4 (iOS Pack)](https://github.com/cantkow/tensorfold-qwen4-ios) | EXL3 2.0bpw | 9.74 GiB | 1x Apple M5 Ultra (256 GB unified), macOS | 113/114/114/113 |  | 0.47 | logic 8/10 -> 9/10, gsm8k 47/50, mmlu 49/57, vis 6/6 | 2026-12-22 |
| [Qwen4-35B-A3B-Abliterated-v1 EXL3 4bpw + DFlash2](https://github.com/cantkow/qwen4-35b-abliterated-v1-exl3-5090) | EXL3 4.0bpw | 22.9 GiB | 1x NVIDIA RTX 5090 (32 GB) | spec 338.0 (1.91x) |  |  | logic 9/10 -> 10/10, vis 6/6 | 2026-12-09 |
| [Qwen4-35B-A3B-Abliterated-v1 EXL3 4bpw + DFlash2, 1M](https://github.com/cantkow/qwen4-35b-abliterated-v1-exl3-metal) | EXL3 4.0bpw | 22.9 GiB | 1x Apple M5 Ultra (256 GB unified), macOS | 235/383/308/331 |  | 0.16 | logic 10/10 -> 10/10, vis 6/6 | 2026-12-09 |
| [Qwen4-35B-A3B-OBLITERATED EXL3 3.5bpw + DFlash2](https://github.com/cantkow/qwen4-35b-obliterated-exl3-5090) | EXL3 3.5bpw | 20.1 GiB | 1x NVIDIA RTX 5090 (32 GB) | spec 326.6 (1.91x) |  |  | logic 10/10 -> 10/10, vis 6/6 | 2026-12-15 |
| [Qwen4-35B-A3B-OBLITERATED EXL3 4bpw + DFlash2](https://github.com/cantkow/qwen4-35b-obliterated-exl3-metal) | EXL3 4.0bpw | 21.3 GiB | 1x Apple M5 Ultra (512 GB unified), macOS | spec 171.2 (1.60x) |  |  | logic 9/10 -> 10/10, vis 6/6 | 2026-12-08 |
| [Qwen4-35B-A3B-OBLITERATED EXL3 4bpw + DFlash2](https://github.com/cantkow/qwen4-35b-obliterated-exl3-5090) | EXL3 4.0bpw | 21.3 GiB | 1x NVIDIA RTX 5090 (32 GB) | spec 335.3 (1.96x) |  |  | logic 10/10 -> 10/10, vis 6/6 | 2026-12-09 |
| [Qwen4-35B-A3B-OBLITERATED EXL3 8bpw + DFlash2](https://github.com/cantkow/qwen4-35b-obliterated-exl3-8bpw-metal) | EXL3 8.0bpw | 36.3 GiB | 1x Apple M5 Ultra (512 GB unified), macOS | spec 209.2 (1.53x) |  |  | logic 10/10 -> 10/10, vis 6/6 | 2026-12-09 |
| [Qwen4-35B-A3B-Unfiltered EXL3 4bpw + DFlash2](https://github.com/cantkow/qwen4-35b-unfiltered-exl3-5090) | EXL3 4.0bpw | 21.3 GiB | 1x NVIDIA RTX 5090 (32 GB) | spec 303.3 (1.87x) |  |  | logic 8/10 -> 10/10, gsm8k 49/50, mmlu 45/57, vis 6/6 | 2026-12-19 |
| [Qwen4-35B-A3B-Unfiltered EXL3 4bpw + DFlash2, 1M](https://github.com/cantkow/qwen4-35b-unfiltered-exl3-metal) | EXL3 4.0bpw | 21.3 GiB | 1x Apple M5 Ultra (512 GB unified), macOS | 222/376/338/348 |  | 0.21 | logic 10/10 -> 10/10, vis 6/6 | 2026-12-12 |
| [Recursive Flint 40B-A2.5B, MLX INT4 (g64)](https://github.com/cantkow/flint-40b-mlx-int4-m5-ultra) | MLX INT4 | 21.0 GiB | 1x Apple M5 Ultra (256 GB unified), macOS | 182/177/192/178 |  | 0.03 |  | 2026-11-05 |
| [Spark-X2.6-4B, MLX 8-bit](https://github.com/cantkow/spark-x26-4b-bf16-m5-ultra) | MLX 8-bit | 4.1 GiB | 1x Apple M5 Ultra (256 GB unified), macOS | 166/166/166/166 | 4: 366/353/368/362 | 0.04 / 0.09-0.13 |  | 2026-10-30 |
| Spark-X2.6-4B, MLX 8-bit | MLX 8-bit | 4.1 GiB | 1x NVIDIA RTX 4090 (24 GB), Windows | 146/144/147/146 | 4: 548/547/552/550 | 0.03 / 0.07-0.07 | tools 53/60, json 30/30, gsm8k 232/250, mmlu 257/342, humaneval 0/0, ifeval 117/150 | 2026-10-25 |
| Spark-X2.6-4B, MLX 8-bit | MLX 8-bit | 4.1 GiB | 1x NVIDIA RTX 5090 (32 GB) | 199/191/203/204 | 4: 716/709/726/729 | 0.03 / 0.06-0.06 |  | 2026-10-26 |
| [Spark-X2.6-4B, bf16](https://github.com/cantkow/spark-x26-4b-bf16-m5-ultra) | BF16 | 7.66 GiB | 1x Apple M5 Ultra (256 GB unified), macOS | 106/105/105/105 | 4: 318/294/320/314 | 0.06 / 0.13-0.17 |  | 2026-10-30 |
| Step-5-Preview, MLX 2-bit experts (8-bit rest) + MTP | MLX 2-bit | 167.0 GiB | 1x Apple M5 Ultra (256 GB unified), macOS | 38/50/40/48 |  | 0.24 |  | 2026-10-16 |
| [Unlimited-OCR-2, bf16](https://github.com/cantkow/unlimited-ocr-2-m5-ultra) | BF16 | 6.23 GiB | 1x Apple M5 Ultra (256 GB unified), macOS |  |  |  |  | 2026-11-06 |
| [Unlimited-OCR-2, bf16](https://github.com/cantkow/unlimited-ocr-2-gb10) | BF16 | 6.23 GiB | 1x NVIDIA GB10 (DGX Spark class, 128 GB unified) |  |  |  |  | 2026-11-04 |
| [Unlimited-OCR-2, bf16](https://github.com/cantkow/unlimited-ocr-2-rtx-4080) | BF16 | 6.23 GiB | 1x NVIDIA RTX 4080 SUPER (16 GB), Windows 11 |  |  |  |  | 2026-11-03 |
| Unlimited-OCR-2, bf16 | BF16 | 6.23 GiB | 1x NVIDIA RTX 5090 (32 GB), Linux |  |  |  |  | 2026-11-17 |
| [ZONOS3 Mini](https://github.com/cantkow/zonos3-mini-m5-ultra) | BF16 | 30.4 GiB | 1x Apple M5 Ultra (256 GB), macOS |  |  |  |  | 2026-11-19 |
| [ZONOS3 Mini](https://github.com/cantkow/zonos3-mini-rtx-5090) | BF16 | 30.4 GiB | 1x NVIDIA RTX 5090 (32 GB), Linux |  |  |  |  | 2026-11-18 |
| qwen38-27b | MLX 4-bit | 14.9 GiB | ? | 150/230/168/185 |  | 0.10 |  | 2026-10-16 |
| qwen38-27b | MLX 4-bit | 14.9 GiB | ? | 211/398/268/250 |  | 0.10 |  | 2026-10-16 |
| [qwen38-27b](https://github.com/cantkow/qwen38-27b-vision-rtx-5090) | MLX 4-bit | 14.9 GiB | ? | 150/229/167/185 |  | 0.10 |  | 2026-10-16 |
| [qwen38-27b](https://github.com/cantkow/qwen38-27b-vision-rtx-5090) | MLX 4-bit | 14.9 GiB | ? | 236/437/293/288 |  | 0.10 | gsm8k 222/250 | 2026-10-19 |
| [qwen38-27b](https://github.com/cantkow/qwen38-27b-vision-rtx-5090) | MLX 4-bit | 14.9 GiB | ? | 210/397/266/259 |  | 0.10 |  | 2026-10-19 |
| ricursiveAI Ripple-65B-Preview (bf16) | BF16 | 120.7 GiB | 1x Apple M5 Ultra (256 GB unified), macOS | 6/6/6/6 | 2: 14/14/13/14 | 0.52 / 0.79-1.78 |  | 2026-11-06 |
| ricursiveAI Ripple-65B-Preview (bf16) + DFlash2 drafter | BF16 | 120.7 GiB | 1x Apple M5 Ultra (256 GB unified), macOS | 13/31/13/19 | 2: 26/63/26/55 | 0.39 / 3.24-7.98 |  | 2026-11-06 |
| [ricursiveAI Ripple-65B-Preview-NVFP4 (NVFP4 MLPs, bf16 attention)](https://github.com/cantkow/ripple-65b-nvfp4-m5-ultra) | NVFP4 | 53.3 GiB | 1x Apple M5 Ultra (256 GB unified), macOS | 10/10/10/10 | 2: 19/19/19/19 | 0.61 / 0.93-1.10 |  | 2026-11-06 |
| [ricursiveAI Ripple-65B-Preview-NVFP4 (NVFP4 MLPs, bf16 attention) + DFlash2 drafter](https://github.com/cantkow/ripple-65b-nvfp4-m5-ultra) | NVFP4 | 53.3 GiB | 1x Apple M5 Ultra (256 GB unified), macOS | 15/26/17/19 | 2: 21/35/25/37 | 0.55 / 0.83-1.12 |  | 2026-11-06 |

## Ornith-1.5-122B on 127.0.0.1_8888

Target `127.0.0.1_8888`: . Engine: ?; served as `Ornith-1.5-122B`. Weights: MLX 4-bit (g64), 122.6B params, 64.8 GiB weights. Latest: run `20261209-031906-logic` (2026-12-09 03:19, plan logic, done).

Serving: served_model `{"object": "list", "data": [{"id": "Ornith-1.5-122B", "object": "model", "created": 179680`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 8/10 (80.0%) | 207.5 | 4096 | 291.4 | 0.0 | 1.4 | river-capacity, adversarial-pigeonhole |
| thinking on | 10/10 (100.0%) | 208.6 | 50176 | 671.9 | 1194.0 | 3.22 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 5/6 (83.3%) | 96.4 | 38.5 | 0.4 | ocr-code |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 161.4 | 64.5 | 2.50x | 4/4 |  |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 8/10 right (missed: river-capacity, adversarial-pigeonhole); 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1194 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | FAIL: 4/5 tool cases right; failed named/thinking (finish length) |
| vision | FAIL: vision: 5/6 right (missed: ocr-code); 0 errors, 0 cut, 96.4 tok/s |
| speculative | pass: drafted 161.4 vs plain 64.5 tok/s (2.50x); greedy parity 4/4 exact |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-09 03:19 | logic | done |  |  |  |  |
| 2026-12-09 02:25 | logic | done |  |  |  |  |

## Ornith-1.5-122B on 127.0.0.1_8891

Target `127.0.0.1_8891`: . Engine: ?; served as `Ornith-1.5-122B`. Weights: MLX 4-bit (g64), 122.6B params, 64.8 GiB weights. Latest: run `20261209-002733-logic` (2026-12-09 00:27, plan logic, done).

Serving: served_model `{"object": "list", "data": [{"id": "Ornith-1.5-122B", "object": "model", "created": 179679`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 8/10 (80.0%) | 57.3 | 4096 | 254.6 | 0.0 | 4.45 | river-capacity, adversarial-pigeonhole |
| thinking on | 10/10 (100.0%) | 69.3 | 50176 | 679.4 | 1213.7 | 9.8 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 5/6 (83.3%) | 98.9 | 36.7 | 0.37 | ocr-code |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 155.5 | 64.3 | 2.42x | 4/4 |  |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 8/10 right (missed: river-capacity, adversarial-pigeonhole); 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1213 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | FAIL: 4/5 tool cases right; failed named/thinking (finish length) |
| vision | FAIL: vision: 5/6 right (missed: ocr-code); 0 errors, 0 cut, 98.9 tok/s |
| speculative | pass: drafted 155.5 vs plain 64.3 tok/s (2.42x); greedy parity 4/4 exact |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-09 00:27 | logic | done |  |  |  |  |
| 2026-12-09 00:19 | logic | done |  |  |  |  |
| 2026-12-08 23:33 | logic | done |  |  |  |  |
| 2026-12-08 22:56 | logic | done |  |  |  |  |
| 2026-12-08 22:19 | logic | done |  |  |  |  |
| 2026-12-08 21:26 | logic | done |  |  |  |  |
| 2026-12-08 21:21 | logic | done |  |  |  |  |
| 2026-12-08 19:12 | logic | done |  |  |  |  |

## ACE-Music-V1-Flash on 1x Apple M5 Ultra (256 GB), macOS

Target `ace-music-v1-flash-m5`: ACE-Music-V1-Flash BF16 (LM + DSpark drafter + 24L DiT + EAR-VAE2 48 kHz stereo + Music Studio UI), TensorFold native Metal on one M5 Ultra. Engine: TensorFold native, Metal; served as `ACE-Music-V1-Flash`. Weights: BF16 + FP32 VAE (Official), 12.7 GiB weights (BF16 LM + DSpark + 24L DiT + FP32 EAR-VAE2). Recipe: [github.com/cantkow/ace-music-v1-flash-bf16-m5-ultra](https://github.com/cantkow/ace-music-v1-flash-bf16-m5-ultra). Latest: run `20261212-011213-ace-music` (2026-12-12 01:12, plan ace-music, done).

Serving: engine_commit `9c91e42dfe`; binary_sha256 `bf030fdf804af95f709eaa49c413468d3bedfdcfcf6a51fb6596177d18a955c4`; served_model `{"object": "list", "data": [{"id": "ACE-Music-V1-Flash", "object": "model", "created": 179`; chip `Apple M5 Ultra; 274877906944; 27.2.1`

### music

| case | audio (s) | wall (s) | steady ms/frame | x RT | rms L/R | repeat |
|---|---:|---:|---:|---:|---|---|
| lofi-15s | 15.0 | 13.22 |  | 1.13x | 0.149/0.150 | identical |
| vocal-30s | 29.76 | 22.536 |  | 1.32x | 0.133/0.136 | - |
| abc-stream-40s | 40.0 | 42.351 |  | 0.94x | 0.113/0.120 | - |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 94%; total = 4096.00M  us; engine: {"schema_version": 1, "context_fitted": false, "process": {" |
| music | pass: 3/3 cases, peak 1.32x RT, UI ok, 4/4 refusals |
| memory-after | measured: mac: System-wide memory free percentage: 93%; total = 4096.00M  us; engine: {"schema_version": 1, "context_fitted": false, "process": {" |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-12 01:12 | ace-music | done |  |  |  |  |
| 2026-12-12 01:00 | ace-music | done |  |  |  |  |

## Ajax-9B (Official Weights BF16 + PEFT LoRA + MTP) on 1x Apple M5 Ultra (256 GB unified), macOS

Target `ajax-9b-bf16-m5-ultra`: pewdsiepie/Ajax-9B (Official Weights BF16 rev 9a1334a670f8 + runtime PEFT LoRA ajax-adapter r=32 scale=2.0 + MTP + vision, 131,072 context, 2 streams) on TensorFold native Metal 4 (Apple M5 Ultra). Engine: TensorFold native, Metal 4 (qwen27 BF16 + runtime PEFT LoRA + MTP + vision); served as `Ajax-9B`. Weights: BF16 + PEFT LoRA (Official), 9B params, 18.2 GiB weights (18.06 GiB BF16 base+vision+MTP + 0.16 GiB packed BF16 ajax-adapter (0.32 GiB F32 on disk)). Latest: run `20270101-145043-speed` (2027-01-01 14:50, plan speed, done).

Serving: engine_commit `c8fd9f93fd`; binary_sha256 `08354e992fe2070525227fa62f683e73767fcbefc1ff4f7421d86e8aca2d6036`; served_model `{"object": "list", "data": [{"id": "Ajax-9B", "object": "model", "created": 1798815043, "o`; chip `Apple M5 Ultra; 274877906944`; suite_commit `9d39dccadad6`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 54.5 (54.5) | 62.9 (62.9) | 63.5 (63.5) | 65.0 (65.0) | 0.10-0.10 s |
| 2 | 73.3 (36.6) | 203.7 (101.9) | 202.1 (101.0) | 240.9 (120.4) | 0.14-0.27 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 3.027 | 3.0 | 67% | 49.26 | 1 |
| 2 | 3.027 | 3.0 | 67% | 33.63 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 90.6 (90.6) | 68.1 (68.1) | 69.5 (69.5) | 68.9 (68.9) | 0.08-0.35 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 3.027 | 3.0 | 67% | 40.74 | 1 |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 26%; total = 2048.00M  us |
| turns | pass: resumed == again: True; cold (padded): True; cached 5502 of 5567; ttft resumed 0.209s, cold 0.13s |
| memory-busy | measured: mac: System-wide memory free percentage: 23%; total = 2048.00M  us |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2027-01-01 14:50 | speed | done | 62.9 |  |  |  |
| 2027-01-01 12:57 | voxel-demo94 | done |  |  |  |  |
| 2027-01-01 12:48 | voxel-coral | done |  |  |  |  |
| 2027-01-01 12:38 | voxel | done |  |  |  |  |
| 2027-01-01 12:13 | torchlight-depths | done |  |  |  |  |
| 2027-01-01 11:20 | demo-suite | done |  |  |  |  |
| 2027-01-01 11:20 | tools | done |  |  |  |  |
| 2027-01-01 11:18 | structured | done |  |  |  |  |
| 2027-01-01 10:57 | logic | done |  |  |  | 93/107 |

## Ajax-9B (Official Weights BF16 + PEFT LoRA + MTP) on 1x NVIDIA RTX 5090 (32 GB), Ubuntu 24.04

Target `ajax-9b-bf16-rtx5090`: pewdsiepie/Ajax-9B (Official Weights BF16 rev 9a1334a670f8 + runtime PEFT LoRA ajax-adapter r=32 scale=2.0 + MTP + vision, 65,536 context, 2 streams) on TensorFold native CUDA sm_120 (RTX 5090). Engine: TensorFold native, CUDA sm_120 (qwen3_5 BF16 + runtime PEFT LoRA + MTP + vision); served as `Ajax-9B`. Weights: BF16 + PEFT LoRA (Official), 9B params, 18.2 GiB weights (18.06 GiB BF16 base+vision+MTP + 0.16 GiB packed BF16 ajax-adapter (0.32 GiB F32 on disk)). Latest: run `20270101-152628-voxel-demo94` (2027-01-01 15:26, plan voxel-demo94, done).

Serving: engine_commit `c8fd9f93fd`; served_model `{"object": "list", "data": [{"id": "Ajax-9B", "object": "model", "created": 1798817188, "o`; suite_commit `9d39dccadad6`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Second Voxelity '94 (90s Voxel Demoscene) | both | FAIL | 5/6 | 0 | 0 | 0 | 0.0 | 366.8 |

![Second Voxelity '94 (90s Voxel Demoscene)](stats/voxel/ajax-9b-bf16-rtx5090/second-voxelity-94.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/ajax-9b-bf16-rtx5090/second-voxelity-94.scene.html) · [local scene html](stats/voxel/ajax-9b-bf16-rtx5090/second-voxelity-94.scene.html) · [turntable / storyboard](stats/voxel/ajax-9b-bf16-rtx5090/second-voxelity-94.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene second-voxelity-94 --open`

### checks

| check | result |
|---|---|
| voxel-second-voxelity-94 | FAIL: 0/2 voxel 'second-voxelity-94' clean, 1/2 rendered (366.8 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: TypeError: Failed to execute 'shaderSource' on 'WebGL2RenderingContext': parameter 1 is not of type 'WebGLShader'.; at compile (voxel-second-voxelity-94.direct.scene.html:335:8); at voxel-second-voxelity-94.direct.scene.html:342:23); thinking: JS exception: ReferenceError: usLoc is not defined; at render (voxel-second-voxelity-94.thinking.scene.html:506:25); at voxel-second-voxelity-94.thinking.scene.html:591:5, demo timeline did not animate (min_orbit_delta=0.0), repaired on attempt 2/3 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: ReferenceError: normalize is not defined; at Object.lookAt (voxel-sec) |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2027-01-01 15:26 | voxel-demo94 | done |  |  |  |  |
| 2027-01-01 15:22 | voxel-coral | done |  |  |  |  |
| 2027-01-01 15:19 | voxel | done |  |  |  |  |
| 2027-01-01 15:12 | torchlight-depths | done |  |  |  |  |
| 2027-01-01 14:53 | demo-suite | done |  |  |  |  |
| 2027-01-01 14:50 | speed | done | 85.2 |  |  |  |
| 2027-01-01 11:21 | tools | done |  |  |  |  |
| 2027-01-01 11:19 | structured | done |  |  |  |  |
| 2027-01-01 11:02 | logic | done |  |  |  | 94/107 |

## Bimo-7B-CyberAgent, bf16 on 1x Apple M5 Ultra (256 GB unified), macOS

Target `bimo-7b-m5`: Bimo-7B-CyberAgent bf16 as released, TensorFold native Metal (llama family, Qwen2) on one M5 Ultra (32768-token window, 2 streams). Engine: TensorFold native, Metal; served as `bimo`. Weights: BF16 (Official), 7.6B params, 14.2 GiB weights. Recipe: [github.com/cantkow/bimo-7b-cyberagent-bf16-m5-ultra](https://github.com/cantkow/bimo-7b-cyberagent-bf16-m5-ultra). Latest: run `20261124-154508-speed` (2026-11-24 15:45, plan speed, done).

Serving: engine_commit `19382dafb`; binary_sha256 `116ded8b5e5ecb7020263bc2ed6f750db56e60213b8c7ceed35101de1e6f72af`; served_model `{"object": "list", "data": [{"id": "bimo", "object": "model", "created": 1795556716, "owne`; chip `Apple M5 Ultra; 274877906944`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 55.9 (55.9) | 55.3 (55.3) | 55.6 (55.6) | 55.0 (55.0) | 0.07-0.08 s |
| 2 | 111.3 (55.7) | 103.1 (51.6) | 111.1 (55.6) | 114.1 (57.0) | 0.11-0.11 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 1.004 | 0.0 |  | 18.11 | 12 |
| 2 | 1.005 | 0.0 |  | 18.28 | 25 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 55.9 (55.9) | 55.1 (55.1) | 54.3 (54.3) | 55.2 (55.2) | 0.07-0.07 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 1.004 | 0.0 |  | 18.22 | 13 |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 87%; total = 8192.00M  us |
| turns | pass: resumed == again: True; cold (after a restart): True; cached 5493 of 5583; ttft resumed 0.098s, cold 0.978s |
| memory-busy | measured: mac: System-wide memory free percentage: 87%; total = 8192.00M  us |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-11-24 15:45 | speed | done | 55.3 |  |  |  |
| 2026-11-24 15:34 | quick | done | 34.9 |  |  | 103/114 |
| 2026-11-10 22:29 | humaneval-long-32k-off | done |  |  |  | 82/167 |
| 2026-11-10 18:34 | quality-off | done | 45.6 |  |  | 922/1962 |
| 2026-11-10 18:16 | speed | done | 44.4 |  |  |  |
| 2026-11-10 18:03 | speed | done | 44.4 |  |  |  |
| 2026-11-10 17:54 | quick | done | 43.7 |  |  | 103/114 |

## Bimo-7B-CyberAgent, bf16 on 1x Apple M5 Ultra (256 GB unified), macOS

Target `bimo-7b-tools-m5`: Bimo-7B-CyberAgent bf16 as released with the base model's tool-rendering template, TensorFold native Metal (llama family, Qwen2) on one M5 Ultra (32768-token window, 2 streams). Engine: TensorFold native, Metal; served as `bimo`. Weights: BF16 (Official), 7.6B params, 14.2 GiB weights. Recipe: [github.com/cantkow/bimo-7b-cyberagent-bf16-m5-ultra](https://github.com/cantkow/bimo-7b-cyberagent-bf16-m5-ultra). Latest: run `20261124-154833-quick` (2026-11-24 15:48, plan quick, done).

Serving: engine_commit `19382dafb`; binary_sha256 `116ded8b5e5ecb7020263bc2ed6f750db56e60213b8c7ceed35101de1e6f72af`; served_model `{"object": "list", "data": [{"id": "bimo", "object": "model", "created": 1795556921, "owne`; chip `Apple M5 Ultra; 274877906944`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 52.6 (52.6) | 54.1 (54.1) | 55.6 (55.6) | 55.7 (55.7) | 0.07-0.08 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 1.004 | 0.0 |  | 18.42 | 12 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 54.8 (54.8) | 54.5 (54.5) | 53.8 (53.8) | 41.4 (41.4) | 0.07-0.08 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 1.004 | 0.0 |  | 19.65 | 13 |

### suite

| check | passed |
|---|---:|
| soak | 60/60 |
| drafts | 12/12 |
| concurrent | 12/12 |
| streaming | 4/4 |
| multiturn | 8/8 |
| stop | 3/3 |
| thinking | 0/10 |
| copy | 2/2 |
| max-tokens | 2/3 |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 87%; total = 8192.00M  us |
| structured | pass: 18/18 obey; a bad regex -> 400 |
| tools | FAIL: 4/5 tool cases right; failed auto (finish stop) |
| sampling | pass: 9/9 seeded replies equal on repeat; 0 errors |
| turns | pass: resumed == again: True; cold (after a restart): True; cached 5493 of 5583; ttft resumed 0.098s, cold 0.968s |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-11-24 15:48 | quick | done | 54.1 |  |  | 103/114 |
| 2026-11-10 18:07 | quick | done | 51.4 |  |  | 103/114 |

## Cyber-Frost-35B-NVFP4 (Qwen4-35B-A3B) + DFlash2 on 1x NVIDIA RTX 5090 (32 GB)

Target `cyber-frost-35b-nvfp4-5090-dflash2`: Cyber-Frost-35B-NVFP4 (Blackfrost-AI/Cyber-Frost-35B-NVFP4, Qwen4-35B-A3B DERISKED) + Cyber-Frost-35B-DFlash2 block-8 drafter + vision, TensorFold native CUDA on one RTX 5090 (bf16 KV, 196k, 1 stream, vision). Engine: TensorFold native, CUDA; served as `Cyber-Frost-35B-NVFP4`. Weights: NVFP4 (ModelOpt), 35B-A3B params, 25.3 GiB weights (25.33 GiB GPU weights + 19.07 GiB FP8 PLE + 0.74 GiB DFlash2). Recipe: [github.com/cantkow/cyber-frost-35b-nvfp4-5090-dflash2](https://github.com/cantkow/cyber-frost-35b-nvfp4-5090-dflash2). Latest: run `20261206-080924-logic` (2026-12-06 08:09, plan logic, done).

Serving: recipe_commit `cbada58`; engine_commit `b43ba144b`; served_model `{"object": "list", "data": [{"id": "Cyber-Frost-35B-NVFP4", "object": "model", "created": `; suite_commit `fatal: cannot change to '/storage/spark-recipe-ref': No such file or directory`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 399.4 | 4096 | 472.1 | 0.0 | 1.18 | river-capacity |
| thinking on | 10/10 (100.0%) | 377.9 | 50176 | 611.0 | 797.0 | 1.62 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 220.8 | 46.7 | 0.21 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 300.6 | 157.9 | 1.90x | 4/4 | 1.90 tok/rnd (35%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: river-capacity); 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 797 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 220.8 tok/s |
| speculative | pass: drafted 300.6 vs plain 157.9 tok/s (1.90x); greedy parity 4/4 exact; engine 1.90 tok/rnd, 35% accept, 6.3 ms/rnd |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-06 08:09 | logic | done |  |  |  |  |

## Cyber-Frost-35B-NVFP4 (Qwen4-35B-A3B) + MTP on 1x NVIDIA RTX 5090 (32 GB)

Target `cyber-frost-35b-nvfp4-5090`: Cyber-Frost-35B-NVFP4 (Blackfrost-AI/Cyber-Frost-35B-NVFP4, Qwen4-35B-A3B DERISKED) + embedded NVFP4-packed MTP + vision, TensorFold native CUDA on one RTX 5090 (bf16 KV, 196k, 1 stream, vision). Engine: TensorFold native, CUDA; served as `Cyber-Frost-35B-NVFP4`. Weights: NVFP4 (ModelOpt), 35B-A3B params, 25.3 GiB weights (25.33 GiB active GPU weights + 19.07 GiB FP8 PLE in host RAM). Recipe: [github.com/cantkow/cyber-frost-35b-nvfp4-5090](https://github.com/cantkow/cyber-frost-35b-nvfp4-5090). Latest: run `20261205-165134-logic` (2026-12-05 22:51, plan logic, done).

Serving: served_model `{"object": "list", "data": [{"id": "Cyber-Frost-35B-NVFP4", "object": "model", "created": `

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 286.0 | 4096 | 472.1 | 0.0 | 1.65 | river-capacity |
| thinking on | 10/10 (100.0%) | 280.9 | 50176 | 611.0 | 797.0 | 2.18 | - |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: river-capacity); 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 797 chars), 0 leaks |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-05 22:51 | logic | done |  |  |  |  |
| 2026-12-04 16:09 | full | done | 331.1 |  |  | 1239/1364 |

## DeepSeek-V4.1-Flash-1017, 2/3-bit experts on 1x Apple M5 Ultra (256 GB unified), macOS

Target `deepseek-v41-m5`: DeepSeek-V4.1-Flash-1017, 2/3-bit experts with images and DSpark drafts, TensorFold native Metal on one M5 Ultra. Engine: TensorFold native, Metal; served as `DeepSeek-V4.1-Flash`. Weights: MLX 2/3-bit experts + 8-bit dense, 763B params, 200.5 GiB weights (200.52 GiB resident weights + 188.83 GiB mmap'd Engram on SSD). Recipe: [github.com/cantkow/deepseek-v41-flash-mlx-m5-ultra](https://github.com/cantkow/deepseek-v41-flash-mlx-m5-ultra). Latest: run `20261023-021709-dsv41-quality-off` (2026-10-23 02:17, plan dsv41-quality-off, done).

Serving: engine_commit `5babc696`; binary_sha256 `a39c47da690de2f9362f88aa67232798f8cfa6fe1f469b99df381526c15f57b5`; served_model `{"object": "list", "data": [{"id": "DeepSeek-V4.1-Flash-Abliterated", "object": "model", "`; checkpoint `{'repo': 'deepseek-ai/DeepSeek-V4.1-Flash-1017', 'expert_bits': 2, 'layer_bits': '10-29:3'`; chip `Apple M5 Ultra; 274877906944`; suite_commit `277c842a1481`

### suite

| check | passed |
|---|---:|
| drafts | 12/12 |
| streaming | 4/4 |
| multiturn | 8/8 |
| stop | 3/3 |
| thinking | 10/10 |
| copy | 2/2 |
| max-tokens | 3/3 |
| tools | 58/60 |
| json | 30/30 |
| ifeval | 129/150 |
| gsm8k | 246/250 |
| mgsm | 218/240 |
| mmlu | 307/342 |
| math500 | 468/500 |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 93%; total = 1024.00M  us |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-10-23 02:17 | dsv41-quality-off | done |  |  |  | 1498/1614 |
| 2026-10-23 02:13 | speed | done | 104.5 |  |  |  |
| 2026-10-20 09:28 | dsv41-quality-off | done |  |  |  | 1488/1614 |
| 2026-10-20 09:19 | dsv41-speed | done | 104.9 |  |  |  |
| 2026-10-20 08:25 | dsv41-speed | done | 87.7 |  |  |  |
| 2026-10-20 06:19 | dsv41-speed | done | 86.4 |  |  |  |
| 2026-10-20 04:35 | dsv41-quality-off | done |  |  |  | 1490/1614 |
| 2026-10-20 04:30 | dsv41-speed | done | 88.5 |  |  |  |
| 2026-10-19 09:08 | dsv41-speed | done | 90.5 |  |  |  |
| 2026-10-18 20:28 | dsv41-quality | done |  |  |  | 1487/1614 |
| 2026-10-18 18:44 | speed | done | 87.5 |  |  |  |
| 2026-10-18 17:24 | speed | done | 92.5 |  |  |  |
| 2026-10-17 19:33 | speed | done | 96.3 |  |  |  |
| 2026-10-17 17:54 | speed | done | 90.5 |  |  |  |
| 2026-10-17 14:57 | speed | done | 56.7 |  |  |  |

## DeepSeek-V4.1-Flash-1017 EXL3 2.9bpw abliterated on 2x NVIDIA DGX Spark (GB10, 128 GB unified each), TP=2 over RoCE

Target `dsv41-1017-ablit`: DeepSeek-V4.1-Flash-1017 EXL3 2.9 bpw abliterated, TensorFold native (Zig) TP=2 on two DGX Sparks, 4 slots, 1M window. Engine: TensorFold native (Zig, CUDA) + EXL3 TP=2 kit, recipe defaults (replay prefill, DSpark drafts, thinking on); served as `DeepSeek-V4.1-Flash-1017`. Weights: EXL3 2.9bpw, 763B params, 196.3 GiB weights (196.34 GiB EXL3 2.9bpw + 188.83 GiB Engram). Latest: run `20261020-131445-dsv41-speed8` (2026-10-20 13:14, plan dsv41-speed8, done).

Serving: image `d9acaf504779`; patches `8eb5919ff0a4`; ablit `0bdc2036`; served `{"object": "list", "data": [{"id": "DeepSeek-V4.1-Flash-1017", "object": "model", "created`; pack `6c4679e6407806ab`; suite_commit `35b24fedcc37`

### ruler-streams

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 65.3 (65.3) | 94.6 (94.6) | 87.3 (87.3) | 94.9 (94.9) | 0.10-0.16 s |
| 2 | 91.9 (45.9) | 132.3 (66.2) | 109.1 (54.6) | 163.3 (81.6) | 0.15-0.24 s |
| 4 | 119.5 (29.9) | 164.3 (40.0) | 136.1 (34.3) | 211.2 (51.4) | 0.25-0.41 s |
| 8 | 226.2 (27.9) | 318.9 (41.1) | 249.9 (30.6) | 358.8 (43.0) | 1.76-3.96 s |

### checks

| check | result |
|---|---|
| memory-idle | measured: head 6.5 GiB available; worker 8.4 GiB available |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-10-20 13:14 | dsv41-speed8 | done | 94.6 |  |  |  |
| 2026-10-20 13:05 | quick | done | 94.3 |  |  | 114/114 |
| 2026-10-20 12:55 | quick | done | 94.1 |  |  | 114/114 |

## DeepSeek-V4.1-Flash-1017 EXL3 2.9bpw on 2x NVIDIA DGX Spark (GB10, 128 GB unified each), TP=2 over RoCE

Target `dsv41-1017-gb10-native-vision`: DeepSeek-V4.1-Flash-1017 EXL3 2.9 bpw on native TensorFold (main + jayleaton's kit engine 9131e10a ported onto it), native images and video, TP=2 on two DGX Sparks, 4 slots, pool 200K. Engine: TensorFold native (Zig, CUDA): main 9ccf4727 + the DeepSeek-V4.1 kit engine, vision tower (TF_DSV41_IMAGES=native), video as sampled frames, DSpark drafts; served as `DeepSeek-V4.1-Flash-TF`. Weights: EXL3 2.9bpw, 763B params, 196.3 GiB weights (196.34 GiB EXL3 2.9bpw + 188.83 GiB Engram). Recipe: [github.com/cantkow/deepseek-v41-flash-1017-2x-dgx-sparks](https://github.com/cantkow/deepseek-v41-flash-1017-2x-dgx-sparks). Latest: run `20261018-032401-dsv41-speed` (2026-10-18 03:24, plan dsv41-speed, done).

Serving: image `7b3d42e0e5865d34`; pack `778baeaf9fbcd351`

### ruler-streams

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 55.2 (55.2) | 100.4 (100.4) | 62.5 (62.5) | 71.4 (71.4) | 0.19-0.26 s |
| 2 | 81.0 (40.5) | 124.9 (62.5) | 84.2 (42.1) | 143.6 (71.8) | 0.31-0.40 s |
| 4 | 106.5 (26.4) | 161.6 (40.0) | 111.9 (26.9) | 178.7 (43.1) | 0.73-0.99 s |

### checks

| check | result |
|---|---|
| memory-idle | measured: head 6.6 GiB available |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-10-18 03:24 | dsv41-speed | done | 100.4 |  |  |  |

## DeepSeek-V4.1-Flash-1017 EXL3 2.9bpw on 2x NVIDIA DGX Spark (GB10, 128 GB unified each), TP=2 over RoCE

Target `dsv41-1017-gb10-native-vision8`: DeepSeek-V4.1-Flash-1017 EXL3 2.9 bpw (EAQ v1) on latest native TensorFold (main e31eeb976 + CUDA vision, video_url, libtfgrammar, sm_121 x3gm v3), TP=2 on two DGX Sparks, 8 slots, 1M context and pool. Engine: TensorFold native (Zig, CUDA): main e31eeb976 + CUDA vision tower, video_url (libtfvideo), libtfgrammar, DSpark drafts, 8 slots; served as `DeepSeek-V4.1-Flash-TF`. Weights: EXL3 2.9bpw, 763B params, 196.3 GiB weights (196.34 GiB EXL3 2.9bpw + 188.83 GiB Engram). Recipe: [github.com/cantkow/deepseek-v41-flash-1017-2x-dgx-sparks](https://github.com/cantkow/deepseek-v41-flash-1017-2x-dgx-sparks). Latest: run `20261207-020034-logic` (2026-12-07 08:00, plan logic, done).

Serving: image `080df92c41fa7e75`; engine_commit `e31eeb976`; pack `6c4679e6407806ab`; suite_commit `b3b0ef38b8bc`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 73.5 | 4096 | 574.3 | 0.0 | 7.81 | - |
| thinking on | 10/10 (100.0%) | 66.2 | 50176 | 703.1 | 2142.3 | 10.63 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 41.5 | 45.0 | 1.09 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 74.3 | 46.5 | 1.60x | 4/4 | 1.58 tok/rnd (67%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2142 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 41.5 tok/s |
| speculative | pass: drafted 74.3 vs plain 46.5 tok/s (1.60x); greedy parity 4/4 exact; engine 1.58 tok/rnd, 67% accept, 21.3 ms/rnd |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-07 08:00 | logic | done |  |  |  |  |
| 2026-12-07 07:55 | dsv41-speed8 | done | 89.9 |  |  |  |
| 2026-12-07 07:48 | dsv41-speed8 | done | 89.0 |  |  |  |
| 2026-12-07 07:43 | logic | done |  |  |  |  |
| 2026-12-07 06:44 | dsv41-speed8 | done | 73.7 |  |  |  |
| 2026-12-07 06:38 | dsv41-speed8 | done | 81.8 |  |  |  |
| 2026-12-07 06:32 | logic | done |  |  |  |  |
| 2026-10-18 09:22 | dsv41-speed8 | done | 103.5 |  |  |  |

## DeepSeek-V4.1-Flash-1017 EXL3 2.9bpw on 2x NVIDIA DGX Spark (GB10, 128 GB unified each), TP=2 over RoCE

Target `dsv41-1017-gb10-native`: DeepSeek-V4.1-Flash-1017 EXL3 2.9 bpw on native TensorFold (main + the deepseek_v41 CUDA family, PRs 667-727), TP=2 on two DGX Sparks, 4 slots, pool 900K. Engine: TensorFold native (Zig, CUDA): main 9ccf4727 + deepseek_v41 series, kit serving profile, DSpark drafts, images as placeholder; served as `DeepSeek-V4.1-Flash-TF`. Weights: EXL3 2.9bpw, 763B params, 196.3 GiB weights (196.34 GiB EXL3 2.9bpw + 188.83 GiB Engram). Recipe: [github.com/cantkow/deepseek-v41-flash-1017-2x-dgx-sparks](https://github.com/cantkow/deepseek-v41-flash-1017-2x-dgx-sparks). Latest: run `20261018-020350-dsv41-speed` (2026-10-18 02:03, plan dsv41-speed, done).

Serving: image `00b298dda4527ad6`; pack `778baeaf9fbcd351`

### ruler-streams

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 53.3 (53.3) | 98.1 (98.1) | 61.0 (61.0) | 69.3 (69.3) | 0.20-0.28 s |
| 2 | 78.4 (39.2) | 121.8 (60.9) | 82.5 (41.3) | 139.0 (69.5) | 0.30-0.42 s |
| 4 | 105.7 (26.2) | 158.5 (39.4) | 110.6 (26.5) | 176.4 (41.4) | 0.75-1.00 s |

### checks

| check | result |
|---|---|
| memory-idle | measured: head 6.3 GiB available |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-10-18 02:03 | dsv41-speed | done | 98.1 |  |  |  |

## DeepSeek-V4.1-Flash-1017 (1M context) on 2x NVIDIA DGX Spark (GB10, 128 GB unified each), TP=2 over RoCE

Target `dsv41-1017-gb10-sparks`: DeepSeek-V4.1-Flash-1017 (1M context window), TensorFold native CUDA on 2x NVIDIA DGX Spark (TP=2 over RoCE). Engine: TensorFold native, CUDA; served as `DeepSeek-V4.1-Flash-1017`. Weights: EXL3 2.9bpw, 763B params, 196.3 GiB weights (196.34 GiB EXL3 2.9bpw + 188.83 GiB Engram). Recipe: [github.com/cantkow/deepseek-v41-flash-1017-2x-dgx-sparks](https://github.com/cantkow/deepseek-v41-flash-1017-2x-dgx-sparks). Latest: run `20261205-164649-logic` (2026-12-05 22:46, plan logic, done).

Serving: served_model `{"object": "list", "data": [{"id": "DeepSeek-V4.1-Flash-1017", "object": "model", "created`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 44.2 | 4096 | 562.6 | 0.0 | 12.74 | - |
| thinking on | 10/10 (100.0%) | 40.7 | 50176 | 603.1 | 1770.4 | 14.84 | - |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1770 chars), 0 leaks |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-05 22:46 | logic | done |  |  |  |  |

## DeepSeek-V4.1-Flash-1017 EXL3 2.9bpw on 2x NVIDIA DGX Spark (GB10, 128 GB unified each), TP=2 over RoCE

Target `dsv41-1017-gb10`: DeepSeek-V4.1-Flash-1017 EXL3 2.9 bpw, jayleaton's DeepSeek-V4.1 recipe (Python, TensorFold 0.6.0 + patches), TP=2 on two DGX Sparks, 4 slots. Engine: TensorFold 0.6.0 (Python) + jayleaton's DeepSeek-V4.1 patches, recipe defaults (replay prefill, DSpark drafts); served as `DeepSeek-V4.1-Flash-TF`. Weights: EXL3 2.9bpw, 763B params, 196.3 GiB weights (196.34 GiB EXL3 2.9bpw + 188.83 GiB Engram). Recipe: [github.com/cantkow/deepseek-v41-flash-1017-2x-dgx-sparks](https://github.com/cantkow/deepseek-v41-flash-1017-2x-dgx-sparks). Latest: run `20261017-231853-dsv41-speed` (2026-10-17 23:18, plan dsv41-speed, done).

Serving: image `eb2f599de2fb618a`; pack `778baeaf9fbcd351`

### ruler-streams

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 54.7 (54.7) | 100.6 (100.6) | 62.6 (62.6) | 71.3 (71.3) | 0.19-0.26 s |
| 2 | 77.4 (38.7) | 126.5 (63.3) | 84.0 (42.0) | 142.6 (71.3) | 0.30-0.39 s |
| 4 | 103.5 (25.4) | 155.8 (38.4) | 109.0 (27.7) | 173.2 (41.0) | 0.41-0.64 s |

### checks

| check | result |
|---|---|
| memory-idle | measured: head 8.1 GiB available |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-10-17 23:18 | dsv41-speed | done | 100.6 |  |  |  |

## DeepSeek-V4.1-Flash-1017 Keys EXL3 2.9bpw on 2x NVIDIA DGX Spark (GB10, 128 GB unified each), TP=2 over dual-rail RoCE (MTU 4096)

Target `dsv41-1017-keys-gb10`: DeepSeek-V4.1-Flash-1017 EXL3 2.9 bpw + zero-copy Keys L10-35 wo_b EXL3 overlay on native TensorFold (main e31eeb976 + 7 sm_121 patches, CUDA vision, video_url, libtfgrammar), TP=2 over dual-rail MTU-4096 RoCE, 8 slots, 1M context and pool. Engine: TensorFold native (Zig, CUDA): main e31eeb976 + 7 sm_121 patches, KEYS_OVERLAY=1, CUDA vision, video_url, libtfgrammar, DSpark drafts, 8 slots; served as `DeepSeek-V4.1-Flash-1017`. Weights: EXL3 2.9bpw + Keys overlay, 763B params, 199.3 GiB weights (196.34 GiB EXL3 2.9bpw + 3.05 GiB Keys overlay + 188.83 GiB Engram). Recipe: [github.com/cantkow/deepseek-v41-flash-1017-2x-dgx-sparks](https://github.com/cantkow/deepseek-v41-flash-1017-2x-dgx-sparks). Latest: run `20261207-104529-dsv41-speed8` (2026-12-07 16:45, plan dsv41-speed8, done).

Serving: image `080df92c41fa7e75`; engine_commit `e31eeb976`; pack `1f88888a1d70dd2e`; suite_commit `b3b0ef38b8bc`

### ruler-streams

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 58.0 (58.0) | 94.3 (94.3) | 70.3 (70.3) | 67.1 (67.1) | 0.19-0.25 s |
| 2 | 84.9 (42.4) | 130.8 (65.4) | 101.1 (50.5) | 153.2 (76.6) | 0.34-0.48 s |
| 4 | 113.9 (28.2) | 163.2 (40.8) | 136.2 (33.6) | 193.7 (46.1) | 0.67-0.90 s |
| 8 | 141.5 (17.5) | 209.0 (26.1) | 167.8 (21.0) | 214.6 (24.9) | 1.33-1.74 s |

Engine rounds (ruler-streams):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.589 | 2.695 | 60% | 35.75 | 12 |
| 2 | 2.816 | 2.84 | 64% | 47.95 | 25 |
| 4 | 2.798 | 2.836 | 64% | 75.3 | 49 |
| 8 | 2.68 | 2.708 | 62% | 119.79 | 98 |

### checks

| check | result |
|---|---|
| memory-idle | measured: head 6.4 GiB available; worker 7.8 GiB available |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-07 16:45 | dsv41-speed8 | done | 94.3 |  |  |  |
| 2026-12-07 16:41 | logic | done |  |  |  |  |

## DeepSeek-V4.1-Flash-1214-DERISKED (EXL3 2.5bpw mcg + 6bpw dense + DSpark) on 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), TP=2 over dual-rail 200 GbE RoCE RDMA, Ubuntu Linux

Target `dsv41-1214-derisked-exl3-2p5bpw-mcg-2xspark`: DeepSeek-V4.1-Flash-1214-DERISKED EXL3 2.5bpw mcg routed experts + 6bpw dense + 8bpw head + hybrid sm_121a FP8/MXFP4 DSpark + 1214 packed Engram + libtfgrammar (TP=2 dual-rail 200 GbE RoCE RDMA, 1M context, 4 slots, replicated 1M FP8 MLA KV pool) on 2x NVIDIA DGX Spark (GB10). Engine: TensorFold native, CUDA SM12.1 (dsv41 EXL3 mcg 2.5bpw + 6bpw dense + 8bpw head + hybrid sm_121a FP8/MXFP4 DSpark, dual-rail RoCE RDMA, 1214 Engram, libtfgrammar, 4 slots); served as `DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-2.5bpw-mcg`. Weights: EXL3 2.5bpw mcg + 6bpw dense, 763B params, 175.3 GiB weights (175.35 GiB EXL3 2.5bpw + 188.83 GiB packed Engram). Recipe: [github.com/cantkow/deepseek-v41-flash-1017-2x-dgx-sparks](https://github.com/cantkow/deepseek-v41-flash-1017-2x-dgx-sparks). Latest: run `20261222-142122-quick` (2026-12-22 14:21, plan quick, done).

Serving: engine_commit `e29f0d7a56`; binary_sha256 `239f0145442e0fefe3cdd3aa7303817942f5adf16926d4c530b2655c9456d6e7`; served_model `{"object": "list", "data": [{"id": "DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-2.5bpw-mcg", "o`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 49/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 27.3 | 16384 | 671.2 | 0.0 | 24.55 | - |
| thinking on | 10/10 (100.0%) | 21.4 | 50176 | 345.9 | 960.1 | 16.14 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 48.1 | 30.6 | 1.57x | 4/4 | 2.33 tok/rnd (62%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: rank0: Mem:           121Gi       102Gi        14Gi       2.0Gi    ; rank1: Mem:           121Gi       101Gi        18Gi       1.9Gi |
| ttft-hello | pass: cold-direct: 190ms (cached=0/15) [OK]; hello-direct: 150ms (cached=0/6) [OK]; warm-direct: 145ms (cached=0/6) [OK]; hello-thinking: 247ms (content 978ms) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 960 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 49/57 (86.0%, 57 subj x 1); 0 errors, 0 cut, 14.9 tok/s (84s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 22.2 tok/s (110s) |
| prefill | pass: 4118 tokens 790.9 tok/s (5.207 s), 8216 tokens 1123.9 tok/s (7.31 s), 16408 tokens 1086.8 tok/s (15.098 s), 32791 tokens 1204.5 tok/s (27.223 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 22064 tokens; turn1 12197 tok @ 718.0 tok/s (16.988s), warm cache 88.5% (avg ttft 5.17s), 45.5 s |
| story | pass: direct: 27.1 tok/s, 508w, ttft=0.28s [OK]; thinking: 28.0 tok/s, 412w, rt=410, ttft=15.11s [OK] |
| chain | pass: 4/4 chained turns; hello: ttft=241ms, cached=0/32 [OK]; gay-frogs-story: 455w @ 29.2 tok/s, ttft=297ms [OK]; linux-x86-asm: ttft=660ms, cached=0/696 [OK]; baker-fisherman-breakup: ttft=627ms, cached=688/1135 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| speculative | pass: drafted 48.1 vs plain 30.6 tok/s (1.57x); greedy parity 4/4 exact; engine 2.33 tok/rnd, 62% accept, 48.5 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 4557 prompt tokens (cached 0) against 4556; cached 4528 of 4556; ttft resumed 0.51s, cold 3.619s |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-22 14:21 | quick | done |  |  |  | 99/107 |

## DeepSeek-V4.1-Flash-1214-DERISKED (EXL3 2.5bpw mcg + 6bpw dense + DSpark) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `dsv41-1214-derisked-exl3-2p5bpw-mcg-m5-ultra`: DeepSeek-V4.1-Flash-1214-DERISKED EXL3 2.5bpw mcg + 6bpw dense + 8bpw head + hybrid DSpark + vision (1M context, Metal 4 NAX Wave 5+) on one 512 GB Apple M5 Ultra. Engine: TensorFold native, Metal 4 NAX (dsv41_metal EXL3 NAX Wave 5+ + hybrid DSpark); served as `DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-2.5bpw-mcg`. Weights: EXL3 2.5bpw mcg + 6bpw dense, 763B params, 175.3 GiB weights (175.35 GiB EXL3 2.5bpw + 188.83 GiB packed Engram). Recipe: [github.com/cantkow/deepseek-v41-flash-1214-exl3-m5-ultra](https://github.com/cantkow/deepseek-v41-flash-1214-exl3-m5-ultra). Latest: run `20261222-voxel-demo94` (2026-12-22 01:28, plan voxel, failed).

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Second Voxelity '94 (90s Voxel Demoscene) | both | FAIL | 6/6 | 0 | 0 | 0 | 10.8 | 156.3 |

![Second Voxelity '94 (90s Voxel Demoscene)](stats/voxel/dsv41-1214-derisked-exl3-2p5bpw-mcg-m5-ultra/second-voxelity-94.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/dsv41-1214-derisked-exl3-2p5bpw-mcg-m5-ultra/second-voxelity-94.scene.html) · [local scene html](stats/voxel/dsv41-1214-derisked-exl3-2p5bpw-mcg-m5-ultra/second-voxelity-94.scene.html) · [turntable / storyboard](stats/voxel/dsv41-1214-derisked-exl3-2p5bpw-mcg-m5-ultra/second-voxelity-94.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene second-voxelity-94 --open`

### checks

| check | result |
|---|---|
| voxel-second-voxelity-94 | FAIL: 1/2 voxel 'second-voxelity-94' clean, 2/2 rendered (156.3 tok/s); failed: thinking: repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: Shader compile failed; at compileShader (voxel-second-voxelity-94.thinking.scene.html:902:13); at c) |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-22 01:28 | voxel | failed |  |  |  |  |
| 2026-12-22 00:36 | demo-suite | failed |  |  |  |  |
| 2026-12-15 19:39 | structured | done |  |  |  |  |
| 2026-12-15 15:55 | quick | done |  |  |  | 98/107 |
| 2026-12-15 14:25 | quick | done |  |  |  | 97/107 |

## DeepSeek-V4.1-Flash-1214-DERISKED EXL3 2.92bpw (v1.7.2) on 2x NVIDIA DGX Spark (GB10, 128 GB unified each), TP=2 over dual-rail RoCE (MTU 9000)

Target `dsv41-1214-derisked-v172-gb10`: DeepSeek-V4.1-Flash-1214-DERISKED EXL3 2.92 bpw (mul1) on MiaAI-Lab v1.7.2 (TensorFold 83b5b7f1 + patches 0001-0201, PREFILL_FAST=1, PREFILL_PIECES=1, EXPERT_TOPP=0.85, decode turbo knobs), TP=2 dual-rail RoCE, 4 slots, 1M context, 1.5M replicated FP8 MLA KV pool. Engine: TensorFold native (Zig 0.17.0, CUDA 13.3 compat): 83b5b7f1 + MiaAI-Lab v1.7.2 (0001-0201), PREFILL_FAST=1, DSpark drafts, vision sidecar, libtfgrammar, 4 slots; served as `DeepSeek-V4.1-Flash-1214-DERISKED`. Weights: EXL3 2.92bpw. Recipe: [github.com/MiaAI-Lab/DeepSeek-V4.1-Flash-1214-2x-DGX-Sparks](https://github.com/MiaAI-Lab/DeepSeek-V4.1-Flash-1214-2x-DGX-Sparks). Latest: run `20261231-231646-voxel-demo94` (2026-12-31 23:16, plan voxel-demo94, done).

Serving: image `2ae3453bd2c0bcf5`; engine_commit `83b5b7f18657`; pack `7d5f29731f58b888`; suite_commit `9d39dccadad6`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Second Voxelity '94 (90s Voxel Demoscene) | both | FAIL | 6/6 | 0 | 0 | 0 | 14.9 | 181.5 |

![Second Voxelity '94 (90s Voxel Demoscene)](stats/voxel/dsv41-1214-derisked-v172-gb10/second-voxelity-94.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/dsv41-1214-derisked-v172-gb10/second-voxelity-94.scene.html) · [local scene html](stats/voxel/dsv41-1214-derisked-v172-gb10/second-voxelity-94.scene.html) · [turntable / storyboard](stats/voxel/dsv41-1214-derisked-v172-gb10/second-voxelity-94.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene second-voxelity-94 --open`

### checks

| check | result |
|---|---|
| voxel-second-voxelity-94 | FAIL: 0/2 voxel 'second-voxelity-94' clean, 2/2 rendered (181.5 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: shader; at compile (voxel-second-voxelity-94.direct.scene.html); thinking: repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: shader compile; at compile (voxel-second-voxelity-94.thinking.) |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-31 23:16 | voxel-demo94 | done |  |  |  |  |
| 2026-12-31 23:06 | voxel-coral | done |  |  |  |  |
| 2026-12-31 22:56 | voxel | done |  |  |  |  |
| 2026-12-31 22:31 | torchlight-depths | done |  |  |  |  |
| 2026-12-31 21:48 | demo-suite | done |  |  |  |  |
| 2026-12-31 21:00 | dsv41-speed | done | 105.9 |  |  |  |
| 2026-12-31 20:53 | logic | done |  |  |  | 98/107 |

## DeepSeek-V4.1-Flash-1214 (EXL3 2.0bpw mcg + 6bpw dense + DSpark) on 1x Apple M5 Ultra (256 GB unified), macOS

Target `dsv41-1214-exl3-2bpw-mcg-m5`: DeepSeek-V4.1-Flash-1214 EXL3 2.0bpw mcg (exact 65536-state Viterbi) + 6bpw dense + 8bpw head + hybrid DSpark + vision (1M shared KV pool, Metal 4 NAX) on one 256 GB Apple M5 Ultra. Engine: TensorFold native, Metal 4 NAX (dsv41_metal EXL3 NAX + hybrid DSpark); served as `DeepSeek-V4.1-Flash-1214-EXL3-2.0bpw-mcg`. Weights: EXL3 2.0bpw mcg + 6bpw dense, 763B params, 143.7 GiB weights (143.71 GiB EXL3 2.0bpw + 188.83 GiB packed Engram). Recipe: [github.com/cantkow/deepseek-v41-flash-1214-exl3-m5-ultra](https://github.com/cantkow/deepseek-v41-flash-1214-exl3-m5-ultra). Latest: run `20261215-183701-quick` (2026-12-15 18:37, plan quick, done).

Serving: engine_commit `a72350817e`; binary_sha256 `c68f55b2d32406ad394b5177591c35637069a691eff6caa6bc6a9a865977b9dc`; served_model `{"object": "list", "data": [{"id": "DeepSeek-V4.1-Flash-1214-EXL3-2.0bpw-mcg", "object": "`; chip `Apple M5 Ultra; 274877906944; 235520`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 95.8 (95.8) | 156.2 (156.2) | 136.2 (136.2) | 142.0 (142.0) | 0.00-0.00 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 3.717 | 3.679 | 74% | 28.04 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 66.8 (66.8) | 117.5 (117.5) | 97.6 (97.6) | 111.5 (111.5) | 0.03-0.03 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 4.02 | 3.98 | 76% | 40.88 | 1 |

### suite

| check | passed |
|---|---:|
| mmlu | 46/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 75.8 | 16384 | 523.0 | 0.0 | 6.9 | - |
| thinking on | 10/10 (100.0%) | 61.7 | 50176 | 322.6 | 834.0 | 5.23 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 142.7 | 26.3 | 0.18 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 128.8 | 58.3 | 2.21x | 4/4 | 3.08 tok/rnd (65%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 38%; total = 5120.00M  us |
| ttft-hello | pass: cold-direct: 204ms (cached=0/15) [OK]; hello-direct: 4ms (cached=6/6) [OK]; warm-direct: 6ms (cached=6/6) [OK]; hello-thinking: 7ms (content 181ms) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 834 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 46/57 (80.7%, 57 subj x 1); 0 errors, 0 cut, 59.2 tok/s (24s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 77.6 tok/s (28s) |
| prefill | pass: 4120 tokens 3107.1 tok/s (1.326 s), 8213 tokens 3669.8 tok/s (2.238 s), 16408 tokens 4023.5 tok/s (4.078 s), 32792 tokens 4201.4 tok/s (7.805 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 22059 tokens; turn1 12192 tok @ 3483.4 tok/s (3.5s), warm cache 88.8% (avg ttft 0.96s), 9.4 s |
| story | pass: direct: 78.2 tok/s, 759w, ttft=0.01s [OK]; thinking: 78.5 tok/s, 432w, rt=631, ttft=7.95s [OK] |
| chain | pass: 4/4 chained turns; hello: ttft=5ms, cached=32/32 [OK]; gay-frogs-story: 505w @ 135.8 tok/s, ttft=41ms [OK]; linux-x86-asm: ttft=44ms, cached=747/748 [OK]; baker-fisherman-breakup: ttft=46ms, cached=1090/1091 [OK] |
| tools | pass: 1/1 tool cases right; not tested (features.structured = false): required, named, named/thinking, named/stream |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 142.7 tok/s |
| speculative | pass: drafted 128.8 vs plain 58.3 tok/s (2.21x); greedy parity 4/4 exact; engine 3.08 tok/rnd, 65% accept, 23.9 ms/rnd |
| sampling | FAIL: 8/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 4600 prompt tokens (cached 4600) against 4599; cached 4599 of 4599; ttft resumed 0.028s, cold 0.034s |
| urls | pass: public 200; loopback 400; http 400 |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-15 18:37 | quick | done | 156.2 |  |  | 96/107 |

## DeepSeek-V4.1-Flash-1214 (EXL3 2.5bpw mcg + 6bpw dense + DSpark) on 1x Apple M5 Ultra (256 GB unified), macOS

Target `dsv41-1214-exl3-2p5bpw-mcg-m5`: DeepSeek-V4.1-Flash-1214 EXL3 2.5bpw mcg + 6bpw dense + 8bpw head + hybrid DSpark + vision (1M shared KV pool, Metal 4 NAX) on one 256 GB Apple M5 Ultra. Engine: TensorFold native, Metal 4 NAX (dsv41_metal EXL3 NAX + hybrid DSpark); served as `DeepSeek-V4.1-Flash-1214-EXL3-2.5bpw-mcg`. Weights: EXL3 2.5bpw mcg + 6bpw dense, 763B params, 175.3 GiB weights (175.35 GiB EXL3 2.5bpw + 188.83 GiB packed Engram). Recipe: [github.com/cantkow/deepseek-v41-flash-1214-exl3-m5-ultra](https://github.com/cantkow/deepseek-v41-flash-1214-exl3-m5-ultra). Latest: run `20261215-023439-quick` (2026-12-15 02:34, plan quick, done).

Serving: engine_commit `e76b7e0f99`; binary_sha256 `387352c057c3cfcf1ffef88560f1cf7476c7221ae1a9113e76ef1459f42c3eaa`; served_model `{"object": "list", "data": [{"id": "DeepSeek-V4.1-Flash-1214-EXL3-2.5bpw-mcg", "object": "`; chip `Apple M5 Ultra; 274877906944; 235520`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 87.4 (87.4) | 172.0 (172.0) | 137.2 (137.2) | 143.3 (143.3) | 0.00-0.01 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 6.25 | 6.25 | 84% | 46.31 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 87.0 (87.0) | 168.2 (168.2) | 137.0 (137.0) | 144.2 (144.2) | 0.00-0.01 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 6.25 | 6.25 | 84% | 46.61 | 1 |

### suite

| check | passed |
|---|---:|
| mmlu | 48/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 80.7 | 16384 | 555.7 | 0.0 | 6.88 | - |
| thinking on | 10/10 (100.0%) | 60.0 | 50176 | 306.9 | 785.4 | 5.12 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 35.5 | 32.0 | 0.9 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 120.2 | 57.5 | 2.09x | 3/4 | 6.25 tok/rnd (84%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 21%; total = 5120.00M  us |
| ttft-hello | pass: cold-direct: 464ms (cached=0/15) [OK]; hello-direct: 6ms (cached=6/6) [OK]; warm-direct: 4ms (cached=6/6) [OK]; hello-thinking: 41ms (content 408ms) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 785 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 48/57 (84.2%, 57 subj x 1); 0 errors, 0 cut, 56.1 tok/s (25s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 76.3 tok/s (29s) |
| prefill | pass: 4119 tokens 2984.8 tok/s (1.38 s), 8217 tokens 3637.5 tok/s (2.259 s), 16408 tokens 3985.4 tok/s (4.117 s), 32790 tokens 4168.6 tok/s (7.866 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 22039 tokens; turn1 12172 tok @ 3424.9 tok/s (3.554s), warm cache 88.8% (avg ttft 0.97s), 9.6 s |
| story | pass: direct: 72.1 tok/s, 475w, ttft=0.01s [OK]; thinking: 97.3 tok/s, 421w, rt=986, ttft=12.34s [OK] |
| asm | FAIL: 3/4 ASM checks right (129.3 tok/s); failed: apple-silicon-asm(direct): missing macOS Apple Silicon syscall (x16 + svc #0x80) or Mach-O libc call (bl _printf/_puts/_write) |
| chain | pass: 4/4 chained turns; hello: ttft=4ms, cached=32/32 [OK]; gay-frogs-story: 500w @ 121.3 tok/s, ttft=133ms [OK]; linux-x86-asm: ttft=531ms, cached=56/760 [OK]; baker-fisherman-breakup: ttft=313ms, cached=759/1024 [OK] |
| tools | pass: 1/1 tool cases right; not tested (features.structured = false): required, named, named/thinking, named/stream |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 35.5 tok/s |
| speculative | FAIL: drafted 120.2 vs plain 57.5 tok/s (2.09x); greedy parity 3/4 (diff: structured); engine 6.25 tok/rnd, 84% accept, 52.0 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 4585 prompt tokens (cached 4508) against 4584; cached 4577 of 4584; ttft resumed 0.069s, cold 0.211s |
| urls | pass: public 200; loopback 400; http 400 |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-15 02:34 | quick | done | 172.0 |  |  | 98/107 |
| 2026-12-15 00:41 | quick | done | 177.2 |  |  | 99/107 |
| 2026-12-14 20:41 | voxel-coral | done |  |  |  |  |
| 2026-12-14 20:12 | voxel | done |  |  |  |  |
| 2026-12-14 19:35 | voxel-coral | done |  |  |  |  |
| 2026-12-14 19:23 | voxel | done |  |  |  |  |
| 2026-12-14 18:49 | quick | done | 172.8 |  |  | 99/107 |

## DeepSeek-V4.1-Flash-1214 (EXL3 3.0bpw mcg + 6bpw dense + DSpark) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `dsv41-1214-exl3-3bpw-mcg-m5-ultra`: DeepSeek-V4.1-Flash-1214 EXL3 3.0bpw mcg + 6bpw dense + 8bpw head + hybrid DSpark + vision (1M context, Metal 4 NAX) on one 512 GB Apple M5 Ultra. Engine: TensorFold native, Metal 4 NAX (dsv41_metal EXL3 NAX + hybrid DSpark); served as `DeepSeek-V4.1-Flash-1214-EXL3-3.0bpw-mcg`. Weights: EXL3 3.0bpw mcg + 6bpw dense, 763B params, 207.0 GiB weights (206.99 GiB EXL3 3.0bpw + 188.83 GiB packed Engram). Recipe: [github.com/cantkow/deepseek-v41-flash-1214-exl3-m5-ultra](https://github.com/cantkow/deepseek-v41-flash-1214-exl3-m5-ultra). Latest: run `20261214-225417-quick` (2026-12-14 22:54, plan quick, done).

Serving: engine_commit `53602de30`; binary_sha256 `4068743db618ef206c0d4aecf2f9aaa64c72fa5870b600fe2181f41c007401d8`; served_model `{"object": "list", "data": [{"id": "DeepSeek-V4.1-Flash-1214-EXL3-3.0bpw-mcg", "object": "`; chip `Apple M5 Ultra; 549755813888; 491520`

### suite

| check | passed |
|---|---:|
| mmlu | 50/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 58.1 | 16384 | 557.7 | 0.0 | 9.59 | - |
| thinking on | 10/10 (100.0%) | 50.9 | 50176 | 417.7 | 1168.1 | 8.2 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 32.9 | 29.5 | 0.9 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 101.5 | 49.9 | 2.03x | 2/4 | 2.88 tok/rnd (61%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 51%; total = 1024.00M  us |
| ttft-hello | pass: cold-direct: 257ms (cached=0/15) [OK]; hello-direct: 52ms (cached=0/6) [OK]; warm-direct: 6ms (cached=6/6) [OK]; hello-thinking: 140ms (content 411ms) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1168 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 50/57 (87.7%, 57 subj x 1); 0 errors, 0 cut, 33.5 tok/s (40s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 49.9 tok/s (47s) |
| prefill | pass: 4121 tokens 2120.9 tok/s (1.943 s), 8216 tokens 2503.4 tok/s (3.282 s), 16407 tokens 2730.9 tok/s (6.008 s), 32790 tokens 2811.7 tok/s (11.662 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 22075 tokens; turn1 12200 tok @ 2076.6 tok/s (5.875s), warm cache 88.8% (avg ttft 1.38s), 14.7 s |
| story | pass: direct: 71.3 tok/s, 487w, ttft=0.12s [OK]; thinking: 68.3 tok/s, 490w, rt=199, ttft=2.89s [OK] |
| asm | pass: 4/4 ASM checks right (109.4 tok/s) |
| chain | pass: 4/4 chained turns; hello: ttft=45ms, cached=31/32 [OK]; gay-frogs-story: 487w @ 120.4 tok/s, ttft=131ms [OK]; linux-x86-asm: ttft=582ms, cached=60/714 [OK]; baker-fisherman-breakup: ttft=333ms, cached=713/991 [OK] |
| tools | pass: 1/1 tool cases right; not tested (features.structured = false): required, named, named/thinking, named/stream |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 32.9 tok/s |
| speculative | FAIL: drafted 101.5 vs plain 49.9 tok/s (2.03x); greedy parity 2/4 (diff: prose, code); engine 2.88 tok/rnd, 61% accept, 28.3 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 4588 prompt tokens (cached 4508) against 4587; cached 4580 of 4587; ttft resumed 0.065s, cold 0.189s |
| urls | pass: public 200; loopback 400; http 400 |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-14 22:54 | quick | done |  |  |  | 99/107 |

## DeepSeek-V4.1-Flash-1214 (EXL3 3.0bpw mcg + 6bpw dense + DSpark) on 1x Apple M5 Ultra (256 GB unified), macOS

Target `dsv41-1214-exl3-3bpw-mcg-m5`: DeepSeek-V4.1-Flash-1214 EXL3 3.0bpw mcg + 6bpw dense + 8bpw head + hybrid DSpark + vision (1M shared KV pool, Metal 4 NAX) on one 256 GB Apple M5 Ultra. Engine: TensorFold native, Metal 4 NAX (dsv41_metal EXL3 NAX + hybrid DSpark); served as `DeepSeek-V4.1-Flash-1214-EXL3-3.0bpw-mcg`. Weights: EXL3 3.0bpw mcg + 6bpw dense, 763B params, 207.0 GiB weights (206.99 GiB EXL3 3.0bpw + 188.83 GiB packed Engram). Recipe: [github.com/cantkow/deepseek-v41-flash-1214-exl3-m5-ultra](https://github.com/cantkow/deepseek-v41-flash-1214-exl3-m5-ultra). Latest: run `20261215-061704-voxel-coral` (2026-12-15 06:17, plan voxel-coral, done).

Serving: engine_commit `8cf1d914ad`; binary_sha256 `369262b87771df2ad89be9c0d87d3c7ca5698b938d5788357e1c86feda0e641c`; served_model `{"object": "list", "data": [{"id": "DeepSeek-V4.1-Flash-1214-EXL3-3.0bpw-mcg", "object": "`; chip `Apple M5 Ultra; 274877906944; 235520`; suite_commit `b3b0ef38b8bc`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Sunken Coral Metro Station | both | FAIL | 6/6 | 6 | 16 | 103 | 48.1 | 77.2 |

![The Sunken Coral Metro Station](stats/voxel/dsv41-1214-exl3-3bpw-mcg-m5/sunken-coral-metro.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/dsv41-1214-exl3-3bpw-mcg-m5/sunken-coral-metro.scene.html) · [local scene html](stats/voxel/dsv41-1214-exl3-3bpw-mcg-m5/sunken-coral-metro.scene.html) · [turntable / storyboard](stats/voxel/dsv41-1214-exl3-3bpw-mcg-m5/sunken-coral-metro.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene sunken-coral-metro --open`

### checks

| check | result |
|---|---|
| voxel-sunken-coral-metro | FAIL: 0/2 voxel 'sunken-coral-metro' clean (77.2 tok/s); z-fighting worst=103px, coplanar=16, dup_voxels=6; failed: direct: duplicate/overlapping voxels (4 > 0), coplanar z-fighting face pairs (16 = 16 same-normal + 0 doubleside-opposing > 0); thinking: duplicate/overlapping voxels (6 > 0), coplanar z-fighting face pairs (12 = 12 same-normal + 0 doubleside-opposing > 0), visual z-fighting detected during 3D rotation (worst angle 103 px across 6 patches, threshold 32 px) |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-15 06:17 | voxel-coral | done |  |  |  |  |
| 2026-12-15 06:03 | voxel | done |  |  |  |  |
| 2026-12-15 03:23 | quick | done | 151.5 |  |  | 100/107 |

## DeepSeek-V4.1-Flash-1214 (EXL3 3.5bpw mcg + 6bpw dense + DSpark) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `dsv41-1214-exl3-3p5bpw-mcg-m5-ultra`: DeepSeek-V4.1-Flash-1214 EXL3 3.5bpw mcg + 6bpw dense + 8bpw head + hybrid DSpark + vision (1M context, Metal 4 NAX) on one 512 GB Apple M5 Ultra. Engine: TensorFold native, Metal 4 NAX (dsv41_metal EXL3 NAX + hybrid DSpark); served as `DeepSeek-V4.1-Flash-1214-EXL3-3.5bpw-mcg`. Weights: EXL3 3.5bpw mcg + 6bpw dense, 763B params, 238.6 GiB weights (238.63 GiB EXL3 3.5bpw + 188.83 GiB packed Engram). Recipe: [github.com/cantkow/deepseek-v41-flash-1214-exl3-m5-ultra](https://github.com/cantkow/deepseek-v41-flash-1214-exl3-m5-ultra). Latest: run `20261215-060945-quick` (2026-12-15 06:09, plan quick, done).

Serving: engine_commit `53602de30`; binary_sha256 `4068743db618ef206c0d4aecf2f9aaa64c72fa5870b600fe2181f41c007401d8`; served_model `{"object": "list", "data": [{"id": "DeepSeek-V4.1-Flash-1214-EXL3-3.5bpw-mcg", "object": "`; chip `Apple M5 Ultra; 549755813888; 491520`

### suite

| check | passed |
|---|---:|
| mmlu | 48/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 53.0 | 16384 | 533.1 | 0.0 | 10.07 | - |
| thinking on | 10/10 (100.0%) | 41.5 | 50176 | 301.2 | 785.2 | 7.27 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 31.1 | 27.8 | 0.89 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 99.0 | 49.4 | 2.00x | 0/4 | 2.92 tok/rnd (61%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 42%; total = 1024.00M  us |
| ttft-hello | pass: cold-direct: 80ms (cached=0/15) [OK]; hello-direct: 53ms (cached=0/6) [OK]; warm-direct: 4ms (cached=6/6) [OK]; hello-thinking: 145ms (content 585ms) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 785 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 48/57 (84.2%, 57 subj x 1); 0 errors, 0 cut, 33.3 tok/s (42s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 49.0 tok/s (50s) |
| prefill | pass: 4119 tokens 2163.3 tok/s (1.904 s), 8217 tokens 2567.0 tok/s (3.201 s), 16406 tokens 2762.4 tok/s (5.939 s), 32792 tokens 2859.4 tok/s (11.468 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 22047 tokens; turn1 12180 tok @ 2052.9 tok/s (5.933s), warm cache 88.8% (avg ttft 1.42s), 14.3 s |
| story | pass: direct: 65.3 tok/s, 532w, ttft=0.12s [OK]; thinking: 70.0 tok/s, 440w, rt=320, ttft=4.78s [OK] |
| asm | pass: 4/4 ASM checks right (110.5 tok/s) |
| chain | pass: 4/4 chained turns; hello: ttft=45ms, cached=31/32 [OK]; gay-frogs-story: 492w @ 104.8 tok/s, ttft=156ms [OK]; linux-x86-asm: ttft=633ms, cached=64/795 [OK]; baker-fisherman-breakup: ttft=502ms, cached=794/1262 [OK] |
| tools | pass: 1/1 tool cases right; not tested (features.structured = false): required, named, named/thinking, named/stream |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 31.1 tok/s |
| speculative | FAIL: drafted 99.0 vs plain 49.4 tok/s (2.00x); greedy parity 0/4 (diff: prose, code, structured, list); engine 2.92 tok/rnd, 61% accept, 29.5 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 4588 prompt tokens (cached 4508) against 4587; cached 4580 of 4587; ttft resumed 0.066s, cold 0.192s |
| urls | pass: public 200; loopback 400; http 400 |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-15 06:09 | quick | done |  |  |  | 98/107 |

## DeepSeek-V4.1-Flash-1214 (EXL3 4.0bpw mcg + 6bpw dense + DSpark) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `dsv41-1214-exl3-4bpw-mcg-m5-ultra`: DeepSeek-V4.1-Flash-1214 EXL3 4.0bpw mcg + 6bpw dense + 8bpw head + hybrid DSpark + vision (1M context, Metal 4 NAX Wave 5) on one 512 GB Apple M5 Ultra. Engine: TensorFold native, Metal 4 NAX (dsv41_metal EXL3 NAX Wave 5 + hybrid DSpark); served as `DeepSeek-V4.1-Flash-1214-EXL3-4.0bpw-mcg`. Weights: EXL3 4.0bpw mcg + 6bpw dense, 763B params, 270.0 GiB weights (270.0 GiB EXL3 4.0bpw + 188.83 GiB packed Engram). Recipe: [github.com/cantkow/deepseek-v41-flash-1214-exl3-m5-ultra](https://github.com/cantkow/deepseek-v41-flash-1214-exl3-m5-ultra). Latest: run `20261215-102129-quick` (2026-12-15 10:21, plan quick, done).

Serving: engine_commit `156561bb4`; binary_sha256 `b1a8947b3bdffb7e9dff73528902a751409d38a93f135df0371af6f4b991cbb4`; served_model `{"object": "list", "data": [{"id": "DeepSeek-V4.1-Flash-1214-EXL3-4.0bpw-mcg", "object": "`; chip `Apple M5 Ultra; 549755813888; 491520`

### suite

| check | passed |
|---|---:|
| mmlu | 47/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 58.3 | 16384 | 540.4 | 0.0 | 9.27 | - |
| thinking on | 10/10 (100.0%) | 47.3 | 50176 | 292.0 | 735.5 | 6.17 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 123.4 | 26.5 | 0.21 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 99.7 | 51.3 | 1.94x | 3/4 | 2.90 tok/rnd (65%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 39%; total = 1024.00M  us |
| ttft-hello | pass: cold-direct: 159ms (cached=0/15) [OK]; hello-direct: 4ms (cached=6/6) [OK]; warm-direct: 4ms (cached=6/6) [OK]; hello-thinking: 5ms (content 94ms) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 735 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 47/57 (82.5%, 57 subj x 1); 0 errors, 0 cut, 45.0 tok/s (29s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 61.2 tok/s (38s) |
| prefill | pass: 4122 tokens 3096.9 tok/s (1.331 s), 8215 tokens 3643.0 tok/s (2.255 s), 16406 tokens 4014.2 tok/s (4.087 s), 32790 tokens 4196.9 tok/s (7.813 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 22092 tokens; turn1 12225 tok @ 3429.2 tok/s (3.565s), warm cache 88.8% (avg ttft 0.99s), 9.8 s |
| story | pass: direct: 72.5 tok/s, 554w, ttft=0.01s [OK]; thinking: 67.6 tok/s, 446w, rt=431, ttft=6.09s [OK] |
| chain | pass: 4/4 chained turns; hello: ttft=5ms, cached=32/32 [OK]; gay-frogs-story: 464w @ 73.1 tok/s, ttft=43ms [OK]; linux-x86-asm: ttft=46ms, cached=726/727 [OK]; baker-fisherman-breakup: ttft=47ms, cached=961/962 [OK] |
| tools | pass: 1/1 tool cases right; not tested (features.structured = false): required, named, named/thinking, named/stream |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 123.4 tok/s |
| speculative | FAIL: drafted 99.7 vs plain 51.3 tok/s (1.94x); greedy parity 3/4 (diff: structured); engine 2.90 tok/rnd, 65% accept, 29.1 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 4595 prompt tokens (cached 4595) against 4594; cached 4594 of 4594; ttft resumed 0.011s, cold 0.011s |
| urls | pass: public 200; loopback 400; http 400 |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-15 10:21 | quick | done |  |  |  | 97/107 |
| 2026-12-15 10:16 | quick | done |  |  |  | 98/107 |

## DeepSeek-V4.1-Flash-1214 Keys EXL3 2.92bpw on 2x NVIDIA DGX Spark (GB10, 128 GB unified each), TP=2 over dual-rail RoCE (MTU 4096)

Target `dsv41-1214-keys-gb10`: DeepSeek-V4.1-Flash-1214 EXL3 2.92 bpw (mul1) + drowzeys Keys L10-35 wo_b overlay on MiaAI-Lab v1.4.5 (TensorFold 83b5b7f1 + patches 0001-0110) + npushkarev patches 0111-0114 (FP8 MoE prefill, BF16 down2, TC router, persistent 4K ws, FP8 Engram W_K/W_V, CUDA fuse_dec), TP=2 dual-rail RoCE, 4 slots, 1M context, 1.5M replicated FP8 MLA KV pool. Engine: TensorFold native (Zig 0.17.0, CUDA 13.3 compat): 83b5b7f1 + MiaAI-Lab v1.4.5 (0001-0110) + npushkarev 0111-0114, DSpark drafts, vision sidecar, libtfgrammar, 4 slots; served as `DeepSeek-V4.1-Flash-1214`. Weights: EXL3 2.92bpw + Keys overlay, 763B params. Recipe: [github.com/MiaAI-Lab/DeepSeek-V4.1-Flash-1214-2x-DGX-Sparks](https://github.com/MiaAI-Lab/DeepSeek-V4.1-Flash-1214-2x-DGX-Sparks). Latest: run `20261222-voxel-demo94` (2026-12-22 01:30, plan voxel, failed).

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Second Voxelity '94 (90s Voxel Demoscene) | both | FAIL | 6/6 | 0 | 0 | 0 | 18.1 | 94.9 |

![Second Voxelity '94 (90s Voxel Demoscene)](stats/voxel/dsv41-1214-keys-gb10/second-voxelity-94.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/dsv41-1214-keys-gb10/second-voxelity-94.scene.html) · [local scene html](stats/voxel/dsv41-1214-keys-gb10/second-voxelity-94.scene.html) · [turntable / storyboard](stats/voxel/dsv41-1214-keys-gb10/second-voxelity-94.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene second-voxelity-94 --open`

### checks

| check | result |
|---|---|
| voxel-second-voxelity-94 | FAIL: 1/2 voxel 'second-voxelity-94' clean, 2/2 rendered (94.9 tok/s); failed: direct: demo timeline did not animate (min_orbit_delta=0.0) |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-22 01:30 | voxel | failed |  |  |  |  |
| 2026-12-22 00:36 | demo-suite | failed |  |  |  |  |
| 2026-12-19 00:34 | dsv41-speed | done | 107.4 |  |  |  |
| 2026-12-19 00:26 | logic | done |  |  |  | 98/107 |

## DeepSeek-V4.1-Flash-Abyss1-EXL3-3.0bpw on 1x Apple M5 Ultra (256 GB unified), macOS

Target `dsv41-abyss1-exl3-m5`: DeepSeek-V4.1-Flash-Abyss1 EXL3 3.0 bpw abliterated, TensorFold native Metal on one M5 Ultra. Engine: TensorFold native, Metal 4 NAX + DSpark drafts; served as `DeepSeek-V4.1-Flash-Abyss1-EXL3-3.0bpw`. Weights: EXL3 3.0bpw mcg + 6bpw dense, 763B params, 207.0 GiB weights (206.99 GiB EXL3 3.0bpw + 188.83 GiB packed Engram). Recipe: [github.com/cantkow/dsv41-abliterated-exl3-m5-ultra](https://github.com/cantkow/dsv41-abliterated-exl3-m5-ultra). Latest: run `20261213-185853-voxel` (2026-12-13 18:58, plan voxel, done).

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Sunken Coral Metro Station | reference | PASS | 6/6 | 0 | 0 | 0 | 37.9 | - |

![The Sunken Coral Metro Station](stats/voxel/dsv41-abyss1-exl3-m5/sunken-coral-metro.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/dsv41-abyss1-exl3-m5/sunken-coral-metro.scene.html) · [local scene html](stats/voxel/dsv41-abyss1-exl3-m5/sunken-coral-metro.scene.html) · [turntable / storyboard](stats/voxel/dsv41-abyss1-exl3-m5/sunken-coral-metro.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene sunken-coral-metro --open`

### checks

| check | result |
|---|---|
| voxel-sunken-coral-metro | pass: 1/1 voxel 'sunken-coral-metro' clean; z-fighting worst=0px, coplanar=0, dup_voxels=0 |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-13 18:58 | voxel | done |  |  |  |  |
| 2026-12-13 18:03 | voxel | done |  |  |  |  |

## Amazon Ergo (1.1T / 55B active), EXL3 4.0 bpw mcg + Q4_64 dense + Ergo-dspark on 2x Apple M5 Ultra (512 GB unified each), Thunderbolt 5 RDMA (MCDMA), macOS

Target `ergo-exl3-2x-m5-ultra`: Amazon Ergo 1.1T EXL3 4.0 bpw mcg + Q4_64 dense + Ergo-dspark, TensorFold native Metal TP=2+EP=2 over TB5 RDMA on 2x M5 Ultra 512 GB. Engine: TensorFold native, Metal 4 (families/ergo MTL4CommandQueue + A/B ping-pong INT8 RDMA + EXL3 4.0bpw + Ergo-dspark); served as `amazon-ergo`. Weights: EXL3 4.0bpw mcg + Q4 dense, 1.1T / 55B params, 552.3 GiB weights (552.30 GiB EXL3 4.0bpw checkpoint + 6.03 GiB Ergo-dspark). Recipe: [github.com/cantkow/ergo-exl3-2x-m5-ultra](https://github.com/cantkow/ergo-exl3-2x-m5-ultra). Latest: run `20261207-210000-speed` (2026-12-08 03:00, plan speed, done).

Serving: engine_commit `437821fd2`; binary_sha256 `5db3ba700be630cb7f1a32de2be66da947dbe19990abceb9c18bc69bff8dbcc5`; served_model `{"object": "list", "data": [{"id": "amazon-ergo", "object": "model", "created": 1796698800`; chip `Apple M5 Ultra; 549755813888; 491520`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 33.5 (33.5) | 37.0 (37.0) | 40.2 (40.2) | 33.0 (33.0) | 0.15-0.28 s |
| 2 | 40.1 (20.0) | 43.0 (21.5) | 41.2 (20.6) | 43.3 (21.6) | 0.23-0.41 s |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 33.6 (33.6) | 37.0 (37.0) | 40.4 (40.4) | 33.7 (33.7) | 0.16-0.29 s |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac_rank0: System-wide memory free percentage: 28%; total = 1024.00M  us |
| turns | measured: resumed == again: True; cold (padded) not compared: 5576 prompt tokens (cached 0) against 5575; cached 5491 of 5575; ttft resumed 0.32s, cold 4.417s |
| memory-busy | measured: mac_rank0: System-wide memory free percentage: 28%; total = 1024.00M  us |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-08 03:00 | speed | done | 37.0 |  |  |  |
| 2026-12-08 02:52 | logic | done |  |  |  |  |
| 2026-12-06 12:50 | logic | done |  |  |  |  |
| 2026-12-06 12:43 | speculative | done |  |  |  |  |
| 2026-12-06 12:35 | tools | done |  |  |  |  |
| 2026-12-06 12:31 | structured | done |  |  |  |  |
| 2026-12-06 12:28 | speculative | done |  |  |  |  |
| 2026-12-06 12:16 | speculative | done |  |  |  |  |
| 2026-12-06 11:47 | logic-only | done |  |  |  |  |
| 2026-12-06 11:45 | speculative | done |  |  |  |  |
| 2026-12-06 11:29 | structured | done |  |  |  |  |
| 2026-12-06 11:29 | tools | done |  |  |  |  |
| 2026-12-06 11:26 | speculative | done |  |  |  |  |
| 2026-12-06 08:22 | logic | done |  |  |  |  |
| 2026-12-06 08:00 | logic | done |  |  |  |  |
| 2026-12-06 07:46 | speculative | done |  |  |  |  |
| 2026-12-06 07:28 | speculative | done |  |  |  |  |
| 2026-12-06 07:20 | speculative | done |  |  |  |  |
| 2026-12-06 05:26 | logic | done |  |  |  |  |
| 2026-12-06 05:10 | logic | done |  |  |  |  |
| 2026-12-06 04:20 | logic | done |  |  |  |  |
| 2026-12-06 02:40 | logic | done |  |  |  |  |

## Recursive Flint 40B-A2.5B, MLX INT4 (g64) on 1x Apple M5 Ultra (256 GB unified), macOS

Target `flint-40b-native-m5`: Recursive Flint 40B-A2.5B, MLX INT4 (g64), TensorFold native Metal on one M5 Ultra. Engine: TensorFold native, Metal; served as `flint`. Weights: MLX INT4 (g64), 40B-A2.5B params, 21.0 GiB weights. Recipe: [github.com/cantkow/flint-40b-mlx-int4-m5-ultra](https://github.com/cantkow/flint-40b-mlx-int4-m5-ultra). Latest: run `20261109-105247-quick` (2026-11-09 10:52, plan quick, done).

Serving: engine_commit `06c04ccc6`; binary_sha256 `034c77766e023bb128a2292769071613f6932a29d7228045880d1432c3e6cd62`; served_model `{"object": "list", "data": [{"id": "flint", "object": "model", "created": 1794243175, "own`; chip `Apple M5 Ultra; 274877906944`; suite_commit `21db9b23f7be-dirty`

### suite

| check | passed |
|---|---:|
| soak | 60/60 |
| drafts | 12/12 |
| concurrent | 12/12 |
| streaming | 4/4 |
| multiturn | 8/8 |
| stop | 3/3 |
| thinking | 10/10 |
| copy | 1/2 |
| max-tokens | 3/3 |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 16%; total = 14336.00M  u |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | pass: resumed == again: True; cold (after a restart): True; cached 4507 of 4529; ttft resumed Nones, cold Nones |
| urls | FAIL: public 400; loopback 400; http 400; unexpected: ['public'] |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-11-09 10:52 | quick | done |  |  |  | 113/114 |
| 2026-11-05 21:36 | quick | done | 176.9 |  |  | 113/114 |
| 2026-11-04 13:40 | quick | done | 178.9 |  |  | 113/114 |
| 2026-10-28 09:14 | quick | done | 179.2 |  |  | 113/114 |
| 2026-10-28 03:49 | streams | done | 177.8 |  |  | 24/24 |
| 2026-10-28 03:44 | together | done |  |  |  | 24/24 |
| 2026-10-28 03:39 | quick | done | 179.0 |  |  | 113/114 |
| 2026-10-28 01:33 | quick | done | 171.7 |  |  | 113/114 |
| 2026-10-28 00:53 | quick | done | 1284.1 |  |  | 107/114 |
| 2026-10-28 00:47 | together | done |  |  |  | 24/24 |
| 2026-10-28 00:41 | quick | done | 0.0 |  |  | 102/114 |
| 2026-10-27 21:31 | quality-off | done | 176.3 |  |  | 1457/2017 |
| 2026-10-27 21:03 | together | done |  |  |  | 24/24 |
| 2026-10-27 20:58 | quick | done | 178.5 |  |  | 113/114 |
| 2026-10-25 08:00 | quick | done | 177.8 |  |  | 113/114 |
| 2026-10-21 19:18 | structured | done |  |  |  |  |
| 2026-10-21 19:17 | mlx-speed | done | 177.0 |  |  |  |
| 2026-10-21 19:14 | speed | done | 177.6 |  |  |  |
| 2026-10-21 18:23 | structured | done |  |  |  |  |
| 2026-10-21 18:22 | mlx-speed | done | 177.0 |  |  |  |
| 2026-10-21 18:21 | speed | done | 176.2 |  |  |  |
| 2026-10-21 17:56 | structured | done |  |  |  |  |
| 2026-10-21 17:55 | mlx-speed | done | 166.2 |  |  |  |
| 2026-10-21 17:53 | speed | done | 164.9 |  |  |  |
| 2026-10-21 17:23 | speed | done | 132.7 |  |  |  |
| 2026-10-21 17:08 | structured | done |  |  |  |  |
| 2026-10-21 17:06 | mlx-speed | done | 131.3 |  |  |  |

## Gemini Neon on Cloud Reference (Frontier)

Target `gemini-4-neon`: Gemini Neon frontier reference benchmark for the 3D voxel diorama & 90s voxel demoscene suite, the 5-demo Real-Time WebGL2 GPU Shaders & Simulation suite, and the Torchlight Depths 3D isometric game benchmark. Engine: Google DeepMind Gemini Neon; served as `Gemini Neon`. Weights: Cloud API (Cloud frontier reference endpoint). Latest: run `20261222-141805-demo-torchlight-depths` (2026-12-22 14:18, plan gpu-demo, done).

### 3d game benchmarks

| game | category | mode | status | themes | live fps | hero dist | handover | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---|---:|---:|
| Torchlight Depths: Self-Playing 3D Isometric Dungeon | 3D Isometric Action Game (Three.js) | reference | PASS | 8/8 | 60.2 | 30.4 | OK | 19.3 | - |

![Torchlight Depths: Self-Playing 3D Isometric Dungeon](stats/demos/gemini-4-neon/torchlight-depths.hero.png)

Artifacts: [play live game](https://recipes.c21r.com/demos/gemini-4-neon/torchlight-depths.scene.html) · [local game html](stats/demos/gemini-4-neon/torchlight-depths.scene.html) · [8-frame gameplay storyboard](stats/demos/gemini-4-neon/torchlight-depths.turntable.png).

Prompt credit: [@loktar00](https://x.com/loktar00/status/2135188103421657434)

Run yourself: `python3 -m harness run <target> --plan torchlight-depths --no-restart`

### checks

| check | result |
|---|---|
| demo-torchlight-depths | pass: 1/1 gpu-demo 'torchlight-depths' clean; fps=60.2, hero_dist=30.362, motion=19.34 |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-22 14:18 | gpu-demo | done |  |  |  |  |
| 2026-12-22 00:02 | gpu-demo | done |  |  |  |  |
| 2026-12-22 00:02 | gpu-demo | done |  |  |  |  |
| 2026-12-22 00:02 | gpu-demo | done |  |  |  |  |
| 2026-12-22 00:02 | gpu-demo | done |  |  |  |  |
| 2026-12-22 00:02 | gpu-demo | done |  |  |  |  |
| 2026-12-22 00:02 | voxel | done |  |  |  |  |
| 2026-12-13 17:38 | voxel | done |  |  |  |  |
| 2026-12-13 16:56 | voxel | done |  |  |  |  |

## Gemma 4 12B, MLX 4-bit + MTP assistant on 1x Apple M5 Ultra (256 GB unified), macOS

Target `gemma4-12b-m5`: Gemma 4 12B 4-bit (groups of 64), MTP assistant drafts, images, TensorFold native Metal on one M5 Ultra. Engine: TensorFold native, Metal; served as `gemma4-12b`. Weights: MLX 4-bit (g64), 12B params, 6.3 GiB weights (6.31 GiB 4-bit model + 0.82 GiB MTP assistant). Latest: run `20261016-152057-structured` (2026-10-16 15:20, plan structured, done).

Serving: engine_commit `74005ebe`; binary_sha256 `215b4b7e3cd14a9d8178b4dc885d9f1dffbebd0f4ec2e9b274653820b71da8d2`; served_model `{"object": "list", "data": [{"id": "gemma4-12b", "object": "model", "created": 1792182065,`; chip `Apple M5 Ultra; 274877906944`

### checks

| check | result |
|---|---|
| structured | pass: 18/18 obey; a bad regex -> 400 |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-10-16 15:20 | structured | done |  |  |  |  |
| 2026-10-16 11:54 | structured | done |  |  |  |  |
| 2026-10-16 11:53 | structured | done |  |  |  |  |
| 2026-10-16 11:36 | g12-quality | done |  |  |  | 591/682 |
| 2026-10-16 11:31 | quick | done | 223.3 |  |  | 112/114 |

## Gemma 4 12B, oQ8e (8-bit) + MTP assistant on 1x Apple M5 Ultra (256 GB unified), macOS

Target `gemma4-12b-oq8e-m5`: Gemma 4 12B oQ8e (8-bit, groups of 64), MTP assistant drafts, images, TensorFold native Metal on one M5 Ultra. Engine: TensorFold native, Metal; served as `gemma4-12b-oq8e`. Weights: oQ8e 8-bit (g64), 12B params, 11.9 GiB weights (11.90 GiB oQ8e 8-bit model + 0.82 GiB MTP assistant). Latest: run `20261016-175459-speed` (2026-10-16 17:54, plan speed, done).

Serving: engine_commit `d9e36b7f`; binary_sha256 `2e29fee5da96ec1ffb1ba41302ac949dc12205572154f21b800823450eb4b2b0`; served_model `{"object": "list", "data": [{"id": "gemma4-12b-oq8e", "object": "model", "created": 179219`; chip `Apple M5 Ultra; 274877906944`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 92.8 (92.8) | 142.3 (142.3) | 145.7 (145.7) | 158.1 (158.1) | 0.05-0.05 s |
| 4 | 261.5 (64.8) | 324.2 (81.3) | 328.5 (80.7) | 340.0 (83.6) | 0.12-0.12 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 3.55 | 5.525 | 47% | 26.35 | 12 |
| 4 | 2.944 | 3.177 | 62% | 37.94 | 49 |

### suite

| check | passed |
|---|---:|
| drafts | 12/12 |
| concurrent | 12/12 |

### checks

| check | result |
|---|---|
| structured | pass: 18/18 obey; a bad regex -> 400 |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-10-16 17:54 | speed | done | 142.3 |  |  | 24/24 |
| 2026-10-16 17:37 | speed | done | 141.2 |  |  | 24/24 |

## Gemma 4 31B, MLX 4-bit + DFlash on 1x Apple M5 Ultra (256 GB unified), macOS

Target `gemma4-31b-m5`: Gemma 4 31B 4-bit (groups of 64), DFlash drafts, images, TensorFold native Metal on one M5 Ultra. Engine: TensorFold native, Metal; served as `gemma4-31b`. Weights: MLX 4-bit (g64), 31B params, 17.1 GiB weights (17.18 GiB 4-bit model + 2.86 GiB DFlash drafter). Latest: run `20261016-085420-quick` (2026-10-16 08:54, plan quick, done).

Serving: engine_commit `e8b60549`; binary_sha256 `d90e44c9818187ae4bc61d06312989cd796033b5dea6e0fc02164fe2730660fe`; served_model `{"object": "list", "data": [{"id": "gemma4-31b", "object": "model", "created": 1792158874,`; chip `Apple M5 Ultra; 274877906944`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 87.1 (87.1) | 157.9 (157.9) | 156.7 (156.7) | 130.4 (130.4) | 0.08-0.10 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 3.288 | 13.003 | 18% | 24.71 | 12 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 92.1 (92.1) | 161.4 (161.4) | 146.6 (146.6) | 126.1 (126.1) | 0.09-0.10 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 3.333 | 13.215 | 18% | 25.34 | 17 |

### suite

| check | passed |
|---|---:|
| soak | 60/60 |
| drafts | 12/12 |
| concurrent | 12/12 |
| streaming | 4/4 |
| multiturn | 8/8 |
| stop | 3/3 |
| thinking | 10/10 |
| copy | 2/2 |
| max-tokens | 3/3 |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 75%; total = 3072.00M  us |
| structured | pass: 18/18 obey; a bad regex -> 400 |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | pass: resumed == again == cold: True; cached 5494 of 5564; ttft resumed 0.137s, cold 0.137s |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-10-16 08:54 | quick | done | 157.9 |  |  | 114/114 |
| 2026-10-16 06:28 | quick | done | 156.5 |  |  | 114/114 |
| 2026-10-16 05:24 | structured | done |  |  |  |  |
| 2026-10-16 05:11 | structured | done |  |  |  |  |
| 2026-10-15 23:59 | structured | done |  |  |  |  |
| 2026-10-15 20:09 | quick | done | 153.8 |  |  | 114/114 |

## Gemma 4 31B, oQ8e (8-bit) + DFlash on 1x Apple M5 Ultra (256 GB unified), macOS

Target `gemma4-31b-oq8e-m5`: Gemma 4 31B oQ8e (8-bit, groups of 64), DFlash drafts, images, TensorFold native Metal on one M5 Ultra. Engine: TensorFold native, Metal; served as `gemma4-31b-oq8e`. Weights: oQ8e 8-bit (g64), 31B params, 31.4 GiB weights (31.47 GiB oQ8e 8-bit model + 2.86 GiB DFlash drafter). Latest: run `20261016-180201-speed` (2026-10-16 18:02, plan speed, done).

Serving: engine_commit `d9e36b7f`; binary_sha256 `2e29fee5da96ec1ffb1ba41302ac949dc12205572154f21b800823450eb4b2b0`; served_model `{"object": "list", "data": [{"id": "gemma4-31b-oq8e", "object": "model", "created": 179219`; chip `Apple M5 Ultra; 274877906944`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 40.3 (40.3) | 63.1 (63.1) | 52.4 (52.4) | 54.8 (54.8) | 0.10-0.11 s |
| 4 | 109.7 (27.7) | 172.9 (44.8) | 141.5 (34.2) | 180.3 (44.3) | 0.24-0.27 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.759 | 10.847 | 16% | 52.41 | 12 |
| 4 | 2.384 | 3.645 | 38% | 63.19 | 49 |

### suite

| check | passed |
|---|---:|
| drafts | 12/12 |
| concurrent | 12/12 |

### checks

| check | result |
|---|---|
| structured | pass: 18/18 obey; a bad regex -> 400 |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-10-16 18:02 | speed | done | 63.1 |  |  | 24/24 |

## GLM-5.3-DERISKED-Cyber, EXL3 4bpw + DFlash2, 1M context on 1x Apple M5 Ultra (512 GB unified), macOS

Target `glm53-derisked-exl3-m5`: GLM-5.3-DERISKED-Cyber EXL3 4bpw + DFlash2, TensorFold native Metal on 1x M5 Ultra 512 GB (1M context, 2 streams). Engine: TensorFold native, Metal (glm_dsa EXL3 + NAX FlashMLA + DFlash2); served as `glm-5.3-derisked-cyber`. Weights: EXL3 4.0bpw, 744B params, 391.6 GiB weights (391.63 GiB EXL3 4bpw + 4.58 GiB DFlash2 drafter). Recipe: [github.com/cantkow/glm53-derisked-exl3-m5-ultra](https://github.com/cantkow/glm53-derisked-exl3-m5-ultra). Latest: run `20261204-102713-dsv41-speed` (2026-12-04 10:27, plan dsv41-speed, done).

Serving: engine_commit `6400206fd`; binary_sha256 `7434dc898df5a08370ad206a16ad1f157efeeb3cee4117d8f38aa0153ce42bab`; served_model `{"object": "list", "data": [{"id": "glm-5.3-derisked-cyber", "object": "model", "created":`; chip `Apple M5 Ultra; 549755813888; 491520`; suite_commit `b3b0ef38b8bc`

### ruler-streams

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 29.8 (29.8) | 43.0 (43.0) | 40.2 (40.2) | 49.1 (49.1) | 0.07-0.07 s |
| 2 | 34.7 (17.4) | 41.7 (20.8) | 36.5 (18.2) | 69.2 (34.6) | 0.10-0.10 s |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 5%; total = 1024.00M  use |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-04 10:27 | dsv41-speed | done | 43.0 |  |  |  |
| 2026-12-04 03:56 | dsv41-quality | done |  |  |  | 988/1114 |

## GLM-5.3-Flash EXL3 4bpw on 2x NVIDIA DGX Spark (GB10, 128 GB unified each), TP=2 over RoCE

Target `glm53-exl3-gb10-best`: GLM-5.3-Flash EXL3 4bpw, families/glm with 4-bit dense / 8-bit head, DFlash2 and 16 streams (PRs 855+979+984 and packing), TP=2 on two DGX Sparks. Engine: TensorFold native, CUDA: families/glm, packed linears (4/8, bf16 freed), DFlash2, 16 streams, prompts together (prefill_many); served as `GLM-5.3-Flash-EXL3`. Weights: EXL3 4.0bpw, 321B params, 163.6 GiB weights. Recipe: [github.com/cantkow/glm53-flash-exl3-2x-dgx-sparks](https://github.com/cantkow/glm53-flash-exl3-2x-dgx-sparks). Latest: run `20261017-195233-glm-ab-ifeval` (2026-10-17 19:52, plan glm-ab-ifeval, done).

Serving: binary `cf50867102a60c38`

### suite

| check | passed |
|---|---:|
| ifeval | 103/150 |
| json | 30/30 |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-10-17 19:52 | glm-ab-ifeval | done |  |  |  | 133/180 |
| 2026-10-17 16:52 | glm-quality | done | 59.6 |  |  | 348/400 |
| 2026-10-17 16:26 | glm-streams | done | 59.5 | 131.3 | 1.27-1.66 s | 24/24 |
| 2026-10-17 15:56 | glm-streams | done | 67.7 | 132.8 | 1.23-1.59 s | 15/24 |
| 2026-10-17 15:28 | glm-streams | done | 68.3 | 127.5 | 2.63-3.30 s | 24/24 |
| 2026-10-17 14:38 | glm-streams | done | 68.7 | 123.7 | 1.77-2.24 s | 24/24 |
| 2026-10-17 12:40 | glm-streams | done | 69.4 | 125.0 | 2.55-3.17 s | 24/24 |
| 2026-10-17 11:31 | glm-streams | done | 69.8 | 136.4 | 2.55-3.14 s | 24/24 |

## GLM-5.3-Flash EXL3 4bpw on 2x NVIDIA DGX Spark (GB10, 128 GB unified each), TP=2 over RoCE

Target `glm53-exl3-gb10-dflash2`: GLM-5.3-Flash EXL3 4bpw, families/glm with DFlash2 drafts (--drafter, 4-bit), TP=2 on two DGX Sparks. Engine: TensorFold native, CUDA: families/glm + DFlash2 (incoai/GLM-5.3-Flash-DFlash2, opt-in); served as `GLM-5.3-Flash-EXL3`. Weights: EXL3 4.0bpw, 321B params, 163.6 GiB weights (163.65 GiB EXL3 4bpw + 2.18 GiB DFlash2 drafter). Recipe: [github.com/cantkow/glm53-flash-exl3-2x-dgx-sparks](https://github.com/cantkow/glm53-flash-exl3-2x-dgx-sparks). Latest: run `20261017-003221-glm-streams8` (2026-10-17 00:32, plan glm-streams8, done).

Serving: binary `511e7e0521628504`

### ruler-streams

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 27.3 (27.3) | 48.4 (48.4) | 39.2 (39.2) | 33.1 (33.1) | 0.18-0.24 s |
| 4 | 60.0 (14.7) | 84.4 (20.8) | 75.6 (19.2) | 88.1 (21.6) | 0.71-0.88 s |
| 8 | 78.1 (9.7) | 115.4 (14.3) | 98.4 (12.4) | 109.8 (12.9) | 1.49-1.83 s |

### suite-together

| check | passed |
|---|---:|
| concurrent | 12/12 |
| drafts | 12/12 |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-10-17 00:32 | glm-streams8 | done | 48.4 |  |  | 24/24 |

## GLM-5.3-Flash EXL3 4bpw on 2x NVIDIA DGX Spark (GB10, 128 GB unified each), TP=2 over RoCE

Target `glm53-exl3-gb10-main`: TensorFold main 76aafcf2 (with #855, #979, #984, #995 merged): GLM-5.3-Flash EXL3 4bpw, DFlash2, 16 streams, TP=2 on two DGX Sparks. Engine: TensorFold native, CUDA: families/glm (main); served as `GLM-5.3-Flash-EXL3`. Weights: EXL3 4.0bpw, 321B params, 163.6 GiB weights. Recipe: [github.com/cantkow/glm53-flash-exl3-2x-dgx-sparks](https://github.com/cantkow/glm53-flash-exl3-2x-dgx-sparks). Latest: run `20261018-131205-glm-qual1014` (2026-10-18 13:12, plan glm-qual1014, done).

Serving: binary `e2169dae62202aec`

### ruler-c1-16

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 42.8 (42.3) | 67.2 (67.4) | 55.3 (54.8) | 53.1 (52.9) | 0.16-0.22 s |

### ruler-streams

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 8 | 90.0 (11.2) | 120.8 (15.1) | 114.7 (14.1) | 115.5 (14.1) | 1.23-1.57 s |
| 16 | 107.2 (6.6) | 119.6 (7.3) | 119.4 (7.3) | 129.6 (8.1) | 2.69-3.38 s |

### suite

| check | passed |
|---|---:|
| concurrent | 12/12 |
| drafts | 12/12 |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-10-18 13:12 | glm-qual1014 | done |  | 119.6 | 2.69-3.38 s | 24/24 |

## GLM-5.3-Flash EXL3 4bpw on 2x NVIDIA DGX Spark (GB10, 128 GB unified each), TP=2 over RoCE

Target `glm53-exl3-gb10-many-mtp`: #1014 merged onto TensorFold main 76aafcf2, MTP head only (no --drafter), GLM-5.3-Flash EXL3 4bpw, TP=2. Engine: TensorFold native, CUDA: families/glm (many-mtp); served as `GLM-5.3-Flash-EXL3`. Weights: EXL3 4.0bpw, 321B params, 163.6 GiB weights. Recipe: [github.com/cantkow/glm53-flash-exl3-2x-dgx-sparks](https://github.com/cantkow/glm53-flash-exl3-2x-dgx-sparks). Latest: run `20261018-205115-glm-qual1014` (2026-10-18 20:51, plan glm-qual1014, done).

Serving: binary `4f1a478269c0e4fa`

### ruler-c1-16

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 42.1 (41.9) | 52.5 (52.2) | 50.2 (49.9) | 49.0 (49.2) | 0.17-0.22 s |

### ruler-streams

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 8 | 74.8 (9.3) | 95.5 (11.9) | 100.9 (12.6) | 106.0 (13.2) | 0.84-1.05 s |
| 16 | 105.9 (6.6) | 119.7 (7.3) | 131.4 (8.3) | 138.3 (8.5) | 1.32-1.62 s |

### suite

| check | passed |
|---|---:|
| concurrent | 12/12 |
| drafts | 12/12 |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-10-18 20:51 | glm-qual1014 | done |  | 119.7 | 1.32-1.62 s | 24/24 |
| 2026-10-18 14:04 | glm-qual1014 | done |  | 118.6 | 1.28-1.58 s | 24/24 |

## GLM-5.3-Flash EXL3 4bpw on 2x NVIDIA DGX Spark (GB10, 128 GB unified each), TP=2 over RoCE

Target `glm53-exl3-gb10-many`: #1014 merged onto TensorFold main 76aafcf2: batched prompts (prefill_many) with DFlash2's feed and the hold fix, GLM-5.3-Flash EXL3 4bpw, TP=2. Engine: TensorFold native, CUDA: families/glm (many); served as `GLM-5.3-Flash-EXL3`. Weights: EXL3 4.0bpw, 321B params, 163.6 GiB weights. Recipe: [github.com/cantkow/glm53-flash-exl3-2x-dgx-sparks](https://github.com/cantkow/glm53-flash-exl3-2x-dgx-sparks). Latest: run `20261018-202804-glm-qual1014` (2026-10-18 20:28, plan glm-qual1014, done).

Serving: binary `4f1a478269c0e4fa`

### ruler-c1-16

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 42.5 (42.6) | 67.6 (68.2) | 56.1 (55.9) | 55.8 (53.2) | 0.17-0.23 s |

### ruler-streams

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 8 | 92.4 (11.6) | 131.0 (16.2) | 125.4 (15.6) | 147.8 (17.1) | 0.82-1.03 s |
| 16 | 117.4 (7.3) | 134.1 (8.1) | 147.9 (9.3) | 158.6 (9.7) | 1.34-1.66 s |

### suite

| check | passed |
|---|---:|
| concurrent | 12/12 |
| drafts | 12/12 |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-10-18 20:28 | glm-qual1014 | done |  | 134.1 | 1.34-1.66 s | 24/24 |
| 2026-10-18 14:29 | glm-quality | done | 60.1 |  |  | 1947/2418 |
| 2026-10-18 13:40 | glm-qual1014 | done |  | 134.1 | 1.35-1.67 s | 24/24 |

## GLM-5.3-Flash EXL3 4bpw on 2x NVIDIA DGX Spark (GB10, 128 GB unified each), TP=2 over RoCE

Target `glm53-exl3-gb10-packed`: GLM-5.3-Flash EXL3 4bpw, families/glm with 4-bit dense / 8-bit head, DFlash2 and 16 streams (PRs 855+979+984 and packing), TP=2 on two DGX Sparks. Engine: TensorFold native, CUDA: families/glm, packed linears (4/8, bf16 freed), DFlash2, 16 streams, prompts one at a time; served as `GLM-5.3-Flash-EXL3`. Weights: EXL3 4.0bpw, 321B params, 163.6 GiB weights. Recipe: [github.com/cantkow/glm53-flash-exl3-2x-dgx-sparks](https://github.com/cantkow/glm53-flash-exl3-2x-dgx-sparks). Latest: run `20261017-195233-glm-ab-ifeval` (2026-10-17 19:52, plan glm-ab-ifeval, done).

Serving: binary `cf50867102a60c38`

### suite

| check | passed |
|---|---:|
| ifeval | 103/150 |
| json | 30/30 |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-10-17 19:52 | glm-ab-ifeval | done |  |  |  | 133/180 |

## GLM-5.3-Flash EXL3 4bpw on 2x NVIDIA DGX Spark (GB10, 128 GB unified each), TP=2 over RoCE

Target `glm53-exl3-gb10-port`: GLM-5.3-Flash EXL3 4bpw, main's families/glm with PR 855's port, TP=2 on two DGX Sparks. Engine: TensorFold native, CUDA: families/glm on 1.0.12 (PR 855's port); served as `GLM-5.3-Flash-EXL3`. Weights: EXL3 4.0bpw, 321B params, 163.6 GiB weights. Recipe: [github.com/cantkow/glm53-flash-exl3-2x-dgx-sparks](https://github.com/cantkow/glm53-flash-exl3-2x-dgx-sparks). Latest: run `20261016-213802-glm-streams` (2026-10-16 21:38, plan glm-streams, done).

Serving: binary `2b666cc74334abec`

### ruler-streams

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 27.9 (27.9) | 38.0 (38.0) | 33.2 (33.2) | 30.6 (30.6) | 0.18-0.23 s |
| 4 | 48.9 (12.3) | 66.0 (16.7) | 64.8 (16.2) | 63.7 (16.1) | 0.79-0.86 s |
| 8 | 60.3 (7.6) | 75.9 (9.5) | 82.2 (10.3) | 76.3 (9.4) | 1.48-1.73 s |
| 16 | 123.6 (7.6) | 155.5 (9.6) | 149.5 (9.0) | 145.0 (9.1) | 8.50-17.20 s |

### suite-together

| check | passed |
|---|---:|
| concurrent | 12/12 |
| drafts | 12/12 |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-10-16 21:38 | glm-streams | done | 38.0 | 155.5 | 8.50-17.20 s | 24/24 |
| 2026-10-16 21:24 | glm-vision | done |  |  |  | 22/22 |
| 2026-10-16 21:03 | glm-vision | done |  |  |  | 4/6 |
| 2026-10-16 18:10 | glm-quality | done | 38.2 |  |  |  |

## GLM-5.3-Flash EXL3 4bpw on 2x NVIDIA DGX Spark (GB10, 128 GB unified each), TP=2 over RoCE

Target `glm53-exl3-gb10-port16`: GLM-5.3-Flash EXL3 4bpw, families/glm with 4096-row index rings, --parallel 16, TP=2 on two DGX Sparks. Engine: TensorFold native, CUDA: families/glm + index rings (16 streams at 40960); served as `GLM-5.3-Flash-EXL3`. Weights: EXL3 4.0bpw, 321B params, 163.6 GiB weights. Recipe: [github.com/cantkow/glm53-flash-exl3-2x-dgx-sparks](https://github.com/cantkow/glm53-flash-exl3-2x-dgx-sparks). Latest: run `20261017-062916-glm-streams` (2026-10-17 06:29, plan glm-streams, done).

Serving: binary `142bc21ac97bc065`

### ruler-streams

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 28.0 (28.0) | 38.6 (38.6) | 33.5 (33.5) | 30.7 (30.7) | 0.18-0.23 s |
| 4 | 51.3 (12.9) | 65.5 (16.3) | 65.7 (16.5) | 66.0 (16.5) | 0.67-0.81 s |
| 8 | 64.3 (8.1) | 82.3 (10.3) | 83.2 (10.4) | 81.8 (10.2) | 1.41-1.68 s |
| 16 | 86.4 (5.4) | 100.6 (6.3) | 100.2 (6.1) | 101.5 (6.2) | 3.23-3.72 s |

### suite-together

| check | passed |
|---|---:|
| concurrent | 12/12 |
| drafts | 12/12 |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-10-17 06:29 | glm-streams | done | 38.6 | 100.6 | 3.23-3.72 s | 24/24 |
| 2026-10-17 05:56 | glm-streams | done | 39.0 | 90.8 | 3.20-3.67 s | 24/24 |

## GLM-5.3-Flash, EXL3 4 bpw on 2x NVIDIA DGX Spark (GB10, 128 GB unified each), TP=2 over RoCE

Target `glm53-exl3-sparks`: GLM-5.3-Flash EXL3 4 bpw, TensorFold native, TP=2 on two DGX Sparks. Engine: TensorFold native, CUDA; served as `GLM-5.3-Flash-EXL3`. Weights: EXL3 4.0bpw, 321B params, 163.6 GiB weights. Recipe: [github.com/cantkow/glm53-flash-exl3-2x-dgx-sparks](https://github.com/cantkow/glm53-flash-exl3-2x-dgx-sparks). Latest: run `evidence/2026-10-14` (2026-10-14 00:00, plan published evidence, published).

### ruler-shipped-14fb445e-c1-sampled

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 45.1 (45.2) | 64.6 (65.4) | 56.5 (56.2) | 57.0 (54.9) | 0.18-0.25 s |

### ruler-shipped-14fb445e-c1

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 46.5 (45.4) | 68.7 (69.4) | 57.0 (56.4) | 58.8 (55.3) | 0.18-0.24 s |

### ruler-shipped-14fb445e-c16

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 16 | 144.0 (8.9) | 198.3 (12.1) | 180.1 (11.3) | 208.4 (12.5) | 0.91-1.19 s |

### ruler-shipped-14fb445e-c8

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 8 | 110.1 (13.6) | 152.5 (18.6) | 138.7 (17.5) | 157.0 (18.7) | 0.49-0.63 s |

### ruler-shipped-f95f2f70-c1-sampled

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 45.4 (45.4) | 65.8 (67.0) | 56.4 (55.9) | 58.1 (55.3) | 0.17-0.23 s |

### ruler-shipped-f95f2f70-c1

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 47.5 (46.5) | 69.5 (69.9) | 58.2 (56.9) | 60.2 (56.8) | 0.16-0.23 s |

### ruler-shipped-f95f2f70-c16

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 16 | 144.8 (8.9) | 202.2 (12.3) | 181.4 (11.4) | 207.6 (12.5) | 0.85-1.14 s |

### ruler-shipped-f95f2f70-c8

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 8 | 111.1 (13.7) | 154.1 (18.7) | 139.5 (17.2) | 157.3 (18.8) | 0.45-0.60 s |

### ablit/suite

| check | passed |
|---|---:|
| gsm8k | 246/250 |
| mmlu | 292/342 |
| humaneval | 159/164 |
| ifeval | 118/150 |
| tools | 59/60 |
| json | 30/30 |
| mgsm | 221/240 |

### suite-ab

| check | passed |
|---|---:|
| gsm8k | 244/250 |
| mmlu | 292/342 |
| humaneval | 156/164 |
| ifeval | 118/150 |
| tools | 59/60 |
| json | 30/30 |
| mgsm | 223/240 |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-10-14 00:00 | published evidence | published | 68.7 |  |  | 1125/1236 |
| 2026-10-13 00:00 | published evidence | published | 1083.6 |  |  | 1874/2172 |
| 2026-10-12 00:00 | published evidence | published | 62.8 | 169.5 | 0.45-1.19 s |  |

## GLM-5.3-Flash-DERISKED-Cyber (EXL3 4bpw + DFlash2) on 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), dual-rail 200 GbE RoCEv2 RDMA, Ubuntu Linux

Target `glm53-flash-derisked-cyber-exl3-4bpw-2xspark`: GLM-5.3-Flash-DERISKED-Cyber EXL3 4bpw (mcg routed experts, BF16 dense/attention/head/vision, 163.6 GiB) + DFlash2 4-bit drafter, TP=2 dual-rail 200 GbE RoCEv2 RDMA, FP8 paged KV, 4 lanes, 1M context, vision, libtfgrammar structured output on TensorFold native CUDA SM12.1 (2x NVIDIA DGX Spark). Engine: TensorFold native 1.5.2, CUDA SM12.1 (glm5_next EXL3 4bpw mcg + TP=2 RoCEv2 + FP8 paged KV + DFlash2 4-bit + vision + libtfgrammar); served as `GLM-5.3-Flash-DERISKED-Cyber-EXL3-4bpw`. Weights: EXL3 4bpw, 163.6 GiB weights. Recipe: [github.com/cantkow/glm53-flash-exl3-2x-dgx-sparks](https://github.com/cantkow/glm53-flash-exl3-2x-dgx-sparks). Latest: run `20270101-231523-logic` (2027-01-01 23:15, plan logic, done).

Serving: engine_commit `381a707a`; binary_sha256 `5a101f3755e159a6e5e7d327bb9233fcdc45d17b1761aacac06e6ab8f8b2a21e`; served_model `{"object": "list", "data": [{"id": "GLM-5.3-Flash-DERISKED-Cyber-EXL3-4bpw", "object": "mo`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 46/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 17.9 | 16384 | 436.3 | 0.0 | 24.36 | - |
| thinking on | 10/10 (100.0%) | 18.7 | 50176 | 581.2 | 1455.8 | 31.15 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 28.2 | 99.2 | 3.52 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 40.6 | 17.0 | 2.39x | 4/4 | 3.47 tok/rnd (73%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1455 chars), 0 leaks |
| mmlu | FAIL: mmlu (thinking off): 46/57 (80.7%, 57 subj x 1); 0 errors, 8 cut, 13.4 tok/s (468s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 18.6 tok/s (104s) |
| prefill | pass: 4394 tokens 757.6 tok/s (5.8 s), 17480 tokens 621.0 tok/s (28.15 s), 34992 tokens 643.0 tok/s (54.42 s) |
| agentic-hermes | pass: right; 7 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21483 tokens; turn1 12033 tok @ 723.1 tok/s (16.641s), warm cache 83.0% (avg ttft 4.62s), 44.4 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 28.2 tok/s |
| speculative | pass: drafted 40.6 vs plain 17.0 tok/s (2.39x); greedy parity 4/4 exact; engine 3.47 tok/rnd, 73% accept, 85.5 ms/rnd |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2027-01-01 23:15 | logic | done |  |  |  | 96/107 |

## GLM-5.3-Flash (EXL3 v2 2.5bpw + DFlash2, v1210) on 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), dual-rail 200 GbE RoCEv2 RDMA, Ubuntu Linux

Target `glm53-flash-exl3-2p5bpw-v1210-2xspark`: GLM-5.3-Flash EXL3 v2 2.5bpw (mul1 2.56 bpw avg + native 5/6-bit EXL3 dense/attention/head, 97 GiB) + DFlash2 4-bit drafter, MiaAI-Lab v1210 (TensorFold 81de26f649 + patches 0001-0096), TP=2 dual-rail 200 GbE RoCEv2 RDMA, FP8 paged KV (4.20M pool), 4 lanes, 1M context, vision, structured output on 2x NVIDIA DGX Spark (GB10 SM12.1). Engine: TensorFold native (Zig 0.17.0, CUDA SM12.1): 81de26f649 + MiaAI-Lab v1210 (patches 0001-0096, mul1 + FP8-TC prefill + DFlash2 4-bit + FP8 paged KV + vision + libtfgrammar); served as `GLM-5.3-Flash`. Weights: EXL3 2.5bpw, 97.0 GiB weights. Recipe: [github.com/MiaAI-Lab/GLM-5.3-Flash-1210-DGX-Spark](https://github.com/MiaAI-Lab/GLM-5.3-Flash-1210-DGX-Spark). Latest: run `20270102-054049-voxel-demo94` (2027-01-02 05:40, plan voxel-demo94, done).

Serving: image `54e30639159b7c9a`; engine_commit `81de26f64967`; patches `d9244d16f2dc`; pack `92285add16af371f`; served_model `{"object": "list", "data": [{"id": "GLM-5.3-Flash", "object": "model", "created": 17988684`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Second Voxelity '94 (90s Voxel Demoscene) | both | FAIL | 6/6 | 0 | 0 | 0 | 10.6 | 88.2 |

![Second Voxelity '94 (90s Voxel Demoscene)](stats/voxel/glm53-flash-exl3-2p5bpw-v1210-2xspark/second-voxelity-94.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/glm53-flash-exl3-2p5bpw-v1210-2xspark/second-voxelity-94.scene.html) · [local scene html](stats/voxel/glm53-flash-exl3-2p5bpw-v1210-2xspark/second-voxelity-94.scene.html) · [turntable / storyboard](stats/voxel/glm53-flash-exl3-2p5bpw-v1210-2xspark/second-voxelity-94.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene second-voxelity-94 --open`

### checks

| check | result |
|---|---|
| voxel-second-voxelity-94 | FAIL: 0/2 voxel 'second-voxelity-94' clean, 1/2 rendered (88.2 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: ERROR: 0:17: 'xz' : vector field selection out of range; ERROR: 0:17: 'h21' : no matching overloaded function found; ERROR: 0:19: 'xz' : vector field selection out of range; ERROR: 0:19: 'h21' : no matching overloaded function found; 1:); thinking: think-tag leak in content, repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: SyntaxError: missing ) after argument list)) |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2027-01-02 05:40 | voxel-demo94 | done |  |  |  |  |
| 2027-01-02 05:26 | voxel-coral | done |  |  |  |  |
| 2027-01-02 05:02 | voxel-aqueduct | done |  |  |  |  |
| 2027-01-02 03:59 | torchlight-depths | done |  |  |  |  |
| 2027-01-02 01:46 | demo-suite | done |  |  |  |  |
| 2027-01-02 01:39 | logic | done |  |  |  | 99/107 |

## GLM-5.3-Flash, MLX 4-bit on 1x Apple M5 Ultra (256 GB unified), macOS

Target `glm53-m5`: GLM-5.3-Flash MLX 4-bit, TensorFold native on one M5 Ultra Mac (three streams, the full 1M window). Engine: TensorFold native, Metal; served as `GLM-5.3-Flash-MLX-4bit`. Weights: MLX 4-bit, 321B params, 169.2 GiB weights. Recipe: [github.com/cantkow/glm53-flash-mlx4bit-m5-ultra](https://github.com/cantkow/glm53-flash-mlx4bit-m5-ultra). Latest: run `20261109-125500-speed3` (2026-11-09 12:55, plan speed3, done).

Serving: engine_commit `7070b25ca`; binary_sha256 `351fb8c93fee1f096435e85890f21c6a0a9328d7b6623c6d8f52542a6fac12ad`; suite_commit `206803ca7135`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 90.7 (90.7) | 102.7 (102.7) | 97.1 (97.1) | 94.0 (94.0) | 0.11-0.14 s |
| 2 | 115.7 (57.8) | 123.8 (61.9) | 124.5 (62.2) | 136.9 (68.4) | 0.19-0.23 s |
| 3 | 118.2 (40.9) | 132.7 (44.4) | 134.3 (45.2) | 152.7 (52.7) | 0.26-0.34 s |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 90.6 (90.6) | 102.9 (102.9) | 97.7 (97.7) | 92.2 (92.2) | 0.11-0.14 s |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: ssh: Could not resolve hostname unused: nodename nor servnam |
| turns | measured: resumed == again: True; cold (padded) not compared: 4777 prompt tokens (cached 4653) against 4776; cached 4652 of 4776; ttft resumed 0.189s, cold 0.197s |
| memory-busy | measured: mac: ssh: Could not resolve hostname unused: nodename nor servnam |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-11-09 12:55 | speed3 | done | 102.7 |  |  |  |
| 2026-11-09 12:50 | speed3 | done | 102.8 |  |  |  |
| 2026-11-09 12:23 | quick | done | 62.9 |  |  | 114/114 |
| 2026-11-09 12:14 | structured | done |  |  |  |  |
| 2026-11-09 12:07 | quick | done | 103.0 |  |  | 114/114 |
| 2026-11-09 11:35 | quick | done | 103.1 |  |  | 54/114 |
| 2026-11-09 11:09 | speed | done | 101.7 |  |  |  |
| 2026-10-16 08:23 | glm-gate-novision | done | 78.3 |  |  | 677/736 |
| 2026-10-16 08:04 | glm-gate-novision | done | 77.6 |  |  | 679/736 |
| 2026-10-16 00:35 | glm-gate | done | 78.7 |  |  | 689/748 |
| 2026-10-10 00:00 | published evidence | published | 103.7 |  |  | 36/36 |
| 2026-10-10 00:00 | published evidence | published |  |  |  | 1128/1213 |
| 2026-10-10 00:00 | published evidence | published |  |  |  | 1137/1213 |
| 2026-10-10 00:00 | published evidence | published |  |  |  | 1079/1213 |
| 2026-10-09 00:00 | published evidence | published | 104.6 |  |  |  |
| 2026-10-09 00:00 | published evidence | published |  |  |  | 349/403 |
| 2026-10-09 00:00 | published evidence | published |  |  |  | 42/42 |

## GLM-5.4 EXL3 (2.08 bpw mixed, 1M Q4 KV) on 1x Apple M5 Ultra (512 GB unified; 225 GiB footprint fits 256 GB), macOS

Target `glm54-exl3-2p08bpw-m5-ultra`: zai-org/GLM-5.4 EXL3 2.08 bpw mixed (from official BF16, mul1 codebook, 192.72 GiB on disk, 197.9 GiB wired, Hessian-allocated 2.0/2.5 bpw routed experts + 4.0 bpw dense + 6.0 bpw lm_head + 2.0 bpw MTP Layer 78 + verbatim BF16 vision/kv_a/kv_b, WHT-32 Q4 1M MLA KV + Q8 indexer KV, ~225 GiB total footprint fits 1x 256 GB Mac), TensorFold native Metal 4 NAX (--context 1048576 --parallel 1 --vision, TF_GLM_LOOP_KV_MODE=q4) on one Apple M5 Ultra. Engine: TensorFold native, Metal 4 NAX (glm_loop EXL3 mul1 + MTP Layer 78 + Q4 1M KV + vision/video); served as `GLM-5.4`. Weights: EXL3 2.08bpw mixed, 754B params, 192.7 GiB weights (192.72 GiB weights (197.9 GiB wired at idle)). Latest: run `20261225-051704-quick` (2026-12-25 05:17, plan quick, done).

Serving: engine_commit `d5538c3881`; binary_sha256 `0cd02f17a13ff90c0fb7786342513c09701de8396f864de9ddec517098fe80df`; served_model `{"object": "list", "data": [{"id": "GLM-5.4", "object": "model", "created": 1798175825, "o`; checkpoint `GLM-5.4-EXL3-2.08bpw-mixed (mul1, 192.72 GiB, 80 shards, from zai-org/GLM-5.4-BF16@a546af7`; chip `Apple M5 Ultra; 549755813888; 471040`

### suite

| check | passed |
|---|---:|
| mmlu | 49/57 |
| gsm8k | 48/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 21.8 | 16384 | 355.6 | 0.0 | 16.32 | - |
| thinking on | 10/10 (100.0%) | 20.8 | 50176 | 658.6 | 1567.8 | 31.64 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 10.3 | 29.5 | 2.86 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 21.9 | 13.5 | 1.62x | 4/4 | 2.60 tok/rnd (65%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 49%; total = 0.00M  used |
| ttft-hello | pass: cold-direct: 807ms (cached=0/26) [OK]; hello-direct: 523ms (cached=8/15) [OK]; warm-direct: 327ms (cached=14/15) [OK]; hello-thinking: 290ms (content 12997ms) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1567 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 49/57 (86.0%, 57 subj x 1); 0 errors, 0 cut, 18.6 tok/s (608s) |
| gsm8k | measured: gsm8k (thinking off): 48/50 (96.0%); 0 errors, 0 cut, 22.2 tok/s (392s) |
| prefill | pass: 4414 tokens 155.0 tok/s (28.481 s), 8758 tokens 142.5 tok/s (61.467 s), 17542 tokens 134.4 tok/s (130.48 s), 35016 tokens 125.9 tok/s (278.141 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21522 tokens; turn1 12060 tok @ 132.6 tok/s (90.937s), warm cache 88.9% (avg ttft 16.27s), 184.1 s |
| story | FAIL: direct: 16.8 tok/s, 923w, ttft=0.92s [FAIL(finish=length, repetition loop detected)]; thinking: 19.2 tok/s, 503w, rt=7456, ttft=399.74s [OK] |
| chain | FAIL: 3/4 chained turns; hello: ttft=774ms, cached=0/14 [OK]; gay-frogs-story: 563w @ 18.4 tok/s, ttft=981ms [OK]; linux-x86-asm: ttft=4050ms, cached=91/901 [OK]; baker-fisherman-breakup: ttft=2466ms, cached=900/1229 [FAIL(finish=length,empty content,expected 4 sentences, got 0,baking puns in only 0/0 sentences,fishing puns in only 0/0 sentences)] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 10.3 tok/s |
| speculative | pass: drafted 21.9 vs plain 13.5 tok/s (1.62x); greedy parity 4/4 exact; engine 2.60 tok/rnd, 65% accept, 118.7 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 4746 prompt tokens (cached 4651) against 4745; cached 4735 of 4745; ttft resumed 0.769s, cold 1.598s |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-25 05:17 | quick | done |  |  |  | 97/107 |
| 2026-12-25 05:14 | speculative | done |  |  |  |  |
| 2026-12-25 03:56 | quick | done |  |  |  | 97/107 |

## GLM-5.4 EXL3 (2.0bpw MoE + 3bpw Dense + DFlash2) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `glm54-exl3-2p0bpw-dense3bpw-dflash2-m5-ultra`: BobClawblaw/GLM-5.4-EXL3-2.0bpw-dense3bpw-mcg (rev cc16377f5af5, EXL3 2.00 bpw uniform routed MoE + 3.0 bpw dense/attention/shared + 6.0 bpw lm_head + load-time OCP MXFP8 kv_b + verbatim BF16 vision/kv_a/indexer, mcg codebook, 184.46 GiB, from zai-org/GLM-5.4-BF16@a546af7b525a) + Inferact/GLM-5.4-DFlash2 Q8 SK=4 confidence-gated 2-step chained speculative drafter (rev 395bae955efe), K-repacked Metal 4 NAX Split-K m8/m16 dense + single-class NAX MoE SK=4/SK=2 + Metal 4 NAX INT8 p128 h4_mcg MoE R=4096 prefill + Q64 NAX DSA indexer + M64 NAX Flash-MLA + DFlash2-compatible prefix KV cache, BF16 KV, TensorFold native Metal 4 NAX (--context 131072 --parallel 1 --vision --drafter) on one Apple M5 Ultra (512 GB). Engine: TensorFold native, Metal 4 NAX (glm_loop EXL3 mcg + Split-K m8/m16 NAX decode + NAX INT8 p128 h4_mcg MoE R=4096 prefill + M64 Flash-MLA + Q64 NAX DSA indexer + 2-step DFlash2 Q8 + prefix KV cache + BF16 KV + vision); served as `GLM-5.4`. Weights: EXL3 2.0bpw + 3bpw dense (mcg), 754B params, 184.2 GiB weights (184.24 GiB EXL3 checkpoint + 3.58 GiB DFlash2 drafter). Recipe: [github.com/cantkow/glm54-exl3-2p0bpw-m5-ultra](https://github.com/cantkow/glm54-exl3-2p0bpw-m5-ultra). Latest: run `20261231-143304-logic` (2026-12-31 14:33, plan logic, done).

Serving: engine_commit `f45779f447`; binary_sha256 `b3a921624368c53281241ce32f9318a207fa7d0354661c50542c0e0a817a080c`; served_model `{"object": "list", "data": [{"id": "GLM-5.4-EXL3-2.0bpw-dense3bpw-mcg", "object": "model",`; checkpoint `BobClawblaw/GLM-5.4-EXL3-2.0bpw-dense3bpw-mcg@cc16377f5af5 (mcg, 2.00 bpw uniform routed M`; chip `Apple M5 Ultra; 549755813888; 471040`

### suite

| check | passed |
|---|---:|
| mmlu | 49/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 53.7 | 16384 | 322.0 | 0.0 | 6.0 | - |
| thinking on | 10/10 (100.0%) | 56.6 | 50176 | 691.6 | 1191.1 | 12.22 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 14.8 | 25.8 | 1.75 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 51.3 | 23.8 | 2.16x | 4/4 | 3.51 tok/rnd (63%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1191 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 49/57 (86.0%, 57 subj x 1); 0 errors, 0 cut, 36.2 tok/s (160s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 55.4 tok/s (152s) |
| prefill | pass: 4411 tokens 541.4 tok/s (8.148 s), 17530 tokens 533.8 tok/s (32.842 s), 34925 tokens 530.6 tok/s (65.822 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21495 tokens; turn1 12017 tok @ 511.4 tok/s (23.496s), warm cache 88.7% (avg ttft 4.39s), 51.0 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 14.8 tok/s |
| speculative | pass: drafted 51.3 vs plain 23.8 tok/s (2.16x); greedy parity 4/4 exact; engine 3.51 tok/rnd, 63% accept, 68.4 ms/rnd |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-31 14:33 | logic | done |  |  |  | 98/107 |
| 2026-12-31 11:48 | logic | done |  |  |  | 99/107 |
| 2026-12-31 00:17 | logic | done |  |  |  | 99/107 |
| 2026-12-30 18:03 | logic | done |  |  |  | 96/107 |
| 2026-12-30 17:20 | logic | done |  |  |  | 99/107 |

## GLM-5.4 EXL3 (2.5bpw MoE + 4bpw Dense + DFlash2) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `glm54-exl3-2p5bpw-dense4bpw-dflash2-m5-ultra`: zai-org/GLM-5.4 EXL3 2.50 bpw MoE + 4.0 bpw dense (from official BF16, mul1 codebook, loop-weighted 2.0/2.5/3.0 bpw routed MoE + 4.0 bpw dense/attention/shared + 6.0 bpw lm_head + verbatim BF16 vision/kv_a/kv_b, Inferact/GLM-5.4-DFlash2 Q8 SK=4 block-8 speculative drafter, K-repacked Metal 4 NAX EXL3 dense + K-contiguous mixed-BPW NAX MoE + NAX Flash-MLA BF16 prefill, BF16 KV), TensorFold native Metal 4 NAX (--context 131072 --parallel 1 --vision --drafter) on one Apple M5 Ultra (512 GB). Engine: TensorFold native, Metal 4 NAX (glm_loop EXL3 mul1 + NAX dense/MoE + Flash-MLA + DFlash2 Q8 + BF16 KV + vision); served as `GLM-5.4`. Weights: EXL3 2.5bpw + 4bpw dense (mul1), 754B params (Loop-weighted 2.0/2.5/3.0bpw MoE + 4bpw dense + 3.58 GiB DFlash2). Latest: run `20261230-130313-logic` (2026-12-30 13:03, plan logic, done).

Serving: engine_commit `0cb3619721`; binary_sha256 `d6466ae303cd3188db34c934b7a1fa724a0490ed9fbd72517a551766584bd2fc`; served_model `{"object": "list", "data": [{"id": "GLM-5.4", "object": "model", "created": 1798635794, "o`; checkpoint `GLM-5.4-EXL3-2.5bpw-dense4bpw (mul1, 2.50 bpw routed MoE + 4.0 bpw dense + 6.0 bpw lm_head`; chip `Apple M5 Ultra; 549755813888; 491520`

### suite

| check | passed |
|---|---:|
| mmlu | 48/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 37.0 | 16384 | 347.0 | 0.0 | 9.38 | - |
| thinking on | 10/10 (100.0%) | 40.0 | 50176 | 636.5 | 994.7 | 15.93 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 12.9 | 27.3 | 2.12 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 35.9 | 16.1 | 2.23x | 4/4 | 4.03 tok/rnd (57%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 994 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 48/57 (84.2%, 57 subj x 1); 0 errors, 0 cut, 26.7 tok/s (265s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 38.9 tok/s (213s) |
| prefill | pass: 4409 tokens 300.1 tok/s (14.692 s), 17486 tokens 263.7 tok/s (66.309 s), 35055 tokens 237.2 tok/s (147.762 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21512 tokens; turn1 12038 tok @ 262.2 tok/s (45.907s), warm cache 0.0% (avg ttft 66.55s), 388.9 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 12.9 tok/s |
| speculative | pass: drafted 35.9 vs plain 16.1 tok/s (2.23x); greedy parity 4/4 exact; engine 4.03 tok/rnd, 57% accept, 112.3 ms/rnd |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-30 13:03 | logic | done |  |  |  | 97/107 |

## GLM-5.4 EXL3 (4.00 bpw, 1M Q8 KV) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `glm54-exl3-4p00bpw-m5-ultra`: zai-org/GLM-5.4 EXL3 4.00 bpw (from official BF16, mul1 codebook, 356.97 GiB on disk, 156 shards, 4.0 bpw routed experts + 4.0 bpw dense + 6.0 bpw lm_head + 4.0 bpw MTP Layer 78 + verbatim BF16 vision/kv_a/kv_b, WHT-32 Q8 1M MLA KV + Q8 indexer KV, 362.2 GiB wired, ~426 GiB total footprint on 1x 512 GB Mac), TensorFold native Metal 4 NAX (--context 1048576 --parallel 1 --vision, TF_GLM_LOOP_KV_MODE=q8) on one Apple M5 Ultra. Engine: TensorFold native, Metal 4 NAX (glm_loop EXL3 mul1 + MTP Layer 78 + Q8 1M KV + vision/video); served as `GLM-5.4`. Weights: EXL3 4.00bpw, 754B params, 357.0 GiB weights (356.97 GiB weights (362.2 GiB wired at idle)). Latest: run `20261225-144355-quick` (2026-12-25 14:43, plan quick, done).

Serving: engine_commit `f62bc7fe5f`; binary_sha256 `3d4e001bfc26df368abcfea46a5ccf9b890ebe3fcc42d0d641c41c5aa9bbcb0c`; served_model `{"object": "list", "data": [{"id": "GLM-5.4", "object": "model", "created": 1798209836, "o`; checkpoint `GLM-5.4-EXL3-4.00bpw-mixed (mul1, 4.0 bpw routed/dense/MTP, 6.0 bpw lm_head, from zai-org/`; chip `Apple M5 Ultra; 549755813888; 471040`

### suite

| check | passed |
|---|---:|
| mmlu | 49/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 22.2 | 16384 | 717.0 | 0.0 | 32.29 | - |
| thinking on | 9/10 (90.0%) | 29.5 | 50176 | 5589.4 | 9271.1 | 189.43 | scheduling-csp |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 8.9 | 25.5 | 2.85 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 22.6 | 13.0 | 1.74x | 4/4 | 3.11 tok/rnd (68%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 24%; total = 0.00M  used |
| ttft-hello | FAIL: cold-direct: 6455ms (cached=0/27) [FAIL (ttft 6455.0ms > 5000ms)]; hello-direct: 514ms (cached=8/15) [OK]; warm-direct: 317ms (cached=14/15) [OK]; hello-thinking: 313ms (content 8834ms) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | FAIL: logic (thinking on): 9/10 right (missed: scheduling-csp); 0 errors, 1 cut at 50176 tok, 10/10 reasoned (avg 9271 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 49/57 (86.0%, 57 subj x 1); 0 errors, 0 cut, 17.4 tok/s (425s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 22.1 tok/s (407s) |
| prefill | pass: 4365 tokens 163.3 tok/s (26.73 s), 8797 tokens 151.0 tok/s (58.257 s), 17535 tokens 142.5 tok/s (123.042 s), 35074 tokens 133.2 tok/s (263.319 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21353 tokens; turn1 11920 tok @ 139.9 tok/s (85.222s), warm cache 88.8% (avg ttft 15.57s), 173.6 s |
| story | pass: direct: 15.6 tok/s, 547w, ttft=0.91s [OK]; thinking: 18.4 tok/s, 514w, rt=3433, ttft=198.38s [OK] |
| chain | pass: 4/4 chained turns; hello: ttft=501ms, cached=9/14 [OK]; gay-frogs-story: 518w @ 18.7 tok/s, ttft=1003ms [OK]; linux-x86-asm: ttft=3795ms, cached=92/836 [OK]; baker-fisherman-breakup: ttft=2034ms, cached=835/1094 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 8.9 tok/s |
| speculative | pass: drafted 22.6 vs plain 13.0 tok/s (1.74x); greedy parity 4/4 exact; engine 3.11 tok/rnd, 68% accept, 137.7 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 4746 prompt tokens (cached 4651) against 4745; cached 4735 of 4745; ttft resumed 0.763s, cold 1.542s |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-25 14:43 | quick | done |  |  |  | 99/107 |

## GLM-5.4 FITQ 2.0 (1.85 bpw mixed, 1M Q4 KV) on 1x Apple M5 Ultra (512 GB unified; 216 GiB footprint fits 256 GB), macOS

Target `glm54-fitq2-1p85bpw-m5-ultra`: zai-org/GLM-5.4 FITQ 2.0 1.85 bpw mixed (from official BF16, 176.35 GiB on disk, Hessian-allocated fq1p75/fq2/fq3 routed experts + fq6 dense/lm_head + fq4 MTP Layer 78 + verbatim BF16 vision/kv_a/kv_b, WHT-32 Q4 1M MLA KV + Q8 indexer KV, ~216 GiB process footprint fits 1x 256 GB Mac), TensorFold native Metal 4 NAX (--context 1048576 --parallel 1 --vision, TF_GLM_LOOP_KV_MODE=q4) on one Apple M5 Ultra. Engine: TensorFold native, Metal 4 NAX (glm_loop FITQ 2.0 + MTP Layer 78 + Q4 1M KV + vision/video); served as `GLM-5.4`. Weights: FITQ 2.0 1.85bpw mixed, 754B params, 176.3 GiB weights (176.35 GiB FITQ 2.0 weights (~216 GiB wired with 1M Q4 KV)). Latest: run `20261225-062112-quick` (2026-12-25 06:21, plan quick, done).

Serving: engine_commit `d5538c3881`; binary_sha256 `0cd02f17a13ff90c0fb7786342513c09701de8396f864de9ddec517098fe80df`; served_model `{"object": "list", "data": [{"id": "GLM-5.4", "object": "model", "created": 1798179673, "o`; checkpoint `GLM-5.4-FITQ2-1.85bpw-mixed (weights_sha256 7b8d2a56337fa187c65330f0065ab4ca87a901917ddc3c`; chip `Apple M5 Ultra; 549755813888; 471040`

### suite

| check | passed |
|---|---:|
| mmlu | 48/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 17.6 | 16384 | 1251.0 | 0.0 | 71.06 | state-tracking |
| thinking on | 10/10 (100.0%) | 18.9 | 50176 | 749.3 | 1520.7 | 39.56 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 7.0 | 19.7 | 2.81 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 18.4 | 13.5 | 1.36x | 4/4 | 1.98 tok/rnd (46%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 60%; total = 0.00M  used |
| ttft-hello | pass: cold-direct: 1571ms (cached=0/27) [OK]; hello-direct: 503ms (cached=8/15) [OK]; warm-direct: 324ms (cached=14/15) [OK]; hello-thinking: 327ms (content 9108ms) [OK] |
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: state-tracking); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1520 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 48/57 (84.2%, 57 subj x 1); 0 errors, 0 cut, 15.9 tok/s (491s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 18.0 tok/s (441s) |
| prefill | pass: 4416 tokens 151.3 tok/s (29.181 s), 8788 tokens 139.3 tok/s (63.065 s), 17492 tokens 131.7 tok/s (132.809 s), 34916 tokens 123.6 tok/s (282.591 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21490 tokens; turn1 12002 tok @ 134.7 tok/s (89.094s), warm cache 88.9% (avg ttft 15.96s), 183.7 s |
| story | FAIL: direct: 11.1 tok/s, 514w, ttft=0.89s [FAIL(finish=length)]; thinking: 16.7 tok/s, 496w, rt=2987, ttft=187.33s [OK] |
| chain | FAIL: 1/4 chained turns; hello: ttft=489ms, cached=9/14 [FAIL(finish=length,empty content)]; gay-frogs-story: 0w @ 18.2 tok/s, ttft=632ms [FAIL(finish=length,empty content,too short (0w < 250w))]; linux-x86-asm: ttft=933ms, cached=0/70 [OK]; baker-fisherman-breakup: ttft=1719ms, cached=69/383 [FAIL(finish=length,empty content,expected 4 sentences, got 0,baking puns in only 0/0 sentences,fishing puns in only 0/0 sentences)] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 7.0 tok/s |
| speculative | pass: drafted 18.4 vs plain 13.5 tok/s (1.36x); greedy parity 4/4 exact; engine 1.98 tok/rnd, 46% accept, 107.4 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 4708 prompt tokens (cached 4651) against 4707; cached 4698 of 4707; ttft resumed 0.64s, cold 1.321s |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-25 06:21 | quick | done |  |  |  | 98/107 |
| 2026-12-24 21:40 | quick | done |  |  |  | 100/107 |

## GLM-5.4 FITQ 2.0 (2.0bpw MoE + 3bpw Dense + DFlash2) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `glm54-fitq2-2p0bpw-dense3bpw-dflash2-m5-ultra`: BobClawblaw/GLM-5.4-FITQ2-2.0bpw-dense3bpw (rev c01575decf15, FITQ 2.0 fq2 2.00 bpw uniform routed MoE + fq3 3.0 bpw dense/attention/shared + fq6 6.0 bpw lm_head + load-time OCP MXFP8 kv_b + verbatim BF16 vision/kv_a/indexer, 184.04 GiB on disk / 184.63 GiB wired, from zai-org/GLM-5.4-BF16@a546af7b525a) + Inferact/GLM-5.4-DFlash2 Q8 SK=4 confidence-gated 2-step chained speculative drafter (rev 395bae955efe), K-contiguous Metal 4 NAX Split-K m8/m16 dense + direct-to-register NAX MoE SK=4/SK=2 + Metal 4 NAX INT8 p128 MoE R=4096 prefill + Q64 NAX DSA indexer + M64 NAX Flash-MLA + DFlash2-compatible prefix KV cache, BF16 KV, TensorFold native Metal 4 NAX (--context 131072 --parallel 1 --vision --drafter) on one Apple M5 Ultra (512 GB). Engine: TensorFold native, Metal 4 NAX (glm_loop FITQ 2.0 fq2/fq3 + Split-K m8/m16 NAX decode + NAX INT8 p128 MoE R=4096 prefill + M64 Flash-MLA + Q64 NAX DSA indexer + 2-step DFlash2 Q8 + prefix KV cache + BF16 KV + vision); served as `GLM-5.4`. Weights: FITQ 2.0 2.0bpw + 3bpw dense, 754B params, 184.1 GiB weights (184.14 GiB FITQ 2.0 checkpoint + 3.58 GiB DFlash2 drafter). Recipe: [github.com/cantkow/glm54-fitq2-2p0bpw-m5-ultra](https://github.com/cantkow/glm54-fitq2-2p0bpw-m5-ultra). Latest: run `20261231-234156-voxel-demo94` (2026-12-31 23:41, plan voxel-demo94, done).

Serving: engine_commit `f45779f447`; binary_sha256 `b3a921624368c53281241ce32f9318a207fa7d0354661c50542c0e0a817a080c`; served_model `{"object": "list", "data": [{"id": "GLM-5.4-FITQ2-2.0bpw-dense3bpw", "object": "model", "c`; checkpoint `BobClawblaw/GLM-5.4-FITQ2-2.0bpw-dense3bpw@c01575decf15 (FITQ 2.0 fq2 2.00 bpw uniform rou`; chip `Apple M5 Ultra; 549755813888; 471040`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Second Voxelity '94 (90s Voxel Demoscene) | both | FAIL | 6/6 | 0 | 0 | 0 | - | 37.5 |

![Second Voxelity '94 (90s Voxel Demoscene)](stats/voxel/glm54-fitq2-2p0bpw-dense3bpw-dflash2-m5-ultra/second-voxelity-94.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/glm54-fitq2-2p0bpw-dense3bpw-dflash2-m5-ultra/second-voxelity-94.scene.html) · [local scene html](stats/voxel/glm54-fitq2-2p0bpw-dense3bpw-dflash2-m5-ultra/second-voxelity-94.scene.html).

Run yourself: `python3 -m harness voxel <target-or-url> --scene second-voxelity-94 --open`

### checks

| check | result |
|---|---|
| voxel-second-voxelity-94 | FAIL: 0/2 voxel 'second-voxelity-94' clean, 0/2 rendered (37.5 tok/s); failed: direct: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: shader; at sh (voxel-second-voxelity-94.direct.scene.html:66:94); at prog (voxel-second-voxelity-94.direct.scene.html:68:20); at voxel-second-voxelity-94.direct.scene.html:524:15); thinking: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: ERROR: 0:2: 'location' : invalid layout qualifier: only valid on program inputs and outputs; ERROR: 0:4: 'gl' : undeclared identifier; ERROR: 0:4: 'VertexID' :  field selection requires structure, vector, or interface block on left han) |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-31 23:41 | voxel-demo94 | done |  |  |  |  |
| 2026-12-31 22:47 | voxel-coral | done |  |  |  |  |
| 2026-12-31 22:13 | voxel | done |  |  |  |  |
| 2026-12-31 20:42 | torchlight-depths | done |  |  |  |  |
| 2026-12-31 18:19 | demo-suite | done |  |  |  |  |
| 2026-12-31 14:16 | logic | done |  |  |  | 97/107 |
| 2026-12-31 11:31 | logic | done |  |  |  | 99/107 |
| 2026-12-31 10:56 | logic | done |  |  |  | 97/107 |
| 2026-12-31 10:24 | logic | done |  |  |  | 98/107 |
| 2026-12-31 07:38 | logic | done |  |  |  | 99/107 |

## GLM-5.4 Official Weights (MXFP8) on 2x Apple M5 Ultra (512 GB unified, TB5 RDMA), macOS

Target `glm54-mxfp8-2x-m5-ultra-rdma`: zai-org/GLM-5.4 Official Weights (verbatim lossless MXFP8 UE8M0 1x32, revision e123c583d8ce, 754B total, 78 physical / 106 effective looped layers, built-in MTP Layer 78 speculative decoding, 100% RAM-resident shard-aware EP=2 parallel MoE over 80 Gbps Thunderbolt 5 RDMA, Metal 4 NAX prefill, DSA sparse MLA + Cycle-1 SWA-128, 24L ViT vision), TensorFold native Metal (--context 65536 --parallel 1 --vision --speed-up) on 2x Apple M5 Ultra (512 GB unified each, macOS). Engine: TensorFold native, Metal (glm_loop MXFP8 + Metal 4 NAX + MTP Layer 78 + 2-node TB5 RDMA EP=2 + vision); served as `GLM-5.4`. Weights: MXFP8 (Official), 754B params, 726.6 GiB weights (Official lossless MXFP8 UE8M0 1x32 (EP=2 across 2x 512 GB)). Latest: run `20261223-221106-logic` (2026-12-23 22:11, plan logic, done).

Serving: engine_commit `54746fa24f`; binary_sha256 `7f57ead618f1c989215b751768f62f691f3cfd3c92677cecdc099fe51261bf3f`; served_model `{"object": "list", "data": [{"id": "GLM-5.4", "object": "model", "created": 1798063867, "o`; checkpoint `zai-org/GLM-5.4@e123c583d8cea643b7fec941d9b4b925a4ca4c2b (official lossless MXFP8)`; chip `Apple M5 Ultra; 549755813888; 491520`

### suite

| check | passed |
|---|---:|
| mmlu | 49/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 13.0 | 16384 | 361.8 | 0.0 | 27.76 | - |
| thinking on | 10/10 (100.0%) | 13.7 | 50176 | 571.3 | 1000.4 | 41.77 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 4.7 | 23.2 | 4.98 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 13.6 | 7.2 | 1.89x | 4/4 | 3.06 tok/rnd (65%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1000 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 49/57 (86.0%, 57 subj x 1); 0 errors, 0 cut, 10.2 tok/s (751s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 13.1 tok/s (664s) |
| prefill | pass: 4404 tokens 69.8 tok/s (63.091 s), 17459 tokens 66.3 tok/s (263.428 s), 34932 tokens 64.2 tok/s (543.981 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21526 tokens; turn1 12051 tok @ 66.2 tok/s (182.143s), warm cache 0.0% (avg ttft 257.75s), 1494.3 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 4.7 tok/s |
| speculative | pass: drafted 13.6 vs plain 7.2 tok/s (1.89x); greedy parity 4/4 exact; engine 3.06 tok/rnd, 65% accept, 224.8 ms/rnd |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-23 22:11 | logic | done |  |  |  | 99/107 |

## GLM-5.4 Official Weights (MXFP8 + DFlash2) on 2x Apple M5 Ultra (512 GB unified, TB5 RDMA), macOS

Target `glm54-mxfp8-dflash2-2x-m5-ultra-rdma`: zai-org/GLM-5.4 Official Weights (verbatim lossless MXFP8 UE8M0 1x32, revision e123c583d8ce, 754B total, 78 physical / 106 effective looped layers, Inferact/GLM-5.4-DFlash2 block-8 speculative drafter, 100% RAM-resident shard-aware EP=2 parallel MoE over 80 Gbps Thunderbolt 5 RDMA, Metal 4 NAX prefill + DFlash2 NAX, DSA sparse MLA + Cycle-1 SWA-128, 24L ViT vision), TensorFold native Metal (--context 65536 --parallel 1 --vision --speed-up --drafter) on 2x Apple M5 Ultra (512 GB unified each, macOS). Engine: TensorFold native, Metal (glm_loop MXFP8 + Metal 4 NAX + DFlash2 + 2-node TB5 RDMA EP=2 + vision); served as `GLM-5.4`. Weights: MXFP8 (Official), 754B params, 726.6 GiB weights (726.69 GiB Official MXFP8 + 3.58 GiB DFlash2 drafter). Latest: run `20261230-041400-logic` (2026-12-30 04:14, plan logic, done).

Serving: engine_commit `74caf3ee45`; binary_sha256 `9be663ff9d716af9d987fa015833a9f678eda977b37ea9c4ef5cbf6adb19b474`; served_model `{"object": "list", "data": [{"id": "GLM-5.4", "object": "model", "created": 1798604041, "o`; checkpoint `zai-org/GLM-5.4@e123c583d8cea643b7fec941d9b4b925a4ca4c2b (official lossless MXFP8) + Infer`; chip `Apple M5 Ultra; 549755813888; 491520`

### suite

| check | passed |
|---|---:|
| mmlu | 50/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 15.0 | 16384 | 458.1 | 0.0 | 30.48 | - |
| thinking on | 10/10 (100.0%) | 16.6 | 50176 | 598.4 | 1012.0 | 35.99 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 3.3 | 23.3 | 6.98 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 16.7 | 7.1 | 2.35x | 4/4 | 4.55 tok/rnd (61%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1012 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 50/57 (87.7%, 57 subj x 1); 0 errors, 0 cut, 10.4 tok/s (800s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 16.0 tok/s (555s) |
| prefill | pass: 4392 tokens 43.6 tok/s (100.745 s), 17503 tokens 41.8 tok/s (418.712 s), 34961 tokens 40.7 tok/s (859.419 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21474 tokens; turn1 12041 tok @ 38.9 tok/s (309.25s), warm cache 0.0% (avg ttft 437.07s), 2513.3 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 3.3 tok/s |
| speculative | pass: drafted 16.7 vs plain 7.1 tok/s (2.35x); greedy parity 4/4 exact; engine 4.55 tok/rnd, 61% accept, 272.5 ms/rnd |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-30 04:14 | logic | done |  |  |  | 100/107 |

## Hy4-flash (EXL3 2.5bpw MoE + 4bpw dense + DFly2) on 1x Apple M5 Ultra (256 GB unified), macOS

Target `hy4-flash-exl3-2p5bpw-dense4bpw-m5`: Hy4-flash speed-first EXL3 (2.5bpw mul1 routed MoE + 4bpw dense/DFly2 + 5bpw q_a/kv_a/head + 6bpw embed + 8-bit GPU Engram, 128K context, 4 GiB prompt cache) served by TensorFold native Metal 4 NAX on one 256 GB Apple M5 Ultra. Engine: TensorFold native, Metal 4 NAX (hy4_flash EXL3 NAX + DFly2); served as `Hy4-flash-EXL3-2.5bpw-dense4bpw`. Weights: EXL3 2.5bpw + 4bpw dense, 220B params, 109.1 GiB weights. Latest: run `20261216-125731-logic` (2026-12-16 12:57, plan logic, done).

Serving: engine_commit `fe09d7063f`; binary_sha256 `fe566ce3abbe1a2fe859bd6fd904125e8a197152123a0f9dd60dd5ba3c23f95f`; served_model `{"object": "list", "data": [{"id": "Hy4-flash-EXL3-2.5bpw-dense4bpw", "object": "model", "`; chip `Apple M5 Ultra; 274877906944`; suite_commit `b3b0ef38b8bc`

### suite

| check | passed |
|---|---:|
| mmlu | 47/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 141.0 | 16384 | 1112.8 | 0.0 | 7.89 | river-capacity |
| thinking on | 10/10 (100.0%) | 104.8 | 50176 | 533.5 | 1507.8 | 5.09 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 108.9 | 60.4 | 1.80x | 4/4 | 2.48 tok/rnd (42%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: river-capacity); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1507 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 47/57 (82.5%, 57 subj x 1); 0 errors, 0 cut, 70.6 tok/s (43s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 120.2 tok/s (85s) |
| prefill | pass: 4653 tokens 1962.5 tok/s (2.371 s), 18614 tokens 1993.4 tok/s (9.338 s), 37208 tokens 1739.2 tok/s (21.394 s) |
| agentic-hermes | pass: right; 8 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21594 tokens; turn1 11764 tok @ 774.2 tok/s (15.195s), warm cache 77.6% (avg ttft 5.15s), 51.4 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | measured: vision skipped: model advertises capabilities.vision = false (text-only) |
| speculative | pass: drafted 108.9 vs plain 60.4 tok/s (1.80x); greedy parity 4/4 exact; engine 2.48 tok/rnd, 42% accept, 22.8 ms/rnd |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-16 12:57 | logic | done |  |  |  | 97/107 |

## Hy4-flash (EXL3 2.5bpw mul1 + DFly2) on 1x Apple M5 Ultra (256 GB unified), macOS

Target `hy4-flash-exl3-2p5bpw-m5`: Hy4-flash EXL3 2.5bpw mul1 (turboderp/Hy4-flash-exl3@sc_2.50bpw, 6bpw dense + 4bpw head/MLP + Q8 kv_b + GPU Engram + 5-layer DFly2 drafter, 128K context, 4 GiB prompt cache) served by TensorFold native Metal 4 NAX on one 256 GB Apple M5 Ultra. Engine: TensorFold native, Metal 4 NAX (hy4_flash EXL3 NAX + Q8 kv_b + GPU Engram + DFly2); served as `Hy4-flash-EXL3-2.5bpw`. Weights: EXL3 2.5bpw (mul1), 220B params, 110.4 GiB weights. Latest: run `20261216-044157-logic` (2026-12-16 04:41, plan logic, done).

Serving: engine_commit `64bfacfef4`; binary_sha256 `d0017f79bbcea2cc18e4966afb74f847334c83ac6ac02a455c061d0028243618`; served_model `{"object": "list", "data": [{"id": "Hy4-flash-EXL3-2.5bpw", "object": "model", "created": `; chip `Apple M5 Ultra; 274877906944`; suite_commit `b3b0ef38b8bc`

### suite

| check | passed |
|---|---:|
| mmlu | 47/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 107.2 | 16384 | 790.7 | 0.0 | 7.38 | adversarial-pigeonhole |
| thinking on | 10/10 (100.0%) | 93.5 | 50176 | 526.8 | 1436.6 | 5.63 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 95.0 | 51.7 | 1.84x | 4/4 | 2.56 tok/rnd (36%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: adversarial-pigeonhole); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1436 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 47/57 (82.5%, 57 subj x 1); 0 errors, 0 cut, 66.9 tok/s (48s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 108.6 tok/s (98s) |
| prefill | pass: 4678 tokens 1462.8 tok/s (3.198 s), 18590 tokens 1364.1 tok/s (13.628 s), 37244 tokens 886.1 tok/s (42.033 s) |
| agentic-hermes | pass: right; 8 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21543 tokens; turn1 11713 tok @ 314.6 tok/s (37.235s), warm cache 90.9% (avg ttft 1.43s), 47.3 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | measured: vision skipped: model advertises capabilities.vision = false (text-only) |
| speculative | pass: drafted 95.0 vs plain 51.7 tok/s (1.84x); greedy parity 4/4 exact; engine 2.56 tok/rnd, 36% accept, 26.9 ms/rnd |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-16 04:41 | logic | done |  |  |  | 97/107 |

## Hy4-flash (EXL3 3.5bpw MoE + 4bpw dense + DFly2) on 1x Apple M5 Ultra (256 GB unified), macOS

Target `hy4-flash-exl3-3p5bpw-dense4bpw-m5`: Hy4-flash custom balanced EXL3 (3.5bpw mul1 routed MoE + 4bpw dense/DFly2 + 5bpw q_a/kv_a/head + 6bpw embed + 8-bit GPU Engram + SigLIP2 vision 6bpw EXL3 -> BF16, 128K context, 4 GiB prompt cache) served by TensorFold native Metal 4 NAX on one 256 GB Apple M5 Ultra. Engine: TensorFold native, Metal 4 NAX (hy4_flash EXL3 NAX + DFly2); served as `Hy4-flash-EXL3-3.5bpw-dense4bpw`. Weights: EXL3 3.5bpw + 4bpw dense, 220B params, 126.4 GiB weights. Recipe: [github.com/cantkow/hy4-flash-exl3-m5-ultra](https://github.com/cantkow/hy4-flash-exl3-m5-ultra). Latest: run `20261217-022450-voxel-coral` (2026-12-17 02:24, plan voxel-coral, done).

Serving: engine_commit `5fd0d0213e`; binary_sha256 `c360b66db8b527829a943c98dfb1482de1c6550afaf5f159c8f5b6b3d217c0a4`; served_model `{"object": "list", "data": [{"id": "Hy4-flash-EXL3-3.5bpw-dense4bpw", "object": "model", "`; chip `Apple M5 Ultra; 274877906944`; suite_commit `b3b0ef38b8bc`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Sunken Coral Metro Station | both | FAIL | 6/6 | 1 | 8 | 19 | 34.5 | 56.8 |

![The Sunken Coral Metro Station](stats/voxel/hy4-flash-exl3-3p5bpw-dense4bpw-m5/sunken-coral-metro.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/hy4-flash-exl3-3p5bpw-dense4bpw-m5/sunken-coral-metro.scene.html) · [local scene html](stats/voxel/hy4-flash-exl3-3p5bpw-dense4bpw-m5/sunken-coral-metro.scene.html) · [turntable / storyboard](stats/voxel/hy4-flash-exl3-3p5bpw-dense4bpw-m5/sunken-coral-metro.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene sunken-coral-metro --open`

### checks

| check | result |
|---|---|
| voxel-sunken-coral-metro | FAIL: 1/2 voxel 'sunken-coral-metro' clean (56.8 tok/s); z-fighting worst=19px, coplanar=8, dup_voxels=1; failed: direct: duplicate/overlapping voxels (1 > 0), coplanar z-fighting face pairs (8 = 8 same-normal + 0 doubleside-opposing > 0) |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-17 02:24 | voxel-coral | done |  |  |  |  |
| 2026-12-17 02:13 | voxel | done |  |  |  |  |
| 2026-12-17 01:10 | logic | done |  |  |  | 98/107 |
| 2026-12-16 12:48 | logic | done |  |  |  | 98/107 |
| 2026-12-16 08:50 | logic | done |  |  |  | 97/107 |

## Hy4-flash (EXL3 3.5bpw mul1 + DFly2) on 1x Apple M5 Ultra (256 GB unified), macOS

Target `hy4-flash-exl3-3p5bpw-m5`: Hy4-flash EXL3 3.5bpw mul1 (turboderp/Hy4-flash-exl3@sc_3.50bpw, 7bpw dense + 6bpw head/embed + 8-bit Engram + 5-layer DFly2 drafter, 128K context, 4 GiB prompt cache) served by TensorFold native Metal 4 NAX on one 256 GB Apple M5 Ultra. Engine: TensorFold native, Metal 4 NAX (hy4_flash EXL3 NAX + Q8 kv_b + GPU Engram + DFly2); served as `Hy4-flash-EXL3-3.5bpw`. Weights: EXL3 3.5bpw (mul1), 220B params, 128.5 GiB weights. Latest: run `20261216-084016-logic` (2026-12-16 08:40, plan logic, done).

Serving: engine_commit `15ae8e5dd6`; binary_sha256 `1b76deab7e851a70621a7f4ff1dd195844a26b5e5fed4c16a20978353665cafe`; served_model `{"object": "list", "data": [{"id": "Hy4-flash-EXL3-3.5bpw", "object": "model", "created": `; chip `Apple M5 Ultra; 274877906944`; suite_commit `b3b0ef38b8bc`

### suite

| check | passed |
|---|---:|
| mmlu | 48/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 108.9 | 16384 | 721.0 | 0.0 | 6.62 | adversarial-pigeonhole |
| thinking on | 10/10 (100.0%) | 87.4 | 50176 | 447.3 | 1280.7 | 5.12 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 89.3 | 50.2 | 1.78x | 4/4 | 2.55 tok/rnd (36%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: adversarial-pigeonhole); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1280 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 48/57 (84.2%, 57 subj x 1); 0 errors, 0 cut, 61.4 tok/s (44s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 105.6 tok/s (97s) |
| prefill | pass: 4657 tokens 1729.3 tok/s (2.693 s), 18652 tokens 1738.1 tok/s (10.731 s), 37188 tokens 1517.5 tok/s (24.506 s) |
| agentic-hermes | pass: right; 8 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21600 tokens; turn1 11770 tok @ 664.1 tok/s (17.722s), warm cache 90.7% (avg ttft 4.32s), 48.0 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | measured: vision skipped: model advertises capabilities.vision = false (text-only) |
| speculative | pass: drafted 89.3 vs plain 50.2 tok/s (1.78x); greedy parity 4/4 exact; engine 2.55 tok/rnd, 36% accept, 28.5 ms/rnd |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-16 08:40 | logic | done |  |  |  | 98/107 |
| 2026-12-16 04:31 | logic | done |  |  |  | 98/107 |
| 2026-12-16 00:14 | logic | done |  |  |  | 98/107 |

## Hy4-flash (EXL3 4.0bpw MoE + 4bpw dense + DFly2) on 1x Apple M5 Ultra (256 GB unified), macOS

Target `hy4-flash-exl3-4bpw-dense4bpw-m5`: Hy4-flash high-precision balanced EXL3 (4.0bpw mul1 routed MoE + 4bpw dense/DFly2 + 5bpw q_a/kv_a/head + 6bpw embed + 8-bit GPU Engram, 128K context, 4 GiB prompt cache) served by TensorFold native Metal 4 NAX on one 256 GB Apple M5 Ultra. Engine: TensorFold native, Metal 4 NAX (hy4_flash EXL3 NAX + DFly2); served as `Hy4-flash-EXL3-4.0bpw-dense4bpw`. Weights: EXL3 4.0bpw + 4bpw dense, 220B params, 135.1 GiB weights. Latest: run `20261216-141720-logic` (2026-12-16 14:17, plan logic, done).

Serving: engine_commit `fe09d7063f`; binary_sha256 `fe566ce3abbe1a2fe859bd6fd904125e8a197152123a0f9dd60dd5ba3c23f95f`; served_model `{"object": "list", "data": [{"id": "Hy4-flash-EXL3-4.0bpw-dense4bpw", "object": "model", "`; chip `Apple M5 Ultra; 274877906944`; suite_commit `b3b0ef38b8bc`

### suite

| check | passed |
|---|---:|
| mmlu | 48/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 8/10 (80.0%) | 117.5 | 16384 | 741.8 | 0.0 | 6.31 | river-capacity, adversarial-pigeonhole |
| thinking on | 10/10 (100.0%) | 106.3 | 50176 | 505.1 | 1411.0 | 4.75 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 101.3 | 58.7 | 1.73x | 4/4 | 2.33 tok/rnd (42%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 8/10 right (missed: river-capacity, adversarial-pigeonhole); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1411 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 48/57 (84.2%, 57 subj x 1); 0 errors, 0 cut, 71.3 tok/s (42s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 120.5 tok/s (86s) |
| prefill | pass: 4677 tokens 1975.9 tok/s (2.367 s), 18657 tokens 2034.1 tok/s (9.172 s), 37086 tokens 1324.6 tok/s (27.998 s) |
| agentic-hermes | pass: right; 8 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21611 tokens; turn1 11781 tok @ 473.5 tok/s (24.883s), warm cache 91.0% (avg ttft 1.05s), 32.3 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | measured: vision skipped: model advertises capabilities.vision = false (text-only) |
| speculative | pass: drafted 101.3 vs plain 58.7 tok/s (1.73x); greedy parity 4/4 exact; engine 2.33 tok/rnd, 42% accept, 23.0 ms/rnd |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-16 14:17 | logic | done |  |  |  | 98/107 |

## Hy4.1-flash Official Weights (BF16) on 4x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), TP=4 over dual-rail 200 GbE RoCE RDMA, Ubuntu Linux

Target `hy41-flash-bf16-4x-dgx-spark-roce`: tencent/Hy4.1-flash Official Weights (verbatim lossless BF16, revision e08355106a42, 220.26B total, 42L hybrid sliding/sparse MLA + LatentMoE 512E top-16 + 4x BF16 Engram O_DIRECT + built-in 5L DFly2.1 drafter + 27L SigLIP2 ViT), TensorFold native CUDA SM12.1 (TP=4 dual-rail 200 GbE RoCE RDMA, --context 131072 --parallel 1 --vision) on 4x NVIDIA DGX Spark (GB10, 128 GB unified each). Engine: TensorFold native, CUDA SM12.1 (hy4_flash lossless BF16 + grouped BF16 experts + O_DIRECT Engram + DFly2.1 + TP=4 dual-rail RoCE RDMA + vision); served as `Hy4.1-flash`. Weights: BF16 (Official), 220.3B params, 292.3 GiB weights (292.3 GiB BF16 backbone/ViT/DFly2.1 (TP=4) + 118.0 GiB O_DIRECT Engram). Latest: run `20261230-231350-logic` (2026-12-30 23:13, plan logic, done).

Serving: engine_commit `b71b8a29d6`; binary_sha256 `8e412244e3a2187611c57b4ff5df1630e9ee8ee496d1f288e85d10f4909ebea8`; served_model `{"object": "list", "data": [{"id": "Hy4.1-flash", "object": "model", "created": 1798672431`; checkpoint `tencent/Hy4.1-flash@e08355106a4203e212bc512c809912a28d2509ff (official lossless BF16)`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`; gpu_rank2 `NVIDIA GB10, 580.196.07`; gpu_rank3 `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 45/57 |
| gsm8k | 44/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 29.6 | 16384 | 833.5 | 0.0 | 28.18 | - |
| thinking on | 10/10 (100.0%) | 30.5 | 50176 | 762.7 | 2287.4 | 25.0 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 5/6 (83.3%) | 29.9 | 190.0 | 6.35 | multi-image-compare |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 24.9 | 20.0 | 1.24x | 4/4 | 2.08 tok/rnd (31%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2287 chars), 0 leaks |
| mmlu | FAIL: mmlu (thinking off): 45/57 (78.9%, 57 subj x 1); 0 errors, 7 cut, 24.6 tok/s (705s) |
| gsm8k | measured: gsm8k (thinking off): 44/50 (88.0%); 0 errors, 5 cut, 30.9 tok/s (854s) |
| prefill | pass: 4710 tokens 246.4 tok/s (19.117 s), 18548 tokens 1466.2 tok/s (12.65 s), 37240 tokens 1842.5 tok/s (20.212 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21517 tokens; turn1 11751 tok @ 334.0 tok/s (35.178s), warm cache 0.0% (avg ttft 11.65s), 97.7 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | FAIL: vision: 5/6 right (missed: multi-image-compare); 0 errors, 1 cut, 29.9 tok/s |
| speculative | pass: drafted 24.9 vs plain 20.0 tok/s (1.24x); greedy parity 4/4 exact; engine 2.08 tok/rnd, 31% accept, 83.4 ms/rnd |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-30 23:13 | logic | done |  |  |  | 89/107 |
| 2026-12-30 09:50 | logic | done |  |  |  | 89/107 |
| 2026-12-27 23:44 | demo-suite | done |  |  |  |  |
| 2026-12-27 22:44 | torchlight-depths | done |  |  |  |  |
| 2026-12-27 21:52 | voxel-demo94 | done |  |  |  |  |
| 2026-12-27 21:22 | voxel | done |  |  |  |  |
| 2026-12-27 20:24 | logic | done |  |  |  | 100/107 |

## Hy4.1-flash Official Weights (BF16 + DFly2.1) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `hy41-flash-bf16-m5-ultra-512`: tencent/Hy4.1-flash Official Weights (verbatim lossless BF16, revision e08355106a42, 220.26B total, 42L hybrid sliding/sparse MLA + LatentMoE 512E top-16 + 4x BF16 Engram NVMe + 5L DFly2.1 built-in drafter + 27L SigLIP2 ViT), TensorFold native Metal 4 NAX (--context 131072 --parallel 1 --vision) on one Apple M5 Ultra (512 GB unified, macOS). Engine: TensorFold native, Metal 4 NAX (hy4_flash lossless BF16 + NAX prefill/MoE + DFly2.1 + vision); served as `Hy4.1-flash`. Weights: BF16 (Official), 220.3B params, 292.3 GiB weights (292.3 GiB resident BF16 + 118.0 GiB NVMe lazy-mmap Engram). Latest: run `20261227-235026-demo-suite` (2026-12-27 23:50, plan demo-suite, done).

Serving: engine_commit `25f2142880`; binary_sha256 `1052e4dc7920ffaaa21c10fe98997cd51f0e3c53cdae04f5f44fa4937e1c91b5`; served_model `{"object": "list", "data": [{"id": "Hy4.1-flash", "object": "model", "created": 1798415427`; checkpoint `tencent/Hy4.1-flash@e08355106a4203e212bc512c809912a28d2509ff (official lossless BF16)`; chip `Apple M5 Ultra; 549755813888; 491520`

### gpu demos

| demo | category | mode | status | themes | shader errors | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---:|
| Event Horizon: Relativistic Black Hole | Relativistic Raytracing | both | FAIL | 6/6 | 0 | 27.6 | 32.5 |
| Aurelia: Infinite Fractal Cathedral | SDF Fractal Raymarching | both | FAIL | 6/6 | 0 | 7.5 | 36.8 |
| Aether Drift: 100K GPU Curl-Noise Particles | GPGPU Particle Simulation | both | FAIL | 5/6 | 0 | 6.1 | 36.5 |
| Mercuria '94: Liquid Chrome & Prismatic Glass | PBR Raytraced Reflections & Dispersion | both | FAIL | 6/6 | 0 | 46.2 | 37.3 |
| Chroma Fluid: GPU Navier-Stokes & Cymatics | GPU PDE Fluid Dynamics | both | FAIL | 6/6 | 0 | 8.8 | 36.0 |

![Event Horizon: Relativistic Black Hole](stats/demos/hy41-flash-bf16-m5-ultra-512/black-hole-lensing.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/hy41-flash-bf16-m5-ultra-512/black-hole-lensing.scene.html) · [local demo html](stats/demos/hy41-flash-bf16-m5-ultra-512/black-hole-lensing.scene.html) · [8-frame storyboard](stats/demos/hy41-flash-bf16-m5-ultra-512/black-hole-lensing.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene black-hole-lensing --open`

![Aurelia: Infinite Fractal Cathedral](stats/demos/hy41-flash-bf16-m5-ultra-512/fractal-golden-cathedral.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/hy41-flash-bf16-m5-ultra-512/fractal-golden-cathedral.scene.html) · [local demo html](stats/demos/hy41-flash-bf16-m5-ultra-512/fractal-golden-cathedral.scene.html) · [8-frame storyboard](stats/demos/hy41-flash-bf16-m5-ultra-512/fractal-golden-cathedral.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene fractal-golden-cathedral --open`

![Aether Drift: 100K GPU Curl-Noise Particles](stats/demos/hy41-flash-bf16-m5-ultra-512/gpu-curl-particles.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/hy41-flash-bf16-m5-ultra-512/gpu-curl-particles.scene.html) · [local demo html](stats/demos/hy41-flash-bf16-m5-ultra-512/gpu-curl-particles.scene.html) · [8-frame storyboard](stats/demos/hy41-flash-bf16-m5-ultra-512/gpu-curl-particles.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene gpu-curl-particles --open`

![Mercuria '94: Liquid Chrome & Prismatic Glass](stats/demos/hy41-flash-bf16-m5-ultra-512/chrome-glass-kinetics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/hy41-flash-bf16-m5-ultra-512/chrome-glass-kinetics.scene.html) · [local demo html](stats/demos/hy41-flash-bf16-m5-ultra-512/chrome-glass-kinetics.scene.html) · [8-frame storyboard](stats/demos/hy41-flash-bf16-m5-ultra-512/chrome-glass-kinetics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene chrome-glass-kinetics --open`

![Chroma Fluid: GPU Navier-Stokes & Cymatics](stats/demos/hy41-flash-bf16-m5-ultra-512/navier-stokes-cymatics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/hy41-flash-bf16-m5-ultra-512/navier-stokes-cymatics.scene.html) · [local demo html](stats/demos/hy41-flash-bf16-m5-ultra-512/navier-stokes-cymatics.scene.html) · [8-frame storyboard](stats/demos/hy41-flash-bf16-m5-ultra-512/navier-stokes-cymatics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene navier-stokes-cymatics --open`

### checks

| check | result |
|---|---|
| demo-black-hole-lensing | FAIL: 1/2 gpu-demo 'black-hole-lensing' clean, 2/2 rendered (32.5 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: demo timeline did not animate (min_orbit_delta=0.64) |
| demo-fractal-golden-cathedral | FAIL: 1/2 gpu-demo 'fractal-golden-cathedral' clean, 2/2 rendered (36.8 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: demo timeline did not animate (min_orbit_delta=0.0), repaired on attempt 3/3 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: SyntaxError: Unexpected identifier 'p')) |
| demo-gpu-curl-particles | FAIL: 1/2 gpu-demo 'gpu-curl-particles' clean, 2/2 rendered (36.5 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: shader compile; at sh (demo-gpu-curl-particles.direct.scene.ht) |
| demo-chrome-glass-kinetics | FAIL: 1/2 gpu-demo 'chrome-glass-kinetics' clean, 2/2 rendered (37.3 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: demo timeline did not animate (min_orbit_delta=0.0), repaired on attempt 3/3 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (console: Error: ERROR: 0:122: 'half' : Illegal use of reserved word; ERROR: 0:122: 'h) |
| demo-navier-stokes-cymatics | FAIL: 1/2 gpu-demo 'navier-stokes-cymatics' clean, 2/2 rendered (36.0 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: demo timeline did not animate (min_orbit_delta=1.8), repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: ERROR: 0:28: 'vUv' : undeclared identifier; ERROR: 0:28: 'texture') |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-27 23:50 | demo-suite | done |  |  |  |  |
| 2026-12-27 22:48 | torchlight-depths | done |  |  |  |  |
| 2026-12-27 21:45 | voxel-demo94 | done |  |  |  |  |
| 2026-12-27 21:22 | voxel | done |  |  |  |  |
| 2026-12-27 17:58 | logic | done |  |  |  | 100/107 |

## Hy4.1-flash EXL3 2.5bpw dense4 (mul1 + DFly2.1, 1x Spark) on 1x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified), Ubuntu Linux

Target `hy41-flash-exl3-2p5bpw-dense4bpw-1x-dgx-spark`: tencent/Hy4.1-flash EXL3 mul1 (2.5 bpw routed experts, 4-bit MLX affine backbone g64 packed to SM12.1 FP8G + 4-bit Engram g32 resident RAM + 5L DFly2.1 drafter + 27L BF16 SigLIP2 ViT, 86.75 GiB total, from official BF16 rev e08355106a42), TensorFold native CUDA SM12.1 (single-node TP=1, --context 131072 --parallel 1 --vision) on 1x NVIDIA DGX Spark (GB10, 128 GB unified). Engine: TensorFold native, CUDA SM12.1 (hy4_flash EXL3 mul1 2.5bpw + 4-bit affine->FP8G backbone + 4-bit Engram resident RAM + DFly2.1 + single-GPU TP=1 + vision); served as `Hy4.1-flash-EXL3-2.5bpw-dense4bpw`. Weights: EXL3 2.5bpw + 4-bit dense, 220.3B params, 86.8 GiB weights (49.87 GiB backbone/MoE/ViT/DFly2.1 + 36.88 GiB resident 4-bit Engram). Recipe: [github.com/cantkow/hy41-flash-exl3-2p5bpw-dgx-spark](https://github.com/cantkow/hy41-flash-exl3-2p5bpw-dgx-spark). Latest: run `20261229-224853-logic` (2026-12-29 22:48, plan logic, done).

Serving: engine_commit `6da6599eee`; binary_sha256 `7681b9575b537fe9cdef99d251cfd61f44572822c886e37914abb4aaf05406f4`; served_model `{"object": "list", "data": [{"id": "Hy4.1-flash-EXL3-2.5bpw-dense4bpw", "object": "model",`; checkpoint `Hy4.1-flash-EXL3-2.5bpw-dense4bpw (2.5bpw mul1 experts + 4-bit MLX affine backbone/Engram `; gpu_rank0 `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 49/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 31.4 | 16384 | 781.5 | 0.0 | 24.88 | river-capacity |
| thinking on | 10/10 (100.0%) | 32.0 | 50176 | 962.1 | 3081.9 | 30.08 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 30.2 | 55.8 | 1.85 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 31.1 | 20.1 | 1.55x | 4/4 | 2.37 tok/rnd (39%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: river-capacity); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 3081 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 49/57 (86.0%, 57 subj x 1); 0 errors, 0 cut, 29.2 tok/s (305s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 39.3 tok/s (320s) |
| prefill | pass: 4670 tokens 812.0 tok/s (5.751 s), 18705 tokens 632.1 tok/s (29.593 s), 37275 tokens 659.4 tok/s (56.532 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21505 tokens; turn1 11732 tok @ 610.0 tok/s (19.233s), warm cache 0.0% (avg ttft 29.09s), 169.5 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 30.2 tok/s |
| speculative | pass: drafted 31.1 vs plain 20.1 tok/s (1.55x); greedy parity 4/4 exact; engine 2.37 tok/rnd, 39% accept, 76.2 ms/rnd |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-29 22:48 | logic | done |  |  |  | 99/107 |

## Hy4.1-flash EXL3 2.5bpw dense4 (mul1 + DFly2.1, 2x Spark) on 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), TP=2 over dual-rail 200 GbE RoCE RDMA, Ubuntu Linux

Target `hy41-flash-exl3-2p5bpw-dense4bpw-2x-dgx-spark-roce`: tencent/Hy4.1-flash EXL3 mul1 (2.5 bpw routed experts, 4-bit MLX affine backbone g64 packed to SM12.1 FP8G + 4-bit Engram g32 resident RAM + 5L DFly2.1 drafter + 27L BF16 SigLIP2 ViT, 86.75 GiB total, from official BF16 rev e08355106a42), TensorFold native CUDA SM12.1 (TP=2 dual-rail 200 GbE RoCE RDMA, --context 131072 --parallel 1 --vision) on 2x NVIDIA DGX Spark (GB10, 128 GB unified each). Engine: TensorFold native, CUDA SM12.1 (hy4_flash EXL3 mul1 2.5bpw expert-parallel + 4-bit affine->FP8G backbone + 4-bit Engram resident RAM + DFly2.1 + TP=2 dual-rail RoCE RDMA + vision); served as `Hy4.1-flash-EXL3-2.5bpw-dense4bpw`. Weights: EXL3 2.5bpw + 4-bit dense, 220.3B params, 86.8 GiB weights (49.87 GiB backbone/MoE/ViT/DFly2.1 + 36.88 GiB resident 4-bit Engram). Recipe: [github.com/cantkow/hy41-flash-exl3-2p5bpw-dgx-spark](https://github.com/cantkow/hy41-flash-exl3-2p5bpw-dgx-spark). Latest: run `20261229-232046-logic` (2026-12-29 23:20, plan logic, done).

Serving: engine_commit `6da6599eee`; binary_sha256 `7681b9575b537fe9cdef99d251cfd61f44572822c886e37914abb4aaf05406f4`; served_model `{"object": "list", "data": [{"id": "Hy4.1-flash-EXL3-2.5bpw-dense4bpw", "object": "model",`; checkpoint `Hy4.1-flash-EXL3-2.5bpw-dense4bpw (2.5bpw mul1 experts + 4-bit MLX affine backbone/Engram `; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 48/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 62.8 | 16384 | 723.6 | 0.0 | 11.52 | - |
| thinking on | 10/10 (100.0%) | 51.5 | 50176 | 1104.7 | 3387.7 | 21.43 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 45.3 | 55.0 | 1.21 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 48.8 | 31.9 | 1.53x | 4/4 | 2.35 tok/rnd (36%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 3387 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 48/57 (84.2%, 57 subj x 1); 0 errors, 0 cut, 45.0 tok/s (191s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 64.7 tok/s (190s) |
| prefill | pass: 4688 tokens 1233.4 tok/s (3.801 s), 18606 tokens 1231.2 tok/s (15.112 s), 37184 tokens 943.7 tok/s (39.402 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21517 tokens; turn1 11744 tok @ 615.2 tok/s (19.09s), warm cache 0.0% (avg ttft 21.69s), 130.6 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 45.3 tok/s |
| speculative | pass: drafted 48.8 vs plain 31.9 tok/s (1.53x); greedy parity 4/4 exact; engine 2.35 tok/rnd, 36% accept, 48.1 ms/rnd |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-29 23:20 | logic | done |  |  |  | 98/107 |

## Hy4.1-flash EXL3 2.5bpw dense4 (mul1 + DFly2.1, 256 GB M5 Ultra) on 1x Apple M5 Ultra (256 GB unified), macOS

Target `hy41-flash-exl3-2p5bpw-dense4bpw-m5-ultra-256`: tencent/Hy4.1-flash EXL3 mul1 (2.5 bpw routed experts, 4-bit MLX affine backbone g64 + 4-bit Engram g32 + 5L DFly2.1 drafter TF_HY4_DRAFT_BITS=4 + 27L BF16 SigLIP2 ViT, from official BF16 rev e08355106a42), TensorFold native Metal 4 NAX (--context 131072 --parallel 1 --vision) on one Apple M5 Ultra (256 GB unified, macOS). Engine: TensorFold native, Metal 4 NAX (hy4_flash EXL3 mul1 2.5bpw routed experts + 4-bit MLX affine backbone + DFly2.1 4-bit + vision); served as `Hy4.1-flash-EXL3-2.5bpw-dense4bpw`. Weights: EXL3 2.5bpw + 4-bit dense, 220.3B params, 86.8 GiB weights (49.87 GiB backbone/MoE/ViT/DFly2.1 + 36.88 GiB resident 4-bit Engram). Recipe: [github.com/cantkow/hy41-flash-exl3-2p5bpw-m5-ultra](https://github.com/cantkow/hy41-flash-exl3-2p5bpw-m5-ultra). Latest: run `20261230-020515-logic` (2026-12-30 02:05, plan logic, done).

Serving: engine_commit `6da6599eee`; binary_sha256 `5cfae5d9d44c55f5ebbdc015787e12a3959b72d3ab15696a17cdd93c46ff1191`; served_model `{"object": "list", "data": [{"id": "Hy4.1-flash-EXL3-2.5bpw-dense4bpw", "object": "model",`; checkpoint `Hy4.1-flash-EXL3-2.5bpw-dense4bpw (2.5bpw mul1 experts + 4-bit MLX affine backbone/Engram `; chip `Apple M5 Ultra; 274877906944; 235520`

### suite

| check | passed |
|---|---:|
| mmlu | 50/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 96.4 | 16384 | 803.5 | 0.0 | 8.34 | - |
| thinking on | 10/10 (100.0%) | 84.9 | 50176 | 948.0 | 2880.9 | 11.16 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 63.0 | 62.3 | 0.99 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 77.3 | 49.4 | 1.56x | 4/4 | 2.25 tok/rnd (37%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2880 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 50/57 (87.7%, 57 subj x 1); 0 errors, 0 cut, 67.9 tok/s (117s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 101.1 tok/s (121s) |
| prefill | pass: 4690 tokens 1605.1 tok/s (2.922 s), 18608 tokens 1744.4 tok/s (10.667 s), 37231 tokens 1750.7 tok/s (21.266 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21505 tokens; turn1 11726 tok @ 1614.0 tok/s (7.265s), warm cache 88.4% (avg ttft 1.43s), 16.4 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 63.0 tok/s |
| speculative | pass: drafted 77.3 vs plain 49.4 tok/s (1.56x); greedy parity 4/4 exact; engine 2.25 tok/rnd, 37% accept, 29.1 ms/rnd |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-30 02:05 | logic | done |  |  |  | 100/107 |

## Hy4.1-flash EXL3 2.5bpw dense4 (mul1 + DFly2.1) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `hy41-flash-exl3-2p5bpw-dense4bpw-m5-ultra-512`: tencent/Hy4.1-flash EXL3 mul1 (2.5 bpw routed experts, 4-bit MLX affine backbone g64 + 4-bit Engram g32 + 5L DFly2.1 drafter TF_HY4_DRAFT_BITS=4 + 27L BF16 SigLIP2 ViT, 86.75 GiB total, from official BF16 rev e08355106a42), TensorFold native Metal 4 NAX (--context 131072 --parallel 1 --vision) on one Apple M5 Ultra (512 GB unified, macOS). Engine: TensorFold native, Metal 4 NAX (hy4_flash EXL3 mul1 2.5bpw h5 tensor-unit tiles + 4-bit MLX affine backbone + DFly2.1 4-bit + vision); served as `Hy4.1-flash-EXL3-2.5bpw-dense4bpw`. Weights: EXL3 2.5bpw + 4-bit dense, 220.3B params, 86.8 GiB weights (49.87 GiB backbone/MoE/ViT/DFly2.1 + 36.88 GiB resident 4-bit Engram). Recipe: [github.com/cantkow/hy41-flash-exl3-2p5bpw-m5-ultra](https://github.com/cantkow/hy41-flash-exl3-2p5bpw-m5-ultra). Latest: run `20261229-223202-logic` (2026-12-29 22:32, plan logic, done).

Serving: engine_commit `6da6599eee`; binary_sha256 `7ec750d4933a8b03d57351560520b0104f048b9000bc0883946ef822e9c63822`; served_model `{"object": "list", "data": [{"id": "Hy4.1-flash-EXL3-2.5bpw-dense4bpw", "object": "model",`; checkpoint `Hy4.1-flash-EXL3-2.5bpw-dense4bpw (2.5bpw mul1 experts + 4-bit MLX affine backbone/Engram `; chip `Apple M5 Ultra; 549755813888; 471040`

### suite

| check | passed |
|---|---:|
| mmlu | 50/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 94.7 | 16384 | 803.5 | 0.0 | 8.48 | - |
| thinking on | 10/10 (100.0%) | 83.3 | 50176 | 948.0 | 2880.9 | 11.39 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 59.1 | 62.3 | 1.06 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 78.1 | 48.4 | 1.61x | 4/4 |  |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2880 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 50/57 (87.7%, 57 subj x 1); 0 errors, 0 cut, 66.0 tok/s (120s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 99.3 tok/s (123s) |
| prefill | pass: 4679 tokens 1580.2 tok/s (2.961 s), 18520 tokens 1715.9 tok/s (10.793 s), 37133 tokens 1732.0 tok/s (21.439 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21525 tokens; turn1 11749 tok @ 1559.7 tok/s (7.533s), warm cache 88.5% (avg ttft 1.54s), 16.9 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 59.1 tok/s |
| speculative | pass: drafted 78.1 vs plain 48.4 tok/s (1.61x); greedy parity 4/4 exact |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-29 22:32 | logic | done |  |  |  | 100/107 |

## Hy4.1-flash EXL3 3.0bpw (mul1) on 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), TP=2 over dual-rail 200 GbE RoCE RDMA, Ubuntu Linux

Target `hy41-flash-exl3-3bpw-2x-dgx-spark-roce`: tencent/Hy4.1-flash EXL3 mul1 (3.0 bpw routed experts, lossless BF16 backbone + 4x BF16 Engram O_DIRECT + 27L SigLIP2 ViT, from official BF16 rev e08355106a42), TensorFold native CUDA SM12.1 (TP=2 dual-rail 200 GbE RoCE RDMA, --context 131072 --parallel 1 --vision) on 2x NVIDIA DGX Spark (GB10, 128 GB unified each). Engine: TensorFold native, CUDA SM12.1 (hy4_flash EXL3 mul1 expert-parallel + BF16 backbone + O_DIRECT Engram + TP=2 dual-rail RoCE RDMA + vision); served as `Hy4.1-flash-EXL3-3.0bpw`. Weights: EXL3 3.0bpw (BF16 dense), 220.3B params. Latest: run `20261229-014829-demo-suite` (2026-12-29 01:48, plan demo-suite, done).

Serving: engine_commit `25f2142880`; binary_sha256 `40b145cb4f0d4f1848501d26550ae8f21a440d3013e72063d0f14aaa255ecbb9`; served_model `{"object": "list", "data": [{"id": "Hy4.1-flash-EXL3-3.0bpw", "object": "model", "created"`; checkpoint `Hy4.1-flash-EXL3-3.0bpw (mul1 routed experts from tencent/Hy4.1-flash@e08355106a4203e212bc`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### gpu demos

| demo | category | mode | status | themes | shader errors | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---:|
| Event Horizon: Relativistic Black Hole | Relativistic Raytracing | both | PASS | 6/6 | 0 | 8.5 | 25.1 |
| Aurelia: Infinite Fractal Cathedral | SDF Fractal Raymarching | both | FAIL | 6/6 | 0 | 26.7 | 60.6 |
| Aether Drift: 100K GPU Curl-Noise Particles | GPGPU Particle Simulation | both | FAIL | 6/6 | 0 | 11.2 | 55.4 |
| Mercuria '94: Liquid Chrome & Prismatic Glass | PBR Raytraced Reflections & Dispersion | both | FAIL | 6/6 | 0 | 47.6 | 52.2 |
| Chroma Fluid: GPU Navier-Stokes & Cymatics | GPU PDE Fluid Dynamics | both | FAIL | 6/6 | 0 | 0.3 | 28.2 |

![Event Horizon: Relativistic Black Hole](stats/demos/hy41-flash-exl3-3bpw-2x-dgx-spark-roce/black-hole-lensing.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/hy41-flash-exl3-3bpw-2x-dgx-spark-roce/black-hole-lensing.scene.html) · [local demo html](stats/demos/hy41-flash-exl3-3bpw-2x-dgx-spark-roce/black-hole-lensing.scene.html) · [8-frame storyboard](stats/demos/hy41-flash-exl3-3bpw-2x-dgx-spark-roce/black-hole-lensing.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene black-hole-lensing --open`

![Aurelia: Infinite Fractal Cathedral](stats/demos/hy41-flash-exl3-3bpw-2x-dgx-spark-roce/fractal-golden-cathedral.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/hy41-flash-exl3-3bpw-2x-dgx-spark-roce/fractal-golden-cathedral.scene.html) · [local demo html](stats/demos/hy41-flash-exl3-3bpw-2x-dgx-spark-roce/fractal-golden-cathedral.scene.html) · [8-frame storyboard](stats/demos/hy41-flash-exl3-3bpw-2x-dgx-spark-roce/fractal-golden-cathedral.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene fractal-golden-cathedral --open`

![Aether Drift: 100K GPU Curl-Noise Particles](stats/demos/hy41-flash-exl3-3bpw-2x-dgx-spark-roce/gpu-curl-particles.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/hy41-flash-exl3-3bpw-2x-dgx-spark-roce/gpu-curl-particles.scene.html) · [local demo html](stats/demos/hy41-flash-exl3-3bpw-2x-dgx-spark-roce/gpu-curl-particles.scene.html) · [8-frame storyboard](stats/demos/hy41-flash-exl3-3bpw-2x-dgx-spark-roce/gpu-curl-particles.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene gpu-curl-particles --open`

![Mercuria '94: Liquid Chrome & Prismatic Glass](stats/demos/hy41-flash-exl3-3bpw-2x-dgx-spark-roce/chrome-glass-kinetics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/hy41-flash-exl3-3bpw-2x-dgx-spark-roce/chrome-glass-kinetics.scene.html) · [local demo html](stats/demos/hy41-flash-exl3-3bpw-2x-dgx-spark-roce/chrome-glass-kinetics.scene.html) · [8-frame storyboard](stats/demos/hy41-flash-exl3-3bpw-2x-dgx-spark-roce/chrome-glass-kinetics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene chrome-glass-kinetics --open`

![Chroma Fluid: GPU Navier-Stokes & Cymatics](stats/demos/hy41-flash-exl3-3bpw-2x-dgx-spark-roce/navier-stokes-cymatics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/hy41-flash-exl3-3bpw-2x-dgx-spark-roce/navier-stokes-cymatics.scene.html) · [local demo html](stats/demos/hy41-flash-exl3-3bpw-2x-dgx-spark-roce/navier-stokes-cymatics.scene.html) · [8-frame storyboard](stats/demos/hy41-flash-exl3-3bpw-2x-dgx-spark-roce/navier-stokes-cymatics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene navier-stokes-cymatics --open`

### checks

| check | result |
|---|---|
| demo-black-hole-lensing | pass: 2/2 gpu-demo 'black-hole-lensing' clean, 2/2 rendered (25.1 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0 |
| demo-fractal-golden-cathedral | FAIL: 1/2 gpu-demo 'fractal-golden-cathedral' clean, 2/2 rendered (60.6 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: demo timeline did not animate (min_orbit_delta=0.4), repaired on attempt 2/2 (attempt 1: JS exception: ReferenceError: TAU is not defined; at camera (demo-fractal-golden-cathedral.direct.scene.html:532:34); at render (demo-) |
| demo-gpu-curl-particles | FAIL: 1/2 gpu-demo 'gpu-curl-particles' clean, 2/2 rendered (55.4 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: ERROR: 0:160: 'gl_PointCoord' : undeclared identifier; ERROR: 0:16) |
| demo-chrome-glass-kinetics | FAIL: 1/2 gpu-demo 'chrome-glass-kinetics' clean, 2/2 rendered (52.2 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: demo timeline did not animate (min_orbit_delta=0.0), repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: ERROR: 0:361: 'envStudio' : no matching overloaded function found) |
| demo-navier-stokes-cymatics | FAIL: 0/2 gpu-demo 'navier-stokes-cymatics' clean, 2/2 rendered (28.2 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: demo timeline did not animate (min_orbit_delta=0.33); thinking: demo timeline did not animate (min_orbit_delta=0.56), repaired on attempt 3/3 (attempt 1: JS exception: TypeError: curlFBO.clear is not a function; at setTime (demo-navier-stokes-cymatics.thinking.scene.html:573:62); at resi) |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-29 01:48 | demo-suite | done |  |  |  |  |
| 2026-12-29 00:00 | torchlight-depths | done |  |  |  |  |
| 2026-12-28 23:07 | voxel-demo94 | done |  |  |  |  |
| 2026-12-28 22:32 | voxel | done |  |  |  |  |
| 2026-12-28 21:58 | logic | done |  |  |  | 100/107 |

## Hy4.1-flash EXL3 3.0bpw dense4 (mul1 + DFly2.1) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `hy41-flash-exl3-3bpw-dense4bpw-m5-ultra-512`: tencent/Hy4.1-flash EXL3 mul1 (3.0 bpw routed experts, 4-bit MLX affine backbone g64 + 4-bit Engram g32 + 5L DFly2.1 drafter TF_HY4_DRAFT_BITS=4 + 27L BF16 SigLIP2 ViT, from official BF16 rev e08355106a42), TensorFold native Metal 4 NAX (--context 131072 --parallel 1 --vision) on one Apple M5 Ultra (512 GB unified, macOS). Engine: TensorFold native, Metal 4 NAX (hy4_flash EXL3 mul1 routed experts + 4-bit MLX affine backbone + DFly2.1 4-bit + vision); served as `Hy4.1-flash-EXL3-3.0bpw-dense4bpw`. Weights: EXL3 3.0bpw + 4-bit dense, 220.3B params. Latest: run `20261229-112908-logic` (2026-12-29 11:29, plan logic, done).

Serving: engine_commit `25f2142880`; binary_sha256 `ea1a199ce72375388bf194d11c462854a13028f0ba460898143bc913ae6be644`; served_model `{"object": "list", "data": [{"id": "Hy4.1-flash-EXL3-3.0bpw-dense4bpw", "object": "model",`; checkpoint `Hy4.1-flash-EXL3-3.0bpw-dense4bpw (3.0bpw mul1 experts + 4-bit MLX affine backbone from te`; chip `Apple M5 Ultra; 549755813888; 471040`

### suite

| check | passed |
|---|---:|
| mmlu | 50/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 95.3 | 16384 | 771.5 | 0.0 | 8.1 | - |
| thinking on | 10/10 (100.0%) | 83.0 | 50176 | 875.1 | 2654.1 | 10.54 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 62.8 | 59.2 | 0.94 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 79.8 | 48.7 | 1.64x | 4/4 | 2.40 tok/rnd (35%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2654 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 50/57 (87.7%, 57 subj x 1); 0 errors, 0 cut, 66.9 tok/s (151s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 101.5 tok/s (123s) |
| prefill | pass: 4722 tokens 1588.8 tok/s (2.972 s), 18614 tokens 1727.5 tok/s (10.775 s), 37124 tokens 1748.3 tok/s (21.234 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21544 tokens; turn1 11768 tok @ 1566.4 tok/s (7.513s), warm cache 88.5% (avg ttft 1.53s), 17.2 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | FAIL: 3/5 tool cases right; failed named (finish length); named/stream (finish length) |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 62.8 tok/s |
| speculative | pass: drafted 79.8 vs plain 48.7 tok/s (1.64x); greedy parity 4/4 exact; engine 2.40 tok/rnd, 35% accept, 30.1 ms/rnd |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-29 11:29 | logic | done |  |  |  | 100/107 |

## Hy4.1-flash EXL3 3.0bpw dense6 (mul1 + DFly2.1) on 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), TP=2 over dual-rail 200 GbE RoCE RDMA, Ubuntu Linux

Target `hy41-flash-exl3-3bpw-dense6bpw-2x-dgx-spark-roce`: tencent/Hy4.1-flash EXL3 mul1 (3.0 bpw routed experts, 6-bit MLX affine backbone g64 packed to SM12.1 FP8G + 6-bit Engram g32 resident RAM + 5L DFly2.1 drafter + 27L BF16 SigLIP2 ViT, from official BF16 rev e08355106a42), TensorFold native CUDA SM12.1 (TP=2 dual-rail 200 GbE RoCE RDMA, --context 131072 --parallel 1 --vision) on 2x NVIDIA DGX Spark (GB10, 128 GB unified each). Engine: TensorFold native, CUDA SM12.1 (hy4_flash EXL3 mul1 expert-parallel + 6-bit affine->FP8G backbone + 6-bit Engram resident RAM + DFly2.1 + TP=2 dual-rail RoCE RDMA + vision); served as `Hy4.1-flash-EXL3-3.0bpw-dense6bpw`. Weights: EXL3 3.0bpw + 6-bit dense, 220.3B params. Recipe: [github.com/cantkow/hy41-flash-exl3-3bpw-2x-dgx-sparks](https://github.com/cantkow/hy41-flash-exl3-3bpw-2x-dgx-sparks). Latest: run `20261229-234136-logic` (2026-12-29 23:41, plan logic, done).

Serving: engine_commit `6da6599eee`; binary_sha256 `7681b9575b537fe9cdef99d251cfd61f44572822c886e37914abb4aaf05406f4`; served_model `{"object": "list", "data": [{"id": "Hy4.1-flash-EXL3-3.0bpw-dense6bpw", "object": "model",`; checkpoint `Hy4.1-flash-EXL3-3.0bpw-dense6bpw (3.0bpw mul1 experts + 6-bit MLX affine backbone from te`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 49/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 60.3 | 16384 | 681.7 | 0.0 | 11.3 | adversarial-pigeonhole |
| thinking on | 10/10 (100.0%) | 47.4 | 50176 | 770.7 | 2250.4 | 16.27 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 50.5 | 64.8 | 1.28 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 43.9 | 31.2 | 1.41x | 4/4 | 2.18 tok/rnd (36%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: adversarial-pigeonhole); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2250 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 49/57 (86.0%, 57 subj x 1); 0 errors, 0 cut, 43.0 tok/s (181s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 62.7 tok/s (182s) |
| prefill | pass: 4722 tokens 1231.0 tok/s (3.836 s), 18602 tokens 1175.0 tok/s (15.831 s), 37180 tokens 911.3 tok/s (40.797 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21573 tokens; turn1 11794 tok @ 787.3 tok/s (14.98s), warm cache 0.0% (avg ttft 23.54s), 136.2 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 50.5 tok/s |
| speculative | pass: drafted 43.9 vs plain 31.2 tok/s (1.41x); greedy parity 4/4 exact; engine 2.18 tok/rnd, 36% accept, 49.6 ms/rnd |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-29 23:41 | logic | done |  |  |  | 99/107 |
| 2026-12-29 14:53 | logic | done |  |  |  | 99/107 |

## Hy4.1-flash EXL3 3.0bpw dense6 (mul1 + DFly2.1) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `hy41-flash-exl3-3bpw-dense6bpw-m5-ultra-512`: tencent/Hy4.1-flash EXL3 mul1 (3.0 bpw routed experts, 6-bit MLX affine backbone g64 + 6-bit Engram g32 + 5L DFly2.1 drafter TF_HY4_DRAFT_BITS=6 + 27L BF16 SigLIP2 ViT, from official BF16 rev e08355106a42), TensorFold native Metal 4 NAX (--context 131072 --parallel 1 --vision) on one Apple M5 Ultra (512 GB unified, macOS). Engine: TensorFold native, Metal 4 NAX (hy4_flash EXL3 mul1 routed experts + 6-bit MLX affine backbone + DFly2.1 6-bit + vision); served as `Hy4.1-flash-EXL3-3.0bpw-dense6bpw`. Weights: EXL3 3.0bpw + 6-bit dense, 220.3B params. Recipe: [github.com/cantkow/hy41-flash-exl3-3bpw-m5-ultra](https://github.com/cantkow/hy41-flash-exl3-3bpw-m5-ultra). Latest: run `20261229-142933-logic` (2026-12-29 14:29, plan logic, done).

Serving: engine_commit `25f2142880`; binary_sha256 `6c5cea4edb3c2bbdb7a3e68f09b2c139f11e6d7e3f0633d25b714490ab9257eb`; served_model `{"object": "list", "data": [{"id": "Hy4.1-flash-EXL3-3.0bpw-dense6bpw", "object": "model",`; checkpoint `Hy4.1-flash-EXL3-3.0bpw-dense6bpw (3.0bpw mul1 experts + 6-bit MLX affine backbone from te`; chip `Apple M5 Ultra; 549755813888; 471040`

### suite

| check | passed |
|---|---:|
| mmlu | 51/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 90.0 | 16384 | 742.8 | 0.0 | 8.26 | - |
| thinking on | 10/10 (100.0%) | 82.5 | 50176 | 772.6 | 2239.5 | 9.37 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 66.7 | 72.2 | 1.08 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 70.1 | 44.9 | 1.56x | 4/4 | 2.23 tok/rnd (39%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2239 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 51/57 (89.5%, 57 subj x 1); 0 errors, 0 cut, 61.7 tok/s (134s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 93.8 tok/s (130s) |
| prefill | pass: 4665 tokens 1461.0 tok/s (3.193 s), 18585 tokens 1569.5 tok/s (11.841 s), 37106 tokens 1588.8 tok/s (23.354 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21564 tokens; turn1 11778 tok @ 1443.9 tok/s (8.157s), warm cache 88.5% (avg ttft 1.63s), 18.6 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 66.7 tok/s |
| speculative | pass: drafted 70.1 vs plain 44.9 tok/s (1.56x); greedy parity 4/4 exact; engine 2.23 tok/rnd, 39% accept, 31.8 ms/rnd |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-29 14:29 | logic | done |  |  |  | 101/107 |

## Hy4.1-flash EXL3 3.0bpw dense8 (mul1 + DFly2.1) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `hy41-flash-exl3-3bpw-dense8bpw-m5-ultra-512`: tencent/Hy4.1-flash EXL3 mul1 (3.0 bpw routed experts, 8-bit MLX affine backbone g64 + 8-bit Engram g32 + 5L DFly2.1 drafter TF_HY4_DRAFT_BITS=8 + 27L BF16 SigLIP2 ViT, from official BF16 rev e08355106a42), TensorFold native Metal 4 NAX (--context 131072 --parallel 1 --vision) on one Apple M5 Ultra (512 GB unified, macOS). Engine: TensorFold native, Metal 4 NAX (hy4_flash EXL3 mul1 routed experts + 8-bit MLX affine backbone + DFly2.1 8-bit + vision); served as `Hy4.1-flash-EXL3-3.0bpw-dense8bpw`. Weights: EXL3 3.0bpw + 8-bit dense, 220.3B params. Latest: run `20261229-111803-logic` (2026-12-29 11:18, plan logic, done).

Serving: engine_commit `25f2142880`; binary_sha256 `ea1a199ce72375388bf194d11c462854a13028f0ba460898143bc913ae6be644`; served_model `{"object": "list", "data": [{"id": "Hy4.1-flash-EXL3-3.0bpw-dense8bpw", "object": "model",`; checkpoint `Hy4.1-flash-EXL3-3.0bpw-dense8bpw (3.0bpw mul1 experts + 8-bit MLX affine backbone from te`; chip `Apple M5 Ultra; 549755813888; 471040`

### suite

| check | passed |
|---|---:|
| mmlu | 51/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 84.5 | 16384 | 678.6 | 0.0 | 8.03 | river-capacity |
| thinking on | 10/10 (100.0%) | 79.0 | 50176 | 748.5 | 2172.3 | 9.48 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 63.8 | 71.8 | 1.13 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 67.9 | 41.8 | 1.62x | 4/4 | 2.28 tok/rnd (38%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: river-capacity); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2172 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 51/57 (89.5%, 57 subj x 1); 0 errors, 0 cut, 58.5 tok/s (128s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 90.1 tok/s (134s) |
| prefill | pass: 4671 tokens 1457.4 tok/s (3.205 s), 18630 tokens 1581.5 tok/s (11.78 s), 37311 tokens 1605.3 tok/s (23.243 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21533 tokens; turn1 11747 tok @ 1435.4 tok/s (8.184s), warm cache 88.5% (avg ttft 1.64s), 18.9 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 63.8 tok/s |
| speculative | pass: drafted 67.9 vs plain 41.8 tok/s (1.62x); greedy parity 4/4 exact; engine 2.28 tok/rnd, 38% accept, 33.6 ms/rnd |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-29 11:18 | logic | done |  |  |  | 101/107 |

## Hy4.1-flash EXL3 3.0bpw (mul1 + DFly2.1) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `hy41-flash-exl3-3bpw-m5-ultra-512`: tencent/Hy4.1-flash EXL3 mul1 (3.0 bpw routed experts, lossless BF16 backbone + 4x BF16 Engram NVMe + 5L DFly2.1 built-in drafter + 27L SigLIP2 ViT, from official BF16 rev e08355106a42), TensorFold native Metal 4 NAX (--context 131072 --parallel 1 --vision) on one Apple M5 Ultra (512 GB unified, macOS). Engine: TensorFold native, Metal 4 NAX (hy4_flash EXL3 mul1 routed experts + BF16 backbone + DFly2.1 + vision); served as `Hy4.1-flash-EXL3-3.0bpw`. Weights: EXL3 3.0bpw (BF16 dense), 220.3B params. Latest: run `20261229-012923-demo-suite` (2026-12-29 01:29, plan demo-suite, done).

Serving: engine_commit `25f2142880`; binary_sha256 `ea1a199ce72375388bf194d11c462854a13028f0ba460898143bc913ae6be644`; served_model `{"object": "list", "data": [{"id": "Hy4.1-flash-EXL3-3.0bpw", "object": "model", "created"`; checkpoint `Hy4.1-flash-EXL3-3.0bpw (mul1 routed experts from tencent/Hy4.1-flash@e08355106a4203e212bc`; chip `Apple M5 Ultra; 549755813888; 471040`

### gpu demos

| demo | category | mode | status | themes | shader errors | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---:|
| Event Horizon: Relativistic Black Hole | Relativistic Raytracing | both | PASS | 6/6 | 0 | 18.4 | 40.6 |
| Aurelia: Infinite Fractal Cathedral | SDF Fractal Raymarching | both | FAIL | 6/6 | 0 | 17.9 | 47.4 |
| Aether Drift: 100K GPU Curl-Noise Particles | GPGPU Particle Simulation | both | FAIL | 6/6 | 0 | 1.5 | 47.5 |
| Mercuria '94: Liquid Chrome & Prismatic Glass | PBR Raytraced Reflections & Dispersion | both | FAIL | 6/6 | 0 | 0.0 | 47.3 |
| Chroma Fluid: GPU Navier-Stokes & Cymatics | GPU PDE Fluid Dynamics | both | PASS | 6/6 | 0 | 34.8 | 42.3 |

![Event Horizon: Relativistic Black Hole](stats/demos/hy41-flash-exl3-3bpw-m5-ultra-512/black-hole-lensing.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/hy41-flash-exl3-3bpw-m5-ultra-512/black-hole-lensing.scene.html) · [local demo html](stats/demos/hy41-flash-exl3-3bpw-m5-ultra-512/black-hole-lensing.scene.html) · [8-frame storyboard](stats/demos/hy41-flash-exl3-3bpw-m5-ultra-512/black-hole-lensing.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene black-hole-lensing --open`

![Aurelia: Infinite Fractal Cathedral](stats/demos/hy41-flash-exl3-3bpw-m5-ultra-512/fractal-golden-cathedral.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/hy41-flash-exl3-3bpw-m5-ultra-512/fractal-golden-cathedral.scene.html) · [local demo html](stats/demos/hy41-flash-exl3-3bpw-m5-ultra-512/fractal-golden-cathedral.scene.html) · [8-frame storyboard](stats/demos/hy41-flash-exl3-3bpw-m5-ultra-512/fractal-golden-cathedral.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene fractal-golden-cathedral --open`

![Aether Drift: 100K GPU Curl-Noise Particles](stats/demos/hy41-flash-exl3-3bpw-m5-ultra-512/gpu-curl-particles.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/hy41-flash-exl3-3bpw-m5-ultra-512/gpu-curl-particles.scene.html) · [local demo html](stats/demos/hy41-flash-exl3-3bpw-m5-ultra-512/gpu-curl-particles.scene.html) · [8-frame storyboard](stats/demos/hy41-flash-exl3-3bpw-m5-ultra-512/gpu-curl-particles.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene gpu-curl-particles --open`

![Mercuria '94: Liquid Chrome & Prismatic Glass](stats/demos/hy41-flash-exl3-3bpw-m5-ultra-512/chrome-glass-kinetics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/hy41-flash-exl3-3bpw-m5-ultra-512/chrome-glass-kinetics.scene.html) · [local demo html](stats/demos/hy41-flash-exl3-3bpw-m5-ultra-512/chrome-glass-kinetics.scene.html) · [8-frame storyboard](stats/demos/hy41-flash-exl3-3bpw-m5-ultra-512/chrome-glass-kinetics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene chrome-glass-kinetics --open`

![Chroma Fluid: GPU Navier-Stokes & Cymatics](stats/demos/hy41-flash-exl3-3bpw-m5-ultra-512/navier-stokes-cymatics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/hy41-flash-exl3-3bpw-m5-ultra-512/navier-stokes-cymatics.scene.html) · [local demo html](stats/demos/hy41-flash-exl3-3bpw-m5-ultra-512/navier-stokes-cymatics.scene.html) · [8-frame storyboard](stats/demos/hy41-flash-exl3-3bpw-m5-ultra-512/navier-stokes-cymatics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene navier-stokes-cymatics --open`

### checks

| check | result |
|---|---|
| demo-black-hole-lensing | pass: 2/2 gpu-demo 'black-hole-lensing' clean, 2/2 rendered (40.6 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0 |
| demo-fractal-golden-cathedral | FAIL: 1/2 gpu-demo 'fractal-golden-cathedral' clean, 2/2 rendered (47.4 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: repaired on attempt 3/3 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: FBO incomplete; at makeFBO (demo-fractal-golden-cathedral.dire) |
| demo-gpu-curl-particles | FAIL: 0/2 gpu-demo 'gpu-curl-particles' clean, 2/2 rendered (47.5 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: floor.vs: ERROR: 0:6: '*' : wrong operand types - no operation '*); thinking: demo timeline did not animate (min_orbit_delta=1.53) |
| demo-chrome-glass-kinetics | FAIL: 0/2 gpu-demo 'chrome-glass-kinetics' clean, 2/2 rendered (47.3 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: demo timeline did not animate (min_orbit_delta=0.0), repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: ERROR: 0:106: 'assign' : cannot convert from 'highp 2X2 matrix of); thinking: repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: ERROR: Recursive function call in the following call chain: trace) |
| demo-navier-stokes-cymatics | pass: 2/2 gpu-demo 'navier-stokes-cymatics' clean, 2/2 rendered (42.3 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0 |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-29 01:29 | demo-suite | done |  |  |  |  |
| 2026-12-29 00:12 | torchlight-depths | done |  |  |  |  |
| 2026-12-28 23:29 | voxel-demo94 | done |  |  |  |  |
| 2026-12-28 23:06 | voxel | done |  |  |  |  |
| 2026-12-28 22:49 | logic | done |  |  |  | 101/107 |

## Hy4.1-flash FITQ 2.0 2.5bpw dense4 (fq2p5 + DFly2.1, 1x Spark) on 1x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified), Ubuntu Linux

Target `hy41-flash-fitq2-2p5bpw-dense4bpw-1x-dgx-spark`: tencent/Hy4.1-flash FITQ 2.0 fq2p5 (2.5 bpw routed experts, 4-bit MLX affine backbone g64 packed to SM12.1 FP8G + 4-bit Engram g32 resident RAM + 5L DFly2.1 drafter + 27L BF16 SigLIP2 ViT, from official BF16 rev e08355106a42), TensorFold native CUDA SM12.1 (single-node TP=1, --context 131072 --parallel 1 --vision) on 1x NVIDIA DGX Spark (GB10, 128 GB unified). Engine: TensorFold native, CUDA SM12.1 (hy4_flash FITQ 2.0 fq2p5 2.5bpw + 4-bit affine->FP8G backbone + 4-bit Engram resident RAM + DFly2.1 + single-GPU TP=1 + vision); served as `Hy4.1-flash-FITQ2-2.5bpw-dense4bpw`. Weights: FITQ 2.0 2.5bpw + 4-bit dense, 220.3B params, 86.8 GiB weights (49.88 GiB backbone/MoE/ViT/DFly2.1 + 36.88 GiB resident 4-bit Engram). Recipe: [github.com/cantkow/hy41-flash-fitq2-2p5bpw-dgx-spark](https://github.com/cantkow/hy41-flash-fitq2-2p5bpw-dgx-spark). Latest: run `20261230-004150-logic` (2026-12-30 00:41, plan logic, done).

Serving: engine_commit `6da6599eee`; binary_sha256 `7681b9575b537fe9cdef99d251cfd61f44572822c886e37914abb4aaf05406f4`; served_model `{"object": "list", "data": [{"id": "Hy4.1-flash-FITQ2-2.5bpw-dense4bpw", "object": "model"`; checkpoint `Hy4.1-flash-FITQ2-2.5bpw-dense4bpw (2.5bpw fq2p5 experts + 4-bit MLX affine backbone/Engra`; gpu_rank0 `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 50/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 32.3 | 16384 | 688.6 | 0.0 | 21.29 | - |
| thinking on | 10/10 (100.0%) | 31.2 | 50176 | 1006.7 | 3191.6 | 32.22 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 23.6 | 51.5 | 2.18 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 31.7 | 21.4 | 1.48x | 4/4 | 2.30 tok/rnd (39%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 3191 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 50/57 (87.7%, 57 subj x 1); 0 errors, 0 cut, 25.9 tok/s (331s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 36.1 tok/s (336s) |
| prefill | pass: 4700 tokens 208.7 tok/s (22.52 s), 18661 tokens 206.5 tok/s (90.361 s), 37220 tokens 208.0 tok/s (178.97 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21565 tokens; turn1 11771 tok @ 201.0 tok/s (58.571s), warm cache 0.0% (avg ttft 86.81s), 496.9 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 23.6 tok/s |
| speculative | pass: drafted 31.7 vs plain 21.4 tok/s (1.48x); greedy parity 4/4 exact; engine 2.30 tok/rnd, 39% accept, 72.4 ms/rnd |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-30 00:41 | logic | done |  |  |  | 100/107 |

## Hy4.1-flash FITQ 2.0 2.5bpw dense4 (fq2p5 + DFly2.1, 2x Spark) on 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), TP=2 over dual-rail 200 GbE RoCE RDMA, Ubuntu Linux

Target `hy41-flash-fitq2-2p5bpw-dense4bpw-2x-dgx-spark-roce`: tencent/Hy4.1-flash FITQ 2.0 fq2p5 (2.5 bpw routed experts, 4-bit MLX affine backbone g64 packed to SM12.1 FP8G + 4-bit Engram g32 resident RAM + 5L DFly2.1 drafter + 27L BF16 SigLIP2 ViT, from official BF16 rev e08355106a42), TensorFold native CUDA SM12.1 (TP=2 dual-rail 200 GbE RoCE RDMA, --context 131072 --parallel 1 --vision) on 2x NVIDIA DGX Spark (GB10, 128 GB unified each). Engine: TensorFold native, CUDA SM12.1 (hy4_flash FITQ 2.0 fq2p5 2.5bpw expert-parallel + 4-bit affine->FP8G backbone + 4-bit Engram resident RAM + DFly2.1 + TP=2 dual-rail RoCE RDMA + vision); served as `Hy4.1-flash-FITQ2-2.5bpw-dense4bpw`. Weights: FITQ 2.0 2.5bpw + 4-bit dense, 220.3B params, 86.8 GiB weights (49.88 GiB backbone/MoE/ViT/DFly2.1 + 36.88 GiB resident 4-bit Engram). Recipe: [github.com/cantkow/hy41-flash-fitq2-2p5bpw-dgx-spark](https://github.com/cantkow/hy41-flash-fitq2-2p5bpw-dgx-spark). Latest: run `20261230-012547-logic` (2026-12-30 01:25, plan logic, done).

Serving: engine_commit `6da6599eee`; binary_sha256 `7681b9575b537fe9cdef99d251cfd61f44572822c886e37914abb4aaf05406f4`; served_model `{"object": "list", "data": [{"id": "Hy4.1-flash-FITQ2-2.5bpw-dense4bpw", "object": "model"`; checkpoint `Hy4.1-flash-FITQ2-2.5bpw-dense4bpw (2.5bpw fq2p5 experts + 4-bit MLX affine backbone/Engra`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 50/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 56.6 | 16384 | 769.8 | 0.0 | 13.59 | - |
| thinking on | 10/10 (100.0%) | 46.4 | 50176 | 1136.0 | 3499.1 | 24.49 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 19.2 | 49.3 | 2.57 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 50.0 | 32.4 | 1.54x | 4/4 | 2.34 tok/rnd (40%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 3499 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 50/57 (87.7%, 57 subj x 1); 0 errors, 0 cut, 37.9 tok/s (209s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 47.0 tok/s (262s) |
| prefill | pass: 4716 tokens 351.8 tok/s (13.404 s), 18645 tokens 357.6 tok/s (52.143 s), 37306 tokens 328.4 tok/s (113.592 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21513 tokens; turn1 11745 tok @ 334.6 tok/s (35.1s), warm cache 0.0% (avg ttft 63.98s), 358.7 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 19.2 tok/s |
| speculative | pass: drafted 50.0 vs plain 32.4 tok/s (1.54x); greedy parity 4/4 exact; engine 2.34 tok/rnd, 40% accept, 46.9 ms/rnd |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-30 01:25 | logic | done |  |  |  | 100/107 |

## Hy4.1-flash FITQ 2.0 2.5bpw dense4 (fq2p5 + DFly2.1, 256 GB M5 Ultra) on 1x Apple M5 Ultra (256 GB unified), macOS

Target `hy41-flash-fitq2-2p5bpw-dense4bpw-m5-ultra-256`: tencent/Hy4.1-flash FITQ 2.0 fq2p5 (2.5 bpw routed experts, 4-bit MLX affine backbone g64 + 4-bit Engram g32 + 5L DFly2.1 drafter TF_HY4_DRAFT_BITS=4 + 27L BF16 SigLIP2 ViT, from official BF16 rev e08355106a42), TensorFold native Metal 4 NAX (--context 131072 --parallel 1 --vision) on one Apple M5 Ultra (256 GB unified, macOS). Engine: TensorFold native, Metal 4 NAX (hy4_flash FITQ 2.0 fq2p5 2.5bpw routed experts + 4-bit MLX affine backbone + DFly2.1 4-bit + vision); served as `Hy4.1-flash-FITQ2-2.5bpw-dense4bpw`. Weights: FITQ 2.0 2.5bpw + 4-bit dense, 220.3B params, 86.8 GiB weights (49.88 GiB backbone/MoE/ViT/DFly2.1 + 36.88 GiB resident 4-bit Engram). Recipe: [github.com/cantkow/hy41-flash-fitq2-2p5bpw-m5-ultra](https://github.com/cantkow/hy41-flash-fitq2-2p5bpw-m5-ultra). Latest: run `20261230-015315-logic` (2026-12-30 01:53, plan logic, done).

Serving: engine_commit `6da6599eee`; binary_sha256 `5cfae5d9d44c55f5ebbdc015787e12a3959b72d3ab15696a17cdd93c46ff1191`; served_model `{"object": "list", "data": [{"id": "Hy4.1-flash-FITQ2-2.5bpw-dense4bpw", "object": "model"`; checkpoint `Hy4.1-flash-FITQ2-2.5bpw-dense4bpw (2.5bpw fq2p5 experts + 4-bit MLX affine backbone/Engra`; chip `Apple M5 Ultra; 274877906944; 235520`

### suite

| check | passed |
|---|---:|
| mmlu | 51/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 94.1 | 16384 | 867.7 | 0.0 | 9.22 | - |
| thinking on | 10/10 (100.0%) | 83.5 | 50176 | 1012.4 | 3216.3 | 12.12 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 63.6 | 54.8 | 0.86 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 85.9 | 54.3 | 1.58x | 4/4 | 2.35 tok/rnd (44%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 3216 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 51/57 (89.5%, 57 subj x 1); 0 errors, 0 cut, 68.1 tok/s (122s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 99.9 tok/s (126s) |
| prefill | pass: 4650 tokens 1287.0 tok/s (3.613 s), 18665 tokens 1394.7 tok/s (13.383 s), 37206 tokens 1397.5 tok/s (26.624 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21583 tokens; turn1 11789 tok @ 1388.6 tok/s (8.49s), warm cache 88.5% (avg ttft 1.59s), 18.3 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 63.6 tok/s |
| speculative | pass: drafted 85.9 vs plain 54.3 tok/s (1.58x); greedy parity 4/4 exact; engine 2.35 tok/rnd, 44% accept, 27.4 ms/rnd |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-30 01:53 | logic | done |  |  |  | 101/107 |

## Hy4.1-flash FITQ 2.0 3.0bpw (fq3) on 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), TP=2 over dual-rail 200 GbE RoCE RDMA, Ubuntu Linux

Target `hy41-flash-fitq2-3bpw-2x-dgx-spark-roce`: tencent/Hy4.1-flash FITQ 2.0 fq3 (3.0 bpw routed experts, lossless BF16 backbone + 4x BF16 Engram O_DIRECT + 27L SigLIP2 ViT, from official BF16 rev e08355106a42), TensorFold native CUDA SM12.1 (TP=2 dual-rail 200 GbE RoCE RDMA, --context 131072 --parallel 1 --vision) on 2x NVIDIA DGX Spark (GB10, 128 GB unified each). Engine: TensorFold native, CUDA SM12.1 (hy4_flash FITQ 2.0 fq3 expert-parallel + BF16 backbone + O_DIRECT Engram + TP=2 dual-rail RoCE RDMA + vision); served as `Hy4.1-flash-FITQ2-3.0bpw`. Weights: FITQ 2.0 3.0bpw (BF16 dense), 220.3B params. Latest: run `20261228-154306-demo-suite` (2026-12-28 15:43, plan demo-suite, done).

Serving: engine_commit `25f2142880`; binary_sha256 `40b145cb4f0d4f1848501d26550ae8f21a440d3013e72063d0f14aaa255ecbb9`; served_model `{"object": "list", "data": [{"id": "Hy4.1-flash-FITQ2-3.0bpw", "object": "model", "created`; checkpoint `Hy4.1-flash-FITQ2-3.0bpw (fq3 routed experts from tencent/Hy4.1-flash@e08355106a4203e212bc`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### gpu demos

| demo | category | mode | status | themes | shader errors | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---:|
| Event Horizon: Relativistic Black Hole | Relativistic Raytracing | both | PASS | 6/6 | 0 | 17.0 | 24.4 |
| Aurelia: Infinite Fractal Cathedral | SDF Fractal Raymarching | both | FAIL | 6/6 | 0 | 28.4 | 25.5 |
| Aether Drift: 100K GPU Curl-Noise Particles | GPGPU Particle Simulation | both | FAIL | 6/6 | 0 | 9.9 | 26.2 |
| Mercuria '94: Liquid Chrome & Prismatic Glass | PBR Raytraced Reflections & Dispersion | both | FAIL | 6/6 | 0 | 37.2 | 47.5 |
| Chroma Fluid: GPU Navier-Stokes & Cymatics | GPU PDE Fluid Dynamics | both | FAIL | 6/6 | 0 | 0.0 | 47.7 |

![Event Horizon: Relativistic Black Hole](stats/demos/hy41-flash-fitq2-3bpw-2x-dgx-spark-roce/black-hole-lensing.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/hy41-flash-fitq2-3bpw-2x-dgx-spark-roce/black-hole-lensing.scene.html) · [local demo html](stats/demos/hy41-flash-fitq2-3bpw-2x-dgx-spark-roce/black-hole-lensing.scene.html) · [8-frame storyboard](stats/demos/hy41-flash-fitq2-3bpw-2x-dgx-spark-roce/black-hole-lensing.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene black-hole-lensing --open`

![Aurelia: Infinite Fractal Cathedral](stats/demos/hy41-flash-fitq2-3bpw-2x-dgx-spark-roce/fractal-golden-cathedral.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/hy41-flash-fitq2-3bpw-2x-dgx-spark-roce/fractal-golden-cathedral.scene.html) · [local demo html](stats/demos/hy41-flash-fitq2-3bpw-2x-dgx-spark-roce/fractal-golden-cathedral.scene.html) · [8-frame storyboard](stats/demos/hy41-flash-fitq2-3bpw-2x-dgx-spark-roce/fractal-golden-cathedral.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene fractal-golden-cathedral --open`

![Aether Drift: 100K GPU Curl-Noise Particles](stats/demos/hy41-flash-fitq2-3bpw-2x-dgx-spark-roce/gpu-curl-particles.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/hy41-flash-fitq2-3bpw-2x-dgx-spark-roce/gpu-curl-particles.scene.html) · [local demo html](stats/demos/hy41-flash-fitq2-3bpw-2x-dgx-spark-roce/gpu-curl-particles.scene.html) · [8-frame storyboard](stats/demos/hy41-flash-fitq2-3bpw-2x-dgx-spark-roce/gpu-curl-particles.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene gpu-curl-particles --open`

![Mercuria '94: Liquid Chrome & Prismatic Glass](stats/demos/hy41-flash-fitq2-3bpw-2x-dgx-spark-roce/chrome-glass-kinetics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/hy41-flash-fitq2-3bpw-2x-dgx-spark-roce/chrome-glass-kinetics.scene.html) · [local demo html](stats/demos/hy41-flash-fitq2-3bpw-2x-dgx-spark-roce/chrome-glass-kinetics.scene.html) · [8-frame storyboard](stats/demos/hy41-flash-fitq2-3bpw-2x-dgx-spark-roce/chrome-glass-kinetics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene chrome-glass-kinetics --open`

![Chroma Fluid: GPU Navier-Stokes & Cymatics](stats/demos/hy41-flash-fitq2-3bpw-2x-dgx-spark-roce/navier-stokes-cymatics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/hy41-flash-fitq2-3bpw-2x-dgx-spark-roce/navier-stokes-cymatics.scene.html) · [local demo html](stats/demos/hy41-flash-fitq2-3bpw-2x-dgx-spark-roce/navier-stokes-cymatics.scene.html) · [8-frame storyboard](stats/demos/hy41-flash-fitq2-3bpw-2x-dgx-spark-roce/navier-stokes-cymatics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene navier-stokes-cymatics --open`

### checks

| check | result |
|---|---|
| demo-black-hole-lensing | pass: 2/2 gpu-demo 'black-hole-lensing' clean, 2/2 rendered (24.4 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0 |
| demo-fractal-golden-cathedral | FAIL: 1/2 gpu-demo 'fractal-golden-cathedral' clean, 1/2 rendered (25.5 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: ERROR: 0:70: 'constructor' : too many arguments; ERROR: 0:89: '*' : wrong operand types - no operation '*' exists that takes a left-hand operand of type 'highp 2X2 matrix of float' and a right operand of type 'highp 3-component vector) |
| demo-gpu-curl-particles | FAIL: 1/2 gpu-demo 'gpu-curl-particles' clean, 1/2 rendered (26.2 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: shader compile; at compile (demo-gpu-curl-particles.direct.scene.html:51:11); at program (demo-gpu-curl-particles.direct.scene.html:57:22); at demo-gpu-curl-particles.direct.scene.html:422:15; at demo-gpu-curl-particles.d) |
| demo-chrome-glass-kinetics | FAIL: 1/2 gpu-demo 'chrome-glass-kinetics' clean, 2/2 rendered (47.5 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: Shader compile failed: ERROR: 0:450: '*' : wrong operand types - ) |
| demo-navier-stokes-cymatics | FAIL: 0/2 gpu-demo 'navier-stokes-cymatics' clean, 2/2 rendered (47.7 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: repaired on attempt 2/2 (attempt 1: JS exception: TypeError: Failed to execute 'deleteTexture' on 'WebGL2RenderingContext': parameter 1 is not of type 'WebGLTexture'.; at al); thinking: demo timeline did not animate (min_orbit_delta=0.0) |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-28 15:43 | demo-suite | done |  |  |  |  |
| 2026-12-28 14:47 | torchlight-depths | done |  |  |  |  |
| 2026-12-28 13:53 | voxel-demo94 | done |  |  |  |  |
| 2026-12-28 13:17 | voxel | done |  |  |  |  |
| 2026-12-28 12:34 | logic | done |  |  |  | 100/107 |

## Hy4.1-flash FITQ 2.0 3.0bpw dense6 (fq3 + DFly2.1) on 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), TP=2 over dual-rail 200 GbE RoCE RDMA, Ubuntu Linux

Target `hy41-flash-fitq2-3bpw-dense6bpw-2x-dgx-spark-roce`: tencent/Hy4.1-flash FITQ 2.0 fq3 (3.0 bpw routed experts, 6-bit MLX affine backbone g64 packed to SM12.1 FP8G + 6-bit Engram g32 resident RAM + 5L DFly2.1 drafter + 27L BF16 SigLIP2 ViT, from official BF16 rev e08355106a42), TensorFold native CUDA SM12.1 (TP=2 dual-rail 200 GbE RoCE RDMA, --context 131072 --parallel 1 --vision) on 2x NVIDIA DGX Spark (GB10, 128 GB unified each). Engine: TensorFold native, CUDA SM12.1 (hy4_flash FITQ 2.0 fq3 expert-parallel + 6-bit affine->FP8G backbone + 6-bit Engram resident RAM + DFly2.1 + TP=2 dual-rail RoCE RDMA + vision); served as `Hy4.1-flash-FITQ2-3.0bpw-dense6bpw`. Weights: FITQ 2.0 3.0bpw + 6-bit dense, 220.3B params. Recipe: [github.com/cantkow/hy41-flash-fitq2-3bpw-2x-dgx-sparks](https://github.com/cantkow/hy41-flash-fitq2-3bpw-2x-dgx-sparks). Latest: run `20261230-000251-logic` (2026-12-30 00:02, plan logic, done).

Serving: engine_commit `6da6599eee`; binary_sha256 `7681b9575b537fe9cdef99d251cfd61f44572822c886e37914abb4aaf05406f4`; served_model `{"object": "list", "data": [{"id": "Hy4.1-flash-FITQ2-3.0bpw-dense6bpw", "object": "model"`; checkpoint `Hy4.1-flash-FITQ2-3.0bpw-dense6bpw (3.0bpw fq3 experts + 6-bit MLX affine backbone from te`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 49/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 8/10 (80.0%) | 43.0 | 16384 | 668.3 | 0.0 | 15.53 | river-capacity, adversarial-pigeonhole |
| thinking on | 10/10 (100.0%) | 50.1 | 50176 | 761.8 | 2304.4 | 15.2 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 39.8 | 73.8 | 1.86 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 45.0 | 30.5 | 1.48x | 4/4 | 2.31 tok/rnd (37%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 8/10 right (missed: river-capacity, adversarial-pigeonhole); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2304 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 49/57 (86.0%, 57 subj x 1); 0 errors, 0 cut, 37.0 tok/s (186s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 54.3 tok/s (211s) |
| prefill | pass: 4693 tokens 349.3 tok/s (13.435 s), 18714 tokens 275.0 tok/s (68.046 s), 37169 tokens 291.4 tok/s (127.539 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21562 tokens; turn1 11774 tok @ 305.9 tok/s (38.486s), warm cache 0.0% (avg ttft 53.71s), 310.8 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 39.8 tok/s |
| speculative | pass: drafted 45.0 vs plain 30.5 tok/s (1.48x); greedy parity 4/4 exact; engine 2.31 tok/rnd, 37% accept, 51.4 ms/rnd |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-30 00:02 | logic | done |  |  |  | 99/107 |
| 2026-12-29 15:30 | logic | done |  |  |  | 99/107 |

## Hy4.1-flash FITQ 2.0 3.0bpw dense6 (fq3 + DFly2.1) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `hy41-flash-fitq2-3bpw-dense6bpw-m5-ultra-512`: tencent/Hy4.1-flash FITQ 2.0 fq3 (3.0 bpw routed experts, 6-bit MLX affine backbone g64 + 6-bit Engram g32 + 5L DFly2.1 drafter TF_HY4_DRAFT_BITS=6 + 27L BF16 SigLIP2 ViT, from official BF16 rev e08355106a42), TensorFold native Metal 4 NAX (--context 131072 --parallel 1 --vision) on one Apple M5 Ultra (512 GB unified, macOS). Engine: TensorFold native, Metal 4 NAX (hy4_flash FITQ 2.0 fq3 routed experts + 6-bit MLX affine backbone + DFly2.1 6-bit + vision); served as `Hy4.1-flash-FITQ2-3.0bpw-dense6bpw`. Weights: FITQ 2.0 3.0bpw + 6-bit dense, 220.3B params. Recipe: [github.com/cantkow/hy41-flash-fitq2-3bpw-m5-ultra](https://github.com/cantkow/hy41-flash-fitq2-3bpw-m5-ultra). Latest: run `20261229-141919-logic` (2026-12-29 14:19, plan logic, done).

Serving: engine_commit `25f2142880`; binary_sha256 `6c5cea4edb3c2bbdb7a3e68f09b2c139f11e6d7e3f0633d25b714490ab9257eb`; served_model `{"object": "list", "data": [{"id": "Hy4.1-flash-FITQ2-3.0bpw-dense6bpw", "object": "model"`; checkpoint `Hy4.1-flash-FITQ2-3.0bpw-dense6bpw (3.0bpw fq3 experts + 6-bit MLX affine backbone from te`; chip `Apple M5 Ultra; 549755813888; 471040`

### suite

| check | passed |
|---|---:|
| mmlu | 50/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 98.6 | 16384 | 700.2 | 0.0 | 7.1 | - |
| thinking on | 10/10 (100.0%) | 89.2 | 50176 | 765.7 | 2286.2 | 8.59 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 71.2 | 78.3 | 1.1 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 81.4 | 51.1 | 1.59x | 4/4 | 2.32 tok/rnd (38%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2286 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 50/57 (87.7%, 57 subj x 1); 0 errors, 0 cut, 67.9 tok/s (98s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 101.7 tok/s (114s) |
| prefill | pass: 4672 tokens 1276.5 tok/s (3.66 s), 18726 tokens 1357.9 tok/s (13.79 s), 37152 tokens 1368.4 tok/s (27.149 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21554 tokens; turn1 11778 tok @ 1351.5 tok/s (8.715s), warm cache 88.5% (avg ttft 1.71s), 19.2 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 71.2 tok/s |
| speculative | pass: drafted 81.4 vs plain 51.1 tok/s (1.59x); greedy parity 4/4 exact; engine 2.32 tok/rnd, 38% accept, 28.5 ms/rnd |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-29 14:19 | logic | done |  |  |  | 100/107 |

## Hy4.1-flash FITQ 2.0 3.0bpw (fq3 + DFly2.1) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `hy41-flash-fitq2-3bpw-m5-ultra-512`: tencent/Hy4.1-flash FITQ 2.0 fq3 (3.0 bpw routed experts, lossless BF16 backbone + 4x BF16 Engram NVMe + 5L DFly2.1 built-in drafter + 27L SigLIP2 ViT, from official BF16 rev e08355106a42), TensorFold native Metal 4 NAX (--context 131072 --parallel 1 --vision) on one Apple M5 Ultra (512 GB unified, macOS). Engine: TensorFold native, Metal 4 NAX (hy4_flash FITQ 2.0 fq3 routed experts + BF16 backbone + DFly2.1 + vision); served as `Hy4.1-flash-FITQ2-3.0bpw`. Weights: FITQ 2.0 3.0bpw (BF16 dense), 220.3B params. Latest: run `20261228-073447-demo-suite` (2026-12-28 07:34, plan demo-suite, done).

Serving: engine_commit `25f2142880`; binary_sha256 `ea1a199ce72375388bf194d11c462854a13028f0ba460898143bc913ae6be644`; served_model `{"object": "list", "data": [{"id": "Hy4.1-flash-FITQ2-3.0bpw", "object": "model", "created`; checkpoint `Hy4.1-flash-FITQ2-3.0bpw (fq3 routed experts from tencent/Hy4.1-flash@e08355106a4203e212bc`; chip `Apple M5 Ultra; 549755813888; 491520`

### gpu demos

| demo | category | mode | status | themes | shader errors | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---:|
| Event Horizon: Relativistic Black Hole | Relativistic Raytracing | both | PASS | 6/6 | 0 | 11.7 | 42.5 |
| Aurelia: Infinite Fractal Cathedral | SDF Fractal Raymarching | both | FAIL | 6/6 | 0 | 26.7 | 48.7 |
| Aether Drift: 100K GPU Curl-Noise Particles | GPGPU Particle Simulation | both | PASS | 6/6 | 0 | 5.1 | 43.5 |
| Mercuria '94: Liquid Chrome & Prismatic Glass | PBR Raytraced Reflections & Dispersion | both | FAIL | 6/6 | 0 | 49.6 | 42.4 |
| Chroma Fluid: GPU Navier-Stokes & Cymatics | GPU PDE Fluid Dynamics | both | FAIL | 6/6 | 0 | 35.9 | 43.9 |

![Event Horizon: Relativistic Black Hole](stats/demos/hy41-flash-fitq2-3bpw-m5-ultra-512/black-hole-lensing.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/hy41-flash-fitq2-3bpw-m5-ultra-512/black-hole-lensing.scene.html) · [local demo html](stats/demos/hy41-flash-fitq2-3bpw-m5-ultra-512/black-hole-lensing.scene.html) · [8-frame storyboard](stats/demos/hy41-flash-fitq2-3bpw-m5-ultra-512/black-hole-lensing.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene black-hole-lensing --open`

![Aurelia: Infinite Fractal Cathedral](stats/demos/hy41-flash-fitq2-3bpw-m5-ultra-512/fractal-golden-cathedral.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/hy41-flash-fitq2-3bpw-m5-ultra-512/fractal-golden-cathedral.scene.html) · [local demo html](stats/demos/hy41-flash-fitq2-3bpw-m5-ultra-512/fractal-golden-cathedral.scene.html) · [8-frame storyboard](stats/demos/hy41-flash-fitq2-3bpw-m5-ultra-512/fractal-golden-cathedral.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene fractal-golden-cathedral --open`

![Aether Drift: 100K GPU Curl-Noise Particles](stats/demos/hy41-flash-fitq2-3bpw-m5-ultra-512/gpu-curl-particles.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/hy41-flash-fitq2-3bpw-m5-ultra-512/gpu-curl-particles.scene.html) · [local demo html](stats/demos/hy41-flash-fitq2-3bpw-m5-ultra-512/gpu-curl-particles.scene.html) · [8-frame storyboard](stats/demos/hy41-flash-fitq2-3bpw-m5-ultra-512/gpu-curl-particles.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene gpu-curl-particles --open`

![Mercuria '94: Liquid Chrome & Prismatic Glass](stats/demos/hy41-flash-fitq2-3bpw-m5-ultra-512/chrome-glass-kinetics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/hy41-flash-fitq2-3bpw-m5-ultra-512/chrome-glass-kinetics.scene.html) · [local demo html](stats/demos/hy41-flash-fitq2-3bpw-m5-ultra-512/chrome-glass-kinetics.scene.html) · [8-frame storyboard](stats/demos/hy41-flash-fitq2-3bpw-m5-ultra-512/chrome-glass-kinetics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene chrome-glass-kinetics --open`

![Chroma Fluid: GPU Navier-Stokes & Cymatics](stats/demos/hy41-flash-fitq2-3bpw-m5-ultra-512/navier-stokes-cymatics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/hy41-flash-fitq2-3bpw-m5-ultra-512/navier-stokes-cymatics.scene.html) · [local demo html](stats/demos/hy41-flash-fitq2-3bpw-m5-ultra-512/navier-stokes-cymatics.scene.html) · [8-frame storyboard](stats/demos/hy41-flash-fitq2-3bpw-m5-ultra-512/navier-stokes-cymatics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene navier-stokes-cymatics --open`

### checks

| check | result |
|---|---|
| demo-black-hole-lensing | pass: 2/2 gpu-demo 'black-hole-lensing' clean, 2/2 rendered (42.5 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0 |
| demo-fractal-golden-cathedral | FAIL: 0/2 gpu-demo 'fractal-golden-cathedral' clean, 1/2 rendered (48.7 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: repaired on attempt 3/3 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: ERROR: 0:143: 'min' : no matching overloaded function found; ERROR); thinking: think-tag leak in content, HTML scene too short (24 non-empty lines), missing <html> / <!DOCTYPE html> wrapper, missing <script> block, missing Three.js or WebGL renderer setup, missing 3D voxel/mesh geometry or WebGL shader renderer, missing procedural pixel/canvas textures, missing 3D orbital rotation or timeline choreography logic |
| demo-gpu-curl-particles | pass: 2/2 gpu-demo 'gpu-curl-particles' clean, 2/2 rendered (43.5 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0 |
| demo-chrome-glass-kinetics | FAIL: 1/2 gpu-demo 'chrome-glass-kinetics' clean, 2/2 rendered (42.4 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: demo timeline did not animate (min_orbit_delta=0.16) |
| demo-navier-stokes-cymatics | FAIL: 1/2 gpu-demo 'navier-stokes-cymatics' clean, 2/2 rendered (43.9 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: demo timeline did not animate (min_orbit_delta=0.0) |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-28 07:34 | demo-suite | done |  |  |  |  |
| 2026-12-28 06:44 | torchlight-depths | done |  |  |  |  |
| 2026-12-28 06:06 | voxel-demo94 | done |  |  |  |  |
| 2026-12-28 05:48 | voxel | done |  |  |  |  |
| 2026-12-28 05:35 | logic | done |  |  |  | 100/107 |

## Ideogram-4.6-Dev on 1x Apple M5 Ultra (256 GB), macOS

Target `ideogram-4.6-dev-bf16-m5`: Ideogram 4.6 Dev BF16 (Qwen3-VL-8B DeepStack TE + 34-layer DiT + Flux.2 2D VAE), TensorFold native Metal 4 NAX on one M5 Ultra. Engine: TensorFold native, Metal; served as `ideogram-4.6-dev`. Weights: BF16 (Official), 9.3B + 8B TE params, 35.3 GiB weights (Qwen3-VL-8B TE + 34L DiT + Flux.2 2D VAE). Recipe: [github.com/cantkow/ideogram-4.6-dev-bf16-m5-ultra](https://github.com/cantkow/ideogram-4.6-dev-bf16-m5-ultra). Latest: run `20261222-151015-images-ideogram46` (2026-12-22 15:10, plan images-ideogram46, done).

Serving: engine_commit `193723adaa`; binary_sha256 `6f2e64a186a6213cfd23193b51bfd2d049b6e4bccb4e2b988a44322c38f89d0f`; served_model `{"object": "list", "data": [{"id": "ideogram-4.6-dev", "object": "model", "created": 17979`; chip `Apple M5 Ultra; 274877906944; 27.2.1`

### images

| case | mode | size | steps | wall (s) | s/step | quality / determinism | sha256 |
|---|---|---|---:|---:|---:|---|---|
| bench-fox-sign | generate | 1024x1024 | 12 | 71.59 | 5.966 | repeat exact | `d9d40347352795d2` |
| bench-poster-type | generate | 1024x1024 | 12 | 40.43 | 3.369 | - | `ad2aaff6f47612e1` |
| bench-neon-ramen | generate | 1024x1024 | 12 | 38.47 | 3.206 | - | `ad4f1b1df78dbcbe` |
| bench-watch-macro | generate | 1024x1024 | 12 | 38.00 | 3.167 | - | `f7ca63a238235341` |
| bench-botanical-ink | generate | 1024x1024 | 12 | 43.81 | 3.651 | - | `793470aa027715e9` |
| bench-cathedral-light | generate | 1024x1024 | 12 | 40.92 | 3.410 | - | `ed9277c52de23a26` |
| bench-fox-edit | edit | 1024x1024 | 12 | 53.18 | 4.432 | edit of bench-fox-sign | `fe81656a0d50072f` |
| detail-20 | generate | 1024x1024 | 20 | 67.88 | 3.394 | - | `a06f9f8f65ca3e67` |
| fast-512 | generate | 512x512 | 12 | 9.61 | 0.801 | repeat exact | `dc2fb4784cc862c3` |

### reference images

**Dawn Fox & Painted Sign** (`bench-fox-sign`, 1024x1024, 12 steps, 71.59 s). Prompt: `A red fox sitting in fresh snow at dawn, soft golden light, a rustic wooden sign beside it clearly painted with the words "TENSORFOLD BENCHMARK".`

![Dawn Fox & Painted Sign](stats/images/ideogram-4.6-dev-bf16-m5/bench-fox-sign.png)

**Swiss Graphic Poster** (`bench-poster-type`, 1024x1024, 12 steps, 40.43 s). Prompt: `Minimalist Swiss graphic design exhibition poster on matte off-white paper with bold black geometric typography reading "LOCAL METAL 4", red accent circle, crisp Swiss grid layout, subtitle "APPLE SILICON 2026".`

![Swiss Graphic Poster](stats/images/ideogram-4.6-dev-bf16-m5/bench-poster-type.png)

**Rainy Tokyo Ramen Alley** (`bench-neon-ramen`, 1024x1024, 12 steps, 38.47 s). Prompt: `Rainy Tokyo alleyway at night, warm glowing neon sign reading "RAMEN 24H" reflected in wet cobblestone puddles, steam rising from a small wooden counter, cinematic 35mm photography.`

![Rainy Tokyo Ramen Alley](stats/images/ideogram-4.6-dev-bf16-m5/bench-neon-ramen.png)

**Chronograph Watch Macro** (`bench-watch-macro`, 1024x1024, 12 steps, 38.00 s). Prompt: `Studio macro product photograph of a mechanical chronograph wristwatch resting on dark slate stone, brushed titanium case, sapphire crystal catching soft key light, visible blued steel hands and crisp dial numerals, shallow depth of field.`

![Chronograph Watch Macro](stats/images/ideogram-4.6-dev-bf16-m5/bench-watch-macro.png)

**Monarch Botanical Plate** (`bench-botanical-ink`, 1024x1024, 12 steps, 43.81 s). Prompt: `Detailed vintage botanical field-guide illustration of a monarch butterfly resting on a blooming orange milkweed branch, fine ink linework and delicate watercolor washes on aged cream parchment, small handwritten Latin label "Danaus plexippus".`

![Monarch Botanical Plate](stats/images/ideogram-4.6-dev-bf16-m5/bench-botanical-ink.png)

**Brutalist Library Atrium** (`bench-cathedral-light`, 1024x1024, 12 steps, 40.92 s). Prompt: `Wide-angle architectural photograph inside a sunlit brutalist concrete library atrium, dramatic diagonal sunbeams cutting through tall clerestory windows onto warm oak reading tables and tiered bookshelves, ultra-sharp architectural lines.`

![Brutalist Library Atrium](stats/images/ideogram-4.6-dev-bf16-m5/bench-cathedral-light.png)

**Fox + Scarf & Sign Edit** (`bench-fox-edit`, 1024x1024, 12 steps, 53.18 s). Prompt: `Add a cozy knitted crimson wool scarf around the fox's neck and repaint the wooden sign to read "M5 ULTRA", keeping the fox's pose, snow, and dawn lighting unchanged.`

![Fox + Scarf & Sign Edit](stats/images/ideogram-4.6-dev-bf16-m5/bench-fox-edit.png)

**20-Step High Detail (Fox)** (`detail-20`, 1024x1024, 20 steps, 67.88 s). Prompt: `A red fox sitting in fresh snow at dawn, soft golden light, a rustic wooden sign beside it clearly painted with the words "TENSORFOLD BENCHMARK".`

![20-Step High Detail (Fox)](stats/images/ideogram-4.6-dev-bf16-m5/detail-20.png)

**512x512 Fast Poster** (`fast-512`, 512x512, 12 steps, 9.61 s). Prompt: `Minimalist studio poster with bold geometric typography reading "TENSORFOLD METAL 4" on matte off-white paper.`

![512x512 Fast Poster](stats/images/ideogram-4.6-dev-bf16-m5/fast-512.png)

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 50%; total = 17408.00M  u; engine: {"schema_version": 1, "context_fitted": false, "process": {" |
| images | pass: 9/9 images generated; 1024x1024 12-step Euler 71.59 s (5.966 s/step); edits 1/1; repeat identical 2/2; refusals 5/5 |
| memory-after | measured: mac: System-wide memory free percentage: 45%; total = 8192.00M  us; engine: {"schema_version": 1, "context_fitted": false, "process": {" |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-22 15:10 | images-ideogram46 | done |  |  |  |  |
| 2026-12-22 14:19 | images-ideogram46 | done |  |  |  |  |

## Inkling-2-Small-DERISKED EXL3 2.55bpw on 2x NVIDIA DGX Spark (GB10, 128 GB unified each), TP=2 over RoCE

Target `inkling-2-small-derisked-gb10`: Inkling-2-Small-DERISKED (512k context, vision + reasoning + structured output), TensorFold native CUDA v1.2 (0001-0089) on 2x NVIDIA DGX Spark (TP=2 over dual-rail RoCE, 2350 MHz cap). Engine: TensorFold native (Zig, CUDA): Inkling-2-Small EXL3 2.55bpw v1.2 (patches 0001-0089), DSpark drafts, libtfgrammar, vision, 4 slots; served as `Inkling-2-Small-DERISKED`. Weights: EXL3 2.55bpw, 187.1 GiB weights. Latest: run `20261207-101935-dsv41-speed` (2026-12-07 16:19, plan dsv41-speed, done).

Serving: image `0cd9211448c7f024`; patches `9cca3ac84a84`; suite_commit `b3b0ef38b8bc`

### ruler-streams

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 41.1 (41.1) | 67.9 (67.9) | 43.3 (43.3) | 54.6 (54.6) | 0.10-0.16 s |
| 2 | 51.0 (25.5) | 103.6 (51.8) | 55.4 (27.7) | 96.8 (48.4) | 0.17-0.43 s |
| 4 | 78.8 (19.5) | 123.8 (32.0) | 77.0 (19.1) | 117.8 (29.0) | 0.64-0.77 s |

Engine rounds (ruler-streams):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.77 | 3.149 | 56% | 53.56 | 12 |
| 2 | 1.809 | 1.176 | 68% | 47.18 | 24 |
| 4 | 1.948 | 1.477 | 64% | 78.29 | 50 |

### checks

| check | result |
|---|---|
| memory-idle | measured: head 7.9 GiB available; worker 11.0 GiB available |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-07 16:19 | dsv41-speed | done | 67.9 |  |  |  |
| 2026-12-07 16:13 | logic | done |  |  |  |  |
| 2026-12-05 22:46 | logic | done |  |  |  |  |

## Ling-3.2-flash EXL3 3bpw-mcg-sw4 on 1x Apple M5 Ultra (512 GB unified), macOS

Target `ling-32-flash-exl3-3bpw-mcg-sw4-m5`: Ling-3.2-flash (inclusionAI/Ling-3.2-flash, 72L hybrid 7:1 KDA+MLA, 512E top-8 MoE + external Metal 4 DFlash2 + BF16 Qwen3-VL Vision, native 262K context) EXL3 3bpw-mcg-sw4 (3.18 eff. bpw: 3.0 bpw mcg L08..L63 + 4.0 bpw mcg L04..L07 & L64..L71, v3 exact TG-SRAM + per_group_g + block_actorder + intra_tile_weights, 65,536-token tool-calibrated streaming Hessian calibration, verbatim BF16 backbones, SwiGLU limit=10 on L64..L71), TensorFold native Metal 4 NAX (packed Q4_g64 ks4/ks8 + 4-SG BN=128 BF16 GEMM + BK=192/64-split MLA + NAX qlat/uv decode + GPU BlitEncoder snapshots + R=16384 prefill) on one Apple M5 Ultra (512 GB unified, macOS). Engine: TensorFold native, Metal 4 NAX; served as `Ling-3.2-flash`. Weights: EXL3 3.0bpw (mcg-sw4), 573B params, 238.9 GiB weights (238.90 GiB EXL3 3.0bpw + 2.18 GiB DFlash2 drafter). Recipe: [github.com/cantkow/ling-32-flash-exl3-m5-ultra](https://github.com/cantkow/ling-32-flash-exl3-m5-ultra). Latest: run `20261218-031544-quick` (2026-12-18 03:15, plan quick, done).

Serving: engine_commit `0587ea66b`; binary_sha256 `413afe16b7f0f4bcaa486012805ff68f8c98ce79ec399c0efcff34e369f32aa9`; served_model `{"object": "list", "data": [{"id": "Ling-3.2-flash", "object": "model", "created": 1797563`; chip `Apple M5 Ultra; 549755813888`; suite_commit `b3b0ef38b8bc-dirty`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 63.4 (63.4) | 106.9 (106.9) | 79.7 (79.7) | 102.2 (102.2) | 0.69-0.75 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 4.267 | 5.483 | 59% | 48.45 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 63.4 (63.4) | 107.8 (107.8) | 80.0 (80.0) | 102.9 (102.9) | 0.10-0.56 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 4.267 | 5.483 | 59% | 48.21 | 1 |

### suite

| check | passed |
|---|---:|
| mmlu | 48/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 56.8 | 16384 | 763.3 | 0.0 | 13.43 | - |
| thinking on | 10/10 (100.0%) | 56.5 | 50176 | 685.4 | 1463.8 | 12.14 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 37.0 | 44.0 | 1.19 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 95.3 | 37.7 | 2.53x | 4/4 |  |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 43%; total = 2048.00M  us |
| ttft-hello | pass: cold-direct: 151ms (cached=0/40) [OK]; hello-direct: 54ms (cached=12/23) [OK]; warm-direct: 50ms (cached=12/23) [OK]; hello-thinking: 92ms (content 653ms) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1463 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 48/57 (84.2%, 57 subj x 1); 0 errors, 3 cut, 49.7 tok/s (166s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 60.0 tok/s (89s) |
| prefill | pass: 4143 tokens 1268.1 tok/s (3.267 s), 8237 tokens 1338.3 tok/s (6.155 s), 16431 tokens 1322.2 tok/s (12.427 s), 32815 tokens 1157.1 tok/s (28.359 s) |
| agentic-hermes | pass: right; 7 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 34846 tokens; turn1 13205 tok @ 1267.8 tok/s (10.416s), warm cache 83.2% (avg ttft 4.75s), 45.7 s |
| story | pass: direct: 57.4 tok/s, 730w, ttft=0.79s [OK]; thinking: 82.0 tok/s, 487w, rt=8225, ttft=106.19s [OK] |
| chain | pass: 4/4 chained turns; hello: ttft=413ms, cached=12/22 [OK]; gay-frogs-story: 566w @ 53.8 tok/s, ttft=746ms [OK]; linux-x86-asm: ttft=1484ms, cached=12/860 [OK]; baker-fisherman-breakup: ttft=1195ms, cached=853/1437 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 37.0 tok/s |
| speculative | pass: drafted 95.3 vs plain 37.7 tok/s (2.53x); greedy parity 4/4 exact |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 5579 prompt tokens (cached 0) against 5578; cached 5542 of 5578; ttft resumed 0.871s, cold 4.593s |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-18 03:15 | quick | done | 106.9 |  |  | 97/107 |
| 2026-12-17 05:41 | quick | done | 105.4 |  |  | 97/107 |
| 2026-12-17 02:11 | voxel-coral | done |  |  |  |  |
| 2026-12-17 01:40 | voxel | done |  |  |  |  |
| 2026-12-17 00:36 | quick | done | 100.7 |  |  |  |

## Ling-3.3-flash (EXL3 2.5bpw + 4bpw dense + DSpark) on 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), TP=2 over dual-rail 200 GbE RoCE RDMA, Ubuntu Linux

Target `ling-33-flash-exl3-2p5bpw-dense4bpw-dspark-2x-dgx-spark-roce`: BobClawblaw/Ling-3.3-flash-EXL3-2.5bpw-dense4bpw (rev d312456a8629, EXL3 2.5 bpw routed MoE + 4.0 bpw mul1 backbone, lossless BF16 router/CSA/vision, 171.26 GiB, from inclusionAI/Ling-3.3-flash@dc830a57e4d0) + official inclusionAI/Ling-3.3-flash-dspark BF16 drafter (clean weights rev 5f452e1905d3, config rev 209b980dcb8f), TensorFold native CUDA SM12.1 (TP=2 dual-rail 200 GbE RoCE RDMA, --context 262144 --parallel 1 --vision --drafter) on 2x NVIDIA DGX Spark (GB10, 128 GB unified each). Engine: TensorFold native, CUDA SM12.1 (Ling-3.3 EXL3 2.5bpw mul1 routed + 4.0bpw mul1 backbone + BailingCSAIndexer + TP=2 dual-rail RoCE RDMA + DSpark + vision); served as `Ling-3.3-flash-EXL3-2.5bpw-dense4bpw`. Weights: EXL3 2.5bpw + 4bpw dense, 564.5B params, 171.2 GiB weights (171.26 GiB EXL3 checkpoint + 11.97 GiB BF16 DSpark drafter). Recipe: [github.com/cantkow/ling-33-flash-exl3-2p5bpw-2x-dgx-sparks](https://github.com/cantkow/ling-33-flash-exl3-2p5bpw-2x-dgx-sparks). Latest: run `20261230-160927-logic` (2026-12-30 16:09, plan logic, done).

Serving: engine_commit `f829d19029`; binary_sha256 `b419dbd5e9ea969d54eed5f6485ba5eee45922d3c8acea62ac08ca03509d9561`; served_model `{"object": "list", "data": [{"id": "Ling-3.3-flash-EXL3-2.5bpw-dense4bpw", "object": "mode`; checkpoint `BobClawblaw/Ling-3.3-flash-EXL3-2.5bpw-dense4bpw@d312456a8629 (mul1 2.5bpw routed + 4.0bpw`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 51/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 40.2 | 16384 | 857.7 | 0.0 | 21.34 | - |
| thinking on | 10/10 (100.0%) | 37.0 | 50176 | 1247.3 | 3450.9 | 33.68 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 31.3 | 45.5 | 1.46 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 37.6 | 18.9 | 1.99x | 4/4 | 3.11 tok/rnd (56%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 3450 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 51/57 (89.5%, 57 subj x 1); 0 errors, 3 cut, 34.4 tok/s (520s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 42.6 tok/s (273s) |
| prefill | pass: 4143 tokens 534.6 tok/s (7.749 s), 16431 tokens 453.7 tok/s (36.213 s), 32815 tokens 420.1 tok/s (78.112 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 24081 tokens; turn1 13232 tok @ 411.7 tok/s (32.141s), warm cache 0.0% (avg ttft 50.26s), 283.5 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 31.3 tok/s |
| speculative | pass: drafted 37.6 vs plain 18.9 tok/s (1.99x); greedy parity 4/4 exact; engine 3.11 tok/rnd, 56% accept, 82.8 ms/rnd |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-30 16:09 | logic | done |  |  |  | 100/107 |

## Ling-3.3-flash (EXL3 2.5bpw + 4bpw dense + DSpark) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `ling-33-flash-exl3-2p5bpw-dense4bpw-dspark-m5-ultra-512`: BobClawblaw/Ling-3.3-flash-EXL3-2.5bpw-dense4bpw (rev d312456a8629, EXL3 2.5 bpw routed MoE + 4.0 bpw mul1 backbone, lossless BF16 router/CSA/vision, 171.26 GiB, from inclusionAI/Ling-3.3-flash@dc830a57e4d0) + official inclusionAI/Ling-3.3-flash-dspark BF16 drafter (clean weights rev 5f452e1905d3, config rev 209b980dcb8f), TensorFold native Metal (--context 1048576 --parallel 1 --vision --drafter) on 1x Apple M5 Ultra (512 GB unified, macOS). Engine: TensorFold native, Metal (Ling-3.3 EXL3 2.5bpw routed + 4.0bpw mul1 backbone + Metal 4 NAX + BailingCSAIndexer + DSpark + vision); served as `Ling-3.3-flash-EXL3-2.5bpw-dense4bpw`. Weights: EXL3 2.5bpw + 4bpw dense, 564.5B params, 171.2 GiB weights (171.26 GiB EXL3 checkpoint + 11.97 GiB BF16 DSpark drafter). Recipe: [github.com/cantkow/ling-33-flash-exl3-2p5bpw-m5-ultra](https://github.com/cantkow/ling-33-flash-exl3-2p5bpw-m5-ultra). Latest: run `20261230-133516-logic` (2026-12-30 13:35, plan logic, done).

Serving: engine_commit `3023014afb`; binary_sha256 `625715a7f2aa20e3531dcccae39b70c5159fea97bdb047894227823ffa7848bf`; served_model `{"object": "list", "data": [{"id": "Ling-3.3-flash-EXL3-2.5bpw-dense4bpw", "object": "mode`; checkpoint `BobClawblaw/Ling-3.3-flash-EXL3-2.5bpw-dense4bpw@d312456a8629 (mul1 2.5bpw routed + 4.0bpw`; chip `Apple M5 Ultra; 549755813888; 471040`

### suite

| check | passed |
|---|---:|
| mmlu | 50/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 54.7 | 16384 | 884.0 | 0.0 | 16.16 | - |
| thinking on | 10/10 (100.0%) | 45.6 | 50176 | 1063.9 | 2931.9 | 23.35 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 30.5 | 44.8 | 1.47 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 53.2 | 23.1 | 2.30x | 4/4 | 3.30 tok/rnd (64%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2931 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 50/57 (87.7%, 57 subj x 1); 0 errors, 3 cut, 44.9 tok/s (382s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 55.1 tok/s (202s) |
| prefill | pass: 4143 tokens 1020.2 tok/s (4.061 s), 16429 tokens 1054.4 tok/s (15.581 s), 32813 tokens 1019.0 tok/s (32.202 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 24028 tokens; turn1 13179 tok @ 937.7 tok/s (14.054s), warm cache 88.4% (avg ttft 3.16s), 29.9 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 30.5 tok/s |
| speculative | pass: drafted 53.2 vs plain 23.1 tok/s (2.30x); greedy parity 4/4 exact; engine 3.30 tok/rnd, 64% accept, 62.1 ms/rnd |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-30 13:35 | logic | done |  |  |  | 99/107 |

## Ling-3.3-flash (EXL3 2.5bpw mul1 + DSpark) on 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), TP=2 over dual-rail 200 GbE RoCE RDMA, Ubuntu Linux

Target `ling-33-flash-exl3-2p5bpw-dspark-2x-dgx-spark-roce`: inclusionAI/Ling-3.3-flash EXL3 2.5 bpw (mul1 routed MoE + verbatim official FP8 backbone/CSA + BF16 vision, 178.08 GiB) + official inclusionAI/Ling-3.3-flash-dspark BF16 drafter (clean weights rev 5f452e1905d3, config rev 209b980dcb8f), TensorFold native CUDA SM12.1 (TP=2 dual-rail 200 GbE RoCE RDMA, --context 262144 --parallel 1 --vision --drafter) on 2x NVIDIA DGX Spark (GB10, 128 GB unified each). Engine: TensorFold native, CUDA SM12.1 (Ling-3.3 EXL3 2.5bpw mul1 + official FP8 backbone + BailingCSAIndexer + TP=2 dual-rail RoCE RDMA + DSpark + vision); served as `Ling-3.3-flash-EXL3-2.5bpw-fp8bb`. Weights: EXL3 2.5bpw (FP8 backbone), 564.5B params, 178.1 GiB weights (178.12 GiB EXL3 checkpoint + 11.97 GiB BF16 DSpark drafter). Recipe: [github.com/cantkow/ling-33-flash-exl3-2p5bpw-2x-dgx-sparks](https://github.com/cantkow/ling-33-flash-exl3-2p5bpw-2x-dgx-sparks). Latest: run `20261228-034442-logic` (2026-12-28 03:44, plan logic, done).

Serving: engine_commit `a461b5467a`; binary_sha256 `921c799ab5432d4e19c8df6e14cdef40383ad741c739bd1d34f09af2e44abd8b`; served_model `{"object": "list", "data": [{"id": "Ling-3.3-flash-EXL3-2.5bpw-fp8bb", "object": "model", `; checkpoint `Ling-3.3-flash-EXL3-2.5bpw-fp8bb (mul1 routed MoE + verbatim official FP8 backbone, 178.08`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 52/57 |
| gsm8k | 48/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 33.6 | 16384 | 1192.7 | 0.0 | 35.49 | - |
| thinking on | 10/10 (100.0%) | 27.5 | 50176 | 887.5 | 2318.6 | 32.32 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 25.9 | 63.7 | 2.46 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 29.8 | 14.2 | 2.10x | 4/4 | 3.03 tok/rnd (53%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2318 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 52/57 (91.2%, 57 subj x 1); 0 errors, 2 cut, 27.7 tok/s (581s) |
| gsm8k | measured: gsm8k (thinking off): 48/50 (96.0%); 0 errors, 0 cut, 36.1 tok/s (313s) |
| prefill | pass: 4142 tokens 544.6 tok/s (7.606 s), 16429 tokens 470.0 tok/s (34.954 s), 32813 tokens 445.7 tok/s (73.62 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 24034 tokens; turn1 13185 tok @ 414.0 tok/s (31.846s), warm cache 0.0% (avg ttft 48.94s), 276.6 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 25.9 tok/s |
| speculative | pass: drafted 29.8 vs plain 14.2 tok/s (2.10x); greedy parity 4/4 exact; engine 3.03 tok/rnd, 53% accept, 101.7 ms/rnd |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-28 03:44 | logic | done |  |  |  | 100/107 |
| 2026-12-27 10:18 | voxel-demo94 | done |  |  |  |  |
| 2026-12-27 09:31 | voxel-coral | done |  |  |  |  |
| 2026-12-27 08:47 | voxel | done |  |  |  |  |
| 2026-12-27 06:57 | torchlight-depths | done |  |  |  |  |
| 2026-12-27 02:16 | demo-suite | done |  |  |  |  |
| 2026-12-26 08:23 | logic | done |  |  |  | 99/107 |
| 2026-12-26 07:29 | logic | done |  |  |  | 99/107 |

## Ling-3.3-flash (EXL3 2.5bpw mul1 + DSpark) on 4x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), TP=4/EP=4 over dual-rail 200 GbE RoCE RDMA, Ubuntu Linux

Target `ling-33-flash-exl3-2p5bpw-dspark-4x-dgx-spark-roce`: inclusionAI/Ling-3.3-flash EXL3 2.5 bpw (mul1 routed MoE + verbatim official FP8 backbone/CSA + BF16 vision, 178.08 GiB) + official inclusionAI/Ling-3.3-flash-dspark BF16 drafter (clean weights rev 5f452e1905d3, config rev 209b980dcb8f), TensorFold native CUDA SM12.1 (TP=4/EP=4 dual-rail 200 GbE RoCE RDMA, fused KDA/MLP projections, graphed DSpark RoCE, Tensor Core CSA MMA, --context 262144 --parallel 1 --prompt-cache-gib 16 --vision --drafter) on 4x NVIDIA DGX Spark (GB10, 128 GB unified each). Engine: TensorFold native, CUDA SM12.1 (Ling-3.3 EXL3 2.5bpw mul1 + official FP8 backbone + Tensor Core CSA MMA + TP=4/EP=4 dual-rail RoCE RDMA + graphed DSpark + 16 GiB prompt cache + vision); served as `Ling-3.3-flash-EXL3-2.5bpw-fp8bb`. Weights: EXL3 2.5bpw (FP8 backbone), 564.5B params, 178.1 GiB weights (178.12 GiB EXL3 checkpoint + 11.97 GiB BF16 DSpark drafter). Latest: run `20261228-020819-logic` (2026-12-28 02:08, plan logic, done).

Serving: engine_commit `a461b5467a`; binary_sha256 `921c799ab5432d4e19c8df6e14cdef40383ad741c739bd1d34f09af2e44abd8b`; served_model `{"object": "list", "data": [{"id": "Ling-3.3-flash-EXL3-2.5bpw-fp8bb", "object": "model", `; checkpoint `Ling-3.3-flash-EXL3-2.5bpw-fp8bb (mul1 routed MoE + verbatim official FP8 backbone, 178.08`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`; gpu_rank2 `NVIDIA GB10, 580.196.07`; gpu_rank3 `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 49/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 43.2 | 16384 | 807.2 | 0.0 | 18.71 | adversarial-pigeonhole |
| thinking on | 10/10 (100.0%) | 39.8 | 50176 | 996.0 | 2658.3 | 25.03 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 31.6 | 44.7 | 1.41 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 46.4 | 19.4 | 2.39x | 4/4 | 3.12 tok/rnd (57%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: adversarial-pigeonhole); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2658 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 49/57 (86.0%, 57 subj x 1); 0 errors, 2 cut, 45.5 tok/s (364s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 47.1 tok/s (242s) |
| prefill | pass: 4144 tokens 732.3 tok/s (5.659 s), 16431 tokens 851.6 tok/s (19.295 s), 32813 tokens 855.5 tok/s (38.355 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 24014 tokens; turn1 13165 tok @ 746.1 tok/s (17.645s), warm cache 88.3% (avg ttft 3.73s), 36.4 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 31.6 tok/s |
| speculative | pass: drafted 46.4 vs plain 19.4 tok/s (2.39x); greedy parity 4/4 exact; engine 3.12 tok/rnd, 57% accept, 67.3 ms/rnd |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-28 02:08 | logic | done |  |  |  | 98/107 |

## Ling-3.3-flash (EXL3 2.5bpw mul1 + DSpark) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `ling-33-flash-exl3-2p5bpw-dspark-m5-ultra-512`: inclusionAI/Ling-3.3-flash EXL3 2.5 bpw (mul1 routed MoE, lossless BF16 backbone/CSA/vision via TF_LING_BACKBONE=bf16, 191.86 GiB) + official inclusionAI/Ling-3.3-flash-dspark BF16 drafter (clean weights rev 5f452e1905d3, config rev 209b980dcb8f), TensorFold native Metal (--context 1048576 --parallel 1 --vision --drafter) on 1x Apple M5 Ultra (512 GB unified, macOS). Engine: TensorFold native, Metal (Ling-3.3 EXL3 2.5bpw mul1 + BF16 backbone + Metal 4 NAX + BailingCSAIndexer + DSpark + vision); served as `Ling-3.3-flash-EXL3-2.5bpw`. Weights: EXL3 2.5bpw (FP8 backbone), 564.5B params, 178.1 GiB weights (178.12 GiB EXL3 checkpoint + 11.97 GiB BF16 DSpark drafter). Recipe: [github.com/cantkow/ling-33-flash-exl3-2p5bpw-m5-ultra](https://github.com/cantkow/ling-33-flash-exl3-2p5bpw-m5-ultra). Latest: run `20261226-214240-voxel-demo94` (2026-12-26 21:42, plan voxel-demo94, done).

Serving: engine_commit `7ce16ac88c`; binary_sha256 `1ab79406035c3a7fef6be8a062e01ab2a63ffc263d4fbb52fbd45d06b8d98733`; served_model `{"object": "list", "data": [{"id": "Ling-3.3-flash-EXL3-2.5bpw", "object": "model", "creat`; checkpoint `Ling-3.3-flash-EXL3-2.5bpw (mul1, 191.86 GiB, from inclusionAI/Ling-3.3-flash@dc830a57e4d0`; chip `Apple M5 Ultra; 549755813888; 471040`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Second Voxelity '94 (90s Voxel Demoscene) | both | FAIL | 6/6 | 0 | 0 | 0 | - | 43.0 |

![Second Voxelity '94 (90s Voxel Demoscene)](stats/voxel/ling-33-flash-exl3-2p5bpw-dspark-m5-ultra-512/second-voxelity-94.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/ling-33-flash-exl3-2p5bpw-dspark-m5-ultra-512/second-voxelity-94.scene.html) · [local scene html](stats/voxel/ling-33-flash-exl3-2p5bpw-dspark-m5-ultra-512/second-voxelity-94.scene.html).

Run yourself: `python3 -m harness voxel <target-or-url> --scene second-voxelity-94 --open`

### checks

| check | result |
|---|---|
| voxel-second-voxelity-94 | FAIL: 0/2 voxel 'second-voxelity-94' clean, 0/2 rendered (43.0 tok/s); failed: direct: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: shader compile; at compile (voxel-second-voxelity-94.direct.scene.html:615:11); at voxel-second-voxelity-94.direct.scene.html:621:23); thinking: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: SyntaxError: Unexpected token '}') |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-26 21:42 | voxel-demo94 | done |  |  |  |  |
| 2026-12-26 20:04 | voxel-demo94 | done |  |  |  |  |
| 2026-12-26 19:02 | voxel-coral | done |  |  |  |  |
| 2026-12-26 18:32 | voxel | done |  |  |  |  |
| 2026-12-26 17:02 | torchlight-depths | done |  |  |  |  |
| 2026-12-26 13:57 | demo-suite | done |  |  |  |  |
| 2026-12-26 06:36 | logic | done |  |  |  | 98/107 |
| 2026-12-26 06:15 | logic | done |  |  |  | 96/107 |

## Ling-3.3-flash (FITQ2 2.5bpw + 4bpw dense + DSpark) on 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), TP=2 over dual-rail 200 GbE RoCE RDMA, Ubuntu Linux

Target `ling-33-flash-fitq2-2p5bpw-dense4bpw-dspark-2x-dgx-spark-roce`: BobClawblaw/Ling-3.3-flash-FITQ2-2.5bpw-dense4bpw (rev de9b009509b8, FITQ 2.0 2.5 bpw fq2p5 routed MoE + 4.0 bpw fq4 + plain8 backbone, lossless BF16 router/CSA/vision, 171.82 GiB, from inclusionAI/Ling-3.3-flash@dc830a57e4d0) + official inclusionAI/Ling-3.3-flash-dspark BF16 drafter (clean weights rev 5f452e1905d3, config rev 209b980dcb8f), TensorFold native CUDA SM12.1 (TP=2 dual-rail 200 GbE RoCE RDMA, --context 262144 --parallel 1 --vision --drafter) on 2x NVIDIA DGX Spark (GB10, 128 GB unified each). Engine: TensorFold native, CUDA SM12.1 (Ling-3.3 FITQ2 2.5bpw fq2p5 routed + 4.0bpw fq4 backbone + MMA prefill + BailingCSAIndexer + TP=2 dual-rail RoCE RDMA + DSpark + vision); served as `Ling-3.3-flash-FITQ2-2.5bpw-dense4bpw`. Weights: FITQ 2.0 2.5bpw + 4bpw dense, 564.5B params, 171.7 GiB weights (171.82 GiB FITQ 2.0 checkpoint + 11.97 GiB BF16 DSpark drafter). Recipe: [github.com/cantkow/ling-33-flash-fitq2-2p5bpw-2x-dgx-sparks](https://github.com/cantkow/ling-33-flash-fitq2-2p5bpw-2x-dgx-sparks). Latest: run `20261230-152246-logic` (2026-12-30 15:22, plan logic, done).

Serving: engine_commit `f829d19029`; binary_sha256 `b419dbd5e9ea969d54eed5f6485ba5eee45922d3c8acea62ac08ca03509d9561`; served_model `{"object": "list", "data": [{"id": "Ling-3.3-flash-FITQ2-2.5bpw-dense4bpw", "object": "mod`; checkpoint `BobClawblaw/Ling-3.3-flash-FITQ2-2.5bpw-dense4bpw@de9b009509b8 (fq2p5 2.5bpw routed + fq4 `; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 51/57 |
| gsm8k | 48/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 30.9 | 16384 | 607.0 | 0.0 | 19.62 | adversarial-pigeonhole |
| thinking on | 10/10 (100.0%) | 26.5 | 50176 | 1419.6 | 3959.7 | 53.64 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 27.3 | 54.2 | 1.99 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 31.5 | 18.4 | 1.71x | 4/4 | 3.28 tok/rnd (57%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: adversarial-pigeonhole); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 3959 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 51/57 (89.5%, 57 subj x 1); 0 errors, 1 cut, 23.3 tok/s (699s) |
| gsm8k | measured: gsm8k (thinking off): 48/50 (96.0%); 0 errors, 0 cut, 26.1 tok/s (437s) |
| prefill | pass: 4143 tokens 523.3 tok/s (7.917 s), 16430 tokens 483.3 tok/s (33.998 s), 32816 tokens 456.5 tok/s (71.88 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 24072 tokens; turn1 13223 tok @ 274.9 tok/s (48.094s), warm cache 0.0% (avg ttft 53.43s), 321.2 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 27.3 tok/s |
| speculative | pass: drafted 31.5 vs plain 18.4 tok/s (1.71x); greedy parity 4/4 exact; engine 3.28 tok/rnd, 57% accept, 104.2 ms/rnd |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-30 15:22 | logic | done |  |  |  | 99/107 |

## Ling-3.3-flash (FITQ2 2.5bpw + 4bpw dense + DSpark) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `ling-33-flash-fitq2-2p5bpw-dense4bpw-dspark-m5-ultra-512`: BobClawblaw/Ling-3.3-flash-FITQ2-2.5bpw-dense4bpw (rev de9b009509b8, FITQ 2.0 2.5 bpw fq2p5 routed MoE + 4.0 bpw fq4 + plain8 backbone, lossless BF16 router/CSA/vision, 171.82 GiB, from inclusionAI/Ling-3.3-flash@dc830a57e4d0) + official inclusionAI/Ling-3.3-flash-dspark BF16 drafter (clean weights rev 5f452e1905d3, config rev 209b980dcb8f), TensorFold native Metal (--context 1048576 --parallel 1 --vision --drafter) on 1x Apple M5 Ultra (512 GB unified, macOS). Engine: TensorFold native, Metal (Ling-3.3 FITQ2 2.5bpw fq2p5 routed + 4.0bpw fq4 backbone + Metal 4 NAX + BailingCSAIndexer + DSpark + vision); served as `Ling-3.3-flash-FITQ2-2.5bpw-dense4bpw`. Weights: FITQ 2.0 2.5bpw + 4bpw dense, 564.5B params, 171.7 GiB weights (171.82 GiB FITQ 2.0 checkpoint + 11.97 GiB BF16 DSpark drafter). Recipe: [github.com/cantkow/ling-33-flash-fitq2-2p5bpw-m5-ultra](https://github.com/cantkow/ling-33-flash-fitq2-2p5bpw-m5-ultra). Latest: run `20261230-135047-logic` (2026-12-30 13:50, plan logic, done).

Serving: engine_commit `5a3a6d9488`; binary_sha256 `357971c074340a164bfe030b3aba447c74abc21791d7268964b11e056ef3dc25`; served_model `{"object": "list", "data": [{"id": "Ling-3.3-flash-FITQ2-2.5bpw-dense4bpw", "object": "mod`; checkpoint `BobClawblaw/Ling-3.3-flash-FITQ2-2.5bpw-dense4bpw@de9b009509b8 (fq2p5 2.5bpw routed + fq4 `; chip `Apple M5 Ultra; 549755813888; 491520`

### suite

| check | passed |
|---|---:|
| mmlu | 50/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 49.3 | 16384 | 559.7 | 0.0 | 11.36 | - |
| thinking on | 10/10 (100.0%) | 41.5 | 50176 | 1265.5 | 3303.4 | 30.5 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 30.5 | 56.3 | 1.85 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 45.1 | 20.3 | 2.22x | 4/4 | 3.19 tok/rnd (62%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 3303 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 50/57 (87.7%, 57 subj x 1); 0 errors, 2 cut, 40.0 tok/s (441s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 48.4 tok/s (231s) |
| prefill | pass: 4142 tokens 670.7 tok/s (6.176 s), 16432 tokens 680.9 tok/s (24.133 s), 32814 tokens 667.2 tok/s (49.182 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 24076 tokens; turn1 13227 tok @ 701.1 tok/s (18.866s), warm cache 88.4% (avg ttft 3.85s), 41.4 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 30.5 tok/s |
| speculative | pass: drafted 45.1 vs plain 20.3 tok/s (2.22x); greedy parity 4/4 exact; engine 3.19 tok/rnd, 62% accept, 70.7 ms/rnd |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-30 13:50 | logic | done |  |  |  | 100/107 |

## Ling-3.3-flash (FITQ2 2.5bpw fq2p5 + DSpark) on 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), TP=2 over dual-rail 200 GbE RoCE RDMA, Ubuntu Linux

Target `ling-33-flash-fitq2-2p5bpw-dspark-2x-dgx-spark-roce`: inclusionAI/Ling-3.3-flash FITQ 2.0 2.5 bpw (fq2p5 routed MoE + verbatim official FP8 backbone/CSA + BF16 vision, 177.92 GiB) + official inclusionAI/Ling-3.3-flash-dspark BF16 drafter (clean weights rev 5f452e1905d3, config rev 209b980dcb8f), TensorFold native CUDA SM12.1 (TP=2 dual-rail 200 GbE RoCE RDMA, --context 262144 --parallel 1 --vision --drafter) on 2x NVIDIA DGX Spark (GB10, 128 GB unified each). Engine: TensorFold native, CUDA SM12.1 (Ling-3.3 FITQ2 2.5bpw fq2p5 + official FP8 backbone + BailingCSAIndexer + TP=2 dual-rail RoCE RDMA + DSpark + vision); served as `Ling-3.3-flash-FITQ2-2.5bpw-fp8bb`. Weights: FITQ 2.0 2.5bpw (FP8 backbone), 564.5B params, 177.9 GiB weights (178.01 GiB FITQ 2.0 checkpoint + 11.97 GiB BF16 DSpark drafter). Recipe: [github.com/cantkow/ling-33-flash-fitq2-2p5bpw-2x-dgx-sparks](https://github.com/cantkow/ling-33-flash-fitq2-2p5bpw-2x-dgx-sparks). Latest: run `20261228-030120-logic` (2026-12-28 03:01, plan logic, done).

Serving: engine_commit `a461b5467a`; binary_sha256 `921c799ab5432d4e19c8df6e14cdef40383ad741c739bd1d34f09af2e44abd8b`; served_model `{"object": "list", "data": [{"id": "Ling-3.3-flash-FITQ2-2.5bpw-fp8bb", "object": "model",`; checkpoint `Ling-3.3-flash-FITQ2-2.5bpw-fp8bb (fq2p5 routed MoE + verbatim official FP8 backbone, 177.`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 50/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 31.6 | 16384 | 1016.7 | 0.0 | 32.22 | - |
| thinking on | 10/10 (100.0%) | 24.7 | 50176 | 860.4 | 2285.9 | 34.77 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 19.7 | 75.8 | 3.86 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 35.8 | 15.8 | 2.27x | 4/4 | 3.37 tok/rnd (58%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2285 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 50/57 (87.7%, 57 subj x 1); 0 errors, 2 cut, 28.0 tok/s (555s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 33.5 tok/s (356s) |
| prefill | pass: 4140 tokens 599.1 tok/s (6.91 s), 16431 tokens 480.9 tok/s (34.167 s), 32812 tokens 386.1 tok/s (84.98 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 23938 tokens; turn1 13089 tok @ 501.4 tok/s (26.103s), warm cache 0.0% (avg ttft 46.21s), 259.8 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 19.7 tok/s |
| speculative | pass: drafted 35.8 vs plain 15.8 tok/s (2.27x); greedy parity 4/4 exact; engine 3.37 tok/rnd, 58% accept, 94.1 ms/rnd |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-28 03:01 | logic | done |  |  |  | 100/107 |
| 2026-12-26 23:52 | voxel-demo94 | done |  |  |  |  |
| 2026-12-26 22:01 | voxel-coral | done |  |  |  |  |
| 2026-12-26 21:24 | voxel | done |  |  |  |  |
| 2026-12-26 19:30 | torchlight-depths | done |  |  |  |  |
| 2026-12-26 13:57 | demo-suite | done |  |  |  |  |
| 2026-12-26 11:59 | logic | done |  |  |  | 98/107 |

## Ling-3.3-flash (FITQ2 2.5bpw fq2p5 + DSpark) on 4x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), TP=4/EP=4 over dual-rail 200 GbE RoCE RDMA, Ubuntu Linux

Target `ling-33-flash-fitq2-2p5bpw-dspark-4x-dgx-spark-roce`: inclusionAI/Ling-3.3-flash FITQ 2.0 2.5 bpw (fq2p5 routed MoE + verbatim official FP8 backbone/CSA + BF16 vision, 177.92 GiB) + official inclusionAI/Ling-3.3-flash-dspark BF16 drafter (clean weights rev 5f452e1905d3, config rev 209b980dcb8f), TensorFold native CUDA SM12.1 (TP=4/EP=4 dual-rail 200 GbE RoCE RDMA, fused KDA/MLP projections, graphed DSpark RoCE, Tensor Core FITQ2+CSA MMA, --context 262144 --parallel 1 --prompt-cache-gib 16 --vision --drafter) on 4x NVIDIA DGX Spark (GB10, 128 GB unified each). Engine: TensorFold native, CUDA SM12.1 (Ling-3.3 FITQ2 2.5bpw fq2p5 + Tensor Core FITQ2+CSA MMA + official FP8 backbone + TP=4/EP=4 dual-rail RoCE RDMA + graphed DSpark + 16 GiB prompt cache + vision); served as `Ling-3.3-flash-FITQ2-2.5bpw-fp8bb`. Weights: FITQ 2.0 2.5bpw (FP8 backbone), 564.5B params, 177.9 GiB weights (178.01 GiB FITQ 2.0 checkpoint + 11.97 GiB BF16 DSpark drafter). Latest: run `20261228-023354-logic` (2026-12-28 02:33, plan logic, done).

Serving: engine_commit `a461b5467a`; binary_sha256 `921c799ab5432d4e19c8df6e14cdef40383ad741c739bd1d34f09af2e44abd8b`; served_model `{"object": "list", "data": [{"id": "Ling-3.3-flash-FITQ2-2.5bpw-fp8bb", "object": "model",`; checkpoint `Ling-3.3-flash-FITQ2-2.5bpw-fp8bb (fq2p5 routed MoE + verbatim official FP8 backbone, 177.`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`; gpu_rank2 `NVIDIA GB10, 580.196.07`; gpu_rank3 `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 51/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 45.3 | 16384 | 747.8 | 0.0 | 16.5 | - |
| thinking on | 10/10 (100.0%) | 43.1 | 50176 | 932.1 | 2391.2 | 21.61 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 41.5 | 61.2 | 1.47 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 50.4 | 22.1 | 2.28x | 4/4 | 3.29 tok/rnd (58%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2391 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 51/57 (89.5%, 57 subj x 1); 0 errors, 3 cut, 39.2 tok/s (438s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 49.8 tok/s (225s) |
| prefill | pass: 4140 tokens 786.5 tok/s (5.264 s), 16432 tokens 778.6 tok/s (21.105 s), 32812 tokens 761.9 tok/s (43.068 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 23962 tokens; turn1 13113 tok @ 818.3 tok/s (16.025s), warm cache 88.3% (avg ttft 3.07s), 34.3 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 41.5 tok/s |
| speculative | pass: drafted 50.4 vs plain 22.1 tok/s (2.28x); greedy parity 4/4 exact; engine 3.29 tok/rnd, 58% accept, 65.3 ms/rnd |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-28 02:33 | logic | done |  |  |  | 100/107 |

## Ling-3.3-flash (FITQ2 2.5bpw fq2p5 + DSpark) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `ling-33-flash-fitq2-2p5bpw-dspark-m5-ultra-512`: inclusionAI/Ling-3.3-flash FITQ 2.0 2.5 bpw (fq2p5 routed MoE, lossless BF16 backbone/CSA/vision via TF_LING_BACKBONE=bf16, 191.66 GiB) + official inclusionAI/Ling-3.3-flash-dspark BF16 drafter (clean weights rev 5f452e1905d3, config rev 209b980dcb8f), TensorFold native Metal (--context 1048576 --parallel 1 --vision --drafter) on 1x Apple M5 Ultra (512 GB unified, macOS). Engine: TensorFold native, Metal (Ling-3.3 FITQ2 2.5bpw fq2p5 + BF16 backbone + Metal 4 NAX + BailingCSAIndexer + DSpark + vision); served as `Ling-3.3-flash-FITQ2-2.5bpw`. Weights: FITQ 2.0 2.5bpw (FP8 backbone), 564.5B params, 177.9 GiB weights (178.01 GiB FITQ 2.0 checkpoint + 11.97 GiB BF16 DSpark drafter). Recipe: [github.com/cantkow/ling-33-flash-fitq2-2p5bpw-m5-ultra](https://github.com/cantkow/ling-33-flash-fitq2-2p5bpw-m5-ultra). Latest: run `20261226-214241-voxel-demo94` (2026-12-26 21:42, plan voxel-demo94, done).

Serving: engine_commit `7ce16ac88c`; binary_sha256 `1ab79406035c3a7fef6be8a062e01ab2a63ffc263d4fbb52fbd45d06b8d98733`; served_model `{"object": "list", "data": [{"id": "Ling-3.3-flash-FITQ2-2.5bpw", "object": "model", "crea`; checkpoint `Ling-3.3-flash-FITQ2-2.5bpw (fq2p5, 191.66 GiB, from inclusionAI/Ling-3.3-flash@dc830a57e4`; chip `Apple M5 Ultra; 549755813888; 491520`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Second Voxelity '94 (90s Voxel Demoscene) | both | FAIL | 6/6 | 0 | 0 | 0 | 1.8 | 83.8 |

![Second Voxelity '94 (90s Voxel Demoscene)](stats/voxel/ling-33-flash-fitq2-2p5bpw-dspark-m5-ultra-512/second-voxelity-94.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/ling-33-flash-fitq2-2p5bpw-dspark-m5-ultra-512/second-voxelity-94.scene.html) · [local scene html](stats/voxel/ling-33-flash-fitq2-2p5bpw-dspark-m5-ultra-512/second-voxelity-94.scene.html) · [turntable / storyboard](stats/voxel/ling-33-flash-fitq2-2p5bpw-dspark-m5-ultra-512/second-voxelity-94.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene second-voxelity-94 --open`

### checks

| check | result |
|---|---|
| voxel-second-voxelity-94 | FAIL: 0/2 voxel 'second-voxelity-94' clean, 1/2 rendered (83.8 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Uncaught); thinking: demo timeline did not animate (min_orbit_delta=1.76), repaired on attempt 3/3 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: shader compile; at compile (voxel-second-voxelity-94.thinking.) |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-26 21:42 | voxel-demo94 | done |  |  |  |  |
| 2026-12-26 19:41 | voxel-demo94 | done |  |  |  |  |
| 2026-12-26 19:00 | voxel-coral | done |  |  |  |  |
| 2026-12-26 18:32 | voxel | done |  |  |  |  |
| 2026-12-26 17:24 | torchlight-depths | done |  |  |  |  |
| 2026-12-26 13:57 | demo-suite | done |  |  |  |  |
| 2026-12-26 11:14 | logic | done |  |  |  | 99/107 |

## Ling-3.3-flash Official Weights (FP8) on 2x Apple M5 Ultra (512 GB unified, TB5 RDMA), macOS

Target `ling-33-flash-fp8-2x-m5-ultra-rdma`: inclusionAI/Ling-3.3-flash Official Weights (verbatim lossless FP8 E4M3 128x128 block, revision dc830a57e4d0, 564.5B total / 25B active, 72L hybrid 63 KDA + 9 MLA with BailingCSAIndexer and absorbed w_kc/w_vc, 512E top-8 MoE with SwiGLU limit=10 on L64..L71, 100% RAM-resident EP=2 parallel FP8 MoE over 80 Gbps Thunderbolt 5 RDMA, Metal 4 NAX prefill, lossless BF16 backbones, Qwen3-VL vision tower, native 1M context), TensorFold native Metal (--context 1048576 --parallel 1 --vision --speed-up) on 2x Apple M5 Ultra (512 GB unified each, macOS). Engine: TensorFold native, Metal (Ling-3.3 FP8 + Metal 4 NAX + BailingCSAIndexer + 2-node TB5 RDMA EP=2 + vision); served as `Ling-3.3-flash`. Weights: FP8 (Official), 564.5B params, 527.8 GiB weights. Latest: run `20261225-181615-quick` (2026-12-25 18:16, plan quick, done).

Serving: engine_commit `ce06363c13`; binary_sha256 `83d2ef5698a387e89b5ecc21a191fbd50ad5bc44398d54192b4d60ec95222d69`; served_model `{"object": "list", "data": [{"id": "Ling-3.3-flash", "object": "model", "created": 1798222`; checkpoint `inclusionAI/Ling-3.3-flash@dc830a57e4d00d675978946b7a48f33115a6af6c (official lossless FP8`; chip `Apple M5 Ultra; 549755813888; 471040`

### suite

| check | passed |
|---|---:|
| mmlu | 51/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 9.0 | 16384 | 953.5 | 0.0 | 105.69 | - |
| thinking on | 10/10 (100.0%) | 9.5 | 50176 | 1312.1 | 3250.5 | 138.16 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 6.9 | 55.8 | 8.06 | - |

### checks

| check | result |
|---|---|
| memory-idle | measured: rank0: System-wide memory free percentage: 37%; total = 0.00M  used ; rank1: System-wide memory free percentage: 46%; total = 1024.00M  us |
| ttft-hello | pass: cold-direct: 780ms (cached=0/40) [OK]; hello-direct: 529ms (cached=0/23) [OK]; warm-direct: 671ms (cached=0/23) [OK]; hello-thinking: 572ms (content 4934ms) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 3250 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 51/57 (89.5%, 57 subj x 1); 0 errors, 1 cut, 8.7 tok/s (1923s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 8.4 tok/s (1421s) |
| prefill | pass: 4142 tokens 192.4 tok/s (21.525 s), 8237 tokens 192.2 tok/s (42.853 s), 16431 tokens 192.3 tok/s (85.446 s), 32814 tokens 191.0 tok/s (171.798 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 24047 tokens; turn1 13198 tok @ 182.1 tok/s (72.477s), warm cache 88.4% (avg ttft 13.2s), 148.9 s |
| story | pass: direct: 8.2 tok/s, 655w, ttft=1.07s [OK]; thinking: 9.3 tok/s, 563w, rt=189, ttft=24.08s [OK] |
| chain | FAIL: 3/4 chained turns; hello: ttft=4235ms, cached=0/22 [OK]; gay-frogs-story: 507w @ 14.1 tok/s, ttft=1139ms [OK]; linux-x86-asm: ttft=9044ms, cached=0/857 [OK]; baker-fisherman-breakup: ttft=4941ms, cached=850/1294 [FAIL(finish=length,empty content,expected 4 sentences, got 0,baking puns in only 0/0 sentences,fishing puns in only 0/0 sentences)] |
| structured | pass: 18/18 obey; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 6.9 tok/s |
| sampling | pass: 9/9 seeded replies equal on repeat; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 5579 prompt tokens (cached 0) against 5578; cached 5565 of 5578; ttft resumed 0.531s, cold 29.775s |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-25 18:16 | quick | done |  |  |  | 100/107 |

## Ling-3.3-flash Official Weights (FP8 + DSpark) on 2x Apple M5 Ultra (512 GB unified, TB5 RDMA), macOS

Target `ling-33-flash-fp8-dspark-2x-m5-ultra-rdma`: inclusionAI/Ling-3.3-flash Official Weights (verbatim lossless FP8 E4M3 128x128 block, revision dc830a57e4d0) + official inclusionAI/Ling-3.3-flash-dspark BF16 drafter (clean weights rev 5f452e1905d3, config rev 209b980dcb8f, 3L MLA SWA-2048 + 128E top-4 MoE + vanilla Markov head, block_size=5), TensorFold native Metal (--context 1048576 --parallel 1 --vision --speed-up --drafter) on 2x Apple M5 Ultra (512 GB unified each, TB5 RDMA, macOS). Engine: TensorFold native, Metal (Ling-3.3 FP8 + Metal 4 NAX + BailingCSAIndexer + 2-node TB5 RDMA EP=2 + DSpark + vision); served as `Ling-3.3-flash`. Weights: FP8 (Official), 564.5B params, 527.8 GiB weights (527.79 GiB Official FP8 + 11.97 GiB BF16 DSpark drafter). Latest: run `20261225-221526-logic` (2026-12-25 22:15, plan logic, done).

Serving: engine_commit `d3841afb26`; binary_sha256 `1db7b49f41862a02e55459adfa075773dd5873a45728de847e60a3854436f582`; served_model `{"object": "list", "data": [{"id": "Ling-3.3-flash", "object": "model", "created": 1798236`; checkpoint `inclusionAI/Ling-3.3-flash@dc830a57e4d00d675978946b7a48f33115a6af6c + inclusionAI/Ling-3.3`; chip `Apple M5 Ultra; 549755813888; 471040`

### suite

| check | passed |
|---|---:|
| mmlu | 51/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 32.8 | 16384 | 1360.8 | 0.0 | 41.52 | - |
| thinking on | 10/10 (100.0%) | 33.6 | 50176 | 1312.1 | 3250.5 | 39.04 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 20.9 | 60.0 | 2.88 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 35.1 | 9.9 | 3.55x | 4/4 | 3.39 tok/rnd (47%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 3250 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 51/57 (89.5%, 57 subj x 1); 0 errors, 2 cut, 27.4 tok/s (598s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 33.6 tok/s (365s) |
| prefill | pass: 4139 tokens 193.8 tok/s (21.359 s), 16429 tokens 191.9 tok/s (85.597 s), 32814 tokens 191.3 tok/s (171.511 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 24036 tokens; turn1 13177 tok @ 186.1 tok/s (70.806s), warm cache 88.4% (avg ttft 12.81s), 139.9 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 20.9 tok/s |
| speculative | pass: drafted 35.1 vs plain 9.9 tok/s (3.55x); greedy parity 4/4 exact; engine 3.39 tok/rnd, 47% accept, 96.6 ms/rnd |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-25 22:15 | logic | done |  |  |  | 101/107 |

## LLaDA3.0-Air-Preview Official Weights (BF16) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `llada3-air-preview-bf16-m5-ultra-512`: inclusionAI/LLaDA3.0-Air-Preview Official Weights (verbatim lossless BF16, revision 153b62502953, 232.63 GiB, 42L hybrid 35 KDA + 7 MLA + 512E top-8 MoE + 27L Qwen3-VL vision tower), TensorFold native Metal 4 NAX + native Self-Spec Block Diffusion (--context 262144 --parallel 1 --vision) on one Apple M5 Ultra (512 GB unified, macOS). Engine: TensorFold native, Metal 4 NAX (llada3_moe_vl lossless BF16 + Self-Spec BiKDA/TVCE + vision); served as `LLaDA3.0-Air-Preview`. Weights: BF16 (Official), 124.9B params, 232.6 GiB weights. Latest: run `20261231-103144-logic` (2026-12-31 10:31, plan logic, done).

Serving: engine_commit `e75f82c9f4`; binary_sha256 `51e614e978a699b634209cd8ec580d2e4ef437353184f4dd00dcd7a6551436a5`; served_model `{"object": "list", "data": [{"id": "LLaDA3.0-Air-Preview", "object": "model", "created": 1`; checkpoint `inclusionAI/LLaDA3.0-Air-Preview@153b6250295304060e8cd0087d092165ed7e0101 (official lossle`; chip `Apple M5 Ultra; 549755813888; 491520`

### suite

| check | passed |
|---|---:|
| mmlu | 49/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 69.0 | 16384 | 1270.5 | 0.0 | 18.43 | adversarial-pigeonhole |
| thinking on | 10/10 (100.0%) | 62.7 | 50176 | 906.2 | 1594.0 | 14.45 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 33.7 | 32.2 | 0.95 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 56.3 | 38.5 | 1.46x | 4/4 | 4.72 tok/rnd (53%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: adversarial-pigeonhole); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1594 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 49/57 (86.0%, 57 subj x 1); 0 errors, 1 cut, 47.6 tok/s (302s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 62.8 tok/s (186s) |
| prefill | pass: 4142 tokens 2621.5 tok/s (1.58 s), 16428 tokens 1728.9 tok/s (9.502 s), 32812 tokens 1078.1 tok/s (30.436 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 24066 tokens; turn1 13206 tok @ 1742.7 tok/s (7.578s), warm cache 88.4% (avg ttft 3.12s), 27.5 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 33.7 tok/s |
| speculative | pass: drafted 56.3 vs plain 38.5 tok/s (1.46x); greedy parity 4/4 exact; engine 4.72 tok/rnd, 53% accept, 83.8 ms/rnd |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-31 10:31 | logic | done |  |  |  | 99/107 |
| 2026-12-31 09:03 | logic | done |  |  |  | 97/107 |

## LLaDA3.0-Air-Preview (EXL3 4bpw + dense 4bpw) on 1x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified), Ubuntu Linux

Target `llada3-air-preview-exl3-4bpw-dense4bpw-1x-dgx-spark`: inclusionAI/LLaDA3.0-Air-Preview EXL3 4.0 bpw routed MoE + 4.0 bpw dense (mul1, 60.48 GiB across 84 shards, calibrated from official BF16 rev 153b62502953, lossless BF16/F32 vision/TVCE/embeddings/lm_head), TensorFold native CUDA SM 12.1 + native Self-Spec Block Diffusion (--context 262144 --parallel 1 --vision) on one NVIDIA DGX Spark (GB10, 128 GB unified, Ubuntu Linux). Engine: TensorFold native, CUDA SM12.1 (llada3_moe_vl EXL3 4bpw mul1 + dense 4bpw + Self-Spec BiKDA/TVCE + vision); served as `LLaDA3.0-Air-Preview-EXL3-4bpw-dense4bpw`. Weights: EXL3 4bpw + 4bpw dense, 60.5 GiB weights. Latest: run `20261231-160720-logic` (2026-12-31 16:07, plan logic, done).

Serving: engine_commit `f8838b215a`; binary_sha256 `93d47be31f45c22cb82f256229783ff07d83a33ea35f4291d5e32756aad796d7`; served_model `{"object": "list", "data": [{"id": "LLaDA3.0-Air-Preview-EXL3-4bpw-dense4bpw", "object": "`; checkpoint `LLaDA3.0-Air-Preview-EXL3-4bpw-dense4bpw (mul1 4bpw routed MoE + 4bpw dense, 60.48 GiB, fr`; gpu `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 48/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 60.4 | 16384 | 378.2 | 0.0 | 6.26 | adversarial-pigeonhole |
| thinking on | 9/10 (90.0%) | 61.6 | 50176 | 892.1 | 1743.8 | 14.49 | river-capacity |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 39.3 | 32.0 | 0.81 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 56.3 | 44.1 | 1.28x | 4/4 | 4.61 tok/rnd (58%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: adversarial-pigeonhole); 0 errors, 0 cut at 16384 tok |
| logic-thinking | FAIL: logic (thinking on): 9/10 right (missed: river-capacity); 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1743 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 48/57 (84.2%, 57 subj x 1); 0 errors, 0 cut, 48.5 tok/s (276s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 64.2 tok/s (184s) |
| prefill | pass: 4143 tokens 1547.6 tok/s (2.677 s), 16431 tokens 1550.1 tok/s (10.6 s), 32814 tokens 1456.9 tok/s (22.523 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 24034 tokens; turn1 13171 tok @ 1257.7 tok/s (10.472s), warm cache 88.3% (avg ttft 2.31s), 26.6 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 39.3 tok/s |
| speculative | pass: drafted 56.3 vs plain 44.1 tok/s (1.28x); greedy parity 4/4 exact; engine 4.61 tok/rnd, 58% accept, 81.9 ms/rnd |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-31 16:07 | logic | done |  |  |  | 98/107 |

## LLaDA3.0-Air-Preview (EXL3 4bpw + dense 4bpw) on 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), TP=2 over dual-rail 200 GbE RoCE RDMA, Ubuntu Linux

Target `llada3-air-preview-exl3-4bpw-dense4bpw-2x-dgx-spark-roce`: inclusionAI/LLaDA3.0-Air-Preview EXL3 4.0 bpw routed MoE + 4.0 bpw dense (mul1, 60.48 GiB across 84 shards, calibrated from official BF16 rev 153b62502953, lossless BF16/F32 vision/TVCE/embeddings/lm_head), TensorFold native CUDA SM 12.1 (TP=2 dual-rail 200 GbE RoCE RDMA + native Self-Spec Block Diffusion, --context 262144 --parallel 1 --vision) on 2x NVIDIA DGX Spark (GB10, 128 GB unified each, Ubuntu Linux). Engine: TensorFold native, CUDA SM12.1 (llada3_moe_vl EXL3 4bpw mul1 + dense 4bpw + TP=2 dual-rail RoCE RDMA + Self-Spec BiKDA/TVCE + vision); served as `LLaDA3.0-Air-Preview-EXL3-4bpw-dense4bpw`. Weights: EXL3 4bpw + 4bpw dense, 60.5 GiB weights. Latest: run `20261231-182432-demo-suite` (2026-12-31 18:24, plan demo-suite, aborted: the server died during demo-gpu-curl-particles; its result is discarded).

Serving: engine_commit `f8838b215a`; binary_sha256 `93d47be31f45c22cb82f256229783ff07d83a33ea35f4291d5e32756aad796d7`; served_model `{"object": "list", "data": [{"id": "LLaDA3.0-Air-Preview-EXL3-4bpw-dense4bpw", "object": "`; checkpoint `LLaDA3.0-Air-Preview-EXL3-4bpw-dense4bpw (mul1 4bpw routed MoE + 4bpw dense, 60.48 GiB, fr`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### gpu demos

| demo | category | mode | status | themes | shader errors | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---:|
| Event Horizon: Relativistic Black Hole | Relativistic Raytracing | both | FAIL | 6/6 | 0 | 0.0 | 62.5 |
| Aurelia: Infinite Fractal Cathedral | SDF Fractal Raymarching | both | FAIL | 6/6 | 0 | 0.0 | 166.1 |

![Event Horizon: Relativistic Black Hole](stats/demos/llada3-air-preview-exl3-4bpw-dense4bpw-2x-dgx-spark-roce/black-hole-lensing.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/llada3-air-preview-exl3-4bpw-dense4bpw-2x-dgx-spark-roce/black-hole-lensing.scene.html) · [local demo html](stats/demos/llada3-air-preview-exl3-4bpw-dense4bpw-2x-dgx-spark-roce/black-hole-lensing.scene.html) · [8-frame storyboard](stats/demos/llada3-air-preview-exl3-4bpw-dense4bpw-2x-dgx-spark-roce/black-hole-lensing.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene black-hole-lensing --open`

![Aurelia: Infinite Fractal Cathedral](stats/demos/llada3-air-preview-exl3-4bpw-dense4bpw-2x-dgx-spark-roce/fractal-golden-cathedral.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/llada3-air-preview-exl3-4bpw-dense4bpw-2x-dgx-spark-roce/fractal-golden-cathedral.scene.html) · [local demo html](stats/demos/llada3-air-preview-exl3-4bpw-dense4bpw-2x-dgx-spark-roce/fractal-golden-cathedral.scene.html) · [8-frame storyboard](stats/demos/llada3-air-preview-exl3-4bpw-dense4bpw-2x-dgx-spark-roce/fractal-golden-cathedral.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene fractal-golden-cathedral --open`

### checks

| check | result |
|---|---|
| demo-black-hole-lensing | FAIL: 0/2 gpu-demo 'black-hole-lensing' clean, 1/2 rendered (62.5 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: shader compile failed; at compile (demo-black-hole-lensing.direct.scene.html:357:11); at program (demo-black-hole-lensing.direct.scene.html:364:22); at demo-black-hole-lensing.direct.scene.html:460:18); thinking: demo timeline did not animate (min_orbit_delta=0.0) |
| demo-fractal-golden-cathedral | FAIL: 0/2 gpu-demo 'fractal-golden-cathedral' clean, 2/2 rendered (166.1 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: demo timeline did not animate (min_orbit_delta=0.0), repaired on attempt 3/3 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: shader compile failed; at compile (demo-fractal-golden-cathedr); thinking: repaired on attempt 3/3 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: Shader compile failed: ERROR: 0:2: '; ' : #version directive must ) |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-31 18:24 | demo-suite | aborted: the server died during demo-gpu-curl-particles; its result is discarded |  |  |  |  |
| 2026-12-31 17:59 | voxel-demo94 | done |  |  |  |  |
| 2026-12-31 17:44 | voxel-coral | done |  |  |  |  |
| 2026-12-31 17:22 | voxel | done |  |  |  |  |
| 2026-12-31 16:37 | torchlight-depths | done |  |  |  |  |
| 2026-12-31 16:25 | logic | done |  |  |  | 100/107 |

## LLaDA3.0-Air-Preview (EXL3 4bpw + dense 4bpw) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `llada3-air-preview-exl3-4bpw-dense4bpw-m5-ultra-512`: inclusionAI/LLaDA3.0-Air-Preview EXL3 4.0 bpw routed MoE + 4.0 bpw dense (mul1, 60.48 GiB across 84 shards, calibrated from official BF16 rev 153b62502953, lossless BF16/F32 vision/TVCE/embeddings/lm_head), TensorFold native Metal 4 NAX + native Self-Spec Block Diffusion (--context 262144 --parallel 1 --vision) on one Apple M5 Ultra (512 GB unified, macOS). Engine: TensorFold native, Metal 4 NAX (llada3_moe_vl EXL3 4bpw mul1 + dense 4bpw + Self-Spec BiKDA/TVCE + vision); served as `LLaDA3.0-Air-Preview-EXL3-4bpw-dense4bpw`. Weights: EXL3 4bpw + 4bpw dense, 60.5 GiB weights. Latest: run `20261231-160753-logic` (2026-12-31 16:07, plan logic, done).

Serving: engine_commit `f8838b215a`; binary_sha256 `100dbc054ce0c20b1aa1d2ace304f3d6343a2b3a538ec49748d3b9a326cc0b07`; served_model `{"object": "list", "data": [{"id": "LLaDA3.0-Air-Preview-EXL3-4bpw-dense4bpw", "object": "`; checkpoint `LLaDA3.0-Air-Preview-EXL3-4bpw-dense4bpw (mul1 4bpw routed MoE + 4bpw dense, 60.48 GiB, fr`; chip `Apple M5 Ultra; 549755813888; 491520`

### suite

| check | passed |
|---|---:|
| mmlu | 49/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 98.2 | 16384 | 387.5 | 0.0 | 3.94 | - |
| thinking on | 10/10 (100.0%) | 105.9 | 50176 | 751.2 | 1241.1 | 7.09 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 46.3 | 31.0 | 0.67 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 99.6 | 61.2 | 1.63x | 4/4 | 4.70 tok/rnd (56%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1241 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 49/57 (86.0%, 57 subj x 1); 0 errors, 0 cut, 78.3 tok/s (172s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 106.8 tok/s (100s) |
| prefill | pass: 4140 tokens 2955.0 tok/s (1.401 s), 16431 tokens 1830.8 tok/s (8.975 s), 32814 tokens 1118.4 tok/s (29.34 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 24049 tokens; turn1 13186 tok @ 1954.9 tok/s (6.745s), warm cache 88.4% (avg ttft 2.75s), 24.0 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 46.3 tok/s |
| speculative | pass: drafted 99.6 vs plain 61.2 tok/s (1.63x); greedy parity 4/4 exact; engine 4.70 tok/rnd, 56% accept, 47.2 ms/rnd |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-31 16:07 | logic | done |  |  |  | 98/107 |

## LLaDA3.0-Air-Preview (FITQ 2.0 4bpw + dense 4bpw) on 1x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified), Ubuntu Linux

Target `llada3-air-preview-fitq2-4bpw-dense4bpw-1x-dgx-spark`: inclusionAI/LLaDA3.0-Air-Preview FITQ 2.0 fq4 (4.0 bpw) routed MoE + fq4 (4.0 bpw) dense (60.41 GiB across 84 shards, signed fitq_manifest.json, calibrated from official BF16 rev 153b62502953, lossless BF16/F32 vision/TVCE/embeddings/lm_head), TensorFold native CUDA SM 12.1 + native Self-Spec Block Diffusion (--context 262144 --parallel 1 --vision) on one NVIDIA DGX Spark (GB10, 128 GB unified, Ubuntu Linux). Engine: TensorFold native, CUDA SM12.1 (llada3_moe_vl FITQ 2.0 fq4 + dense fq4 + Self-Spec BiKDA/TVCE + vision); served as `LLaDA3.0-Air-Preview-FITQ2-4bpw-dense4bpw`. Weights: FITQ 2.0 4bpw + 4bpw dense, 60.4 GiB weights. Latest: run `20261231-192352-logic` (2026-12-31 19:23, plan logic, done).

Serving: engine_commit `f8838b215a`; binary_sha256 `93d47be31f45c22cb82f256229783ff07d83a33ea35f4291d5e32756aad796d7`; served_model `{"object": "list", "data": [{"id": "LLaDA3.0-Air-Preview-FITQ2-4bpw-dense4bpw", "object": `; checkpoint `LLaDA3.0-Air-Preview-FITQ2-4bpw-dense4bpw (FITQ 2.0 fq4 routed MoE + fq4 dense, 60.41 GiB,`; gpu `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 49/57 |
| gsm8k | 48/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 44.0 | 16384 | 366.3 | 0.0 | 8.33 | - |
| thinking on | 10/10 (100.0%) | 40.9 | 50176 | 943.5 | 2398.8 | 23.09 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 27.6 | 27.8 | 1.01 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 39.0 | 44.7 | 0.87x | 4/4 | 4.10 tok/rnd (69%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2398 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 49/57 (86.0%, 57 subj x 1); 0 errors, 0 cut, 36.7 tok/s (386s) |
| gsm8k | measured: gsm8k (thinking off): 48/50 (96.0%); 0 errors, 0 cut, 45.2 tok/s (249s) |
| prefill | pass: 4140 tokens 1345.0 tok/s (3.078 s), 16429 tokens 1351.3 tok/s (12.158 s), 32815 tokens 1250.8 tok/s (26.236 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 24044 tokens; turn1 13181 tok @ 999.8 tok/s (13.184s), warm cache 88.3% (avg ttft 3.43s), 36.0 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 27.6 tok/s |
| speculative | pass: drafted 39.0 vs plain 44.7 tok/s (0.87x); greedy parity 4/4 exact; engine 4.10 tok/rnd, 69% accept, 105.0 ms/rnd |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-31 19:23 | logic | done |  |  |  | 97/107 |

## LLaDA3.0-Air-Preview (FITQ 2.0 4bpw + dense 4bpw) on 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), TP=2 over dual-rail 200 GbE RoCE RDMA, Ubuntu Linux

Target `llada3-air-preview-fitq2-4bpw-dense4bpw-2x-dgx-spark-roce`: inclusionAI/LLaDA3.0-Air-Preview FITQ 2.0 fq4 (4.0 bpw) routed MoE + fq4 (4.0 bpw) dense (60.41 GiB across 84 shards, signed fitq_manifest.json, calibrated from official BF16 rev 153b62502953, lossless BF16/F32 vision/TVCE/embeddings/lm_head), TensorFold native CUDA SM 12.1 (TP=2 dual-rail 200 GbE RoCE RDMA + native Self-Spec Block Diffusion, --context 262144 --parallel 1 --vision) on 2x NVIDIA DGX Spark (GB10, 128 GB unified each, Ubuntu Linux). Engine: TensorFold native, CUDA SM12.1 (llada3_moe_vl FITQ 2.0 fq4 + dense fq4 + TP=2 dual-rail RoCE RDMA + Self-Spec BiKDA/TVCE + vision); served as `LLaDA3.0-Air-Preview-FITQ2-4bpw-dense4bpw`. Weights: FITQ 2.0 4bpw + 4bpw dense, 60.4 GiB weights. Latest: run `20261231-194534-logic` (2026-12-31 19:45, plan logic, done).

Serving: engine_commit `f8838b215a`; binary_sha256 `93d47be31f45c22cb82f256229783ff07d83a33ea35f4291d5e32756aad796d7`; served_model `{"object": "list", "data": [{"id": "LLaDA3.0-Air-Preview-FITQ2-4bpw-dense4bpw", "object": `; checkpoint `LLaDA3.0-Air-Preview-FITQ2-4bpw-dense4bpw (FITQ 2.0 fq4 routed MoE + fq4 dense, 60.41 GiB,`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 49/57 |
| gsm8k | 48/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 52.2 | 16384 | 354.2 | 0.0 | 6.79 | adversarial-pigeonhole |
| thinking on | 9/10 (90.0%) | 78.1 | 50176 | 5594.5 | 19586.6 | 71.66 | adversarial-pigeonhole |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 32.8 | 31.7 | 0.96 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 43.1 | 55.7 | 0.77x | 4/4 | 4.16 tok/rnd (55%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: adversarial-pigeonhole); 0 errors, 0 cut at 16384 tok |
| logic-thinking | FAIL: logic (thinking on): 9/10 right (missed: adversarial-pigeonhole); 0 errors, 1 cut at 50176 tok, 10/10 reasoned (avg 19586 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 49/57 (86.0%, 57 subj x 1); 0 errors, 1 cut, 39.1 tok/s (342s) |
| gsm8k | measured: gsm8k (thinking off): 48/50 (96.0%); 0 errors, 0 cut, 59.1 tok/s (178s) |
| prefill | pass: 4140 tokens 1377.2 tok/s (3.006 s), 16428 tokens 1866.6 tok/s (8.801 s), 32813 tokens 1626.7 tok/s (20.172 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 24120 tokens; turn1 13195 tok @ 1621.4 tok/s (8.138s), warm cache 88.3% (avg ttft 1.88s), 21.1 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 32.8 tok/s |
| speculative | pass: drafted 43.1 vs plain 55.7 tok/s (0.77x); greedy parity 4/4 exact; engine 4.16 tok/rnd, 55% accept, 96.6 ms/rnd |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-31 19:45 | logic | done |  |  |  | 97/107 |

## LLaDA3.0-Air-Preview (FITQ 2.0 4bpw + dense 4bpw) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `llada3-air-preview-fitq2-4bpw-dense4bpw-m5-ultra-512`: inclusionAI/LLaDA3.0-Air-Preview FITQ 2.0 fq4 (4.0 bpw) routed MoE + fq4 (4.0 bpw) dense (60.41 GiB across 84 shards, signed fitq_manifest.json, calibrated from official BF16 rev 153b62502953, lossless BF16/F32 vision/TVCE/embeddings/lm_head), TensorFold native Metal 4 NAX + native Self-Spec Block Diffusion (--context 262144 --parallel 1 --vision) on one Apple M5 Ultra (512 GB unified, macOS). Engine: TensorFold native, Metal 4 NAX (llada3_moe_vl FITQ 2.0 fq4 + dense fq4 + Self-Spec BiKDA/TVCE + vision); served as `LLaDA3.0-Air-Preview-FITQ2-4bpw-dense4bpw`. Weights: FITQ 2.0 4bpw + 4bpw dense, 60.4 GiB weights. Latest: run `20261231-195241-demo-fluid` (2026-12-31 19:52, plan demo-fluid, done).

Serving: engine_commit `f8838b215a`; binary_sha256 `100dbc054ce0c20b1aa1d2ace304f3d6343a2b3a538ec49748d3b9a326cc0b07`; served_model `{"object": "list", "data": [{"id": "LLaDA3.0-Air-Preview-FITQ2-4bpw-dense4bpw", "object": `; checkpoint `LLaDA3.0-Air-Preview-FITQ2-4bpw-dense4bpw (FITQ 2.0 fq4 routed MoE + fq4 dense, 60.41 GiB,`; chip `Apple M5 Ultra; 549755813888; 491520`

### gpu demos

| demo | category | mode | status | themes | shader errors | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---:|
| Chroma Fluid: GPU Navier-Stokes & Cymatics | GPU PDE Fluid Dynamics | both | FAIL | 6/6 | 0 | 19.6 | 88.1 |

![Chroma Fluid: GPU Navier-Stokes & Cymatics](stats/demos/llada3-air-preview-fitq2-4bpw-dense4bpw-m5-ultra-512/navier-stokes-cymatics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/llada3-air-preview-fitq2-4bpw-dense4bpw-m5-ultra-512/navier-stokes-cymatics.scene.html) · [local demo html](stats/demos/llada3-air-preview-fitq2-4bpw-dense4bpw-m5-ultra-512/navier-stokes-cymatics.scene.html) · [8-frame storyboard](stats/demos/llada3-air-preview-fitq2-4bpw-dense4bpw-m5-ultra-512/navier-stokes-cymatics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene navier-stokes-cymatics --open`

### checks

| check | result |
|---|---|
| demo-navier-stokes-cymatics | FAIL: 0/2 gpu-demo 'navier-stokes-cymatics' clean, 1/2 rendered (88.1 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: shader compile failed; at compileShader (demo-navier-stokes-cymatics.direct.scene.html:392:11); at createProgram (demo-navier-stokes-cymatics.direct.scene.html:400:14); at init (demo-navier-stokes-cymatics.direct.scene.html:); thinking: console error: FS: ERROR: 0:79: 'jetField' : no matching overloaded function found; ERROR: 0:80: '+' : wrong operand types - no operation '+' exists that takes a left-hand operand of type 'highp 3-component vector of float' and a right operand of type 'hig |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-31 19:52 | demo-fluid | done |  |  |  |  |
| 2026-12-31 19:42 | demo-chrome | done |  |  |  |  |
| 2026-12-31 19:30 | demo-particles | done |  |  |  |  |
| 2026-12-31 19:15 | logic | done |  |  |  | 99/107 |

## LTX-2.5 on 1x NVIDIA DGX Spark GB10 (128 GB), Linux

Target `ltx-2.5-bf16-dgx-spark`: LTX-2.5 Official BF16 (22B dual-stream audio-video DiT full-resident + Gemma 4 12B + Diffusion Video VAE + 48 kHz stereo vocoder), TensorFold native CUDA sm_121 on 1x DGX Spark GB10. Engine: TensorFold native, CUDA; served as `LTX-2.5`. Weights: BF16 (Official), 22B DiT + 12B Gemma 4 params, 66.2 GiB weights (39.13 GiB 22B DiT + 24.46 GiB Gemma 4 + 2.64 GiB VAEs (unified resident)). Recipe: [github.com/cantkow/ltx-2.5-bf16-tensorfold](https://github.com/cantkow/ltx-2.5-bf16-tensorfold). Latest: run `20261231-204501-videos-ltx25` (2026-12-31 20:45, plan videos-ltx25, done).

Serving: engine_commit `56002c27e0`; served_model `{"object": "list", "data": [{"id": "ltx-2.5", "object": "model", "created": 1798749901, "o`

### videos

| case | kind | size | frames | wall (s) | codecs | audio | determinism | sha256 |
|---|---|---|---:|---:|---|---|---|---|
| bench-golden-beach | qual | 512x320 | 25 | 104.28 | h264+aac | 48k/2ch -16.3 dB | repeat exact | `1127e839ec7eb920` |
| bench-neon-rain | qual | 512x320 | 25 | 39.24 | h264+aac | 48k/2ch -17.3 dB | - | `927d15c0df09f07c` |
| bench-alpine-steam | qual | 512x320 | 25 | 36.47 | h264+aac | 48k/2ch -19.8 dB | - | `bbb1f7d411eebaa9` |
| demo-campfire-dusk | demo | 768x512 | 49 | 55.35 | h264+aac | 48k/2ch -14.5 dB | - | `0c9bcc539fc6c4d1` |

### reference videos

**Golden Retriever on Sunny Beach** (`bench-golden-beach`, 512x320, 25f @ 24fps, 104.28 s). Prompt: `A golden retriever running on a sunny beach with waves crashing`

- Video MP4: [bench-golden-beach.mp4](stats/videos/ltx-2.5-bf16-dgx-spark/bench-golden-beach.mp4)

![Golden Retriever on Sunny Beach](stats/videos/ltx-2.5-bf16-dgx-spark/bench-golden-beach.poster.png)

**Rainy Neon Tokyo Street** (`bench-neon-rain`, 512x320, 25f @ 24fps, 39.24 s). Prompt: `Cinematic wide shot of a neon-lit Tokyo street at night in steady rain, glowing red and cyan reflections on wet asphalt, steady rainfall and distant city ambiance`

- Video MP4: [bench-neon-rain.mp4](stats/videos/ltx-2.5-bf16-dgx-spark/bench-neon-rain.mp4)

![Rainy Neon Tokyo Street](stats/videos/ltx-2.5-bf16-dgx-spark/bench-neon-rain.poster.png)

**Alpine Steam Viaduct** (`bench-alpine-steam`, 512x320, 25f @ 24fps, 36.47 s). Prompt: `A vintage black steam locomotive crossing a stone viaduct in snowy alpine mountains, billowing white steam rising into crisp air, rhythmic chugging and echoing mountain wind`

- Video MP4: [bench-alpine-steam.mp4](stats/videos/ltx-2.5-bf16-dgx-spark/bench-alpine-steam.mp4)

![Alpine Steam Viaduct](stats/videos/ltx-2.5-bf16-dgx-spark/bench-alpine-steam.poster.png)

**Twilight Campfire & Acoustic Guitar** (`demo-campfire-dusk`, 768x512, 49f @ 24fps, 55.35 s). Prompt: `Close-up of a crackling campfire at dusk beside a calm pine forest lake, warm orange embers drifting into the twilight sky, gentle fire crackle and soft acoustic guitar chords`

- Video MP4: [demo-campfire-dusk.mp4](stats/videos/ltx-2.5-bf16-dgx-spark/demo-campfire-dusk.mp4)

![Twilight Campfire & Acoustic Guitar](stats/videos/ltx-2.5-bf16-dgx-spark/demo-campfire-dusk.poster.png)

### checks

| check | result |
|---|---|
| memory-idle | measured: engine: {"schema_version": 1, "context_fitted": false, "device": {"a |
| videos | pass: 4/4 videos generated; 512x320 25f 104.28 s; demo 768x512 49f 55.35 s; repeat exact 1/1; refusals 4/4 |
| memory-after | measured: engine: {"schema_version": 1, "context_fitted": false, "device": {"a |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-31 20:45 | videos-ltx25 | done |  |  |  |  |

## LTX-2.5 on 1x Apple M5 Ultra (256 GB), macOS

Target `ltx-2.5-bf16-m5-ultra`: LTX-2.5 Official BF16 (22B dual-stream audio-video DiT + Gemma 4 12B + Diffusion Video VAE + 48 kHz stereo vocoder), TensorFold native Metal on 1x Apple M5 Ultra. Engine: TensorFold native, Metal; served as `LTX-2.5`. Weights: BF16 (Official), 22B DiT + 12B Gemma 4 params, 66.2 GiB weights (39.13 GiB 22B DiT + 24.46 GiB Gemma 4 + 2.64 GiB VAEs/Upsampler (phase-unloaded)). Recipe: [github.com/cantkow/ltx-2.5-bf16-tensorfold](https://github.com/cantkow/ltx-2.5-bf16-tensorfold). Latest: run `20261231-202240-videos-ltx25` (2026-12-31 20:22, plan videos-ltx25, done).

Serving: engine_commit `56002c27e0`; binary_sha256 `7c18f964567f7eb5f189220431a26c6f68659c1d415e18e2fabedb86633689ab`; served_model `{"object": "list", "data": [{"id": "ltx-2.5", "object": "model", "created": 1798748560, "o`; chip `Apple M5 Ultra; 274877906944; 27.2.1`

### videos

| case | kind | size | frames | wall (s) | codecs | audio | determinism | sha256 |
|---|---|---|---:|---:|---|---|---|---|
| bench-golden-beach | qual | 512x320 | 25 | 11.58 | av1+aac | 48k/2ch -37.5 dB | repeat exact | `3d8f14b061588be7` |
| bench-neon-rain | qual | 512x320 | 25 | 12.10 | av1+aac | 48k/2ch -35.5 dB | - | `90cecefea2553036` |
| bench-alpine-steam | qual | 512x320 | 25 | 12.11 | av1+aac | 48k/2ch -35.5 dB | - | `292cdef369ddde68` |
| demo-campfire-dusk | demo | 768x512 | 49 | 19.66 | av1+aac | 48k/2ch -12.9 dB | - | `1e2c159b5448c78a` |

### reference videos

**Golden Retriever on Sunny Beach** (`bench-golden-beach`, 512x320, 25f @ 24fps, 11.58 s). Prompt: `A golden retriever running on a sunny beach with waves crashing`

- Video MP4: [bench-golden-beach.mp4](stats/videos/ltx-2.5-bf16-m5-ultra/bench-golden-beach.mp4)

![Golden Retriever on Sunny Beach](stats/videos/ltx-2.5-bf16-m5-ultra/bench-golden-beach.poster.png)

**Rainy Neon Tokyo Street** (`bench-neon-rain`, 512x320, 25f @ 24fps, 12.10 s). Prompt: `Cinematic wide shot of a neon-lit Tokyo street at night in steady rain, glowing red and cyan reflections on wet asphalt, steady rainfall and distant city ambiance`

- Video MP4: [bench-neon-rain.mp4](stats/videos/ltx-2.5-bf16-m5-ultra/bench-neon-rain.mp4)

![Rainy Neon Tokyo Street](stats/videos/ltx-2.5-bf16-m5-ultra/bench-neon-rain.poster.png)

**Alpine Steam Viaduct** (`bench-alpine-steam`, 512x320, 25f @ 24fps, 12.11 s). Prompt: `A vintage black steam locomotive crossing a stone viaduct in snowy alpine mountains, billowing white steam rising into crisp air, rhythmic chugging and echoing mountain wind`

- Video MP4: [bench-alpine-steam.mp4](stats/videos/ltx-2.5-bf16-m5-ultra/bench-alpine-steam.mp4)

![Alpine Steam Viaduct](stats/videos/ltx-2.5-bf16-m5-ultra/bench-alpine-steam.poster.png)

**Twilight Campfire & Acoustic Guitar** (`demo-campfire-dusk`, 768x512, 49f @ 24fps, 19.66 s). Prompt: `Close-up of a crackling campfire at dusk beside a calm pine forest lake, warm orange embers drifting into the twilight sky, gentle fire crackle and soft acoustic guitar chords`

- Video MP4: [demo-campfire-dusk.mp4](stats/videos/ltx-2.5-bf16-m5-ultra/demo-campfire-dusk.mp4)

![Twilight Campfire & Acoustic Guitar](stats/videos/ltx-2.5-bf16-m5-ultra/demo-campfire-dusk.poster.png)

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 94%; total = 2048.00M  us; engine: {"schema_version": 1, "context_fitted": false, "process": {" |
| videos | pass: 4/4 videos generated; 512x320 25f 11.58 s; demo 768x512 49f 19.66 s; repeat exact 1/1; refusals 4/4 |
| memory-after | measured: mac: System-wide memory free percentage: 94%; total = 2048.00M  us; engine: {"schema_version": 1, "context_fitted": false, "process": {" |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-31 20:22 | videos-ltx25 | done |  |  |  |  |

## LTX-2.5 on 1x NVIDIA RTX 5090 (32 GB), Linux

Target `ltx-2.5-bf16-rtx-5090`: LTX-2.5 Official BF16 (22B dual-stream audio-video DiT async-streamed + Gemma 4 12B + Diffusion Video VAE + 48 kHz stereo vocoder), TensorFold native CUDA sm_120 on 1x RTX 5090. Engine: TensorFold native, CUDA; served as `LTX-2.5`. Weights: BF16 (Official), 22B DiT + 12B Gemma 4 params, 66.2 GiB weights (39.13 GiB 22B DiT (async-streamed) + 24.46 GiB Gemma 4 (resident) + 2.64 GiB VAEs). Recipe: [github.com/cantkow/ltx-2.5-bf16-tensorfold](https://github.com/cantkow/ltx-2.5-bf16-tensorfold). Latest: run `20261231-202409-videos-ltx25` (2026-12-31 20:24, plan videos-ltx25, done).

Serving: engine_commit `56002c27e0`; served_model `{"object": "list", "data": [{"id": "ltx-2.5", "object": "model", "created": 1798748649, "o`

### videos

| case | kind | size | frames | wall (s) | codecs | audio | determinism | sha256 |
|---|---|---|---:|---:|---|---|---|---|
| bench-golden-beach | qual | 512x320 | 25 | 41.84 | h264+aac | 48k/2ch -16.3 dB | repeat exact | `3f62f1961e353c74` |
| bench-neon-rain | qual | 512x320 | 25 | 37.45 | h264+aac | 48k/2ch -16.6 dB | - | `f7f4751d36d706fe` |
| bench-alpine-steam | qual | 512x320 | 25 | 48.11 | h264+aac | 48k/2ch -20.7 dB | - | `a893178332a03f59` |
| demo-campfire-dusk | demo | 768x512 | 49 | 42.96 | h264+aac | 48k/2ch -14.4 dB | - | `280c499a7327b190` |

### reference videos

**Golden Retriever on Sunny Beach** (`bench-golden-beach`, 512x320, 25f @ 24fps, 41.84 s). Prompt: `A golden retriever running on a sunny beach with waves crashing`

- Video MP4: [bench-golden-beach.mp4](stats/videos/ltx-2.5-bf16-rtx-5090/bench-golden-beach.mp4)

![Golden Retriever on Sunny Beach](stats/videos/ltx-2.5-bf16-rtx-5090/bench-golden-beach.poster.png)

**Rainy Neon Tokyo Street** (`bench-neon-rain`, 512x320, 25f @ 24fps, 37.45 s). Prompt: `Cinematic wide shot of a neon-lit Tokyo street at night in steady rain, glowing red and cyan reflections on wet asphalt, steady rainfall and distant city ambiance`

- Video MP4: [bench-neon-rain.mp4](stats/videos/ltx-2.5-bf16-rtx-5090/bench-neon-rain.mp4)

![Rainy Neon Tokyo Street](stats/videos/ltx-2.5-bf16-rtx-5090/bench-neon-rain.poster.png)

**Alpine Steam Viaduct** (`bench-alpine-steam`, 512x320, 25f @ 24fps, 48.11 s). Prompt: `A vintage black steam locomotive crossing a stone viaduct in snowy alpine mountains, billowing white steam rising into crisp air, rhythmic chugging and echoing mountain wind`

- Video MP4: [bench-alpine-steam.mp4](stats/videos/ltx-2.5-bf16-rtx-5090/bench-alpine-steam.mp4)

![Alpine Steam Viaduct](stats/videos/ltx-2.5-bf16-rtx-5090/bench-alpine-steam.poster.png)

**Twilight Campfire & Acoustic Guitar** (`demo-campfire-dusk`, 768x512, 49f @ 24fps, 42.96 s). Prompt: `Close-up of a crackling campfire at dusk beside a calm pine forest lake, warm orange embers drifting into the twilight sky, gentle fire crackle and soft acoustic guitar chords`

- Video MP4: [demo-campfire-dusk.mp4](stats/videos/ltx-2.5-bf16-rtx-5090/demo-campfire-dusk.mp4)

![Twilight Campfire & Acoustic Guitar](stats/videos/ltx-2.5-bf16-rtx-5090/demo-campfire-dusk.poster.png)

### checks

| check | result |
|---|---|
| memory-idle | measured: engine: {"schema_version": 1, "context_fitted": false, "device": {"a |
| videos | pass: 4/4 videos generated; 512x320 25f 41.84 s; demo 768x512 49f 42.96 s; repeat exact 1/1; refusals 4/4 |
| memory-after | measured: engine: {"schema_version": 1, "context_fitted": false, "device": {"a |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-31 20:24 | videos-ltx25 | done |  |  |  |  |

## Magenta RealTime 3 (mrt3_base) on 1x Apple M5 Ultra (512 GB), macOS

Target `magenta-rt3-m5`: Magenta RealTime 3 (mrt3_base), BF16 Depthformer + FP32 SpectroStream + MusicCoCa flow mapper, TensorFold native Metal on one M5 Ultra (25 Hz 48 kHz stereo music + full-duplex A2A). Engine: TensorFold native, Metal; served as `mrt3_base`. Weights: BF16 + FP32 Audio (Official), 2.4B params, 9.14 GiB weights (BF16 Depthformer + FP32 SpectroStream + MusicCoCa). Recipe: [github.com/cantkow/magenta-rt3-m5-ultra](https://github.com/cantkow/magenta-rt3-m5-ultra). Latest: run `20261210-084454-music` (2026-12-10 08:44, plan music, done).

Serving: engine_commit `7cae8b66`; binary_sha256 `292436fffaf3b8f67284ac3e108f150507ed8115e4f97db117d58a8173797e51`; served_info `{"model":"mrt3_base","depthformer_mb":4613.1,"codec":true,"musiccoca":true,"mapper":true,"`; chip `Apple M5 Ultra; 549755813888; 27.2.1`

### music

| case | audio (s) | wall (s) | steady ms/frame | x RT | rms L/R | repeat |
|---|---:|---:|---:|---:|---|---|
| text-piano | 4.0 | 2.602 | 22.36 | 1.79x | 0.083/0.122 | identical |
| prompt-blend | 4.0 | 2.763 | 22.29 | 1.79x | 0.235/0.240 | - |
| no-mapper | 2.0 | 1.345 | 21.76 | 1.84x | 0.008/0.010 | - |
| a2a-bass-drums | 2.0 | 1.464 | 24.66 | 1.62x | 0.099/0.088 | - |
| ws_stream (50f) | 2.0 | 2.259 | 21.99 | 1.82x | 0.109/0.134 | morphed |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 27%; total = 1024.00M  us; engine: {"depthformer_mb":4613.1,"spectrostream_mb":246.9,"gpu_peak_ |
| music | pass: 4/4 cases, peak 1.84x RT, best 21.8 ms/frame, WS 50f (1.82x RT), 2/2 refusals |
| memory-after | measured: mac: System-wide memory free percentage: 26%; total = 1024.00M  us; engine: {"depthformer_mb":4613.1,"spectrostream_mb":246.9,"gpu_peak_ |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-10 08:44 | music | done |  |  |  |  |
| 2026-12-10 08:42 | music | done |  |  |  |  |

## MAGI-2 on 1x Apple M5 Ultra (512 GB), macOS

Target `magi2-bf16-m5-ultra-512`: MAGI-2 Official BF16 (482B MoE joint audio-video DiT + Qwen3.5-27B + TurboVAED + 44.1 kHz stereo EAR-VAE), TensorFold native Metal on 1x Apple M5 Ultra (512 GB). Engine: TensorFold native, Metal; served as `MAGI-2`. Weights: BF16 (Official), 482B MoE DiT + 27B Qwen3.5 params, 951.5 GiB weights (898.81 GiB 482B MoE DiT (15/36 layers UBC-cached + 21/36 SSD-streamed) + 51.75 GiB Qwen3.5-27B (phase-unloaded) + 0.95 GiB TurboVAED/EAR-VAE). Latest: run `20270102-130128-videos-magi2` (2027-01-02 13:01, plan videos-magi2, done).

Serving: engine_commit `2d0a2eb67d`; binary_sha256 `13c7107355efb176f186b6aac5d2cf322522d68d08295551c46b9e4907d41aff`; served_model `{"object": "list", "data": [{"id": "MAGI-2", "object": "model", "created": 1798894891, "ow`; chip `Apple M5 Ultra; 549755813888; 27.2.1`

### videos

| case | kind | size | frames | wall (s) | codecs | audio | determinism | sha256 |
|---|---|---|---:|---:|---|---|---|---|
| bench-golden-beach | qual | 896x512 | 21 | 1437.68 | av1+aac | 44.1k/2ch -30.1 dB | - | `26a3f599b0f1836c` |
| bench-neon-rain | qual | 896x512 | 21 | 1431.28 | av1+aac | 44.1k/2ch -35.2 dB | - | `b763bd4045e8272b` |
| bench-alpine-steam | qual | 896x512 | 21 | 1433.51 | av1+aac | 44.1k/2ch -26.7 dB | - | `36954af809829a6c` |

### reference videos

**Golden Retriever on Sunny Beach** (`bench-golden-beach`, 896x512, 21f @ 12.5fps, 1437.68 s). Prompt: `A golden retriever running on a sunny beach with waves crashing`

- Video MP4: [bench-golden-beach.mp4](stats/videos/magi2-bf16-m5-ultra-512/bench-golden-beach.mp4)

![Golden Retriever on Sunny Beach](stats/videos/magi2-bf16-m5-ultra-512/bench-golden-beach.poster.png)

**Rainy Neon Tokyo Street** (`bench-neon-rain`, 896x512, 21f @ 12.5fps, 1431.28 s). Prompt: `Cinematic wide shot of a neon-lit Tokyo street at night in steady rain, glowing red and cyan reflections on wet asphalt, steady rainfall and distant city ambiance`

- Video MP4: [bench-neon-rain.mp4](stats/videos/magi2-bf16-m5-ultra-512/bench-neon-rain.mp4)

![Rainy Neon Tokyo Street](stats/videos/magi2-bf16-m5-ultra-512/bench-neon-rain.poster.png)

**Alpine Steam Viaduct** (`bench-alpine-steam`, 896x512, 21f @ 12.5fps, 1433.51 s). Prompt: `A vintage black steam locomotive crossing a stone viaduct in snowy alpine mountains, billowing white steam rising into crisp air, rhythmic chugging and echoing mountain wind`

- Video MP4: [bench-alpine-steam.mp4](stats/videos/magi2-bf16-m5-ultra-512/bench-alpine-steam.mp4)

![Alpine Steam Viaduct](stats/videos/magi2-bf16-m5-ultra-512/bench-alpine-steam.poster.png)

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 95%; total = 1024.00M  us; engine: {"schema_version": 1, "context_fitted": false, "process": {" |
| videos | pass: 3/3 videos generated; 896x512 21f 1437.68 s; refusals 4/4 |
| memory-after | measured: mac: System-wide memory free percentage: 91%; total = 1024.00M  us; engine: {"schema_version": 1, "context_fitted": false, "process": {" |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2027-01-02 13:01 | videos-magi2 | done |  |  |  |  |

## MiniMax-M3.1-Flash, EXL3 3.06 bpw (Mia-AiLab EAQ v1), 32k context on 2x NVIDIA DGX Spark (GB10, 128 GB unified each), TP=2 over RoCE

Target `minimax-m31-exl3-gb10x2`: MiniMax-M3.1-Flash, Mia-AiLab EXL3 3.06 bpw as published, DSpark drafts, 32k x 2 streams, TensorFold native CUDA, TP=2 on two DGX Sparks. Engine: TensorFold native, CUDA; served as `MiniMax-M3.1-Flash`. Weights: EXL3 3.06bpw, 431B params, 158.9 GiB weights (158.9 GiB EXL3 3.06bpw weights incl. vision tower). Latest: run `20261028-034040-quick` (2026-10-28 03:40, plan quick, done).

Serving: engine_commit `aad9d2b8a; 0`; binary_sha256 `c23f2266dc7647101818eb9680c25ca75fc8704d13152c39e4ecf29a2dffacf5`; checkpoint_revision `Mia-AiLab/MiniMax-M3.1-Flash-EXL3-EAQ-v1-3.06-bpw c33e7a6619f0f12ac99098e07ec5e56acb7eeda9`; server_args `TF_MINIMAX_RANK=0 TF_MINIMAX_WORLD=2 NCCL_SOCKET_IFNAME=enp1s0f1np1 NCCL_IB_HCA=rocep1s0f1`; suite_commit `277c842a1481`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 24.6 (24.6) | 39.6 (39.6) | 29.7 (29.7) | 30.3 (30.3) | 0.59-0.64 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.708 | 3.41 | 50% | 87.21 | 12 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 24.4 (24.4) | 38.8 (38.8) | 28.9 (28.9) | 30.4 (30.4) | 0.59-0.64 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.658 | 3.238 | 51% | 86.77 | 13 |

### suite

| check | passed |
|---|---:|
| soak | 60/60 |
| drafts | 12/12 |
| concurrent | 12/12 |
| streaming | 4/4 |
| multiturn | 8/8 |
| stop | 3/3 |
| thinking | 10/10 |
| copy | 2/2 |
| max-tokens | 3/3 |

### checks

| check | result |
|---|---|
| memory-idle | measured: head 27.1 GiB available; worker 26.0 GiB available |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | pass: resumed == again: True; cold (after a restart): True; cached 4096 of 4725; ttft resumed 1.623s, cold 10.031s |
| urls | FAIL: public 400; loopback 400; http 400; unexpected: ['public'] |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-10-28 03:40 | quick | done | 39.6 |  |  | 114/114 |
| 2026-10-28 03:26 | speed | done | 38.5 |  |  |  |
| 2026-10-28 02:59 | glm-vision | done |  |  |  | 3/6 |
| 2026-10-28 02:31 | quick | done | 38.1 |  |  | 114/114 |
| 2026-10-28 02:16 | speed | done | 39.2 |  |  |  |

## MiniMax-M3.1-Flash, EXL3 3.06 bpw (Mia-AiLab EAQ v1), 256k context on 1x Apple M5 Ultra (256 GB unified), macOS

Target `minimax-m31-exl3-m5`: MiniMax-M3.1-Flash, EXL3 3.06 bpw (Mia-AiLab EAQ v1), 256k context, TensorFold native Metal on one M5 Ultra. Engine: TensorFold native, Metal; served as `MiniMax-M3.1-Flash`. Weights: EXL3 3.06bpw, 431B params, 158.9 GiB weights (158.9 GiB EXL3 3.06bpw weights incl. vision tower). Recipe: [github.com/cantkow/minimax-m31-flash-exl3-m5-ultra](https://github.com/cantkow/minimax-m31-flash-exl3-m5-ultra). Latest: run `20261029-182420-minimax-math500` (2026-10-29 18:24, plan minimax-math500, done).

Serving: engine_commit `af3573193`; binary_sha256 `90f54df38bb95056e4520d4d5a2b7c6baec75bcad6190711b9bdedbc813cdb8c`; served_model `{"object": "list", "data": [{"id": "MiniMax-M3.1-Flash", "object": "model", "created": 179`; chip `Apple M5 Ultra; 274877906944`; suite_commit `21db9b23f7be`

### suite

| check | passed |
|---|---:|
| math500 | 422/500 |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 32%; total = 4096.00M  us |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-10-29 18:24 | minimax-math500 | done |  |  |  | 422/500 |
| 2026-10-29 18:23 | glm-vision | done |  |  |  | 15/22 |
| 2026-10-29 15:57 | glm-vision | done |  |  |  | 15/22 |
| 2026-10-29 15:25 | speed | done | 33.6 |  |  |  |
| 2026-10-29 15:04 | speed | done | 33.5 |  |  |  |
| 2026-10-29 15:03 | glm-vision | done |  |  |  | 15/22 |
| 2026-10-29 14:44 | quick | done | 34.6 |  |  | 114/114 |
| 2026-10-29 13:49 | speed | done | 40.1 |  |  |  |
| 2026-10-29 13:29 | speed | done | 33.4 |  |  |  |
| 2026-10-29 13:28 | glm-vision | done |  |  |  | 15/22 |
| 2026-10-29 13:09 | quick | done | 33.3 |  |  | 114/114 |
| 2026-10-29 12:23 | speed | done | 39.6 |  |  |  |
| 2026-10-29 12:02 | speed | done | 32.6 |  |  |  |
| 2026-10-29 12:01 | glm-vision | done |  |  |  | 15/22 |
| 2026-10-29 11:42 | quick | done | 33.0 |  |  | 114/114 |
| 2026-10-29 10:36 | speed | done | 25.6 |  |  |  |
| 2026-10-29 10:12 | speed | done | 25.3 |  |  |  |
| 2026-10-29 10:11 | glm-vision | done |  |  |  | 15/22 |
| 2026-10-29 09:48 | quick | done | 25.5 |  |  | 114/114 |
| 2026-10-29 08:50 | speed | done | 20.0 |  |  |  |
| 2026-10-29 08:23 | quick | done | 20.1 |  |  | 114/114 |
| 2026-10-29 07:51 | speed | done | 19.5 |  |  |  |
| 2026-10-29 07:50 | glm-vision | done |  |  |  | 15/22 |
| 2026-10-29 07:24 | quick | done | 19.5 |  |  | 114/114 |
| 2026-10-29 06:55 | speed | done | 19.5 |  |  |  |
| 2026-10-29 06:54 | glm-vision | done |  |  |  | 15/22 |
| 2026-10-29 06:29 | quick | done | 19.5 |  |  | 114/114 |

## MiniMax-M3.1-Flash, MLX mixed 3-bit (mix256k), 144k context on 1x Apple M5 Ultra (256 GB unified), macOS

Target `minimax-m31-mix256k-m5`: MiniMax-M3.1-Flash, MLX mixed 3-bit (mix256k), 144k context, TensorFold native Metal on one M5 Ultra. Engine: TensorFold native, Metal; served as `MiniMax-M3.1-Flash`. Weights: MLX mixed 3/4-bit (mix256k), 431B params, 189.2 GiB weights. Recipe: [github.com/cantkow/minimax-m31-flash-mlx-m5-ultra](https://github.com/cantkow/minimax-m31-flash-mlx-m5-ultra). Latest: run `20261027-233821-glm-vision` (2026-10-27 23:38, plan glm-vision, done).

Serving: engine_commit `16ef3b31b`; binary_sha256 `995f469d85230291c7ef5b6ff101dad5aea9de874847facb72a2a5a4bc073eda`; served_model `{"object": "list", "data": [{"id": "MiniMax-M3.1-Flash", "object": "model", "created": 179`; chip `Apple M5 Ultra; 274877906944`; suite_commit `a7ba7e392d57-dirty`

### suite-vision

| check | passed |
|---|---:|
| vision | 3/6 |
| vision-concurrent | 12/16 |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-10-27 23:38 | glm-vision | done |  |  |  | 15/22 |
| 2026-10-27 23:22 | quick | done | 58.2 |  |  | 114/114 |
| 2026-10-27 06:06 | glm-vision | done |  |  |  | 3/6 |
| 2026-10-27 05:40 | quick | done | 55.8 |  |  | 114/114 |
| 2026-10-26 23:32 | dsv41-quality-off | done |  |  |  | 1402/1614 |
| 2026-10-26 23:31 | glm-vision | done |  |  |  | 3/6 |
| 2026-10-26 23:29 | glm-vision | done |  |  |  | 3/6 |
| 2026-10-26 23:19 | glm-vision | done |  |  |  | 3/6 |
| 2026-10-26 23:03 | quick | done | 58.5 |  |  | 114/114 |
| 2026-10-25 08:05 | quick | done | 59.2 |  |  | 114/114 |
| 2026-10-24 20:24 | dsv41-quality-off | done |  |  |  | 1388/1614 |
| 2026-10-24 19:30 | quick | done | 58.9 |  |  | 114/114 |
| 2026-10-24 18:31 | quick | done | 58.1 |  |  | 114/114 |
| 2026-10-24 18:26 | speed | done | 58.9 |  |  |  |
| 2026-10-24 16:05 | quick | done | 57.4 |  |  | 114/114 |
| 2026-10-24 13:49 | quick | done | 57.6 |  |  | 114/114 |
| 2026-10-24 11:56 | quick | done | 56.4 |  |  | 114/114 |
| 2026-10-24 11:07 | quick | done | 54.7 |  |  | 114/114 |
| 2026-10-24 09:03 | quick | done | 54.9 |  |  | 114/114 |
| 2026-10-24 03:42 | mlx-speed | done | 44.0 |  |  |  |
| 2026-10-24 00:46 | dsv41-quality-off | done |  |  |  | 1401/1614 |
| 2026-10-24 00:45 | structured | done |  |  |  |  |
| 2026-10-24 00:39 | speed | done | 57.9 |  |  |  |

## MiniMax-M3.1-Flash, MLX mixed 4/3-bit (mix34) on 1x Apple M5 Ultra (256 GB unified), macOS

Target `minimax-m31-mix34-m5`: MiniMax-M3.1-Flash, MLX mixed 4/3-bit (mix34), TensorFold native Metal on one M5 Ultra. Engine: TensorFold native, Metal; served as `MiniMax-M3.1-Flash`. Weights: MLX mixed 4/3-bit (mix34), 431B params, 203.7 GiB weights. Recipe: [github.com/cantkow/minimax-m31-flash-mlx-m5-ultra](https://github.com/cantkow/minimax-m31-flash-mlx-m5-ultra). Latest: run `20261027-235721-quick` (2026-10-27 23:57, plan quick, aborted: minimax-m31-mix34-m5 never came up after 1 starts).

Serving: engine_commit `16ef3b31b`; binary_sha256 `995f469d85230291c7ef5b6ff101dad5aea9de874847facb72a2a5a4bc073eda`; served_model `{"object": "list", "data": [{"id": "MiniMax-M3.1-Flash", "object": "model", "created": 179`; chip `Apple M5 Ultra; 274877906944`; suite_commit `a7ba7e392d57-dirty`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 41.0 (41.0) | 63.4 (63.4) | 47.6 (47.6) | 54.5 (54.5) | 0.32-0.34 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.224 | 1.839 | 66% | 43.09 | 12 |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 16%; total = 4096.00M  us |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-10-27 23:57 | quick | aborted: minimax-m31-mix34-m5 never came up after 1 starts | 63.4 |  |  |  |
| 2026-10-27 23:50 | glm-vision | done |  |  |  | 15/22 |
| 2026-10-27 06:26 | glm-vision | done |  |  |  | 3/6 |
| 2026-10-27 06:09 | quick | done | 61.3 |  |  | 114/114 |
| 2026-10-25 01:49 | dsv41-quality-off | done |  |  |  | 1389/1614 |
| 2026-10-24 19:01 | quick | done | 59.2 |  |  | 114/114 |
| 2026-10-24 18:55 | speed | done | 58.5 |  |  |  |
| 2026-10-24 16:21 | quick | done | 65.1 |  |  | 114/114 |
| 2026-10-24 14:06 | quick | done | 65.1 |  |  | 114/114 |
| 2026-10-24 13:20 | quick | done | 66.1 |  |  | 114/114 |
| 2026-10-24 05:59 | quick | done | 65.2 |  |  | 114/114 |
| 2026-10-24 04:09 | quick | done | 66.6 |  |  | 114/114 |
| 2026-10-23 21:17 | dsv41-quality-off | done |  |  |  | 1393/1614 |
| 2026-10-23 21:16 | structured | done |  |  |  |  |
| 2026-10-23 21:07 | structured | done |  |  |  |  |
| 2026-10-23 21:01 | mlx-speed | done | 43.3 |  |  |  |
| 2026-10-23 20:52 | speed | done | 65.9 |  |  |  |
| 2026-10-23 20:28 | speed | aborted: minimax-m31-mix34-m5 never came up after 1 starts | 64.3 |  |  |  |

## MiniMax-M3.1-Flash, NVFP4 (15 MoE layers) + 3-bit refit, dense NVFP4, MXFP8 head, 32k context on 2x NVIDIA DGX Spark (GB10, 128 GB unified each), TP=2 over RoCE

Target `minimax-m31-nvfp4mix-dense4-gb10x2`: MiniMax-M3.1-Flash, NVFP4 x 15 layers + 3-bit, dense NVFP4 + MXFP8 head, DSpark drafts, 32k x 2 streams, TensorFold native CUDA, TP=2 on two DGX Sparks. Engine: TensorFold native, CUDA; served as `MiniMax-M3.1-Flash`. Weights: NVFP4 + 3-bit refit (4-bit dense), 431B params. Recipe: [github.com/cantkow/minimax-m31-flash-nvfp4-2x-dgx-sparks](https://github.com/cantkow/minimax-m31-flash-nvfp4-2x-dgx-sparks). Latest: run `20261026-215020-minimax-thinking` (2026-10-26 21:50, plan minimax-thinking, done).

Serving: engine_commit `1d559dd44; 9`; binary_sha256 `09ac4a25886400303603ffa9221dc29816f77b4821d9a612605d67f242b5ae07`; checkpoint_mix `[20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 31, 49, 52, 57, 59] ['qkv', 'o', 'mlp']`; checkpoint_sha256 `b21fdee27b56408db9f77bb2dc22b93224960d419106db758007d00e9cf43711`; server_args `TF_MINIMAX_RANK=0 TF_MINIMAX_WORLD=2 NCCL_SOCKET_IFNAME=enp1s0f1np1 NCCL_IB_HCA=rocep1s0f1`; suite_commit `a7ba7e392d57`

### suite-thinking

| check | passed |
|---|---:|
| gsm8k | 242/250 |

### checks

| check | result |
|---|---|
| thinking | pass: thinking on: 10/10 right, 10/10 with reasoning_content, 0 leaks, 0 errors, 0 cut at 29696 tokens |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-10-26 21:50 | minimax-thinking | done |  |  |  | 242/250 |
| 2026-10-26 21:32 | minimax-thinking | done |  |  |  | 240/250 |
| 2026-10-26 20:00 | minimax-quality-off | done |  |  |  | 940/1114 |
| 2026-10-26 19:27 | quick | done | 44.7 |  |  | 114/114 |
| 2026-10-26 19:10 | speed3 | done | 45.2 |  |  |  |
| 2026-10-26 17:41 | quick | done | 45.6 |  |  | 114/114 |
| 2026-10-26 17:27 | speed | done | 45.8 |  |  |  |
| 2026-10-26 13:39 | quick | done | 43.3 |  |  | 114/114 |
| 2026-10-26 13:17 | speed | done | 43.1 |  |  |  |

## MiniMax-M3.1-Flash, NVFP4 (15 MoE layers) + 3-bit refit, 32k context on 2x NVIDIA DGX Spark (GB10, 128 GB unified each), TP=2 over RoCE

Target `minimax-m31-nvfp4mix-gb10x2`: MiniMax-M3.1-Flash, NVFP4 x 15 layers + 3-bit, DSpark drafts, 32k x 2 streams, TensorFold native CUDA, TP=2 on two DGX Sparks. Engine: TensorFold native, CUDA; served as `MiniMax-M3.1-Flash`. Weights: NVFP4 + 3-bit refit, 431B params. Recipe: [github.com/cantkow/minimax-m31-flash-nvfp4-2x-dgx-sparks](https://github.com/cantkow/minimax-m31-flash-nvfp4-2x-dgx-sparks). Latest: run `20261026-222738-quick` (2026-10-26 22:27, plan quick, done).

Serving: engine_commit `1d559dd44; 13`; binary_sha256 `67ab85c6e9ba163e87cbdb0dabdcd7e7eda1213453b2536165eab57525306a24`; checkpoint_mix `[20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 31, 49, 52, 57, 59]`; server_args `TF_MINIMAX_RANK=0 TF_MINIMAX_WORLD=2 NCCL_SOCKET_IFNAME=enp1s0f1np1 NCCL_IB_HCA=rocep1s0f1`; suite_commit `277c842a1481`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 23.0 (23.0) | 40.6 (40.6) | 24.7 (24.7) | 32.2 (32.2) | 0.47-0.51 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.698 | 3.526 | 48% | 89.45 | 12 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 22.1 (22.1) | 39.5 (39.5) | 24.7 (24.7) | 31.5 (31.5) | 0.47-0.51 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.713 | 3.771 | 45% | 92.14 | 13 |

### suite

| check | passed |
|---|---:|
| soak | 60/60 |
| drafts | 12/12 |
| concurrent | 12/12 |
| streaming | 4/4 |
| multiturn | 8/8 |
| stop | 3/3 |
| thinking | 10/10 |
| copy | 2/2 |
| max-tokens | 3/3 |

### checks

| check | result |
|---|---|
| memory-idle | measured: head 8.2 GiB available; worker 7.9 GiB available |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | pass: resumed == again: True; cold (after a restart): True; cached 4096 of 4826; ttft resumed 0.993s, cold 5.132s |
| urls | FAIL: public 400; loopback 400; http 400; unexpected: ['public'] |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-10-26 22:27 | quick | done | 40.6 |  |  | 114/114 |
| 2026-10-26 22:11 | speed | done | 40.9 |  |  |  |
| 2026-10-26 13:22 | quick | done | 40.7 |  |  | 114/114 |
| 2026-10-26 10:51 | speed | done | 40.5 |  |  |  |
| 2026-10-26 06:04 | quick | done | 41.1 |  |  | 114/114 |
| 2026-10-26 05:29 | speed | done | 39.9 |  |  |  |
| 2026-10-26 03:16 | quick | done | 39.9 |  |  | 114/114 |
| 2026-10-26 01:40 | quick | done | 34.3 |  |  | 114/114 |

## MOSS-Image-SFT on 1x Apple M5 Ultra (256 GB), macOS

Target `moss-image-sft-m5`: MOSS-Image-SFT BF16 (5B DiT + Qwen3.5 encoder + FLUX.2 Winograd VAE), TensorFold native Metal on one M5 Ultra. Engine: TensorFold native, Metal; served as `moss-image-sft`. Weights: BF16 (Official), 5.1B + TE/VAE params, 25.3 GiB weights. Recipe: [github.com/cantkow/moss-image-base-bf16-m5-ultra](https://github.com/cantkow/moss-image-base-bf16-m5-ultra). Latest: run `20261222-151753-images` (2026-12-22 15:17, plan images, done).

Serving: engine_commit `5e4b1fcffa`; binary_sha256 `9ba0199012293bdcb4af4aee0f29542c245851644d1bd921a2e4f351531152e0`; served_model `{"object": "list", "data": [{"id": "moss-image-sft", "object": "model", "created": 1797952`; chip `Apple M5 Ultra; 274877906944; 27.2.1`

### images

| case | mode | size | steps | wall (s) | s/step | quality / determinism | sha256 |
|---|---|---|---:|---:|---:|---|---|
| euler-50 | generate | 1024x1024 | 50 | 148.74 | 2.975 | - | `14b50450a7f1f3ca` |
| dpm2m-28 | generate | 1024x1024 | 28 | 80.53 | 2.876 | 33.6 dB, 1.85x | `98338ebf8e749246` |
| dpm2m-28-cfg075 | generate | 1024x1024 | 28 | 76.12 | 2.718 | 32.1 dB, 1.95x | `65a567e3401fc662` |
| teacache-50 | generate | 1024x1024 | 50 | 46.65 | 0.933 | 22.6 dB, 3.19x | `8c493f336605eea3` |
| fast-combo | generate | 1024x1024 | 28 | 28.21 | 1.008 | 22.6 dB, 5.27x | `d831f3de3d62d6a7` |
| stream-repeat-512 | generate | 512x512 | 10 | 2.66 | 0.266 | repeat exact, stream exact | `18515ef50f17b161` |
| bench-fox-sign | generate | 1024x1024 | 28 | 76.49 | 2.732 | - | `48f844f2cc252f31` |
| bench-poster-type | generate | 1024x1024 | 28 | 74.90 | 2.675 | - | `7a56164fde7536b7` |
| bench-neon-ramen | generate | 1024x1024 | 28 | 79.11 | 2.825 | - | `370b768184f5a5bd` |
| bench-watch-macro | generate | 1024x1024 | 28 | 73.01 | 2.607 | - | `83348817408c4854` |
| bench-botanical-ink | generate | 1024x1024 | 28 | 77.49 | 2.768 | - | `6a331248c3d23af5` |
| bench-cathedral-light | generate | 1024x1024 | 28 | 74.81 | 2.672 | - | `0f167ddeae12b184` |

### reference images

**50-Step Euler Baseline** (`euler-50`, 1024x1024, 50 steps, 148.74 s). Prompt: `A red fox sitting in fresh snow at dawn, soft golden light, a wooden sign beside it reads "MOSS".`

![50-Step Euler Baseline](stats/images/moss-image-sft-m5/euler-50.png)

**DPM++ 2M (28 steps)** (`dpm2m-28`, 1024x1024, 28 steps, 80.53 s). Prompt: `A red fox sitting in fresh snow at dawn, soft golden light, a wooden sign beside it reads "MOSS".`

![DPM++ 2M (28 steps)](stats/images/moss-image-sft-m5/dpm2m-28.png)

**DPM++ 2M + CFG Stop 0.75** (`dpm2m-28-cfg075`, 1024x1024, 28 steps, 76.12 s). Prompt: `A red fox sitting in fresh snow at dawn, soft golden light, a wooden sign beside it reads "MOSS".`

![DPM++ 2M + CFG Stop 0.75](stats/images/moss-image-sft-m5/dpm2m-28-cfg075.png)

**Euler + TeaCache 0.15** (`teacache-50`, 1024x1024, 50 steps, 46.65 s). Prompt: `A red fox sitting in fresh snow at dawn, soft golden light, a wooden sign beside it reads "MOSS".`

![Euler + TeaCache 0.15](stats/images/moss-image-sft-m5/teacache-50.png)

**Turbo Combo (DPM++ 2M + TeaCache + CFG 0.75)** (`fast-combo`, 1024x1024, 28 steps, 28.21 s). Prompt: `A red fox sitting in fresh snow at dawn, soft golden light, a wooden sign beside it reads "MOSS".`

![Turbo Combo (DPM++ 2M + TeaCache + CFG 0.75)](stats/images/moss-image-sft-m5/fast-combo.png)

**512x512 SSE Stream + Repeat** (`stream-repeat-512`, 512x512, 10 steps, 2.66 s). Prompt: `A red fox sitting in fresh snow at dawn, soft golden light, a wooden sign beside it reads "MOSS".`

![512x512 SSE Stream + Repeat](stats/images/moss-image-sft-m5/stream-repeat-512.png)

**Dawn Fox & Painted Sign** (`bench-fox-sign`, 1024x1024, 28 steps, 76.49 s). Prompt: `A red fox sitting in fresh snow at dawn, soft golden light, a rustic wooden sign beside it clearly painted with the words "TENSORFOLD BENCHMARK".`

![Dawn Fox & Painted Sign](stats/images/moss-image-sft-m5/bench-fox-sign.png)

**Swiss Graphic Poster** (`bench-poster-type`, 1024x1024, 28 steps, 74.90 s). Prompt: `Minimalist Swiss graphic design exhibition poster on matte off-white paper with bold black geometric typography reading "LOCAL METAL 4", red accent circle, crisp Swiss grid layout, subtitle "APPLE SILICON 2026".`

![Swiss Graphic Poster](stats/images/moss-image-sft-m5/bench-poster-type.png)

**Rainy Tokyo Ramen Alley** (`bench-neon-ramen`, 1024x1024, 28 steps, 79.11 s). Prompt: `Rainy Tokyo alleyway at night, warm glowing neon sign reading "RAMEN 24H" reflected in wet cobblestone puddles, steam rising from a small wooden counter, cinematic 35mm photography.`

![Rainy Tokyo Ramen Alley](stats/images/moss-image-sft-m5/bench-neon-ramen.png)

**Chronograph Watch Macro** (`bench-watch-macro`, 1024x1024, 28 steps, 73.01 s). Prompt: `Studio macro product photograph of a mechanical chronograph wristwatch resting on dark slate stone, brushed titanium case, sapphire crystal catching soft key light, visible blued steel hands and crisp dial numerals, shallow depth of field.`

![Chronograph Watch Macro](stats/images/moss-image-sft-m5/bench-watch-macro.png)

**Monarch Botanical Plate** (`bench-botanical-ink`, 1024x1024, 28 steps, 77.49 s). Prompt: `Detailed vintage botanical field-guide illustration of a monarch butterfly resting on a blooming orange milkweed branch, fine ink linework and delicate watercolor washes on aged cream parchment, small handwritten Latin label "Danaus plexippus".`

![Monarch Botanical Plate](stats/images/moss-image-sft-m5/bench-botanical-ink.png)

**Brutalist Library Atrium** (`bench-cathedral-light`, 1024x1024, 28 steps, 74.81 s). Prompt: `Wide-angle architectural photograph inside a sunlit brutalist concrete library atrium, dramatic diagonal sunbeams cutting through tall clerestory windows onto warm oak reading tables and tiered bookshelves, ultra-sharp architectural lines.`

![Brutalist Library Atrium](stats/images/moss-image-sft-m5/bench-cathedral-light.png)

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 45%; total = 8192.00M  us; engine: {"schema_version": 1, "context_fitted": false, "process": {" |
| images | pass: 12/12 images generated; 1024x1024 50-step Euler 148.74 s (2.975 s/step); dpm2m-28 80.53 s (1.85x 33.6 dB), dpm2m-28-cfg075 76.12 s (1.95x 32.1 dB), teacache-50 46.65 s (3.19x 22.6 dB), fast-combo 28.21 s (5.27x 22.6 dB); repeat identical 1/1; stream+previews identical 1/1; refusals 5/5 |
| memory-after | measured: mac: System-wide memory free percentage: 58%; total = 8192.00M  us; engine: {"schema_version": 1, "context_fitted": false, "process": {" |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-22 15:17 | images | done |  |  |  |  |
| 2026-12-09 15:13 | images | done |  |  |  |  |

## Muse-Glimmer-1.5-30B BF16 + DFlash-2 on 1x Apple M5 Ultra (512 GB unified), macOS

Target `muse-glimmer-15-30b-bf16-m5`: meta-models/Muse-Glimmer-1.5-30B (verbatim BF16, 52L hybrid 3:1 sliding RoPE / full NoPE, native 1M context 1,048,576, 50L ViT image + video tower) + official DFlash-2 drafter (meta-models/Muse-Glimmer-1.5-30B-assistant, BF16), TensorFold native Metal 4 NAX (--context 1048576 --parallel 2 --vision --drafter) on one Apple M5 Ultra (512 GB unified, macOS). Engine: TensorFold native, Metal 4 NAX; served as `Muse-Glimmer-1.5-30B`. Weights: BF16 (Official), 30B params, 55.5 GiB weights (55.49 GiB BF16 model + 5.16 GiB assistant/drafter). Recipe: [github.com/cantkow/muse-glimmer-15-30b-bf16-m5-ultra](https://github.com/cantkow/muse-glimmer-15-30b-bf16-m5-ultra). Latest: run `20261219-084406-quick` (2026-12-19 08:44, plan quick, done).

Serving: engine_commit `58e4f37ff`; binary_sha256 `9a4248cad60739158cc5ef03ce107adea18ca9ac22ea7d2ccd379089d4474e59`; served_model `{"object": "list", "data": [{"id": "Muse-Glimmer-1.5-30B", "object": "model", "created": 1`; chip `Apple M5 Ultra; 549755813888`; suite_commit `b3b0ef38b8bc-dirty`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | - | 132.3 (132.3) | 39.1 (39.1) | 42.3 (42.3) | 0.89-5.38 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.57 | 13.118 | 12% | 36.08 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | - | 132.2 (132.2) | 39.2 (39.2) | 42.3 (42.3) | 0.93-5.39 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.57 | 13.118 | 12% | 36.08 | 1 |

### suite

| check | passed |
|---|---:|
| mmlu | 48/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 42.2 | 16384 | 354.7 | 0.0 | 8.4 | - |
| thinking on | 10/10 (100.0%) | 39.5 | 50176 | 1218.5 | 4131.5 | 30.82 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 43.7 | 83.8 | 1.92 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 54.1 | 21.9 | 2.47x | 4/4 |  |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 96%; total = 0.00M  used |
| ttft-hello | pass: cold-direct: 1151ms (cached=0/162) [OK]; hello-direct: 645ms (cached=152/154) [OK]; warm-direct: 640ms (cached=152/154) [OK]; hello-thinking: 451ms (cached=0/154) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 4131 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 48/57 (84.2%, 57 subj x 1); 0 errors, 0 cut, 32.1 tok/s (149s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 50.5 tok/s (106s) |
| prefill | FAIL: ; failed/slow: ['4096', '8192', '16384', '32768'] |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21603 tokens; turn1 11945 tok @ 1335.7 tok/s (8.943s), warm cache 88.4% (avg ttft 2.32s), 21.4 s |
| story | FAIL: direct: 39.3 tok/s, 0w, ttft=n/a [FAIL(finish=length, too short (0w < 250w))]; thinking: 53.7 tok/s, 500w, ttft=94.45s [OK] |
| chain | FAIL: 3/4 chained turns; hello: ttft=429ms, cached=152/154 [FAIL(finish=length,empty content)]; gay-frogs-story: 500w @ 52.3 tok/s, ttft=394ms [OK]; linux-x86-asm: ttft=934ms, cached=152/860 [OK]; baker-fisherman-breakup: ttft=459ms, cached=858/1017 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | FAIL: 2/5 tool cases right; failed required (book_flight: not the prompt's booking {'from': 'Oslo', 'to': 'Rome', 'cabin': 'business', 'passengers': [{'name': 'Ana', 'age': 31}, {'name': 'Ana', 'age': 31}, {'name': 'Leo', 'age': 6}, {'name': 'Leo', 'age': 6}]}); named (book_flight: not the prompt's booking {'from': 'Oslo', 'to': 'Rome', 'cabin': 'business', 'passengers': [{'name': 'Ana', 'age': 31}, {'name': 'Ana', 'age': 31}, {'name': 'Leo', 'age': 6}, {'name': 'Leo', 'age': 6}]}); named/stream (book_flight: not the prompt's booking {'from': 'Oslo', 'to': 'Rome', 'cabin': 'business', 'passengers': [{'name': 'Ana', 'age': 31}, {'name': 'Ana', 'age': 31}, {'name': 'Leo', 'age': 6}, {'name': 'Leo', 'age': 6}]}) |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 43.7 tok/s |
| speculative | pass: drafted 54.1 vs plain 21.9 tok/s (2.47x); greedy parity 4/4 exact |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 5007 prompt tokens (cached 4443) against 5006; cached 4962 of 5006; ttft resumed Nones, cold Nones |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-19 08:44 | quick | done | 132.3 |  |  | 98/107 |
| 2026-12-19 07:14 | quick | running | 0.0 |  |  | 77/107 |
| 2026-12-19 01:57 | quick | done | 133.3 |  |  | 98/107 |
| 2026-12-19 01:15 | structured | done |  |  |  |  |
| 2026-12-19 01:13 | speculative | done |  |  |  |  |
| 2026-12-19 00:22 | quick | done | 75.8 |  |  | 98/107 |

## Muse-Glimmer-1.5-30B EXL3 2.5bpw-mcg + DFlash-2 on 1x Apple M5 Ultra (512 GB unified), macOS

Target `muse-glimmer-15-30b-exl3-2p5bpw-mcg-m5`: Muse-Glimmer-1.5-30B (meta-models/Muse-Glimmer-1.5-30B, 52L 3:1 sliding-2048 RoPE / full NoPE gated attention + 50L BF16 ViT-G/14 perception encoder + official DFlash-2 drafter meta-models/Muse-Glimmer-1.5-30B-assistant, native 1M context) EXL3 2.5 bpw mcg (2.504 bpw weighted: 3bpw QKVG+O+Down+edge, 2bpw interior L03..L49 Gate/Up, v3 exact 16-bit TG-SRAM Viterbi + 131K-token agentic QEP alpha=0.25, shared-suh fused QKVG & GU, verbatim BF16 vision/embed/norms + load-time Q6 NAX lm_head), TensorFold native Metal 4 NAX on one Apple M5 Ultra (512 GB unified, macOS). Engine: TensorFold native, Metal 4 NAX; served as `Muse-Glimmer-1.5-30B`. Weights: EXL3 2.5bpw (mcg), 30B params, 15.9 GiB weights (15.97 GiB EXL3 2.5bpw + 5.16 GiB drafter). Recipe: [github.com/cantkow/muse-glimmer-15-30b-exl3-m5-ultra](https://github.com/cantkow/muse-glimmer-15-30b-exl3-m5-ultra). Latest: run `20261219-070027-quick` (2026-12-19 07:00, plan quick, done).

Serving: engine_commit `58491d3f6`; binary_sha256 `3fc875502d00b74e14d30f4e68a462f17e08ddd26e1d945a2726bd87c1f98e98`; served_model `{"object": "list", "data": [{"id": "Muse-Glimmer-1.5-30B", "object": "model", "created": 1`; chip `Apple M5 Ultra; 549755813888`; suite_commit `b3b0ef38b8bc-dirty`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | - | 228.2 (228.2) | 135.2 (135.2) | - | 0.91-3.27 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.327 | 10.727 | 12% | 12.81 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | - | 232.3 (232.3) | 135.0 (135.0) | - | 0.95-3.27 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.327 | 13.264 | 10% | 12.67 | 1 |

### suite

| check | passed |
|---|---:|
| mmlu | 47/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 83.5 | 16384 | 362.2 | 0.0 | 4.34 | - |
| thinking on | 10/10 (100.0%) | 77.0 | 50176 | 1407.1 | 4737.8 | 18.26 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 88.3 | 78.8 | 0.89 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 138.9 | 59.1 | 2.35x | 4/4 | 2.68 tok/rnd (13%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 96%; total = 0.00M  used |
| ttft-hello | pass: cold-direct: 736ms (cached=0/162) [OK]; hello-direct: 490ms (cached=0/154) [OK]; warm-direct: 173ms (cached=152/154) [OK]; hello-thinking: 304ms (cached=0/154) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 4737 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 47/57 (82.5%, 57 subj x 1); 0 errors, 0 cut, 64.5 tok/s (69s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 97.3 tok/s (54s) |
| prefill | FAIL: ; failed/slow: ['4096', '8192', '16384', '32768'] |
| agentic-hermes | pass: right; 7 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21738 tokens; turn1 11983 tok @ 1393.0 tok/s (8.602s), warm cache 89.6% (avg ttft 1.83s), 20.0 s |
| story | pass: direct: 65.1 tok/s, 576w, ttft=4.20s [OK]; thinking: 113.4 tok/s, 500w, ttft=68.97s [OK] |
| chain | FAIL: 3/4 chained turns; hello: ttft=406ms, cached=152/154 [FAIL(finish=length,empty content)]; gay-frogs-story: 500w @ 131.0 tok/s, ttft=287ms [OK]; linux-x86-asm: ttft=798ms, cached=152/851 [OK]; baker-fisherman-breakup: ttft=495ms, cached=849/1029 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | FAIL: 4/5 tool cases right; failed required (finish length) |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 88.3 tok/s |
| speculative | pass: drafted 138.9 vs plain 59.1 tok/s (2.35x); greedy parity 4/4 exact; engine 2.68 tok/rnd, 13% accept, 19.3 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 5010 prompt tokens (cached 4443) against 5009; cached 4962 of 5009; ttft resumed Nones, cold Nones |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-19 07:00 | quick | done | 228.2 |  |  | 96/107 |
| 2026-12-19 06:46 | quick | done | 225.8 |  |  | 96/107 |

## Muse-Glimmer-1.5-30B EXL3 3bpw-mcg + DFlash-2 on 1x Apple M5 Ultra (512 GB unified), macOS

Target `muse-glimmer-15-30b-exl3-3bpw-mcg-m5`: Muse-Glimmer-1.5-30B (meta-models/Muse-Glimmer-1.5-30B, 52L 3:1 sliding-2048 RoPE / full NoPE gated attention + 50L BF16 ViT-G/14 perception encoder + official DFlash-2 drafter meta-models/Muse-Glimmer-1.5-30B-assistant, native 1M context) EXL3 3.0 bpw mcg (v3 exact 16-bit TG-SRAM Viterbi + per_group_g + block_actorder + intra_tile_weights + 131K-token agentic QEP alpha=0.25, shared-suh fused QKVG & GU, verbatim BF16 vision/embed/norms + load-time Q6 NAX lm_head), TensorFold native Metal 4 NAX on one Apple M5 Ultra (512 GB unified, macOS). Engine: TensorFold native, Metal 4 NAX; served as `Muse-Glimmer-1.5-30B`. Weights: EXL3 3.0bpw (mcg), 30B params, 17.4 GiB weights (17.42 GiB EXL3 3.0bpw + 5.16 GiB drafter). Recipe: [github.com/cantkow/muse-glimmer-15-30b-exl3-m5-ultra](https://github.com/cantkow/muse-glimmer-15-30b-exl3-m5-ultra). Latest: run `20261219-044541-quick` (2026-12-19 04:45, plan quick, done).

Serving: engine_commit `84db06e7a`; binary_sha256 `955693773fbff5c0cfc823e119e64823264619e5bbe1c026d42303d002261360`; served_model `{"object": "list", "data": [{"id": "Muse-Glimmer-1.5-30B", "object": "model", "created": 1`; chip `Apple M5 Ultra; 549755813888`; suite_commit `b3b0ef38b8bc-dirty`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | - | 485.1 (485.1) | 159.7 (159.7) | - | 1.16-3.88 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.327 | 10.9 | 12% | 7.22 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | - | 460.7 (460.7) | 160.1 (160.1) | - | 1.15-3.90 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.246 | 10.096 | 12% | 7.23 | 1 |

### suite

| check | passed |
|---|---:|
| mmlu | 47/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 74.9 | 16384 | 331.0 | 0.0 | 4.42 | - |
| thinking on | 10/10 (100.0%) | 73.1 | 50176 | 1108.3 | 3775.3 | 15.16 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 72.2 | 65.7 | 0.91 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 173.5 | 67.8 | 2.56x | 4/4 | 2.65 tok/rnd (13%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 96%; total = 0.00M  used |
| ttft-hello | pass: cold-direct: 725ms (cached=0/162) [OK]; hello-direct: 401ms (cached=0/154) [OK]; warm-direct: 164ms (cached=152/154) [OK]; hello-thinking: 320ms (content 3632ms) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 3775 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 47/57 (82.5%, 57 subj x 1); 0 errors, 0 cut, 60.5 tok/s (65s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 94.1 tok/s (54s) |
| prefill | FAIL: ; failed/slow: ['4096', '8192', '16384', '32768'] |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21638 tokens; turn1 11980 tok @ 1359.7 tok/s (8.811s), warm cache 88.4% (avg ttft 2.0s), 19.3 s |
| story | FAIL: direct: 714.0 tok/s, 403w, ttft=18.86s [FAIL(finish=length)]; thinking: 109.0 tok/s, 500w, ttft=56.16s [OK] |
| chain | pass: 4/4 chained turns; hello: ttft=409ms, cached=152/154 [OK]; gay-frogs-story: 500w @ 101.3 tok/s, ttft=420ms [OK]; linux-x86-asm: ttft=786ms, cached=152/866 [OK]; baker-fisherman-breakup: ttft=504ms, cached=864/1046 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | FAIL: 4/5 tool cases right; failed required (finish length) |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 72.2 tok/s |
| speculative | pass: drafted 173.5 vs plain 67.8 tok/s (2.56x); greedy parity 4/4 exact; engine 2.65 tok/rnd, 13% accept, 15.3 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 5003 prompt tokens (cached 4443) against 5002; cached 4962 of 5002; ttft resumed Nones, cold Nones |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-19 04:45 | quick | done | 485.1 |  |  | 96/107 |

## Muse-Glimmer-1.5-30B EXL3 3.5bpw-mcg + DFlash-2 on 1x Apple M5 Ultra (512 GB unified), macOS

Target `muse-glimmer-15-30b-exl3-3p5bpw-mcg-m5`: Muse-Glimmer-1.5-30B (meta-models/Muse-Glimmer-1.5-30B, 52L 3:1 sliding-2048 RoPE / full NoPE gated attention + 50L BF16 ViT-G/14 perception encoder + official DFlash-2 drafter meta-models/Muse-Glimmer-1.5-30B-assistant, native 1M context) EXL3 3.5 bpw mcg (3.504 bpw weighted: 4bpw QKVG+O+Down+edge, 3bpw interior L03..L49 Gate/Up, v3 exact 16-bit TG-SRAM Viterbi + 131K-token agentic QEP alpha=0.25, shared-suh fused QKVG & GU, verbatim BF16 vision/embed/norms + load-time Q6 NAX lm_head), TensorFold native Metal 4 NAX on one Apple M5 Ultra (512 GB unified, macOS). Engine: TensorFold native, Metal 4 NAX; served as `Muse-Glimmer-1.5-30B`. Weights: EXL3 3.5bpw (mcg), 30B params, 18.9 GiB weights (18.89 GiB EXL3 3.5bpw + 5.16 GiB drafter). Recipe: [github.com/cantkow/muse-glimmer-15-30b-exl3-m5-ultra](https://github.com/cantkow/muse-glimmer-15-30b-exl3-m5-ultra). Latest: run `20261219-082937-quick` (2026-12-19 08:29, plan quick, done).

Serving: engine_commit `58491d3f6`; binary_sha256 `3fc875502d00b74e14d30f4e68a462f17e08ddd26e1d945a2726bd87c1f98e98`; served_model `{"object": "list", "data": [{"id": "Muse-Glimmer-1.5-30B", "object": "model", "created": 1`; chip `Apple M5 Ultra; 549755813888`; suite_commit `b3b0ef38b8bc-dirty`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | - | 205.1 (205.1) | 114.3 (114.3) | 4993.8 (4993.8) | 0.50-4.00 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.51 | 12.618 | 12% | 1.42 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | - | 205.0 (205.0) | 114.1 (114.1) | 10934.4 (10934.4) | 0.63-4.07 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.56 | 12.04 | 13% | 0.68 | 1 |

### suite

| check | passed |
|---|---:|
| mmlu | 47/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 78.7 | 16384 | 361.7 | 0.0 | 4.59 | - |
| thinking on | 10/10 (100.0%) | 71.1 | 50176 | 1319.9 | 4431.5 | 18.57 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 74.0 | 70.8 | 0.96 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 133.4 | 59.6 | 2.24x | 4/4 | 2.60 tok/rnd (13%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 96%; total = 0.00M  used |
| ttft-hello | pass: cold-direct: 775ms (cached=0/162) [OK]; hello-direct: 546ms (cached=0/154) [OK]; warm-direct: 270ms (cached=152/154) [OK]; hello-thinking: 318ms (content 4946ms) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 4431 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 47/57 (82.5%, 57 subj x 1); 0 errors, 0 cut, 61.4 tok/s (79s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 91.0 tok/s (61s) |
| prefill | FAIL: ; failed/slow: ['4096', '8192', '16384', '32768'] |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21612 tokens; turn1 11954 tok @ 1349.5 tok/s (8.858s), warm cache 88.4% (avg ttft 2.1s), 19.9 s |
| story | pass: direct: 62.5 tok/s, 606w, ttft=3.34s [OK]; thinking: 111.4 tok/s, 500w, ttft=53.73s [OK] |
| chain | FAIL: 3/4 chained turns; hello: ttft=282ms, cached=152/154 [FAIL(finish=length,empty content)]; gay-frogs-story: 500w @ 99.9 tok/s, ttft=298ms [OK]; linux-x86-asm: ttft=826ms, cached=152/885 [OK]; baker-fisherman-breakup: ttft=511ms, cached=883/1044 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | FAIL: 2/5 tool cases right; failed required (finish length); named (book_flight: not the prompt's booking {'from': 'Oslo', 'to': 'Rome', 'cabin': 'business', 'passengers': [{'name': 'Ana', 'age': 31}, {'name': 'Ana', 'age': 31}, {'name': 'Leo', 'age': 6}]}); named/stream (book_flight: not the prompt's booking {'from': 'Oslo', 'to': 'Rome', 'cabin': 'business', 'passengers': [{'name': 'Ana', 'age': 31}, {'name': 'Ana', 'age': 31}, {'name': 'Leo', 'age': 6}]}) |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 74.0 tok/s |
| speculative | pass: drafted 133.4 vs plain 59.6 tok/s (2.24x); greedy parity 4/4 exact; engine 2.60 tok/rnd, 13% accept, 19.5 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 5009 prompt tokens (cached 4443) against 5008; cached 4962 of 5008; ttft resumed Nones, cold Nones |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-19 08:29 | quick | done | 205.1 |  |  | 96/107 |

## Muse-Glimmer-1.5-30B EXL3 4bpw-mcg + DFlash-2 on 1x Apple M5 Ultra (512 GB unified), macOS

Target `muse-glimmer-15-30b-exl3-4bpw-mcg-m5`: Muse-Glimmer-1.5-30B (meta-models/Muse-Glimmer-1.5-30B, 52L 3:1 sliding-2048 RoPE / full NoPE gated attention + 50L BF16 ViT-G/14 perception encoder + official DFlash-2 drafter meta-models/Muse-Glimmer-1.5-30B-assistant, native 1M context) EXL3 4.0 bpw mcg (v3 exact 16-bit TG-SRAM Viterbi + per_group_g + block_actorder + intra_tile_weights + 131K-token agentic QEP alpha=0.25, shared-suh fused QKVG & GU, verbatim BF16 vision/embed/lm_head), TensorFold native Metal 4 NAX on one Apple M5 Ultra (512 GB unified, macOS). Engine: TensorFold native, Metal 4 NAX; served as `Muse-Glimmer-1.5-30B`. Weights: EXL3 4.0bpw (mcg), 30B params, 20.3 GiB weights (20.35 GiB EXL3 4.0bpw + 5.16 GiB drafter). Recipe: [github.com/cantkow/muse-glimmer-15-30b-exl3-m5-ultra](https://github.com/cantkow/muse-glimmer-15-30b-exl3-m5-ultra). Latest: run `20261219-043337-quick` (2026-12-19 04:33, plan quick, done).

Serving: engine_commit `84db06e7a`; binary_sha256 `955693773fbff5c0cfc823e119e64823264619e5bbe1c026d42303d002261360`; served_model `{"object": "list", "data": [{"id": "Muse-Glimmer-1.5-30B", "object": "model", "created": 1`; chip `Apple M5 Ultra; 549755813888`; suite_commit `b3b0ef38b8bc-dirty`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | - | 240.7 (240.7) | 160.6 (160.6) | 10951.5 (10951.5) | 1.49-2.98 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.56 | 10.02 | 16% | 0.68 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | - | 239.1 (239.1) | 161.4 (161.4) | 10988.7 (10988.7) | 1.49-2.99 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.639 | 14.856 | 11% | 0.7 | 1 |

### suite

| check | passed |
|---|---:|
| mmlu | 50/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 81.4 | 16384 | 350.1 | 0.0 | 4.3 | - |
| thinking on | 10/10 (100.0%) | 74.0 | 50176 | 1292.7 | 4455.2 | 17.47 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 76.5 | 80.5 | 1.05 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 177.6 | 70.1 | 2.53x | 4/4 | 2.54 tok/rnd (14%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 96%; total = 0.00M  used |
| ttft-hello | pass: cold-direct: 798ms (cached=0/162) [OK]; hello-direct: 518ms (cached=0/154) [OK]; warm-direct: 271ms (cached=152/154) [OK]; hello-thinking: 318ms (content 3007ms) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 4455 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 50/57 (87.7%, 57 subj x 1); 0 errors, 0 cut, 59.8 tok/s (74s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 93.1 tok/s (58s) |
| prefill | FAIL: ; failed/slow: ['4096', '8192', '16384', '32768'] |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21644 tokens; turn1 11986 tok @ 1343.0 tok/s (8.925s), warm cache 88.4% (avg ttft 2.03s), 19.6 s |
| story | FAIL: direct: 2707.2 tok/s, 124w, ttft=16.72s [FAIL(finish=length, too short (124w < 250w))]; thinking: 116.9 tok/s, 500w, ttft=46.06s [OK] |
| chain | pass: 4/4 chained turns; hello: ttft=289ms, cached=152/154 [OK]; gay-frogs-story: 504w @ 82.8 tok/s, ttft=287ms [OK]; linux-x86-asm: ttft=835ms, cached=173/897 [OK]; baker-fisherman-breakup: ttft=496ms, cached=895/1055 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | FAIL: 4/5 tool cases right; failed required (finish length) |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 76.5 tok/s |
| speculative | pass: drafted 177.6 vs plain 70.1 tok/s (2.53x); greedy parity 4/4 exact; engine 2.54 tok/rnd, 14% accept, 14.3 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 5005 prompt tokens (cached 4443) against 5004; cached 4962 of 5004; ttft resumed Nones, cold Nones |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-19 04:33 | quick | done | 240.7 |  |  | 99/107 |
| 2026-12-19 04:14 | quick | done | 241.7 |  |  | 99/107 |
| 2026-12-19 02:24 | quick | done | 279.9 |  |  | 97/107 |
| 2026-12-19 01:33 | quick | done | 186.6 |  |  | 98/107 |

## Muse-Glimmer-1.5-30B-DERISKED (EXL3 4bpw + INT4 drafter) on 1x NVIDIA RTX 5090 (32 GB)

Target `muse-glimmer-15-30b-exl3-5090`: Muse-Glimmer-1.5-30B-DERISKED (EXL3 4bpw mcg + INT4 assistant drafter + vision, 1M context, 24 GiB prompt cache) on TensorFold native CUDA (1x NVIDIA RTX 5090). Engine: TensorFold native, CUDA (EXL3 4bpw mcg + INT4 drafter); served as `Muse-Glimmer-1.5-30B-DERISKED-EXL3-4bpw-mcg`. Weights: EXL3 4.0bpw, 30B params, 16.5 GiB weights. Latest: run `20261222-voxel-demo94` (2026-12-22 01:02, plan voxel, failed).

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Second Voxelity '94 (90s Voxel Demoscene) | both | FAIL | 6/6 | 0 | 0 | 0 | 13.7 | 423.4 |

![Second Voxelity '94 (90s Voxel Demoscene)](stats/voxel/muse-glimmer-15-30b-exl3-5090/second-voxelity-94.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/muse-glimmer-15-30b-exl3-5090/second-voxelity-94.scene.html) · [local scene html](stats/voxel/muse-glimmer-15-30b-exl3-5090/second-voxelity-94.scene.html) · [turntable / storyboard](stats/voxel/muse-glimmer-15-30b-exl3-5090/second-voxelity-94.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene second-voxelity-94 --open`

### checks

| check | result |
|---|---|
| voxel-second-voxelity-94 | FAIL: 0/2 voxel 'second-voxelity-94' clean, 2/2 rendered (423.4 tok/s); failed: direct: demo timeline did not animate (min_orbit_delta=0.0), repaired on attempt 3/3 (attempt 1: console error: ERROR: 0:71: 'hash' : no matching overloaded function found); thinking: repaired on attempt 2/2 (attempt 1: console error: ERROR: 0:16: 'riverX' : no matching overloaded function found; ERROR: 0:211: 'gl_ActiveTexture' : undeclared identifier) |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-22 01:02 | voxel | failed |  |  |  |  |
| 2026-12-22 00:41 | demo-suite | failed |  |  |  |  |

## Nanbeige4.3-33B, affine 4bit on 1x Apple M5 Ultra (256 GB unified), macOS

Target `nanbeige43-33b-4bit-m5`: Nanbeige4.3-33B MLX affine 4bit (llama_convert.py), TensorFold native Metal (llama) on one M5 Ultra (131072-token window, 2 streams). Engine: TensorFold native, Metal; served as `nanbeige`. Weights: MLX Affine 4-bit, 33.1B params, 17.4 GiB weights. Latest: run `20261026-090304-speed` (2026-10-26 09:03, plan speed, done).

Serving: engine_commit `c0243b7e3`; binary_sha256 `70f5a3c2a635a8d9ddd59cf5e751c38c9cf28faf407348046efd60a14716e3a8`; served_model `{"object": "list", "data": [{"id": "nanbeige", "object": "model", "created": 1793023392, "`; chip `Apple M5 Ultra; 274877906944`; suite_commit `277c842a1481`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 48.5 (48.5) | 47.9 (47.9) | 48.7 (48.7) | 48.6 (48.6) | 0.10-0.12 s |
| 2 | 84.8 (42.4) | 81.3 (40.6) | 84.1 (42.1) | 84.7 (42.4) | 0.16-0.18 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 1.011 | 0.034 | 20% | 20.89 | 12 |
| 2 | 1.022 | 0.05 | 34% | 24.41 | 25 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 48.3 (48.3) | 47.6 (47.6) | 48.4 (48.4) | 48.3 (48.3) | 0.10-0.12 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 1.02 | 0.045 | 32% | 21.17 | 13 |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 53%; total = 4096.00M  us |
| turns | pass: resumed == again: True; cold (after a restart): True; cached 5493 of 5649; ttft resumed 0.217s, cold 4.247s |
| memory-busy | measured: mac: System-wide memory free percentage: 53%; total = 4096.00M  us |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-10-26 09:03 | speed | done | 47.9 |  |  |  |
| 2026-10-26 08:49 | quick | done | 48.1 |  |  | 114/114 |

## Nanbeige4.3-33B, affine 8bit on 1x Apple M5 Ultra (256 GB unified), macOS

Target `nanbeige43-33b-8bit-m5`: Nanbeige4.3-33B MLX affine 8bit (llama_convert.py), TensorFold native Metal (llama) on one M5 Ultra (131072-token window, 2 streams). Engine: TensorFold native, Metal; served as `nanbeige`. Weights: MLX Affine 8-bit, 33.1B params, 32.8 GiB weights. Latest: run `20261026-082437-speed` (2026-10-26 08:24, plan speed, done).

Serving: engine_commit `fa5b1f989`; binary_sha256 `70f5a3c2a635a8d9ddd59cf5e751c38c9cf28faf407348046efd60a14716e3a8`; served_model `{"object": "list", "data": [{"id": "nanbeige", "object": "model", "created": 1793021086, "`; chip `Apple M5 Ultra; 274877906944`; suite_commit `277c842a1481`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 28.7 (28.7) | 28.3 (28.3) | 28.8 (28.8) | 28.8 (28.8) | 0.13-0.15 s |
| 2 | 54.1 (27.1) | 52.5 (26.3) | 53.2 (26.6) | 54.0 (27.0) | 0.19-0.23 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 1.005 | 0.017 | 0% | 35.06 | 12 |
| 2 | 1.022 | 0.051 | 34% | 38.25 | 25 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 28.7 (28.7) | 28.3 (28.3) | 28.7 (28.7) | 28.7 (28.7) | 0.13-0.15 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 1.007 | 0.023 | 10% | 35.19 | 13 |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 47%; total = 4096.00M  us |
| turns | pass: resumed == again: True; cold (after a restart): True; cached 5493 of 5649; ttft resumed 0.256s, cold 4.461s |
| memory-busy | measured: mac: System-wide memory free percentage: 48%; total = 4096.00M  us |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-10-26 08:24 | speed | done | 28.3 |  |  |  |
| 2026-10-26 08:02 | quick | done | 28.4 |  |  | 114/114 |

## Nanbeige4.3-33B bf16, drafted by Nanbeige4.1-3B bf16 on 1x Apple M5 Ultra (256 GB unified), macOS

Target `nanbeige43-33b-bf16draft-m5`: Nanbeige4.3-33B bf16 with Nanbeige4.1-3B bf16 drafting, TensorFold native Metal (llama) on one M5 Ultra (131072-token window, 2 streams, every stream drafted). Engine: TensorFold native, Metal; served as `nanbeige`. Weights: BF16 (Official), 33.1B params, 61.7 GiB weights (61.71 GiB BF16 model + 7.32 GiB Nanbeige4.1-3B BF16 drafter). Recipe: [github.com/cantkow/nanbeige43-33b-bf16-m5-ultra](https://github.com/cantkow/nanbeige43-33b-bf16-m5-ultra). Latest: run `20261029-180246-speed` (2026-10-29 18:02, plan speed, done).

Serving: engine_commit `c3ee3db24`; binary_sha256 `0d5c5c6b34b6267ae99c4d9182b1c71c2e71af9bbfd2e697cbe487398bf0224f`; served_model `{"object": "list", "data": [{"id": "nanbeige", "object": "model", "created": 1793314979, "`; chip `Apple M5 Ultra; 274877906944`; suite_commit `21db9b23f7be`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 114.0 (114.0) | 98.4 (98.4) | 99.0 (99.0) | 106.9 (106.9) | 0.23-0.26 s |
| 2 | 44.1 (22.0) | 58.8 (29.4) | 54.5 (27.2) | 55.9 (27.9) | 0.34-0.39 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 4.77 | 4.408 | 85% | 45.61 | 12 |
| 2 | 4.507 | 3.934 | 89% | 169.14 | 25 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 114.0 (114.0) | 92.5 (92.5) | 101.8 (101.8) | 101.8 (101.8) | 0.23-0.26 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 4.737 | 4.337 | 86% | 46.21 | 13 |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 68%; total = 4096.00M  us |
| turns | pass: resumed == again: True; cold (after a restart): True; cached 5493 of 5649; ttft resumed 0.365s, cold 4.407s |
| memory-busy | measured: mac: System-wide memory free percentage: 67%; total = 4096.00M  us |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-10-29 18:02 | speed | done | 98.4 |  |  |  |
| 2026-10-29 17:37 | quick | done | 81.9 |  |  | 114/114 |
| 2026-10-28 11:59 | speed | done | 108.3 |  |  |  |
| 2026-10-28 11:33 | quick | done | 100.5 |  |  | 114/114 |

## Nanbeige4.3-33B bf16, drafted by Nanbeige4.1-3B 4-bit on 1x Apple M5 Ultra (256 GB unified), macOS

Target `nanbeige43-33b-draft-m5`: Nanbeige4.3-33B bf16 with Nanbeige4.1-3B 4-bit drafting, TensorFold native Metal (llama) on one M5 Ultra (131072-token window, 2 streams). Engine: TensorFold native, Metal; served as `nanbeige`. Weights: BF16 (Official), 33.1B params, 61.7 GiB weights (61.71 GiB BF16 model + 2.08 GiB Nanbeige4.1-3B 4-bit drafter). Recipe: [github.com/cantkow/nanbeige43-33b-bf16-m5-ultra](https://github.com/cantkow/nanbeige43-33b-bf16-m5-ultra). Latest: run `20261026-121700-speed` (2026-10-26 12:17, plan speed, done).

Serving: engine_commit `e1f447bf3`; binary_sha256 `7d06edafe546ae55db81fedc6936810b80219413aac64c847573b4681f8a4674`; served_model `{"object": "list", "data": [{"id": "nanbeige", "object": "model", "created": 1793035033, "`; chip `Apple M5 Ultra; 274877906944`; suite_commit `277c842a1481`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 113.5 (113.5) | 111.0 (111.0) | 108.5 (108.5) | 84.9 (84.9) | 0.23-0.26 s |
| 2 | 63.3 (31.6) | 64.3 (32.1) | 63.8 (31.9) | 58.3 (29.2) | 0.35-0.39 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 4.92 | 4.831 | 81% | 47.08 | 12 |
| 2 | 2.716 | 2.116 | 81% | 87.01 | 25 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 110.5 (110.5) | 108.5 (108.5) | 109.3 (109.3) | 90.0 (90.0) | 0.23-0.26 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 4.847 | 4.736 | 81% | 46.35 | 13 |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 33%; total = 5120.00M  us |
| turns | pass: resumed == again: True; cold (after a restart): True; cached 5493 of 5649; ttft resumed 0.344s, cold 4.491s |
| memory-busy | measured: mac: System-wide memory free percentage: 32%; total = 5120.00M  us |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-10-26 12:17 | speed | done | 111.0 |  |  |  |
| 2026-10-26 11:52 | quick | done | 108.6 |  |  | 114/114 |
| 2026-10-26 11:21 | quick | done | 102.5 |  |  | 57/60 |

## Nanbeige4.3-33B-INT4, int4 g32 (QAT) on 1x Apple M5 Ultra (256 GB unified), macOS

Target `nanbeige43-33b-int4-m5`: Nanbeige4.3-33B-INT4 as released (QAT int4 g32), TensorFold native Metal (llama) on one M5 Ultra (131072-token window, 2 streams). Engine: TensorFold native, Metal; served as `nanbeige`. Weights: QAT INT4 (g32), 33.1B params, 21.0 GiB weights. Recipe: [github.com/cantkow/nanbeige43-33b-int4-m5-ultra](https://github.com/cantkow/nanbeige43-33b-int4-m5-ultra). Latest: run `20261104-120203-speed` (2026-11-04 12:02, plan speed, done).

Serving: engine_commit `b331731e6`; binary_sha256 `ba743ad6bca6b92868bb781e9fbcfc9c610bb3fdedf471b7b2db7a6b1ed9703f`; served_model `{"object": "list", "data": [{"id": "nanbeige", "object": "model", "created": 1793815331, "`; chip `Apple M5 Ultra; 274877906944`; suite_commit `21db9b23f7be`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 47.8 (47.8) | 46.6 (46.6) | 47.7 (47.7) | 47.6 (47.6) | 0.27-0.30 s |
| 2 | 82.3 (41.1) | 57.0 (28.5) | 81.4 (40.7) | 82.2 (41.1) | 0.40-0.45 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 1.005 | 0.017 | 0% | 21.18 | 12 |
| 2 | 1.023 | 0.059 | 30% | 27.02 | 25 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 47.7 (47.7) | 46.6 (46.6) | 47.7 (47.7) | 47.7 (47.7) | 0.27-0.30 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 1.01 | 0.023 | 23% | 21.3 | 13 |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 37%; total = 6144.00M  us |
| turns | pass: resumed == again: True; cold (after a restart): True; cached 5493 of 5649; ttft resumed 0.382s, cold 4.734s |
| memory-busy | measured: mac: System-wide memory free percentage: 37%; total = 6144.00M  us |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-11-04 12:02 | speed | done | 46.6 |  |  |  |
| 2026-11-04 11:45 | quick | done | 46.6 |  |  | 114/114 |
| 2026-10-31 17:15 | quick | done | 46.6 |  |  | 114/114 |
| 2026-10-31 16:57 | speed | done | 46.6 |  |  |  |
| 2026-10-31 14:03 | speed | done | 42.0 |  |  |  |
| 2026-10-31 13:44 | quick | done | 42.0 |  |  | 114/114 |
| 2026-10-31 11:48 | speed | done | 41.4 |  |  |  |
| 2026-10-31 11:03 | quick | done | 40.8 |  |  | 114/114 |

## Nanbeige4.3-33B-INT4 (QAT int4 g32), drafted by Nanbeige4.1-3B bf16 on 1x Apple M5 Ultra (256 GB unified), macOS

Target `nanbeige43-33b-int4draft-m5`: Nanbeige4.3-33B-INT4 (QAT int4 g32) with Nanbeige4.1-3B bf16 drafting, TensorFold native Metal (llama) on one M5 Ultra (131072-token window, 2 streams, every stream drafted). Engine: TensorFold native, Metal; served as `nanbeige`. Weights: QAT INT4 (g32), 33.1B params, 21.0 GiB weights (21.02 GiB QAT INT4 model + 7.32 GiB Nanbeige4.1-3B BF16 drafter). Recipe: [github.com/cantkow/nanbeige43-33b-int4-m5-ultra](https://github.com/cantkow/nanbeige43-33b-int4-m5-ultra). Latest: run `20261031-174034-quick` (2026-10-31 17:40, plan quick, done).

Serving: engine_commit `d8ba67903`; binary_sha256 `0f0997808e0e94760608966df4b23df55d62ac709457c5c2835f32309be010bb`; served_model `{"object": "list", "data": [{"id": "nanbeige", "object": "model", "created": 1793486442, "`; chip `Apple M5 Ultra; 274877906944`; suite_commit `21db9b23f7be`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 87.5 (87.5) | 87.0 (87.0) | 88.2 (88.2) | 85.6 (85.6) | 0.27-0.30 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 1.993 | 1.081 | 91% | 22.89 | 12 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 87.5 (87.5) | 87.2 (87.2) | 88.2 (88.2) | 88.2 (88.2) | 0.27-0.30 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.002 | 1.087 | 91% | 22.81 | 13 |

### suite

| check | passed |
|---|---:|
| soak | 60/60 |
| drafts | 12/12 |
| concurrent | 12/12 |
| streaming | 4/4 |
| multiturn | 8/8 |
| stop | 3/3 |
| thinking | 10/10 |
| copy | 2/2 |
| max-tokens | 3/3 |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 84%; total = 1024.00M  us |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | pass: resumed == again: True; cold (after a restart): True; cached 5493 of 5649; ttft resumed 0.407s, cold 4.584s |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-10-31 17:40 | quick | done | 87.0 |  |  | 114/114 |
| 2026-10-31 17:30 | speed | done | 87.1 |  |  |  |
| 2026-10-31 15:57 | ab-tools-turns | done |  |  |  |  |
| 2026-10-31 15:36 | quick | done | 79.1 |  |  | 114/114 |
| 2026-10-31 15:01 | quick | done | 76.8 |  |  | 114/114 |
| 2026-10-31 14:27 | speed | done | 79.6 |  |  |  |
| 2026-10-31 14:11 | quick | done | 80.9 |  |  | 114/114 |
| 2026-10-31 12:19 | speed | done | 80.7 |  |  |  |
| 2026-10-31 11:57 | speed | done | 80.7 |  |  |  |
| 2026-10-31 11:25 | quick | done | 77.4 |  |  | 114/114 |

## Nanbeige4.3-33B, bf16 on 1x Apple M5 Ultra (256 GB unified), macOS

Target `nanbeige43-33b-m5`: Nanbeige4.3-33B bf16 as released, TensorFold native Metal (llama) on one M5 Ultra (131072-token window, 2 streams). Engine: TensorFold native, Metal; served as `nanbeige`. Weights: BF16 (Official), 33.1B params, 61.7 GiB weights. Recipe: [github.com/cantkow/nanbeige43-33b-bf16-m5-ultra](https://github.com/cantkow/nanbeige43-33b-bf16-m5-ultra). Latest: run `20261028-112259-speed` (2026-10-28 11:22, plan speed, done).

Serving: engine_commit `50fe245ac`; binary_sha256 `c3fcf8cacf289aec9ee53f1eae52fda4fab2f1eeda1bf75b61482542dba4b3d1`; served_model `{"object": "list", "data": [{"id": "nanbeige", "object": "model", "created": 1793204587, "`; chip `Apple M5 Ultra; 274877906944`; suite_commit `21db9b23f7be`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 16.3 (16.3) | 16.2 (16.2) | 16.3 (16.3) | 16.3 (16.3) | 0.23-0.26 s |
| 2 | 31.7 (15.8) | 27.8 (13.9) | 31.4 (15.7) | 31.6 (15.8) | 0.34-0.39 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 1.005 | 0.017 | 0% | 61.7 | 12 |
| 2 | 1.023 | 0.059 | 30% | 66.8 | 25 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 16.3 (16.3) | 16.3 (16.3) | 16.3 (16.3) | 16.3 (16.3) | 0.23-0.26 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 1.007 | 0.022 | 10% | 61.76 | 13 |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 71%; total = 4096.00M  us |
| turns | pass: resumed == again: True; cold (after a restart): True; cached 5493 of 5649; ttft resumed 0.346s, cold 4.387s |
| memory-busy | measured: mac: System-wide memory free percentage: 70%; total = 4096.00M  us |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-10-28 11:22 | speed | done | 16.2 |  |  |  |
| 2026-10-28 10:46 | quick | done | 15.5 |  |  | 114/114 |
| 2026-10-26 06:06 | quick | done | 16.2 |  |  | 114/114 |
| 2026-10-26 04:19 | speed | done | 16.3 |  |  |  |
| 2026-10-26 03:43 | quick | done | 16.2 |  |  | 114/114 |
| 2026-10-26 02:07 | quick | aborted: the server died during suite; its result is discarded | 16.3 |  |  |  |

## Nanbeige4.3-33B, MLX 4-bit on 1x Apple M5 Ultra (256 GB unified), macOS

Target `nanbeige43-33b-mlx4-m5`: Nanbeige4.3-33B MLX 4-bit as published (pratikgx/Nanbeige4.3-33B-MLX-4bit), TensorFold native Metal (llama) on one M5 Ultra (131072-token window, 2 streams). Engine: TensorFold native, Metal; served as `nanbeige`. Weights: MLX 4-bit, 33.1B params, 17.4 GiB weights. Latest: run `20261027-105907-structured` (2026-10-27 10:59, plan structured, done).

Serving: engine_commit `657ac711c`; binary_sha256 `56fb3ebeaa8facd66a071318c4602df8920f6675171b8a3b093c639695609e9c`; served_model `{"object": "list", "data": [{"id": "nanbeige", "object": "model", "created": 1793116747, "`; chip `Apple M5 Ultra; 274877906944`; suite_commit `a7ba7e392d57`

### checks

| check | result |
|---|---|
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-10-27 10:59 | structured | done |  |  |  |  |
| 2026-10-27 10:58 | ab-tools-turns | done |  |  |  |  |
| 2026-10-27 10:32 | ab-tools-turns | done |  |  |  |  |
| 2026-10-27 10:05 | speed | done | 46.0 |  |  |  |
| 2026-10-27 08:05 | quick | done | 45.2 |  |  | 114/114 |

## Nanbeige4.3-33B, MLX 8-bit on 1x Apple M5 Ultra (256 GB unified), macOS

Target `nanbeige43-33b-mlx8-m5`: Nanbeige4.3-33B MLX 8-bit as published (fcmeyer/Nanbeige4.3-33B-MLX-8bit), TensorFold native Metal (llama) on one M5 Ultra (131072-token window, 2 streams). Engine: TensorFold native, Metal; served as `nanbeige`. Weights: MLX 8-bit, 33.1B params, 32.8 GiB weights. Latest: run `20261027-103259-quick` (2026-10-27 10:32, plan quick, done).

Serving: engine_commit `657ac711c`; binary_sha256 `56fb3ebeaa8facd66a071318c4602df8920f6675171b8a3b093c639695609e9c`; served_model `{"object": "list", "data": [{"id": "nanbeige", "object": "model", "created": 1793115187, "`; chip `Apple M5 Ultra; 274877906944`; suite_commit `a7ba7e392d57`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 28.4 (28.4) | 27.9 (27.9) | 28.3 (28.3) | 28.3 (28.3) | 0.15-0.16 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 1.005 | 0.017 | 0% | 35.58 | 12 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 28.3 (28.3) | 27.8 (27.8) | 28.3 (28.3) | 28.3 (28.3) | 0.15-0.16 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 1.007 | 0.022 | 10% | 35.76 | 13 |

### suite

| check | passed |
|---|---:|
| soak | 60/60 |
| drafts | 12/12 |
| concurrent | 12/12 |
| streaming | 4/4 |
| multiturn | 8/8 |
| stop | 3/3 |
| thinking | 10/10 |
| copy | 2/2 |
| max-tokens | 3/3 |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 46%; total = 4096.00M  us |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | pass: resumed == again: True; cold (after a restart): True; cached 5493 of 5649; ttft resumed 0.275s, cold 4.494s |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-10-27 10:32 | quick | done | 27.9 |  |  | 114/114 |
| 2026-10-27 10:13 | speed | done | 27.9 |  |  |  |

## Nanbeige4.3-33B bf16, drafted by Nanbeige4.1-3B MLX 4-bit on 1x Apple M5 Ultra (256 GB unified), macOS

Target `nanbeige43-33b-mlxdraft-m5`: Nanbeige4.3-33B bf16 with Nanbeige4.1-3B MLX 4-bit (mlx-community) drafting, TensorFold native Metal (llama) on one M5 Ultra (131072-token window, 2 streams, every stream drafted). Engine: TensorFold native, Metal; served as `nanbeige`. Weights: BF16 (Official), 33.1B params, 61.7 GiB weights (61.71 GiB BF16 model + 2.08 GiB Nanbeige4.1-3B MLX 4-bit drafter). Recipe: [github.com/cantkow/nanbeige43-33b-bf16-m5-ultra](https://github.com/cantkow/nanbeige43-33b-bf16-m5-ultra). Latest: run `20261028-051302-quality-off` (2026-10-28 05:13, plan quality-off, running).

Serving: engine_commit `b6524565c`; binary_sha256 `4e72f4d002aaa3097489e932c03819764d0ac957c72034463850ccaf265a0103`; served_model `{"object": "list", "data": [{"id": "nanbeige", "object": "model", "created": 1793182390, "`; chip `Apple M5 Ultra; 274877906944`; suite_commit `21db9b23f7be`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 116.7 (116.7) | 110.8 (110.8) | 109.5 (109.5) | 101.7 (101.7) | 0.23-0.26 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 4.884 | 4.755 | 81% | 44.53 | 12 |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-10-28 05:13 | quality-off | running | 110.8 |  |  |  |
| 2026-10-28 05:08 | speed | done | 109.9 |  |  |  |
| 2026-10-28 04:44 | quick | done | 110.6 |  |  | 114/114 |
| 2026-10-28 02:31 | quick | done | 94.0 |  |  | 114/114 |
| 2026-10-27 17:34 | quick | done | 106.9 |  |  | 114/114 |
| 2026-10-27 16:06 | quick | done | 113.7 |  |  | 114/114 |
| 2026-10-27 15:46 | quick | running | 109.7 |  |  |  |
| 2026-10-27 11:30 | speed | done | 110.8 |  |  |  |
| 2026-10-27 11:05 | quick | done | 110.9 |  |  | 114/114 |
| 2026-10-27 10:00 | speed | done | 110.9 |  |  |  |
| 2026-10-27 09:36 | quick | done | 113.7 |  |  | 114/114 |

## Mistral 5 Flash (NemoChonk-422B-A24B EXL3 2.5bpw + d3 Pruned) on 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), 200 GbE RoCE RDMA, Ubuntu Linux

Target `nemochonk-flash-422b-exl3-2p5bpw-dense3bpw-pruned-2xspark`: Mistral 5 Flash (NemoChonk-422B-A24B EXL3 2.5bpw + d3 Pruned, 2.5 bpw mul1 routed + 3.0 bpw mcg dense, 117.78 GiB, TP=2+EP=2 over 200 GbE RoCE RDMA, upstream-native MXFP8 KV cache, bit-exact MTP speculative decoding, Pixtral vision, xgrammar structured output, prompt caching, thinking_budget, --no-thinking default, 1M native context, 1 stream) on TensorFold native CUDA SM12.1 (2x NVIDIA DGX Spark). Engine: TensorFold native, CUDA SM12.1 (nemochonk EXL3 2.5bpw + d3 + dead-neuron-pruned EP=2 MoE + TP=2 RoCE RDMA + MXFP8 KV + lossless LBF11 BF16, MTP, Tekken v15); served as `NemoChonk.2026.Flash.422BA24B.EXL3-2.5bpw-dense3bpw-Pruned`. Weights: MXFP8 (Official), 422B-A24B params, 117.8 GiB weights. Recipe: [github.com/cantkow/nemochonk-flash-422b-exl3-2x-dgx-sparks](https://github.com/cantkow/nemochonk-flash-422b-exl3-2x-dgx-sparks). Latest: run `20270101-054822-logic` (2027-01-01 05:48, plan logic, done).

Serving: engine_commit `c2db1aabc4`; binary_sha256 `c7a3dd87c7460c012730226dd5adb80cb42370b2faee4906a88a8fb44c313bf6`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-2.5bpw-dense3bpw-Pr`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 47/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 8/10 (80.0%) | 53.4 | 16384 | 1939.7 | 0.0 | 36.3 | river-capacity, modular-crt |
| thinking on | 10/10 (100.0%) | 33.7 | 50176 | 602.8 | 1801.2 | 17.91 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 13.6 | 14.0 | 1.03 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 36.8 | 22.9 | 1.61x | 4/4 | 2.33 tok/rnd (56%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 8/10 right (missed: river-capacity, modular-crt); 0 errors, 1 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1801 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 47/57 (82.5%, 57 subj x 1); 0 errors, 0 cut, 26.8 tok/s (82s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 38.0 tok/s (335s) |
| prefill | pass: 4382 tokens 877.3 tok/s (4.995 s), 17458 tokens 1099.3 tok/s (15.881 s), 34985 tokens 1018.5 tok/s (34.35 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21177 tokens; turn1 11684 tok @ 757.5 tok/s (15.424s), warm cache 88.5% (avg ttft 2.93s), 34.4 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 13.6 tok/s |
| speculative | pass: drafted 36.8 vs plain 22.9 tok/s (1.61x); greedy parity 4/4 exact; engine 2.33 tok/rnd, 56% accept, 63.4 ms/rnd |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2027-01-01 05:48 | logic | done |  |  |  | 96/107 |

## Mistral 5 Flash (NemoChonk-422B-A24B EXL3 2.5bpw + d3 Pruned) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `nemochonk-flash-422b-exl3-2p5bpw-dense3bpw-pruned-m5`: Mistral 5 Flash (NemoChonk-422B-A24B EXL3 2.5bpw + d3 Pruned, 2.5 bpw mul1 routed + 3.0 bpw mcg dense, 117.78 GiB, bit-exact Tree-MTP speculative decoding, Pixtral vision, xgrammar structured output, prompt caching, thinking_budget, --no-thinking default, 1M native context, 1 stream) on TensorFold native Metal 4 NAX (Apple M5 Ultra). Engine: TensorFold native, Metal 4 NAX (nemochonk EXL3 2.5bpw + d3 + dead-neuron-pruned MoE + lossless LBF11 BF16, Tree-MTP, Pixtral vision, Tekken v15); served as `NemoChonk.2026.Flash.422BA24B.EXL3-2.5bpw-dense3bpw-Pruned`. Weights: EXL3 2.5bpw + 3bpw dense, 422B-A24B params, 117.8 GiB weights. Recipe: [github.com/cantkow/nemochonk-flash-422b-exl3-m5-ultra](https://github.com/cantkow/nemochonk-flash-422b-exl3-m5-ultra). Latest: run `20270101-054430-logic` (2027-01-01 05:44, plan logic, done).

Serving: engine_commit `c2db1aabc4`; binary_sha256 `7f81d7ced17ffb85e824967d2e91fe46dc2c5135ada5c6cc2cccc93ebc58bfc3`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-2.5bpw-dense3bpw-Pr`; chip `Apple M5 Ultra; 549755813888`

### suite

| check | passed |
|---|---:|
| mmlu | 46/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 8/10 (80.0%) | 116.3 | 16384 | 1967.6 | 0.0 | 16.92 | river-capacity, modular-crt |
| thinking on | 10/10 (100.0%) | 74.0 | 50176 | 506.4 | 1407.2 | 6.84 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 15.8 | 14.3 | 0.91 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 89.7 | 51.6 | 1.74x | 4/4 | 3.31 tok/rnd (33%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 8/10 right (missed: river-capacity, modular-crt); 0 errors, 1 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1407 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 46/57 (80.7%, 57 subj x 1); 0 errors, 0 cut, 27.0 tok/s (53s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 80.2 tok/s (162s) |
| prefill | pass: 4411 tokens 1727.8 tok/s (2.553 s), 17500 tokens 1849.3 tok/s (9.463 s), 35055 tokens 1883.2 tok/s (18.615 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21193 tokens; turn1 11704 tok @ 1482.3 tok/s (7.896s), warm cache 88.6% (avg ttft 1.79s), 17.9 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 15.8 tok/s |
| speculative | pass: drafted 89.7 vs plain 51.6 tok/s (1.74x); greedy parity 4/4 exact; engine 3.31 tok/rnd, 33% accept, 36.9 ms/rnd |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2027-01-01 05:44 | logic | done |  |  |  | 95/107 |

## Mistral 5 Flash (NemoChonk-422B-A24B EXL3 3bpw + d4 Pruned) on 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), 200 GbE RoCE RDMA, Ubuntu Linux

Target `nemochonk-flash-422b-exl3-3bpw-dense4bpw-pruned-2xspark`: Mistral 5 Flash (NemoChonk-422B-A24B EXL3 3bpw + d4 Pruned, 3.0 bpw mcg routed + 4.0 bpw mcg dense, 139.67 GiB, TP=2+EP=2 over 200 GbE RoCE RDMA, upstream-native MXFP8 KV cache, bit-exact MTP speculative decoding, Pixtral vision, xgrammar structured output, prompt caching, thinking_budget, --no-thinking default, 1M native context, 1 stream) on TensorFold native CUDA SM12.1 (2x NVIDIA DGX Spark). Engine: TensorFold native, CUDA SM12.1 (nemochonk EXL3 3bpw + d4 + dead-neuron-pruned EP=2 MoE + TP=2 RoCE RDMA + MXFP8 KV + lossless LBF11 BF16, MTP, Tekken v15); served as `NemoChonk.2026.Flash.422BA24B.EXL3-3bpw-dense4bpw-Pruned`. Weights: MXFP8 (Official), 422B-A24B params, 139.7 GiB weights. Recipe: [github.com/cantkow/nemochonk-flash-422b-exl3-2x-dgx-sparks](https://github.com/cantkow/nemochonk-flash-422b-exl3-2x-dgx-sparks). Latest: run `20261231-223143-logic` (2026-12-31 22:31, plan logic, done).

Serving: engine_commit `b7793a5926`; binary_sha256 `a00e2b1ba29bdfb21e06b828e7d97d9511412aa08dbbf7d4a857388a11de5337`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-3bpw-dense4bpw-Prun`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 49/57 |
| gsm8k | 48/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 44.9 | 16384 | 2147.9 | 0.0 | 47.82 | modular-crt |
| thinking on | 10/10 (100.0%) | 32.9 | 50176 | 487.0 | 1315.8 | 14.78 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 14.4 | 13.7 | 0.95 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 39.9 | 23.9 | 1.67x | 4/4 |  |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: modular-crt); 0 errors, 1 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1315 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 49/57 (86.0%, 57 subj x 1); 0 errors, 1 cut, 32.4 tok/s (250s) |
| gsm8k | measured: gsm8k (thinking off): 48/50 (96.0%); 0 errors, 0 cut, 38.0 tok/s (307s) |
| prefill | pass: 4395 tokens 990.5 tok/s (4.437 s), 17538 tokens 1014.8 tok/s (17.283 s), 34933 tokens 1027.7 tok/s (33.993 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21129 tokens; turn1 11692 tok @ 758.1 tok/s (15.423s), warm cache 88.3% (avg ttft 2.98s), 32.5 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 14.4 tok/s |
| speculative | pass: drafted 39.9 vs plain 23.9 tok/s (1.67x); greedy parity 4/4 exact |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-31 22:31 | logic | done |  |  |  | 97/107 |

## Mistral 5 Flash (NemoChonk-422B-A24B EXL3 3bpw + d4 Pruned) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `nemochonk-flash-422b-exl3-3bpw-dense4bpw-pruned-m5`: Mistral 5 Flash (NemoChonk-422B-A24B EXL3 3bpw + d4 Pruned, 3.0 bpw mcg routed + 4.0 bpw mcg dense, 139.67 GiB, bit-exact Tree-MTP speculative decoding, Pixtral vision, xgrammar structured output, prompt caching, thinking_budget, --no-thinking default, 1M native context, 1 stream) on TensorFold native Metal 4 NAX (Apple M5 Ultra). Engine: TensorFold native, Metal 4 NAX (nemochonk EXL3 3bpw + d4 + dead-neuron-pruned MoE + lossless LBF11 BF16, Tree-MTP, Pixtral vision, Tekken v15); served as `NemoChonk.2026.Flash.422BA24B.EXL3-3bpw-dense4bpw-Pruned`. Weights: EXL3 3bpw + 4bpw dense, 422B-A24B params, 139.7 GiB weights. Recipe: [github.com/cantkow/nemochonk-flash-422b-exl3-m5-ultra](https://github.com/cantkow/nemochonk-flash-422b-exl3-m5-ultra). Latest: run `20270101-011155-logic` (2027-01-01 01:11, plan logic, done).

Serving: engine_commit `b7793a5926`; binary_sha256 `30890ff68cac26e0e73fa42a10c66138188f73877f2301f1e19415c8482fc549`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-3bpw-dense4bpw-Prun`; chip `Apple M5 Ultra; 549755813888`

### suite

| check | passed |
|---|---:|
| mmlu | 50/57 |
| gsm8k | 48/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 102.2 | 16384 | 2470.2 | 0.0 | 24.17 | modular-crt |
| thinking on | 10/10 (100.0%) | 77.3 | 50176 | 471.5 | 1201.8 | 6.1 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 25.2 | 23.8 | 0.95 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 94.7 | 51.6 | 1.84x | 4/4 |  |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: modular-crt); 0 errors, 1 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1201 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 50/57 (87.7%, 57 subj x 1); 0 errors, 0 cut, 64.0 tok/s (132s) |
| gsm8k | measured: gsm8k (thinking off): 48/50 (96.0%); 0 errors, 0 cut, 81.3 tok/s (141s) |
| prefill | pass: 4405 tokens 1735.6 tok/s (2.538 s), 17478 tokens 1886.9 tok/s (9.263 s), 35011 tokens 1916.9 tok/s (18.264 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21108 tokens; turn1 11672 tok @ 1512.9 tok/s (7.715s), warm cache 88.6% (avg ttft 1.74s), 17.1 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 25.2 tok/s |
| speculative | pass: drafted 94.7 vs plain 51.6 tok/s (1.84x); greedy parity 4/4 exact |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2027-01-01 01:11 | logic | done |  |  |  | 98/107 |

## Mistral 5 Flash (NemoChonk-422B-A24B EXL3 3bpw + d6 Pruned) on 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), 200 GbE RoCE RDMA, Ubuntu Linux

Target `nemochonk-flash-422b-exl3-3bpw-dense6bpw-pruned-2xspark`: Mistral 5 Flash (NemoChonk-422B-A24B EXL3 3bpw + d6 Pruned, 3.0 bpw mcg routed + 6.0 bpw mcg dense, 142.59 GiB, TP=2+EP=2 over 200 GbE RoCE RDMA, upstream-native MXFP8 KV cache, bit-exact MTP speculative decoding, Pixtral vision, xgrammar structured output, prompt caching, thinking_budget, --no-thinking default, 1M native context, 1 stream) on TensorFold native CUDA SM12.1 (2x NVIDIA DGX Spark). Engine: TensorFold native, CUDA SM12.1 (nemochonk EXL3 3bpw + d6 + dead-neuron-pruned EP=2 MoE + TP=2 RoCE RDMA + MXFP8 KV + lossless LBF11 BF16, MTP, Tekken v15); served as `NemoChonk.2026.Flash.422BA24B.EXL3-3bpw-dense6bpw-Pruned`. Weights: MXFP8 (Official), 422B-A24B params, 142.6 GiB weights. Recipe: [github.com/cantkow/nemochonk-flash-422b-exl3-2x-dgx-sparks](https://github.com/cantkow/nemochonk-flash-422b-exl3-2x-dgx-sparks). Latest: run `20261231-225739-logic` (2026-12-31 22:57, plan logic, done).

Serving: engine_commit `b7793a5926`; binary_sha256 `a00e2b1ba29bdfb21e06b828e7d97d9511412aa08dbbf7d4a857388a11de5337`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-3bpw-dense6bpw-Prun`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 50/57 |
| gsm8k | 48/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 31.7 | 16384 | 507.9 | 0.0 | 16.01 | - |
| thinking on | 9/10 (90.0%) | 40.5 | 50176 | 5447.7 | 11007.5 | 134.44 | modular-crt |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 9.3 | 8.7 | 0.93 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 35.2 | 19.4 | 1.81x | 4/4 |  |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | FAIL: logic (thinking on): 9/10 right (missed: modular-crt); 0 errors, 1 cut at 50176 tok, 10/10 reasoned (avg 11007 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 50/57 (87.7%, 57 subj x 1); 0 errors, 0 cut, 29.1 tok/s (234s) |
| gsm8k | measured: gsm8k (thinking off): 48/50 (96.0%); 0 errors, 1 cut, 33.2 tok/s (398s) |
| prefill | pass: 4387 tokens 877.8 tok/s (4.998 s), 17477 tokens 1108.4 tok/s (15.768 s), 34971 tokens 1090.0 tok/s (32.084 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21084 tokens; turn1 11647 tok @ 758.6 tok/s (15.353s), warm cache 88.5% (avg ttft 2.92s), 32.2 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 9.3 tok/s |
| speculative | pass: drafted 35.2 vs plain 19.4 tok/s (1.81x); greedy parity 4/4 exact |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-31 22:57 | logic | done |  |  |  | 98/107 |

## Mistral 5 Flash (NemoChonk-422B-A24B EXL3 3bpw + d6 Pruned) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `nemochonk-flash-422b-exl3-3bpw-dense6bpw-pruned-m5`: Mistral 5 Flash (NemoChonk-422B-A24B EXL3 3bpw + d6 Pruned, 3.0 bpw mcg routed + 6.0 bpw mcg dense, 142.59 GiB, bit-exact Tree-MTP speculative decoding, Pixtral vision, xgrammar structured output, prompt caching, thinking_budget, --no-thinking default, 1M native context, 1 stream) on TensorFold native Metal 4 NAX (Apple M5 Ultra). Engine: TensorFold native, Metal 4 NAX (nemochonk EXL3 3bpw + d6 + dead-neuron-pruned MoE + lossless LBF11 BF16, Tree-MTP, Pixtral vision, Tekken v15); served as `NemoChonk.2026.Flash.422BA24B.EXL3-3bpw-dense6bpw-Pruned`. Weights: EXL3 3bpw + 6bpw dense, 422B-A24B params, 142.6 GiB weights. Recipe: [github.com/cantkow/nemochonk-flash-422b-exl3-m5-ultra](https://github.com/cantkow/nemochonk-flash-422b-exl3-m5-ultra). Latest: run `20270101-012445-logic` (2027-01-01 01:24, plan logic, done).

Serving: engine_commit `b7793a5926`; binary_sha256 `30890ff68cac26e0e73fa42a10c66138188f73877f2301f1e19415c8482fc549`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-3bpw-dense6bpw-Prun`; chip `Apple M5 Ultra; 549755813888`

### suite

| check | passed |
|---|---:|
| mmlu | 48/57 |
| gsm8k | 48/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 70.0 | 16384 | 429.4 | 0.0 | 6.14 | - |
| thinking on | 9/10 (90.0%) | 87.7 | 50176 | 5412.4 | 10896.5 | 61.7 | modular-crt |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 26.8 | 26.2 | 0.98 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 87.5 | 43.5 | 2.01x | 4/4 |  |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | FAIL: logic (thinking on): 9/10 right (missed: modular-crt); 0 errors, 1 cut at 50176 tok, 10/10 reasoned (avg 10896 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 48/57 (84.2%, 57 subj x 1); 0 errors, 0 cut, 56.1 tok/s (115s) |
| gsm8k | measured: gsm8k (thinking off): 48/50 (96.0%); 0 errors, 0 cut, 77.5 tok/s (161s) |
| prefill | pass: 4404 tokens 1717.6 tok/s (2.564 s), 17466 tokens 1880.9 tok/s (9.286 s), 34972 tokens 1915.7 tok/s (18.255 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21124 tokens; turn1 11687 tok @ 1503.9 tok/s (7.771s), warm cache 88.6% (avg ttft 1.76s), 17.3 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 26.8 tok/s |
| speculative | pass: drafted 87.5 vs plain 43.5 tok/s (2.01x); greedy parity 4/4 exact |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2027-01-01 01:24 | logic | done |  |  |  | 96/107 |

## Mistral 5 Flash (NemoChonk-422B-A24B EXL3 3bpw Pruned) on 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), 200 GbE RoCE RDMA, Ubuntu Linux

Target `nemochonk-flash-422b-exl3-3bpw-pruned-2xspark`: Mistral 5 Flash (NemoChonk-422B-A24B 3.0 bpw EXL3 dead-neuron-pruned 138.2 GiB, TP=2+EP=2 over 200 GbE RoCE RDMA, upstream-native MXFP8 KV cache, bit-exact MTP speculative decoding, Pixtral vision, xgrammar structured output, prompt caching, thinking_budget, --no-thinking default, 1M native context, 1 stream) on TensorFold native CUDA SM12.1 (2x NVIDIA DGX Spark). Engine: TensorFold native, CUDA SM12.1 (nemochonk EXL3 3bpw + dead-neuron-pruned EP=2 MoE + TP=2 RoCE RDMA + MXFP8 KV + lossless LBF11 BF16, MTP, Pixtral vision, Tekken v15); served as `NemoChonk.2026.Flash.422BA24B.EXL3-3bpw-Pruned`. Weights: EXL3 3.0bpw (Pruned), 422B-A24B params, 138.2 GiB weights. Recipe: [github.com/cantkow/nemochonk-flash-422b-exl3-3bpw-2x-dgx-sparks](https://github.com/cantkow/nemochonk-flash-422b-exl3-3bpw-2x-dgx-sparks). Latest: run `20261222-113436-speculative` (2026-12-22 11:34, plan speculative, done).

Serving: engine_commit `b3d747e9ee`; binary_sha256 `7c4344ff9e17d6f42c6333747452c7a9671c9cd8145ac9c6b938c9e1a3dd3657`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-3bpw-Pruned", "obje`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 48.9 | 26.3 | 1.86x | 4/4 | 2.59 tok/rnd (70%) |

### checks

| check | result |
|---|---|
| speculative | pass: drafted 48.9 vs plain 26.3 tok/s (1.86x); greedy parity 4/4 exact; engine 2.59 tok/rnd, 70% accept, 53.0 ms/rnd |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-22 11:34 | speculative | done |  |  |  |  |
| 2026-12-22 07:01 | voxel | failed |  |  |  |  |
| 2026-12-22 06:27 | voxel | failed |  |  |  |  |
| 2026-12-22 05:52 | voxel | failed |  |  |  |  |
| 2026-12-22 02:58 | demo-suite | failed |  |  |  |  |
| 2026-12-22 02:31 | quick | done |  |  |  | 97/107 |

## Mistral 5 Flash (NemoChonk-422B-A24B EXL3 3bpw Pruned) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `nemochonk-flash-422b-exl3-3bpw-pruned-m5`: Mistral 5 Flash (NemoChonk-422B-A24B 3.0 bpw EXL3 dead-neuron-pruned 138.2 GiB, bit-exact Tree-MTP speculative decoding, Pixtral vision, xgrammar structured output, prompt caching, thinking_budget, --no-thinking default, 1M native context, 1 stream) on TensorFold native Metal 4 NAX (Apple M5 Ultra). Engine: TensorFold native, Metal 4 NAX (nemochonk EXL3 3bpw + dead-neuron-pruned MoE + lossless LBF11 BF16, Tree-MTP, Pixtral vision, Tekken v15); served as `NemoChonk.2026.Flash.422BA24B.EXL3-3bpw-Pruned`. Weights: EXL3 3.0bpw (Pruned), 422B-A24B params, 138.2 GiB weights. Recipe: [github.com/cantkow/nemochonk-flash-422b-exl3-3bpw-m5-ultra](https://github.com/cantkow/nemochonk-flash-422b-exl3-3bpw-m5-ultra). Latest: run `20261222-062350-voxel` (2026-12-22 06:23, plan voxel, failed).

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Second Voxelity '94 (90s Voxel Demoscene) | both | FAIL | 6/6 | 0 | 0 | 0 | 6.9 | 109.0 |

![Second Voxelity '94 (90s Voxel Demoscene)](stats/voxel/nemochonk-flash-422b-exl3-3bpw-pruned-m5/second-voxelity-94.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/nemochonk-flash-422b-exl3-3bpw-pruned-m5/second-voxelity-94.scene.html) · [local scene html](stats/voxel/nemochonk-flash-422b-exl3-3bpw-pruned-m5/second-voxelity-94.scene.html) · [turntable / storyboard](stats/voxel/nemochonk-flash-422b-exl3-3bpw-pruned-m5/second-voxelity-94.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene second-voxelity-94 --open`

### checks

| check | result |
|---|---|
| voxel-second-voxelity-94 | FAIL: 0/2 voxel 'second-voxelity-94' clean, 2/2 rendered (109.0 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: ERROR: 0:437: 'constructor' : array constructor needs one argumen); thinking: repaired on attempt 3/3 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: SyntaxError: Invalid or unexpected token)) |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-22 06:23 | voxel | failed |  |  |  |  |
| 2026-12-22 06:05 | voxel | failed |  |  |  |  |
| 2026-12-22 05:52 | voxel | failed |  |  |  |  |
| 2026-12-22 02:42 | demo-suite | failed |  |  |  |  |
| 2026-12-22 02:31 | quick | done |  |  |  | 97/107 |

## Mistral 5 Flash (NemoChonk-422B-A24B EXL3 3.5bpw + d4 Pruned) on 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), 200 GbE RoCE RDMA, Ubuntu Linux

Target `nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-2xspark`: Mistral 5 Flash (NemoChonk-422B-A24B EXL3 3.5bpw + d4 Pruned, 3.5 bpw mul1 routed + 4.0 bpw mcg dense, 160.09 GiB, TP=2+EP=2 over 200 GbE RoCE RDMA, upstream-native MXFP8 KV cache, bit-exact MTP speculative decoding, Pixtral vision, xgrammar structured output, prompt caching, thinking_budget, --no-thinking default, 1M native context, 1 stream) on TensorFold native CUDA SM12.1 (2x NVIDIA DGX Spark). Engine: TensorFold native, CUDA SM12.1 (nemochonk EXL3 3.5bpw + d4 + dead-neuron-pruned EP=2 MoE + TP=2 RoCE RDMA + MXFP8 KV + lossless LBF11 BF16, MTP, Tekken v15); served as `NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense4bpw-Pruned`. Weights: MXFP8 (Official), 422B-A24B params, 160.1 GiB weights. Recipe: [github.com/cantkow/nemochonk-flash-422b-exl3-2x-dgx-sparks](https://github.com/cantkow/nemochonk-flash-422b-exl3-2x-dgx-sparks). Latest: run `20270101-004727-logic` (2027-01-01 00:47, plan logic, done).

Serving: engine_commit `b7793a5926`; binary_sha256 `a00e2b1ba29bdfb21e06b828e7d97d9511412aa08dbbf7d4a857388a11de5337`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense4bpw-Pr`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 51/57 |
| gsm8k | 48/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 35.2 | 16384 | 573.6 | 0.0 | 16.3 | - |
| thinking on | 10/10 (100.0%) | 32.5 | 50176 | 478.4 | 1368.0 | 14.7 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 10.4 | 9.0 | 0.86 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 36.1 | 21.8 | 1.66x | 4/4 |  |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1368 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 51/57 (89.5%, 57 subj x 1); 0 errors, 0 cut, 30.2 tok/s (198s) |
| gsm8k | measured: gsm8k (thinking off): 48/50 (96.0%); 0 errors, 0 cut, 35.3 tok/s (325s) |
| prefill | pass: 4367 tokens 871.7 tok/s (5.01 s), 17463 tokens 993.4 tok/s (17.579 s), 34924 tokens 995.5 tok/s (35.081 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21173 tokens; turn1 11730 tok @ 738.2 tok/s (15.889s), warm cache 88.3% (avg ttft 2.96s), 33.3 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 10.4 tok/s |
| speculative | pass: drafted 36.1 vs plain 21.8 tok/s (1.66x); greedy parity 4/4 exact |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2027-01-01 00:47 | logic | done |  |  |  | 99/107 |

## Mistral 5 Flash (NemoChonk-422B-A24B EXL3 3.5bpw + d4 Pruned) on 4x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), 200 GbE RoCE RDMA, Ubuntu Linux

Target `nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-4xspark`: Mistral 5 Flash (NemoChonk-422B-A24B EXL3 3.5bpw + d4 Pruned, 3.5 bpw mul1 routed + 4.0 bpw mcg dense, 160.09 GiB, TP=4+EP=4 over 200 GbE RoCE RDMA, upstream-native MXFP8 KV cache, bit-exact MTP speculative decoding, Pixtral vision, xgrammar structured output, prompt caching, thinking_budget, --no-thinking default, 1M native context, 1 stream) on TensorFold native CUDA SM12.1 (4x NVIDIA DGX Spark). Engine: TensorFold native, CUDA SM12.1 (nemochonk EXL3 3.5bpw + d4 + dead-neuron-pruned EP=4 MoE + TP=4 RoCE RDMA + MXFP8 KV + lossless LBF11 BF16, MTP, Tekken v15); served as `NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense4bpw-Pruned`. Weights: MXFP8 (Official), 422B-A24B params, 160.1 GiB weights. Latest: run `20270101-212349-logic` (2027-01-01 21:23, plan logic, done).

Serving: engine_commit `b897df64b2`; binary_sha256 `bf9f0c713ea5714d6e09520d481e40bd317b627a36923d7e8b71fa077186d221`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense4bpw-Pr`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`; gpu_rank2 `NVIDIA GB10, 580.196.07`; gpu_rank3 `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 51/57 |
| gsm8k | 48/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 53.2 | 16384 | 747.8 | 0.0 | 14.06 | - |
| thinking on | 10/10 (100.0%) | 48.3 | 50176 | 436.5 | 1150.2 | 9.04 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 25.5 | 22.2 | 0.87 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 56.3 | 31.8 | 1.77x | 4/4 | 2.57 tok/rnd (63%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1150 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 51/57 (89.5%, 57 subj x 1); 0 errors, 0 cut, 44.8 tok/s (115s) |
| gsm8k | measured: gsm8k (thinking off): 48/50 (96.0%); 0 errors, 1 cut, 54.6 tok/s (232s) |
| prefill | pass: 4410 tokens 1042.6 tok/s (4.23 s), 17502 tokens 1254.9 tok/s (13.947 s), 35008 tokens 1195.8 tok/s (29.275 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21141 tokens; turn1 11698 tok @ 921.5 tok/s (12.695s), warm cache 88.3% (avg ttft 2.25s), 25.7 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 25.5 tok/s |
| speculative | pass: drafted 56.3 vs plain 31.8 tok/s (1.77x); greedy parity 4/4 exact; engine 2.57 tok/rnd, 63% accept, 45.7 ms/rnd |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2027-01-01 21:23 | logic | done |  |  |  | 99/107 |
| 2027-01-01 18:28 | voxel-demo94 | done |  |  |  |  |
| 2027-01-01 17:56 | voxel-coral | done |  |  |  |  |
| 2027-01-01 17:32 | voxel-aqueduct | done |  |  |  |  |
| 2027-01-01 16:36 | torchlight-depths | done |  |  |  |  |
| 2027-01-01 14:47 | demo-suite | done |  |  |  |  |
| 2027-01-01 12:16 | logic | done |  |  |  | 99/107 |

## Mistral 5 Flash (NemoChonk-422B-A24B EXL3 3.5bpw + d4 Pruned) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5`: Mistral 5 Flash (NemoChonk-422B-A24B EXL3 3.5bpw + d4 Pruned, 3.5 bpw mul1 routed + 4.0 bpw mcg dense, 160.09 GiB, bit-exact Tree-MTP speculative decoding, Pixtral vision, xgrammar structured output, prompt caching, thinking_budget, --no-thinking default, 1M native context, 1 stream) on TensorFold native Metal 4 NAX (Apple M5 Ultra). Engine: TensorFold native, Metal 4 NAX (nemochonk EXL3 3.5bpw + d4 + dead-neuron-pruned MoE + lossless LBF11 BF16, Tree-MTP, Pixtral vision, Tekken v15); served as `NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense4bpw-Pruned`. Weights: EXL3 3.5bpw + 4bpw dense, 422B-A24B params, 160.1 GiB weights. Recipe: [github.com/cantkow/nemochonk-flash-422b-exl3-m5-ultra](https://github.com/cantkow/nemochonk-flash-422b-exl3-m5-ultra). Latest: run `20270102-042849-voxel-demo94` (2027-01-02 04:28, plan voxel-demo94, done).

Serving: engine_commit `f98a6d356e`; binary_sha256 `53f25c279cdf01090f5c544b7ef2eb6676392730775b6ff4f02bd884a51a37a6`; chip `Apple M5 Ultra; 549755813888`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Second Voxelity '94 (90s Voxel Demoscene) | both | FAIL | 6/6 | 0 | 0 | 0 | 15.6 | 144.8 |

![Second Voxelity '94 (90s Voxel Demoscene)](stats/voxel/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/second-voxelity-94.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/second-voxelity-94.scene.html) · [local scene html](stats/voxel/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/second-voxelity-94.scene.html) · [turntable / storyboard](stats/voxel/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/second-voxelity-94.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene second-voxelity-94 --open`

### checks

| check | result |
|---|---|
| voxel-second-voxelity-94 | FAIL: 0/2 voxel 'second-voxelity-94' clean, 2/2 rendered (144.8 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: demo timeline did not animate (min_orbit_delta=0.0), repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: SyntaxError: Unexpected identifier 'prog')); thinking: repaired on attempt 3/3 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: SyntaxError: Missing catch or finally after try)) |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2027-01-02 04:28 | voxel-demo94 | done |  |  |  |  |
| 2027-01-02 04:10 | voxel-coral | done |  |  |  |  |
| 2027-01-02 03:44 | voxel-aqueduct | done |  |  |  |  |
| 2027-01-02 03:06 | torchlight-depths | done |  |  |  |  |
| 2027-01-02 01:59 | demo-suite | done |  |  |  |  |
| 2027-01-02 01:50 | logic | done |  |  |  | 99/107 |
| 2027-01-01 23:40 | voxel-demo94 | done |  |  |  |  |
| 2027-01-01 23:24 | voxel-coral | done |  |  |  |  |
| 2027-01-01 23:08 | voxel-aqueduct | done |  |  |  |  |
| 2027-01-01 22:46 | torchlight-depths | done |  |  |  |  |
| 2027-01-01 21:42 | demo-suite | done |  |  |  |  |
| 2027-01-01 21:23 | logic | done |  |  |  | 99/107 |
| 2027-01-01 16:52 | voxel-demo94 | done |  |  |  |  |
| 2027-01-01 16:37 | voxel-coral | done |  |  |  |  |
| 2027-01-01 16:18 | voxel-aqueduct | done |  |  |  |  |
| 2027-01-01 15:57 | torchlight-depths | done |  |  |  |  |
| 2027-01-01 14:47 | demo-suite | done |  |  |  |  |
| 2027-01-01 12:16 | logic | done |  |  |  | 99/107 |
| 2027-01-01 00:46 | logic | done |  |  |  | 100/107 |

## Mistral 5 Flash (NemoChonk-422B-A24B EXL3 3.5bpw + d6 Pruned) on 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), 200 GbE RoCE RDMA, Ubuntu Linux

Target `nemochonk-flash-422b-exl3-3p5bpw-dense6bpw-pruned-2xspark`: Mistral 5 Flash (NemoChonk-422B-A24B EXL3 3.5bpw + d6 Pruned, 3.5 bpw mul1 routed + 6.0 bpw mcg dense, 163.01 GiB, TP=2+EP=2 over 200 GbE RoCE RDMA, upstream-native MXFP8 KV cache, bit-exact MTP speculative decoding, Pixtral vision, xgrammar structured output, prompt caching, thinking_budget, --no-thinking default, 1M native context, 1 stream) on TensorFold native CUDA SM12.1 (2x NVIDIA DGX Spark). Engine: TensorFold native, CUDA SM12.1 (nemochonk EXL3 3.5bpw + d6 + dead-neuron-pruned EP=2 MoE + TP=2 RoCE RDMA + MXFP8 KV + lossless LBF11 BF16, MTP, Tekken v15); served as `NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense6bpw-Pruned`. Weights: MXFP8 (Official), 422B-A24B params, 163.0 GiB weights. Recipe: [github.com/cantkow/nemochonk-flash-422b-exl3-2x-dgx-sparks](https://github.com/cantkow/nemochonk-flash-422b-exl3-2x-dgx-sparks). Latest: run `20270101-010758-logic` (2027-01-01 01:07, plan logic, done).

Serving: engine_commit `b7793a5926`; binary_sha256 `a00e2b1ba29bdfb21e06b828e7d97d9511412aa08dbbf7d4a857388a11de5337`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense6bpw-Pr`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 50/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 33.1 | 16384 | 725.3 | 0.0 | 21.91 | - |
| thinking on | 10/10 (100.0%) | 29.2 | 50176 | 985.3 | 2991.2 | 33.71 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 17.5 | 25.8 | 1.47 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 33.7 | 19.3 | 1.75x | 4/4 |  |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2991 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 50/57 (87.7%, 57 subj x 1); 0 errors, 0 cut, 27.4 tok/s (201s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 31.8 tok/s (376s) |
| prefill | pass: 4414 tokens 866.8 tok/s (5.092 s), 17551 tokens 1083.8 tok/s (16.194 s), 35013 tokens 1086.2 tok/s (32.234 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21093 tokens; turn1 11650 tok @ 790.6 tok/s (14.736s), warm cache 88.2% (avg ttft 3.09s), 32.8 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 17.5 tok/s |
| speculative | pass: drafted 33.7 vs plain 19.3 tok/s (1.75x); greedy parity 4/4 exact |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2027-01-01 01:07 | logic | done |  |  |  | 99/107 |

## Mistral 5 Flash (NemoChonk-422B-A24B EXL3 3.5bpw + d6 Pruned) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `nemochonk-flash-422b-exl3-3p5bpw-dense6bpw-pruned-m5`: Mistral 5 Flash (NemoChonk-422B-A24B EXL3 3.5bpw + d6 Pruned, 3.5 bpw mul1 routed + 6.0 bpw mcg dense, 163.01 GiB, bit-exact Tree-MTP speculative decoding, Pixtral vision, xgrammar structured output, prompt caching, thinking_budget, --no-thinking default, 1M native context, 1 stream) on TensorFold native Metal 4 NAX (Apple M5 Ultra). Engine: TensorFold native, Metal 4 NAX (nemochonk EXL3 3.5bpw + d6 + dead-neuron-pruned MoE + lossless LBF11 BF16, Tree-MTP, Pixtral vision, Tekken v15); served as `NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense6bpw-Pruned`. Weights: EXL3 3.5bpw + 6bpw dense, 422B-A24B params, 163.0 GiB weights. Recipe: [github.com/cantkow/nemochonk-flash-422b-exl3-m5-ultra](https://github.com/cantkow/nemochonk-flash-422b-exl3-m5-ultra). Latest: run `20270101-005826-logic` (2027-01-01 00:58, plan logic, done).

Serving: engine_commit `b7793a5926`; binary_sha256 `30890ff68cac26e0e73fa42a10c66138188f73877f2301f1e19415c8482fc549`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense6bpw-Pr`; chip `Apple M5 Ultra; 549755813888`

### suite

| check | passed |
|---|---:|
| mmlu | 48/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 69.2 | 16384 | 715.5 | 0.0 | 10.34 | - |
| thinking on | 10/10 (100.0%) | 66.2 | 50176 | 487.5 | 1311.0 | 7.36 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 27.6 | 29.3 | 1.06 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 78.9 | 42.5 | 1.86x | 4/4 |  |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1311 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 48/57 (84.2%, 57 subj x 1); 0 errors, 2 cut, 55.8 tok/s (143s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 73.0 tok/s (178s) |
| prefill | pass: 4391 tokens 1705.2 tok/s (2.575 s), 17541 tokens 1832.5 tok/s (9.572 s), 35052 tokens 1874.0 tok/s (18.704 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21135 tokens; turn1 11693 tok @ 1465.3 tok/s (7.98s), warm cache 88.6% (avg ttft 1.84s), 18.1 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 27.6 tok/s |
| speculative | pass: drafted 78.9 vs plain 42.5 tok/s (1.86x); greedy parity 4/4 exact |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2027-01-01 00:58 | logic | done |  |  |  | 97/107 |

## Mistral 5 Flash (NemoChonk-422B-A24B EXL3 4bpw + d6 Pruned) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `nemochonk-flash-422b-exl3-4bpw-dense6bpw-pruned-m5`: Mistral 5 Flash (NemoChonk-422B-A24B EXL3 4bpw + d6 Pruned, 4.0 bpw mcg routed + 6.0 bpw mcg dense, 183.43 GiB, bit-exact Tree-MTP speculative decoding, Pixtral vision, xgrammar structured output, prompt caching, thinking_budget, --no-thinking default, 1M native context, 1 stream) on TensorFold native Metal 4 NAX (Apple M5 Ultra). Engine: TensorFold native, Metal 4 NAX (nemochonk EXL3 4bpw + d6 + dead-neuron-pruned MoE + lossless LBF11 BF16, Tree-MTP, Pixtral vision, Tekken v15); served as `NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-dense6bpw-Pruned`. Weights: EXL3 4bpw + 6bpw dense, 422B-A24B params, 183.4 GiB weights. Recipe: [github.com/cantkow/nemochonk-flash-422b-exl3-m5-ultra](https://github.com/cantkow/nemochonk-flash-422b-exl3-m5-ultra). Latest: run `20270101-014644-logic` (2027-01-01 01:46, plan logic, done).

Serving: engine_commit `b7793a5926`; binary_sha256 `30890ff68cac26e0e73fa42a10c66138188f73877f2301f1e19415c8482fc549`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-dense6bpw-Prun`; chip `Apple M5 Ultra; 549755813888`

### suite

| check | passed |
|---|---:|
| mmlu | 47/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 74.5 | 16384 | 388.6 | 0.0 | 5.22 | river-capacity |
| thinking on | 10/10 (100.0%) | 72.6 | 50176 | 614.0 | 1649.0 | 8.46 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 10.7 | 8.7 | 0.81 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 75.2 | 43.0 | 1.75x | 4/4 |  |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: river-capacity); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1649 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 47/57 (82.5%, 57 subj x 1); 0 errors, 3 cut, 61.7 tok/s (156s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 72.0 tok/s (139s) |
| prefill | pass: 4399 tokens 1711.7 tok/s (2.57 s), 17463 tokens 1871.9 tok/s (9.329 s), 34956 tokens 1900.9 tok/s (18.389 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21181 tokens; turn1 11719 tok @ 1490.0 tok/s (7.865s), warm cache 88.7% (avg ttft 1.68s), 18.7 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 10.7 tok/s |
| speculative | pass: drafted 75.2 vs plain 43.0 tok/s (1.75x); greedy parity 4/4 exact |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2027-01-01 01:46 | logic | done |  |  |  | 96/107 |

## Mistral 5 Flash (NemoChonk-422B-A24B EXL3 4bpw Pruned) on 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), 200 GbE RoCE RDMA, Ubuntu Linux

Target `nemochonk-flash-422b-exl3-4bpw-pruned-2xspark`: Mistral 5 Flash (NemoChonk-422B-A24B 4.0 bpw EXL3 dead-neuron-pruned 180.5 GiB, TP=2+EP=2 over 200 GbE RoCE RDMA, upstream-native MXFP8 KV cache, bit-exact MTP speculative decoding, Pixtral vision, xgrammar structured output, prompt caching, thinking_budget, --no-thinking default, 1M native context, 1 stream) on TensorFold native CUDA SM12.1 (2x NVIDIA DGX Spark). Engine: TensorFold native, CUDA SM12.1 (nemochonk EXL3 4bpw + dead-neuron-pruned EP=2 MoE + TP=2 RoCE RDMA + MXFP8 KV + lossless LBF11 BF16, MTP, Pixtral vision, Tekken v15); served as `NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-Pruned`. Weights: EXL3 4.0bpw (Pruned), 422B-A24B params, 180.5 GiB weights. Recipe: [github.com/cantkow/nemochonk-flash-422b-exl3-2x-dgx-sparks](https://github.com/cantkow/nemochonk-flash-422b-exl3-2x-dgx-sparks). Latest: run `20261222-010341-quick` (2026-12-22 01:03, plan quick, done).

Serving: engine_commit `2b304387f1`; binary_sha256 `a6e1d14b76c230a762c1ac9ab2649c1061f7d89fe280f460396f79022e62517f`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-Pruned", "obje`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 51/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 37.8 | 16384 | 526.1 | 0.0 | 13.91 | river-capacity |
| thinking on | 10/10 (100.0%) | 32.8 | 50176 | 503.0 | 1414.1 | 15.35 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 15.3 | 15.8 | 1.04 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 37.7 | 22.4 | 1.68x | 4/4 | 2.53 tok/rnd (59%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: rank0: Mem:           121Gi       113Gi       6.4Gi       1.9Gi    ; rank1: Mem:           121Gi       110Gi       5.4Gi       1.8Gi |
| ttft-hello | pass: cold-direct: 221ms (cached=0/17) [OK]; hello-direct: 193ms (cached=0/7) [OK]; warm-direct: 78ms (cached=6/7) [OK]; hello-thinking: 275ms (content 1535ms) [OK] |
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: river-capacity); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1414 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 51/57 (89.5%, 57 subj x 1); 0 errors, 0 cut, 31.1 tok/s (196s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 36.1 tok/s (302s) |
| prefill | pass: 4377 tokens 992.3 tok/s (4.411 s), 8748 tokens 1037.0 tok/s (8.436 s), 17507 tokens 1016.3 tok/s (17.226 s), 34958 tokens 1022.4 tok/s (34.193 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21141 tokens; turn1 11704 tok @ 793.2 tok/s (14.756s), warm cache 86.0% (avg ttft 3.46s), 34.3 s |
| story | pass: direct: 25.2 tok/s, 416w, ttft=0.37s [OK]; thinking: 35.0 tok/s, 500w, rt=3314, ttft=97.81s [OK] |
| chain | pass: 4/4 chained turns; hello: ttft=258ms, cached=0/16 [OK]; gay-frogs-story: 500w @ 36.8 tok/s, ttft=304ms [OK]; linux-x86-asm: ttft=1115ms, cached=15/764 [OK]; baker-fisherman-breakup: ttft=634ms, cached=763/969 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 15.3 tok/s |
| speculative | pass: drafted 37.7 vs plain 22.4 tok/s (1.68x); greedy parity 4/4 exact; engine 2.53 tok/rnd, 59% accept, 67.1 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 4876 prompt tokens (cached 4298) against 4875; cached 4836 of 4875; ttft resumed 0.296s, cold 1.379s |
| urls | pass: public 200; loopback 400; http 400 |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-22 01:03 | quick | done |  |  |  | 100/107 |
| 2026-12-22 01:00 | speculative | done |  |  |  |  |
| 2026-12-22 00:45 | speculative | done |  |  |  |  |
| 2026-12-22 00:27 | speculative | done |  |  |  |  |
| 2026-12-21 23:52 | speculative | done |  |  |  |  |
| 2026-12-21 23:28 | quick | running |  |  |  | 49/57 |
| 2026-12-21 23:26 | speculative | done |  |  |  |  |
| 2026-12-21 22:17 | quick | done |  |  |  | 98/107 |
| 2026-12-21 18:14 | quick | done |  |  |  | 97/107 |
| 2026-12-21 17:29 | quick | done |  |  |  | 99/107 |
| 2026-12-21 14:29 | quick | done |  |  |  | 99/107 |

## Mistral 5 Flash (NemoChonk-422B-A24B EXL3 4bpw Pruned) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `nemochonk-flash-422b-exl3-4bpw-pruned-m5`: Mistral 5 Flash (NemoChonk-422B-A24B 4.0 bpw EXL3 dead-neuron-pruned 180.5 GiB, bit-exact Tree-MTP speculative decoding, Pixtral vision, xgrammar structured output, prompt caching, thinking_budget, --no-thinking default, 1M native context, 1 stream) on TensorFold native Metal 4 NAX (Apple M5 Ultra). Engine: TensorFold native, Metal 4 NAX (nemochonk EXL3 4bpw + dead-neuron-pruned MoE + lossless LBF11 BF16, Tree-MTP, Pixtral vision, Tekken v15); served as `NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-Pruned`. Weights: EXL3 4.0bpw (Pruned), 422B-A24B params, 180.5 GiB weights. Recipe: [github.com/cantkow/nemochonk-flash-422b-exl3-m5-ultra](https://github.com/cantkow/nemochonk-flash-422b-exl3-m5-ultra). Latest: run `20261221-231317-quick` (2026-12-21 23:13, plan quick, done).

Serving: engine_commit `d60a87cd65`; binary_sha256 `e749643d552e345b4a955bed6209776ced4921bf1cf87a03435219abb4af9f6f`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-Pruned", "obje`; chip `Apple M5 Ultra; 549755813888`

### suite

| check | passed |
|---|---:|
| mmlu | 45/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 91.9 | 16384 | 534.4 | 0.0 | 5.81 | river-capacity |
| thinking on | 10/10 (100.0%) | 79.1 | 50176 | 540.9 | 1399.7 | 6.83 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 11.5 | 9.2 | 0.8 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 120.5 | 51.1 | 2.36x | 4/4 |  |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 56%; total = 0.00M  used |
| ttft-hello | pass: cold-direct: 117ms (cached=0/17) [OK]; hello-direct: 85ms (cached=0/7) [OK]; warm-direct: 33ms (cached=6/7) [OK]; hello-thinking: 132ms (content 714ms) [OK] |
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: river-capacity); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1399 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 45/57 (78.9%, 57 subj x 1); 0 errors, 2 cut, 74.6 tok/s (137s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 91.5 tok/s (133s) |
| prefill | pass: 4391 tokens 1610.2 tok/s (2.727 s), 8756 tokens 1795.7 tok/s (4.876 s), 17530 tokens 1907.1 tok/s (9.192 s), 34996 tokens 1912.3 tok/s (18.3 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21160 tokens; turn1 11698 tok @ 1542.5 tok/s (7.584s), warm cache 88.3% (avg ttft 1.47s), 17.0 s |
| story | pass: direct: 65.3 tok/s, 630w, ttft=0.21s [OK]; thinking: 91.5 tok/s, 500w, rt=2542, ttft=32.26s [OK] |
| chain | pass: 4/4 chained turns; hello: ttft=441ms, cached=15/16 [OK]; gay-frogs-story: 500w @ 93.4 tok/s, ttft=93ms [OK]; linux-x86-asm: ttft=1128ms, cached=283/750 [OK]; baker-fisherman-breakup: ttft=434ms, cached=749/949 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 11.5 tok/s |
| speculative | pass: drafted 120.5 vs plain 51.1 tok/s (2.36x); greedy parity 4/4 exact |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 4932 prompt tokens (cached 4298) against 4931; cached 4810 of 4931; ttft resumed 0.297s, cold 0.9s |
| urls | pass: public 200; loopback 400; http 400 |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-21 23:13 | quick | done |  |  |  | 94/107 |
| 2026-12-21 23:05 | speculative | done |  |  |  |  |
| 2026-12-21 22:56 | speculative | done |  |  |  |  |
| 2026-12-21 22:46 | speculative | done |  |  |  |  |
| 2026-12-21 22:37 | speculative | done |  |  |  |  |
| 2026-12-21 22:24 | speculative | done |  |  |  |  |
| 2026-12-21 22:16 | speculative | done |  |  |  |  |
| 2026-12-21 22:07 | speculative | done |  |  |  |  |
| 2026-12-21 21:59 | speculative | done |  |  |  |  |
| 2026-12-21 21:39 | quick | done |  |  |  | 93/107 |
| 2026-12-21 17:52 | quick | done |  |  |  | 94/107 |
| 2026-12-21 17:27 | quick | done |  |  |  | 94/107 |
| 2026-12-21 17:11 | quick | done |  |  |  | 94/107 |
| 2026-12-21 15:32 | quick | done |  |  |  | 94/107 |
| 2026-12-21 15:14 | quick | done |  |  |  | 94/107 |
| 2026-12-21 06:02 | quick | done |  |  |  | 94/107 |
| 2026-12-21 06:01 | vision-check | done |  |  |  |  |

## Mistral 5 Flash (NemoChonk-422B-A24B MXFP4) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `nemochonk-flash-422b-mxfp4-m5`: Mistral 5 Flash (NemoChonk-422B-A24B native MXFP4 + lossless LBF11 BF16, bit-exact Tree-MTP speculative decoding, Pixtral vision, xgrammar structured output, prompt caching, thinking_budget, --no-thinking default, 1M native context, 1 stream) on TensorFold native Metal 4 NAX (Apple M5 Ultra). Engine: TensorFold native, Metal 4 NAX (nemochonk MXFP4 + lossless LBF11 BF16, Tree-MTP, Pixtral vision, Tekken v15); served as `NemoChonk.2026.Flash.422BA24B.MXFP4-MiSTRAL`. Weights: MXFP4 (Official), 422B-A24B params, 241.0 GiB weights (Official MXFP4 routed experts + lossless LBF11 BF16 dense). Latest: run `20261219-125752-quick` (2026-12-19 12:57, plan quick, done).

Serving: engine_commit `8241989f0`; binary_sha256 `7cd51b5e7ca26fc51d6c1a2cbc14c9b22f802122ca65db0393fd0e8a48d1829b`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.MXFP4-MiSTRAL", "object"`; chip `Apple M5 Ultra; 549755813888`

### suite

| check | passed |
|---|---:|
| mmlu | 51/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 55.6 | 16384 | 733.8 | 0.0 | 13.2 | - |
| thinking on | 10/10 (100.0%) | 57.4 | 50176 | 483.8 | 1254.5 | 8.43 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 17.5 | 14.7 | 0.84 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 66.3 | 31.5 | 2.10x | 4/4 | 3.72 tok/rnd (47%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 95%; total = 1024.00M  us |
| ttft-hello | pass: cold-direct: 2605ms (cached=0/17) [OK]; hello-direct: 197ms (cached=0/7) [OK]; warm-direct: 119ms (cached=6/7) [OK]; hello-thinking: 282ms (content 895ms) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1254 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 51/57 (89.5%, 57 subj x 1); 0 errors, 0 cut, 42.3 tok/s (86s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 60.5 tok/s (178s) |
| prefill | pass: 4411 tokens 1574.2 tok/s (2.802 s), 8722 tokens 1145.8 tok/s (7.612 s), 17509 tokens 1416.1 tok/s (12.364 s), 34987 tokens 1372.2 tok/s (25.497 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21098 tokens; turn1 11662 tok @ 379.7 tok/s (30.713s), warm cache 88.6% (avg ttft 3.37s), 48.5 s |
| story | pass: direct: 39.8 tok/s, 388w, ttft=0.36s [OK]; thinking: 55.0 tok/s, 500w, rt=3825, ttft=77.37s [OK] |
| chain | pass: 4/4 chained turns; hello: ttft=666ms, cached=13/16 [OK]; gay-frogs-story: 499w @ 60.2 tok/s, ttft=216ms [OK]; linux-x86-asm: ttft=748ms, cached=731/777 [OK]; baker-fisherman-breakup: ttft=503ms, cached=922/963 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 17.5 tok/s |
| speculative | pass: drafted 66.3 vs plain 31.5 tok/s (2.10x); greedy parity 4/4 exact; engine 3.72 tok/rnd, 47% accept, 56.2 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 4876 prompt tokens (cached 0) against 4875; cached 4868 of 4875; ttft resumed 0.234s, cold 3.278s |
| urls | pass: public 200; loopback 400; http 400 |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-19 12:57 | quick | done |  |  |  | 100/107 |
| 2026-12-19 12:56 | vision-check | done |  |  |  |  |
| 2026-12-19 12:38 | speculative | done |  |  |  |  |
| 2026-12-19 12:37 | structured | done |  |  |  |  |
| 2026-12-19 12:28 | speculative | done |  |  |  |  |
| 2026-12-19 12:28 | tools | done |  |  |  |  |
| 2026-12-19 12:26 | structured | done |  |  |  |  |
| 2026-12-19 11:59 | quick | done |  |  |  | 100/107 |
| 2026-12-18 13:04 | voxel | done |  |  |  |  |
| 2026-12-18 12:49 | voxel-coral | done |  |  |  |  |
| 2026-12-18 08:45 | logic | done |  |  |  | 97/107 |

## Blackfrost NemoChonk-Nano-95B-A7B-Preview-Derisked (MXFP4/LBF11 + Tree-DFlash2) on 1x Apple M5 Ultra (256 GB unified), macOS

Target `nemochonk-nano-95b-derisked-mxfp4-m5`: Blackfrost NemoChonk-Nano-95B-A7B-Preview-Derisked (MXFP4 + lossless LBF11 BF16, Tree-DFlash2 + copies 100% lossless speculative decoding, Pixtral vision, xgrammar structured output, prompt caching, --thinking default, 1M native context, 1 stream) on TensorFold native Metal 4 NAX (Apple M5 Ultra). Engine: TensorFold native, Metal 4 NAX (nemochonk MXFP4 + lossless LBF11 BF16, Tree-DFlash2 + copies, Pixtral vision, Tekken v15, origin/main 30a38f33a8); served as `NemoChonk-Nano-95B-A7B-Preview-Derisked`. Weights: MXFP4 (DERISKED), 95B-A7B params, 59.0 GiB weights. Latest: run `20270101-061455-voxel-demo94` (2027-01-01 06:14, plan voxel-demo94, done).

Serving: engine_commit `30a38f33a8`; binary_sha256 `65fea5f1b342b5adc283dd616455b31276360061d8e0bb2447ca8180477aac5f`; served_model `{"object": "list", "data": [{"id": "NemoChonk-Nano-95B-A7B-Preview-Derisked", "object": "m`; chip `Apple M5 Ultra; 274877906944`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Second Voxelity '94 (90s Voxel Demoscene) | both | FAIL | 6/6 | 0 | 0 | 0 | 0.0 | 258.8 |

![Second Voxelity '94 (90s Voxel Demoscene)](stats/voxel/nemochonk-nano-95b-derisked-mxfp4-m5/second-voxelity-94.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/nemochonk-nano-95b-derisked-mxfp4-m5/second-voxelity-94.scene.html) · [local scene html](stats/voxel/nemochonk-nano-95b-derisked-mxfp4-m5/second-voxelity-94.scene.html) · [turntable / storyboard](stats/voxel/nemochonk-nano-95b-derisked-mxfp4-m5/second-voxelity-94.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene second-voxelity-94 --open`

### checks

| check | result |
|---|---|
| voxel-second-voxelity-94 | FAIL: 0/2 voxel 'second-voxelity-94' clean, 2/2 rendered (258.8 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: demo timeline did not animate (min_orbit_delta=0.0), repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: ERROR: 0:337: 'camYaw' : undeclared identifier; ERROR: 0:337: 'cam); thinking: repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: ERROR: 0:104: 'hash3' : no matching overloaded function found; ERR) |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2027-01-01 06:14 | voxel-demo94 | done |  |  |  |  |
| 2027-01-01 06:04 | voxel-coral | done |  |  |  |  |
| 2027-01-01 05:53 | voxel | done |  |  |  |  |
| 2027-01-01 05:31 | torchlight-depths | done |  |  |  |  |
| 2027-01-01 04:53 | demo-suite | done |  |  |  |  |
| 2027-01-01 04:49 | logic | done |  |  |  | 93/107 |
| 2026-12-22 12:51 | voxel-demo94 | done |  |  |  |  |
| 2026-12-22 12:42 | voxel-coral | done |  |  |  |  |
| 2026-12-22 12:36 | voxel | done |  |  |  |  |
| 2026-12-22 12:08 | demo-suite | done |  |  |  |  |
| 2026-12-22 11:59 | logic | done |  |  |  | 93/107 |

## Mistral 5 Nano Preview (NemoChonk-95B-A7B MXFP4) on 1x Apple M5 Ultra (256 GB unified), macOS

Target `nemochonk-nano-95b-mxfp4-m5`: Mistral 5 Nano Preview (NemoChonk-95B-A7B MXFP4/BF16 + Metal 4.1 NAX Q4a/Q8 decode, GPU sampler, coupled MTP-3 + copy_drafts M=1..16, 1M DSA NAX + parallel top-k, double-buffered MoE NAX64, shared-KV Pixtral vision, xgrammar structured output, prompt caching, --no-thinking default, 1M native context, 1 stream) on TensorFold native Metal 4.1 NAX (Apple M5 Ultra). Engine: TensorFold native, Metal 4.1 NAX (mistral5 MXFP4/BF16, NAX Q4a/Q8 decode, GPU sampler, coupled MTP-3+copies, 1M DSA NAX, Pixtral vision, Tekken v15); served as `NemoChonk.2026.Nano.95BA7B.MXFP4-MiSTRAL`. Weights: MXFP4 (Official), 95B-A7B params, 58.9 GiB weights. Recipe: [github.com/cantkow/nemochonk-nano-95b-mxfp4-m5-ultra](https://github.com/cantkow/nemochonk-nano-95b-mxfp4-m5-ultra). Latest: run `20270102-003306-logic` (2027-01-02 00:33, plan logic, done).

Serving: engine_commit `efae7cbff9`; binary_sha256 `2f25533afb2688b0f87acc659d84beff377fa02b96dae3ff642299d91846907d`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Nano.95BA7B.MXFP4-MiSTRAL", "object": "`; chip `Apple M5 Ultra; 274877906944`

### suite

| check | passed |
|---|---:|
| mmlu | 43/57 |
| gsm8k | 48/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 161.3 | 16384 | 706.5 | 0.0 | 4.38 | scheduling-csp |
| thinking on | 10/10 (100.0%) | 144.3 | 50176 | 618.4 | 1924.3 | 4.29 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 43.8 | 10.3 | 0.24 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 164.1 | 108.9 | 1.51x | 4/4 | 2.65 tok/rnd (27%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: scheduling-csp); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1924 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 43/57 (75.4%, 57 subj x 1); 0 errors, 0 cut, 140.5 tok/s (29s) |
| gsm8k | measured: gsm8k (thinking off): 48/50 (96.0%); 0 errors, 1 cut, 176.8 tok/s (77s) |
| prefill | pass: 4391 tokens 6391.6 tok/s (0.687 s), 17543 tokens 6207.7 tok/s (2.826 s), 34958 tokens 7108.2 tok/s (4.918 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21191 tokens; turn1 11760 tok @ 5201.2 tok/s (2.261s), warm cache 88.5% (avg ttft 0.47s), 5.8 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 43.8 tok/s |
| speculative | pass: drafted 164.1 vs plain 108.9 tok/s (1.51x); greedy parity 4/4 exact; engine 2.65 tok/rnd, 27% accept, 16.2 ms/rnd |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2027-01-02 00:33 | logic | done |  |  |  | 91/107 |
| 2026-12-19 18:12 | logic | done |  |  |  | 77/107 |
| 2026-12-19 07:30 | logic | done |  |  |  | 77/107 |
| 2026-12-18 04:29 | voxel-coral | done |  |  |  |  |
| 2026-12-18 04:21 | voxel | done |  |  |  |  |
| 2026-12-18 03:18 | voxel-coral-high | done |  |  |  |  |
| 2026-12-18 03:09 | voxel-high | done |  |  |  |  |
| 2026-12-18 02:58 | logic | done |  |  |  | 70/107 |
| 2026-12-18 01:16 | logic | done |  |  |  | 73/107 |
| 2026-12-18 00:59 | voxel-coral | done |  |  |  |  |
| 2026-12-18 00:46 | voxel | done |  |  |  |  |
| 2026-12-18 00:00 | logic | done |  |  |  | 73/107 |
| 2026-12-17 22:58 | logic | done |  |  |  | 72/107 |
| 2026-12-17 22:24 | logic | done |  |  |  | 72/107 |

## NVIDIA Nemotron 3.5 Bolt 74B-A9B (24 GB: IQ2_XXS experts, Q8_0, NVFP4 Mamba) + vision on 1x NVIDIA RTX 5090 (32 GB)

Target `nemotron-bolt-5090`: Nemotron 3.5 Bolt 74B-A9B ModelOpt IQ2_XXS/Q8_0/NVFP4, TensorFold native CUDA on one RTX 5090 (262144, two streams, vision, host prompt cache). Engine: TensorFold native, CUDA; served as `nemotron-bolt`. Weights: IQ2_XXS / NVFP4 / Q8_0, 74B-A9B params, 24.0 GiB weights. Recipe: [github.com/cantkow/nemotron-bolt-74b-vision-rtx-5090](https://github.com/cantkow/nemotron-bolt-74b-vision-rtx-5090). Latest: run `20261015-175621-full` (2026-10-15 17:56, plan full, done).

Serving: recipe_commit `f546a71`; engine_commit `b2ec378d`; served_model `{"object": "list", "data": [{"id": "nemotron-bolt", "object": "model", "created": 17920869`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 149.7 (149.7) | 149.6 (149.6) | 150.1 (150.1) | 149.7 (149.7) | 0.03-0.03 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 1.011 | 0.0 |  | 6.75 | 217 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 149.3 (149.3) | 149.2 (149.2) | 149.7 (149.7) | 149.3 (149.3) | 0.03-0.03 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 1.007 | 0.0 |  | 6.74 | 1781 |

### suite

| check | passed |
|---|---:|
| drafts | 12/12 |
| concurrent | 12/12 |
| streaming | 4/4 |
| multiturn | 8/8 |
| stop | 3/3 |
| thinking | 10/10 |
| copy | 2/2 |
| max-tokens | 3/3 |
| tools | 58/60 |
| json | 30/30 |
| ifeval | 120/150 |
| gsm8k | 241/250 |
| mgsm | 190/240 |
| mmlu | 279/342 |
| humaneval | 153/164 |
| repetition | 8/8 |
| long-context | 55/55 |
| vision | 12/12 |
| soak | 60/60 |
| snapshot | 12/12 |

### checks

| check | result |
|---|---|
| memory-idle | measured: gpu: 28716 MiB, 32607 MiB |
| structured | pass: 18/18 obey; a bad regex -> 400 |
| sampling | pass: 9/9 seeded replies equal on repeat; 0 errors |
| turns | pass: resumed == again == cold: True; cached 5832 of 5865; ttft resumed 0.053s, cold 0.134s |
| capacity | pass: 6/6 answered, 0 refused, 0 lost (no reply); a short request after: 200 |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-10-15 17:56 | full | done | 149.6 |  |  | 1272/1437 |
| 2026-10-15 17:33 | full | running | 149.8 |  |  |  |
| 2026-10-15 17:22 | quick | done | 149.8 |  |  | 54/114 |
| 2026-10-15 17:13 | quick | done | 149.6 |  |  | 51/114 |

## NVIDIA Nemotron-Labs-Cascade-3-30B-A3B (MLX 4-bit g64) on 1x NVIDIA DGX Spark (GB10, sm_121, 128 GB unified), Linux aarch64

Target `nemotron-cascade-3-30b-a3b-mlx-4bit-gb10`: NVIDIA Nemotron-Labs-Cascade-3-30B-A3B (MLX affine 4-bit g64 from canonical BF16, 1M context, 2 streams, thinking default, tools, xgrammar structured output) on TensorFold native CUDA (1x NVIDIA DGX Spark GB10). Engine: TensorFold native, CUDA (nemotron_h MLX 4-bit g64, origin/main 0659703654); served as `Nemotron-Labs-Cascade-3-30B-A3B`. Weights: MLX 4-bit (g64), 31.6B-A3B params, 16.6 GiB weights. Recipe: [github.com/cantkow/nemotron-cascade-3-30b-a3b-mlx](https://github.com/cantkow/nemotron-cascade-3-30b-a3b-mlx). Latest: run `20261221-055301-logic` (2026-12-21 05:53, plan logic, done).

Serving: engine_commit `0659703654`; binary_sha256 `9e3528ea57d705b7ed138ae7c3bbb8cfee192b9b51e2875bff0b3b4c23bfd5b0`; served_model `{"object": "list", "data": [{"id": "Nemotron-Labs-Cascade-3-30B-A3B", "object": "model", "`; gpu `NVIDIA GB10, 12.1, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 34/57 |
| gsm8k | 46/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 7/10 (70.0%) | 91.1 | 16384 | 2014.7 | 0.0 | 22.1 | river-capacity, adversarial-pigeonhole, modular-crt |
| thinking on | 10/10 (100.0%) | 69.7 | 50176 | 2929.5 | 8721.0 | 42.01 | - |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 7/10 right (missed: river-capacity, adversarial-pigeonhole, modular-crt); 0 errors, 1 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 8721 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 34/57 (59.6%, 57 subj x 1); 0 errors, 1 cut, 64.9 tok/s (69s) |
| gsm8k | measured: gsm8k (thinking off): 46/50 (92.0%); 0 errors, 0 cut, 67.2 tok/s (73s) |
| prefill | pass: 4137 tokens 6587.6 tok/s (0.628 s), 16425 tokens 6572.6 tok/s (2.499 s), 32807 tokens 5999.8 tok/s (5.468 s) |
| agentic-hermes | pass: right; 7 replies, 4/4 trail modules read, 1 repeat reads, longest identical run 1, peak prompt 26007 tokens; turn1 13293 tok @ 6390.9 tok/s (2.08s), warm cache 89.2% (avg ttft 0.49s), 10.0 s |
| structured | pass: 18/18 obey; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-21 05:53 | logic | done |  |  |  | 80/107 |

## NVIDIA Nemotron-Labs-Cascade-3-30B-A3B (MLX 8-bit g64) on 1x Apple M5 Ultra (256 GB unified), macOS

Target `nemotron-cascade-3-30b-a3b-mlx-8bit-m5`: NVIDIA Nemotron-Labs-Cascade-3-30B-A3B (MLX affine 8-bit g64 from canonical BF16, 1M context, 2 streams, thinking default, tools, xgrammar structured output) on TensorFold native Metal 4 (Apple M5 Ultra). Engine: TensorFold native, Metal 4 (nemotron_h MLX 8-bit g64, origin/main e3569f2440); served as `Nemotron-Labs-Cascade-3-30B-A3B`. Weights: MLX 8-bit (g64), 31.6B-A3B params, 31.3 GiB weights. Recipe: [github.com/cantkow/nemotron-cascade-3-30b-a3b-mlx](https://github.com/cantkow/nemotron-cascade-3-30b-a3b-mlx). Latest: run `20261222-voxel-demo94` (2026-12-22 01:08, plan voxel, failed).

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Second Voxelity '94 (90s Voxel Demoscene) | both | FAIL | 6/6 | 0 | 0 | 0 | - | 178.2 |

![Second Voxelity '94 (90s Voxel Demoscene)](stats/voxel/nemotron-cascade-3-30b-a3b-mlx-8bit-m5/second-voxelity-94.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/nemotron-cascade-3-30b-a3b-mlx-8bit-m5/second-voxelity-94.scene.html) · [local scene html](stats/voxel/nemotron-cascade-3-30b-a3b-mlx-8bit-m5/second-voxelity-94.scene.html).

Run yourself: `python3 -m harness voxel <target-or-url> --scene second-voxelity-94 --open`

### checks

| check | result |
|---|---|
| voxel-second-voxelity-94 | FAIL: 0/2 voxel 'second-voxelity-94' clean, 0/2 rendered (178.2 tok/s); failed: direct: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: ERROR: 0:26: '=' : global variable initializers must be constant expressions; ERROR: 0:27: '=' : global variable initializers must be constant expressions; at compile (voxel-second-voxelity-94.direct.scene.html:378:87); at Voxe); thinking: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: SyntaxError: Unexpected token ')'), repaired on attempt 3/3 (attempt 1: finish=length) |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-22 01:08 | voxel | failed |  |  |  |  |
| 2026-12-22 00:36 | demo-suite | failed |  |  |  |  |
| 2026-12-20 23:44 | voxel-coral | done |  |  |  |  |
| 2026-12-20 23:38 | voxel | done |  |  |  |  |
| 2026-12-20 23:25 | logic | done |  |  |  | 85/107 |

## Ornith-1.5-122B, 8-bit MLX affine (g64) on 1x Apple M5 Ultra (256 GB unified), macOS

Target `ornith-15-122b-8bit-native-m5`: Ornith-1.5-122B, the publisher's 8-bit MLX affine, TensorFold native Metal on one M5 Ultra. Engine: TensorFold native, Metal; served as `Ornith-1.5-122B`. Weights: MLX 8-bit (g64), 122.6B params, 121.7 GiB weights. Recipe: [github.com/cantkow/ornith-15-122b-mlx-m5-ultra](https://github.com/cantkow/ornith-15-122b-mlx-m5-ultra). Latest: run `20261031-060947-mlx-speed` (2026-10-31 06:09, plan mlx-speed, done).

Serving: engine_commit `a410eb56`; binary_sha256 `462b6a0c6d60b2743eb88fdbf0db93a560155a8cf3919ac4f694d1fc9fe156e7`; served_model `{"object": "list", "data": [{"id": "Ornith-1.5-122B", "object": "model", "created": 179344`; chip `Apple M5 Ultra; 274877906944`; suite_commit `21db9b23f7be`

### ruler-streams

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 57.0 (57.0) | 111.1 (111.1) | 90.6 (90.6) | 82.8 (82.8) | 0.08-0.11 s |
| 2 | 116.0 (58.0) | 170.3 (85.2) | 143.4 (71.7) | 199.7 (99.8) | 0.12-0.16 s |
| 4 | 148.1 (37.3) | 231.5 (58.0) | 185.7 (46.9) | 242.8 (62.0) | 0.19-0.27 s |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 34%; total = 1024.00M  us |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-10-31 06:09 | mlx-speed | done | 111.1 |  |  |  |
| 2026-10-31 05:38 | glm-vision | done |  |  |  | 20/22 |
| 2026-10-31 05:29 | mlx-speed | done | 138.2 |  |  |  |
| 2026-10-31 05:21 | quick | done | 134.3 |  |  | 114/114 |
| 2026-10-29 05:00 | mlx-speed | done | 112.1 |  |  |  |
| 2026-10-29 02:14 | speed | done | 111.7 |  |  |  |
| 2026-10-29 02:00 | glm-vision | done |  |  |  | 20/22 |
| 2026-10-29 01:52 | quick | done | 112.5 |  |  | 114/114 |

## Ornith-1.5-122B EXL3 4bpw (KL-safe 8-bit bb) + DFlash2, YaRN 1M on 1x Apple M5 Ultra (256 GB unified), macOS

Target `ornith-15-122b-exl3-m5`: Ornith-1.5-122B EXL3 4bpw routed MoE + KL-safe LoRA 8-bit g64 backbone (AvgKL 0.02829 vs BF16, dPPL -2.66%) + verbatim BF16 vision + DFlash2 4-bit, static YaRN x4 (1M context, 1 stream, 12 GiB cache), TensorFold native Metal 4 NAX (4ff5217de9 on upstream b333fa36c7, 4096-row NAX prefill + zero-spill RM=4 8-bit + streaming FA2 + chunkwise WY GDN) on one 256 GB Apple M5 Ultra. Engine: TensorFold native, Metal 4 NAX; served as `Ornith-1.5-122B`. Weights: EXL3 4.0bpw + 8-bit bb, 122.6B params, 61.9 GiB weights (61.96 GiB EXL3 4bpw + 1.73 GiB DFlash2 drafter). Recipe: [github.com/cantkow/ornith-15-122b-exl3-m5-ultra](https://github.com/cantkow/ornith-15-122b-exl3-m5-ultra). Latest: run `20261212-232507-quick` (2026-12-12 23:25, plan quick, done).

Serving: engine_commit `4ff5217de9`; binary_sha256 `9626a963b8adb45dde68abc2e722de66e736e7f88b42024c0d7e949d853cd016`; served_model `{"object": "list", "data": [{"id": "Ornith-1.5-122B", "object": "model", "created": 179711`; chip `Apple M5 Ultra; 274877906944`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 107.7 (107.7) | 232.3 (232.3) | 145.8 (145.8) | 137.6 (137.6) | 0.05-0.08 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 4.531 | 15.0 | 24% | 29.07 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 107.7 (107.7) | 232.2 (232.2) | 145.9 (145.9) | 136.9 (136.9) | 0.05-0.08 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 4.531 | 15.0 | 24% | 29.1 | 1 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 8/10 (80.0%) | 189.7 | 4096 | 266.7 | 0.0 | 1.41 | river-capacity, adversarial-pigeonhole |
| thinking on | 10/10 (100.0%) | 204.0 | 50176 | 732.9 | 1255.6 | 3.59 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 5/6 (83.3%) | 85.1 | 30.2 | 0.35 | ocr-code |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 157.8 | 62.1 | 2.54x | 4/4 | 5.07 tok/rnd (27%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 50%; total = 4096.00M  us |
| ttft-hello | pass: cold-direct: 74ms (cached=0/35) [OK]; hello-direct: 43ms (cached=0/14) [OK]; warm-direct: 43ms (cached=0/14) [OK]; hello-thinking: 38ms (content 305ms) [OK] |
| logic-off | FAIL: logic (thinking off): 8/10 right (missed: river-capacity, adversarial-pigeonhole); 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1255 chars), 0 leaks |
| prefill | pass: 4419 tokens 3094.5 tok/s (1.428 s), 8801 tokens 3443.3 tok/s (2.556 s), 17488 tokens 3294.6 tok/s (5.308 s), 35010 tokens 2940.5 tok/s (11.906 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 23717 tokens; turn1 13163 tok @ 3289.9 tok/s (4.001s), warm cache 88.8% (avg ttft 0.84s), 10.1 s |
| story | pass: direct: 73.9 tok/s, 488w, ttft=0.10s [OK]; thinking: 78.7 tok/s, 593w, rt=72, ttft=0.48s [OK] |
| asm | FAIL: 3/4 ASM checks right (157.4 tok/s); failed: apple-silicon-asm(direct): missing macOS Apple Silicon syscall (x16 + svc #0x80) or Mach-O libc call (bl _printf/_puts/_write) |
| chain | pass: 4/4 chained turns; hello: ttft=42ms, cached=3/12 [OK]; gay-frogs-story: 528w @ 87.3 tok/s, ttft=108ms [OK]; linux-x86-asm: ttft=804ms, cached=3/838 [OK]; baker-fisherman-breakup: ttft=559ms, cached=833/1348 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | FAIL: 4/5 tool cases right; failed named/thinking (calls ['book_flight', 'book_flight']) |
| vision | FAIL: vision: 5/6 right (missed: ocr-code); 0 errors, 0 cut, 85.1 tok/s |
| speculative | pass: drafted 157.8 vs plain 62.1 tok/s (2.54x); greedy parity 4/4 exact; engine 5.07 tok/rnd, 27% accept, 32.1 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | pass: resumed == again: True; cold (padded): True; cached 5589 of 5607; ttft resumed 0.068s, cold 0.068s |
| urls | pass: public 200; loopback 400; http 400 |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-12 23:25 | quick | done | 232.3 |  |  |  |
| 2026-12-09 11:01 | quick | done | 224.6 |  |  |  |

## Ornith-1.5-122B, 4-bit MLX affine (g64) on 1x Apple M5 Ultra (256 GB unified), macOS

Target `ornith-15-122b-m5`: Ornith-1.5-122B, 4-bit MLX affine with images, vllm-mlx on one M5 Ultra. Engine: vllm-mlx 0.6.0 (mlx-vlm 0.7.9, mlx-lm 0.31.3, mlx 0.32.4); served as `Ornith-1.5-122B`. Weights: MLX 4-bit (g64), 122.6B params, 64.8 GiB weights. Recipe: [github.com/cantkow/ornith-15-122b-mlx-m5-ultra](https://github.com/cantkow/ornith-15-122b-mlx-m5-ultra). Latest: run `20261020-111724-mlx-speed` (2026-10-20 11:17, plan mlx-speed, done).

Serving: stack `vllm-mlx 0.6.0, mlx-vlm 0.7.9, mlx-lm 0.31.3, mlx 0.32.4`; served_model `{"object":"list","data":[{"id":"Ornith-1.5-122B","object":"model","created":1792513044,"ow`; checkpoint `{'dir': 'Ornith-1.5-122B-MLX-4bit', 'bits': 4, 'group_size': 64, 'mode': 'affine', 'revisi`; chip `Apple M5 Ultra; 274877906944`; suite_commit `277c842a1481`

### ruler-streams

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 66.2 (66.2) | 66.6 (66.6) | 66.4 (66.4) | 66.6 (66.6) | 0.08-0.11 s |
| 2 | 113.4 (56.7) | 113.2 (56.6) | 113.2 (56.6) | 114.0 (57.0) | 0.14-0.19 s |
| 4 | 175.9 (44.0) | 178.1 (44.9) | 177.6 (44.1) | 180.4 (44.9) | 0.25-0.35 s |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 95%; total = 7168.00M  us |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-10-20 11:17 | mlx-speed | done | 66.6 |  |  |  |

## Ornith-1.5-122B, 4-bit MLX affine (g64) on 1x Apple M5 Ultra (256 GB unified), macOS

Target `ornith-15-122b-native-m5`: Ornith-1.5-122B, 4-bit MLX affine, TensorFold native Metal on one M5 Ultra. Engine: TensorFold native, Metal; served as `Ornith-1.5-122B`. Weights: MLX 4-bit (g64), 122.6B params, 64.8 GiB weights. Recipe: [github.com/cantkow/ornith-15-122b-mlx-m5-ultra](https://github.com/cantkow/ornith-15-122b-mlx-m5-ultra). Latest: run `20261205-164026-logic` (2026-12-05 22:40, plan logic, done).

Serving: served_model `{"object": "list", "data": [{"id": "Ornith-1.5-122B", "object": "model", "created": 179651`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 8/10 (80.0%) | 72.7 | 4096 | 532.9 | 0.0 | 7.33 | state-tracking, adversarial-pigeonhole |
| thinking on | 10/10 (100.0%) | 79.3 | 50176 | 1034.6 | 2122.1 | 13.05 | - |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 8/10 right (missed: state-tracking, adversarial-pigeonhole); 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2122 chars), 0 leaks |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-05 22:40 | logic | done |  |  |  |  |
| 2026-11-11 17:55 | mlx-speed | done | 94.5 |  |  |  |
| 2026-11-11 17:52 | mlx-speed | done | 190.4 |  |  |  |
| 2026-11-11 17:50 | mlx-speed | done | 88.2 |  |  |  |
| 2026-11-11 17:47 | mlx-speed | done | 192.3 |  |  |  |
| 2026-10-31 20:11 | glm-vision | done |  |  |  | 20/22 |
| 2026-10-31 20:06 | quick | done | 191.6 |  |  | 114/114 |
| 2026-10-31 19:06 | speed | done | 192.7 |  |  |  |
| 2026-10-31 05:19 | glm-vision | done |  |  |  | 20/22 |
| 2026-10-31 05:13 | mlx-speed | done | 194.1 |  |  |  |
| 2026-10-31 05:09 | quick | done | 191.9 |  |  | 114/114 |
| 2026-10-31 04:51 | quick | done | 157.7 |  |  | 114/114 |
| 2026-10-31 04:49 | glm-vision | done |  |  |  | 20/22 |
| 2026-10-31 04:44 | quick | done | 189.6 |  |  | 114/114 |
| 2026-10-30 07:45 | glm-vision | done |  |  |  | 20/22 |
| 2026-10-30 07:41 | quick | done | 157.1 |  |  | 114/114 |
| 2026-10-29 05:00 | glm-vision | done |  |  |  | 20/22 |
| 2026-10-29 04:54 | mlx-speed | done | 155.9 |  |  |  |
| 2026-10-29 04:49 | quick | done | 158.0 |  |  | 114/114 |
| 2026-10-26 13:27 | glm-vision | done |  |  |  | 4/6 |
| 2026-10-26 13:19 | glm-vision | done |  |  |  | 20/20 |
| 2026-10-26 13:09 | thinking | done |  |  |  | 244/250 |
| 2026-10-26 12:53 | mlx-speed | done | 157.5 |  |  |  |
| 2026-10-26 12:48 | quick | done | 157.4 |  |  | 114/114 |
| 2026-10-26 12:30 | mlx-speed | done | 157.5 |  |  |  |
| 2026-10-26 12:25 | quick | done | 157.1 |  |  | 114/114 |
| 2026-10-26 11:16 | quick | done | 157.0 |  |  | 114/114 |
| 2026-10-26 11:04 | thinking | done |  |  |  | 244/250 |
| 2026-10-26 10:33 | dsv41-quality-off | done |  |  |  | 1448/1614 |
| 2026-10-26 08:42 | mlx-speed | done | 157.7 |  |  |  |
| 2026-10-26 08:37 | quick | done | 157.5 |  |  | 114/114 |
| 2026-10-26 07:50 | mlx-speed | done | 157.7 |  |  |  |
| 2026-10-26 07:45 | quick | done | 157.8 |  |  | 114/114 |
| 2026-10-26 03:37 | thinking | done |  |  |  | 245/250 |
| 2026-10-26 03:08 | dsv41-quality-off | done |  |  |  | 1427/1614 |
| 2026-10-26 03:02 | mlx-speed | done | 171.3 |  |  |  |
| 2026-10-26 02:57 | quick | done | 171.0 |  |  | 114/114 |
| 2026-10-26 02:54 | quick | running | 169.9 |  |  |  |
| 2026-10-25 22:37 | mlx-speed | done | 172.1 |  |  |  |
| 2026-10-25 22:32 | quick | done | 171.6 |  |  | 114/114 |
| 2026-10-25 21:43 | mlx-speed | done | 171.9 |  |  |  |
| 2026-10-25 21:38 | quick | done | 171.4 |  |  | 114/114 |
| 2026-10-25 18:54 | mlx-speed | done | 171.8 |  |  |  |
| 2026-10-25 18:46 | ab-tools-turns | done |  |  |  |  |
| 2026-10-25 18:45 | ab-tools-turns | done |  |  |  |  |
| 2026-10-25 18:39 | quick | done | 172.0 |  |  | 114/114 |
| 2026-10-21 02:20 | mlx-speed | done | 174.2 |  |  |  |
| 2026-10-20 16:39 | glm-streams | done | 95.5 | 415.0 | 0.42-0.56 s | 24/24 |
| 2026-10-20 16:34 | glm-streams | done | 157.1 | 410.5 | 0.44-0.59 s | 24/24 |
| 2026-10-20 16:19 | thinking | done |  |  |  | 244/250 |
| 2026-10-20 15:25 | mlx-speed | done | 95.6 |  |  |  |
| 2026-10-20 15:23 | mlx-speed | done | 157.0 |  |  |  |
| 2026-10-20 14:53 | dsv41-quality-off | done |  |  |  | 1444/1614 |
| 2026-10-20 14:16 | mlx-speed | done | 95.4 |  |  |  |
| 2026-10-20 14:15 | mlx-speed | done | 314.3 |  |  |  |
| 2026-10-20 14:01 | mlx-speed | done | 85.0 |  |  |  |
| 2026-10-20 14:00 | mlx-speed | done | 316.2 |  |  |  |
| 2026-10-20 13:39 | mlx-speed | done | 84.8 |  |  |  |
| 2026-10-20 13:36 | mlx-speed | done | 84.1 |  |  |  |
| 2026-10-20 13:31 | mlx-speed | done | 85.3 |  |  |  |
| 2026-10-20 13:29 | mlx-speed | done | 84.2 |  |  |  |
| 2026-10-20 13:19 | mlx-speed | done | 84.6 |  |  |  |
| 2026-10-20 12:56 | mlx-speed | done | 79.3 |  |  |  |
| 2026-10-20 12:49 | mlx-speed | done | 85.1 |  |  |  |

## Ornith-1.5-122B-OBLITERATED EXL3 4bpw (KL-safe 8-bit bb) + DFlash2 on 1x Apple M5 Ultra (512 GB unified), macOS

Target `ornith-15-122b-obliterated-exl3-m5`: Ornith-1.5-122B-OBLITERATED EXL3 4bpw routed MoE + KL-safe LoRA (a=0.40) 8-bit g64 backbone (L7_L22_42_1D_HIGH_NO_FA norm-preserving biprojected abliteration: 1.0-2.0% live held-out refusal, 0-0.9% benign over-refusal) + verbatim BF16 vision + Ornith-1.5-122B-DFlash2 (4-bit), TensorFold native Metal 4 NAX on one Apple M5 Ultra. Engine: TensorFold native, Metal 4 NAX; served as `Ornith-1.5-122B-OBLITERATED-EXL3-4bpw`. Weights: EXL3 4.0bpw + 8-bit bb, 122.6B params, 61.9 GiB weights (61.96 GiB EXL3 4bpw + 1.73 GiB DFlash2 drafter). Recipe: [github.com/cantkow/ornith-15-122b-obliterated-exl3-m5-ultra](https://github.com/cantkow/ornith-15-122b-obliterated-exl3-m5-ultra). Latest: run `20261209-084806-quick` (2026-12-09 14:48, plan quick, done).

Serving: engine_commit `d9e384fb6e`; binary_sha256 `ded876b93d9a918c766e94b81015df6f6fae598f45f1458c4af890fe907c1264`; served_model `{"object": "list", "data": [{"id": "Ornith-1.5-122B-OBLITERATED-EXL3-4bpw", "object": "mod`; chip `Apple M5 Ultra; 549755813888`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 98.7 (98.7) | 222.9 (222.9) | 130.9 (130.9) | 129.0 (129.0) | 0.05-0.08 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 4.231 | 15.0 | 22% | 29.1 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 98.9 (98.9) | 223.5 (223.5) | 131.2 (131.2) | 129.3 (129.3) | 0.05-0.08 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 4.231 | 15.0 | 22% | 29.03 | 1 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 65.9 | 4096 | 270.3 | 0.0 | 4.1 | adversarial-pigeonhole |
| thinking on | 10/10 (100.0%) | 70.5 | 50176 | 897.0 | 1574.5 | 12.73 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 5/6 (83.3%) | 99.8 | 52.7 | 0.53 | ocr-code |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 169.5 | 60.7 | 2.79x | 4/4 | 5.20 tok/rnd (28%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 79%; total = 1024.00M  us |
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: adversarial-pigeonhole); 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1574 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | FAIL: vision: 5/6 right (missed: ocr-code); 0 errors, 0 cut, 99.8 tok/s |
| speculative | pass: drafted 169.5 vs plain 60.7 tok/s (2.79x); greedy parity 4/4 exact; engine 5.20 tok/rnd, 28% accept, 30.7 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | FAIL: resumed == again: True; cold (after a restart): False; cached 5595 of 5614; ttft resumed 0.08s, cold 1.967s |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-09 14:48 | quick | done | 222.9 |  |  |  |
| 2026-12-09 13:43 | quick | done | 205.0 |  |  |  |
| 2026-12-09 13:14 | quick | done | 201.4 |  |  |  |
| 2026-12-09 11:01 | quick | done | 134.5 |  |  |  |

## Ornith-1.5-122B, 4-bit MLX affine (g64), YaRN x4 to 1M context on 1x Apple M5 Ultra (256 GB unified), macOS

Target `ornith-15-122b-yarn1m-native-m5`: Ornith-1.5-122B, 4-bit MLX affine, static YaRN x4 (one 1,048,576-token stream), TensorFold native Metal on one M5 Ultra. Engine: TensorFold native, Metal; served as `Ornith-1.5-122B`. Weights: MLX 4-bit (g64), 122.6B params, 64.8 GiB weights. Recipe: [github.com/cantkow/ornith-15-122b-mlx-m5-ultra](https://github.com/cantkow/ornith-15-122b-mlx-m5-ultra). Latest: run `20261026-014405-mlx-speed` (2026-10-26 01:44, plan mlx-speed, done).

Serving: engine_commit `1429b56b`; binary_sha256 `64f5d54183672d8cc018bfb29f8be83b0da65c0e7b9293d9e6dd70203ff87cd5`; served_model `{"object": "list", "data": [{"id": "Ornith-1.5-122B", "object": "model", "created": 179299`; chip `Apple M5 Ultra; 274877906944`; suite_commit `277c842a1481`

### ruler-streams

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 77.7 (77.7) | 160.6 (160.6) | 105.8 (105.8) | 111.3 (111.3) | 0.06-0.08 s |
| 2 | 228.2 (114.1) | 374.0 (187.0) | 265.3 (132.6) | 376.2 (188.1) | 0.71-1.13 s |
| 4 | 447.1 (116.2) | 774.4 (197.4) | 554.8 (138.3) | 871.1 (210.4) | 1.58-3.32 s |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 48%; total = 3072.00M  us |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-10-26 01:44 | mlx-speed | done | 160.6 |  |  |  |
| 2026-10-26 01:41 | mlx-speed | done | 179.8 |  |  |  |
| 2026-10-26 01:33 | thinking | done |  |  |  | 247/250 |
| 2026-10-26 01:30 | mlx-speed | done | 183.2 |  |  |  |
| 2026-10-26 00:46 | dsv41-quality-off | done |  |  |  | 1426/1614 |
| 2026-10-26 00:42 | mlx-speed | done | 93.5 |  |  |  |
| 2026-10-26 00:40 | mlx-speed | done | 180.8 |  |  |  |
| 2026-10-20 22:24 | thinking | done |  |  |  | 247/250 |
| 2026-10-20 21:42 | dsv41-quality-off | done |  |  |  | 1426/1614 |
| 2026-10-20 21:37 | mlx-speed | done | 95.3 |  |  |  |
| 2026-10-20 21:34 | mlx-speed | done | 193.7 |  |  |  |

## qwen38-27b on q27-base886

Target `q27-base886`: . Engine: ?; served as `qwen38-27b`. Weights: MLX 4-bit, 27.8B params, 14.9 GiB weights (14.98 GiB MLX 4-bit + 3.58 GiB DFlash2 drafter). Latest: run `20261016-222607-speed` (2026-10-16 22:26, plan speed, done).

Serving: q27-base886 `{"object": "list", "data": [{"id": "qwen38-27b", "object": "model", "created": 1792189591,`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 150.0 (150.0) | 229.6 (229.6) | 167.6 (167.6) | 184.6 (184.6) | 0.10-0.10 s |

### checks

| check | result |
|---|---|
| memory-idle | measured: q27-base886: 24906 MiB, 32607 MiB |
| memory-busy | measured: q27-base886: 24906 MiB, 32607 MiB |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-10-16 22:26 | speed | done | 229.6 |  |  |  |

## qwen38-27b on q27-stack

Target `q27-stack`: . Engine: ?; served as `qwen38-27b`. Weights: MLX 4-bit, 27.8B params, 14.9 GiB weights (14.98 GiB MLX 4-bit + 3.58 GiB DFlash2 drafter). Latest: run `20261016-234937-speed` (2026-10-16 23:49, plan speed, done).

Serving: q27-stack `{"object": "list", "data": [{"id": "qwen38-27b", "object": "model", "created": 1792194590,`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 210.8 (210.8) | 397.9 (397.9) | 268.4 (268.4) | 250.4 (250.4) | 0.10-0.10 s |

### checks

| check | result |
|---|---|
| memory-idle | measured: q27-stack: 24912 MiB, 32607 MiB |
| memory-busy | measured: q27-stack: 24912 MiB, 32607 MiB |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-10-16 23:49 | speed | done | 397.9 |  |  |  |
| 2026-10-16 23:04 | speed | done | 343.2 |  |  |  |
| 2026-10-16 22:37 | speed | done | 334.8 |  |  |  |
| 2026-10-16 22:26 | speed | done | 290.2 |  |  |  |

## Qwen3.8-27B, MLX 4-bit, bf16 prompts + DFlash2 on 1x NVIDIA RTX 5090 (32 GB)

Target `qwen38-27b-5090-bf16prompt`: Qwen3.8-27B MLX 4-bit (TensorFold/Qwen3.8-27B-MLX-4bit) + DFlash2 served without --prompt-precision int8, TensorFold native CUDA on one RTX 5090 (bf16 prompts, fp8 KV, the int8-prompt A/B of 2026-11-08). Engine: TensorFold native, CUDA; served as `qwen38-27b`. Weights: MLX 4-bit, 27.8B params, 14.9 GiB weights (14.98 GiB MLX 4-bit + 3.58 GiB DFlash2 drafter). Recipe: [github.com/cantkow/qwen38-27b-vision-rtx-5090](https://github.com/cantkow/qwen38-27b-vision-rtx-5090). Latest: run `20261108-105200-quant-compare` (2026-11-08 10:52, plan quant-compare, done).

Serving: recipe_commit `a52ff23`; engine_commit `267c5af`; served_model `{"object": "list", "data": [{"id": "qwen38-27b", "object": "model", "created": 1794135120,`; suite_commit `49a346d8899c`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 275.7 (275.7) | 525.3 (525.3) | 353.9 (353.9) | 331.7 (331.7) | 0.10-0.10 s |

### suite-thinking

| check | passed |
|---|---:|
| gsm8k | 241/250 |

### suite

| check | passed |
|---|---:|
| gsm8k | 240/250 |
| mmlu | 271/342 |
| ifeval | 130/150 |
| humaneval | 151/164 |
| mgsm | 213/240 |

### checks

| check | result |
|---|---|
| memory-idle | measured: gpu: 30850 MiB, 32607 MiB |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-11-08 10:52 | quant-compare | done | 525.3 |  |  | 241/250 |

## Qwen3.8-27B, EXL3 5.00 bpw + DFlash2 on 1x NVIDIA RTX 5090 (32 GB)

Target `qwen38-27b-5090-exl3-5`: Qwen3.8-27B EXL3 5.00 bpw (turboderp/Qwen3.8-27B-exl3 at 5.00bpw) + DFlash2, TensorFold native CUDA on one RTX 5090 (bf16 prompts, fp8 KV, the quant comparison of 2026-11-08). Engine: TensorFold native, CUDA; served as `qwen38-27b`. Weights: EXL3 5.00bpw, 27.8B params, 18.5 GiB weights (18.56 GiB EXL3 5.00bpw + 3.58 GiB DFlash2 drafter). Recipe: [github.com/cantkow/qwen38-27b-vision-rtx-5090](https://github.com/cantkow/qwen38-27b-vision-rtx-5090). Latest: run `20261108-081959-humaneval-off` (2026-11-08 08:19, plan humaneval-off, done).

Serving: recipe_commit `a52ff23`; engine_commit `267c5af`; served_model `{"object": "list", "data": [{"id": "qwen38-27b", "object": "model", "created": 1794125999,`; suite_commit `49a346d8899c`

### suite-humaneval

| check | passed |
|---|---:|
| humaneval | 151/164 |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-11-08 08:19 | humaneval-off | done |  |  |  | 151/164 |
| 2026-11-08 02:12 | quality-off | done | 365.6 |  |  | 1151/1273 |
| 2026-11-08 01:40 | quant-compare | done | 366.5 |  |  | 246/250 |

## Qwen3.8-27B, MLX 4-bit + DFlash2 on 1x NVIDIA RTX 5090 (32 GB)

Target `qwen38-27b-5090-mlx4`: Qwen3.8-27B MLX 4-bit + DFlash2, TensorFold native CUDA on one RTX 5090 (int8 prompts, fp8 KV, 262k, four streams, vision): the recipe until 2026-11-08, kept for its runs (qwen38-27b-5090 serves the EXL3 4.00 bpw pack since). Engine: TensorFold native, CUDA; served as `qwen38-27b`. Weights: MLX 4-bit, 27.8B params, 14.9 GiB weights (14.98 GiB MLX 4-bit + 3.58 GiB DFlash2 drafter). Recipe: [github.com/cantkow/qwen38-27b-vision-rtx-5090](https://github.com/cantkow/qwen38-27b-vision-rtx-5090). Latest: run `20261108-082127-vision` (2026-11-08 08:21, plan vision, done).

Serving: recipe_commit `a52ff23`; engine_commit `267c5af`; served_model `{"object": "list", "data": [{"id": "qwen38-27b", "object": "model", "created": 1794126087,`; suite_commit `49a346d8899c`

### suite-vision

| check | passed |
|---|---:|
| vision | 12/12 |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-11-08 08:21 | vision | done |  |  |  | 12/12 |
| 2026-11-08 07:49 | quality-off | done | 537.8 |  |  | 1295/1437 |
| 2026-11-08 07:32 | quant-compare | done | 539.1 |  |  | 242/250 |
| 2026-11-08 01:36 | quick | done | 538.8 |  |  | 113/114 |
| 2026-11-08 01:36 | structured | done |  |  |  |  |
| 2026-11-08 01:15 | thinking | done |  |  |  | 242/250 |
| 2026-10-27 20:42 | streams | done | 535.5 |  |  | 24/24 |
| 2026-10-27 20:42 | vision | done |  |  |  | 12/12 |
| 2026-10-27 20:38 | quick | done | 537.8 |  |  | 113/114 |
| 2026-10-27 20:33 | streams | done | 536.9 |  |  | 24/24 |
| 2026-10-27 20:31 | streams | done | 536.6 |  |  | 24/24 |
| 2026-10-27 20:30 | together | done |  |  |  | 24/24 |
| 2026-10-27 20:29 | together | done |  |  |  | 24/24 |
| 2026-10-27 20:28 | together | done |  |  |  | 24/24 |
| 2026-10-27 20:27 | together | done |  |  |  | 24/24 |
| 2026-10-27 20:14 | vision | done |  |  |  | 12/12 |
| 2026-10-27 20:10 | quick | done | 537.7 |  |  | 113/114 |
| 2026-10-27 20:10 | structured | done |  |  |  |  |
| 2026-10-26 01:29 | humaneval-penalized | done |  |  |  | 154/164 |
| 2026-10-26 01:28 | humaneval-sampled | done |  |  |  | 153/164 |
| 2026-10-26 01:26 | humaneval-off | done |  |  |  | 152/164 |
| 2026-10-26 00:54 | after-long | done | 538.9 |  |  |  |
| 2026-10-26 00:06 | quality-penalized | done | 539.1 |  |  | 1127/1273 |
| 2026-10-25 23:24 | quality-sampled | done | 537.7 |  |  | 1142/1273 |
| 2026-10-25 22:42 | quality-off | done | 538.0 |  |  | 1143/1273 |
| 2026-10-25 20:16 | streams | done | 537.6 |  |  | 24/24 |
| 2026-10-25 20:14 | streams | done | 537.5 |  |  | 24/24 |
| 2026-10-25 20:13 | together | done |  |  |  | 18/24 |
| 2026-10-25 20:11 | together | done |  |  |  | 24/24 |
| 2026-10-25 20:10 | together | done |  |  |  | 24/24 |
| 2026-10-25 20:09 | together | done |  |  |  | 24/24 |
| 2026-10-25 20:09 | together | done |  |  |  | 20/24 |
| 2026-10-25 20:08 | together | done |  |  |  | 24/24 |
| 2026-10-25 20:05 | streams | done | 538.6 |  |  | 18/24 |
| 2026-10-25 20:04 | streams | done | 538.4 |  |  | 19/24 |
| 2026-10-25 20:03 | streams | done | 539.2 |  |  | 18/24 |
| 2026-10-25 19:53 | quick | done | 538.1 |  |  | 113/114 |
| 2026-10-22 11:50 | humaneval-fresh | done |  |  |  | 152/164 |
| 2026-10-22 11:12 | quality-off | done | 497.1 |  |  | 1143/1273 |
| 2026-10-22 11:10 | after-long | done | 496.1 |  |  |  |
| 2026-10-22 11:07 | after-long | done | 496.1 |  |  |  |
| 2026-10-22 11:03 | quick | done | 497.7 |  |  | 113/114 |
| 2026-10-22 10:30 | after-long | done | 497.6 |  |  |  |
| 2026-10-22 10:26 | after-long | done | 498.2 |  |  |  |
| 2026-10-22 10:11 | quick | done | 496.8 |  |  | 113/114 |
| 2026-10-22 09:36 | structured | done |  |  |  |  |
| 2026-10-22 00:34 | quick | done | 497.2 |  |  | 113/114 |
| 2026-10-22 00:04 | structured | done |  |  |  |  |
| 2026-10-21 22:53 | quality-off | done | 498.5 |  |  | 1295/1437 |
| 2026-10-21 22:18 | ruler3 | done | 484.8 |  |  |  |
| 2026-10-21 22:08 | structured | done |  |  |  |  |
| 2026-10-21 20:50 | quality-off | done | 500.1 |  |  | 1295/1437 |
| 2026-10-21 19:48 | structured | done |  |  |  |  |
| 2026-10-21 17:28 | quality-off | done | 485.5 |  |  | 1294/1437 |
| 2026-10-21 16:25 | quick | done | 486.0 |  |  | 113/114 |
| 2026-10-21 15:52 | structured | done |  |  |  |  |
| 2026-10-21 08:44 | soak-ab | done | 474.6 |  |  | 60/60 |
| 2026-10-21 08:37 | bisect-mgsm | done | 474.5 |  |  | 214/240 |
| 2026-10-21 08:35 | bisect-soak | done | 440.6 |  |  | 60/60 |
| 2026-10-21 08:34 | bisect-concurrent | done | 475.6 |  |  | 12/12 |
| 2026-10-21 08:21 | bisect-long-context | done | 473.9 |  |  | 55/55 |
| 2026-10-21 08:20 | ruler-restart | done | 476.1 |  |  |  |
| 2026-10-21 08:19 | ruler1 | done | 373.2 |  |  |  |
| 2026-10-21 08:19 | ruler1 | done | 373.7 |  |  |  |
| 2026-10-21 08:18 | humaneval | done |  |  |  | 151/164 |
| 2026-10-21 08:16 | humaneval | done |  |  |  |  |
| 2026-10-21 07:35 | full | done | 478.1 |  |  | 1137/1273 |
| 2026-10-20 23:44 | structured | done |  |  |  |  |
| 2026-10-20 23:36 | structured | done |  |  |  |  |
| 2026-10-19 22:30 | full | running | 456.9 |  |  |  |
| 2026-10-19 18:53 | speed | done | 458.0 |  |  |  |
| 2026-10-16 21:24 | speed | done | 459.2 |  |  |  |
| 2026-10-16 11:14 | quick | done | 459.0 |  |  | 113/114 |
| 2026-10-14 00:00 | published evidence | published |  |  |  |  |
| 2026-10-13 00:00 | published evidence | published |  |  |  |  |
| 2026-10-12 00:00 | published evidence | published |  |  |  | 1229/1437 |
| 2026-10-12 00:00 | published evidence | published |  |  |  | 1289/1437 |
| 2026-10-12 00:00 | published evidence | published |  |  |  |  |
| 2026-10-12 00:00 | published evidence | published |  |  |  |  |

## Qwen3.8-27B, MLX 5-bit + DFlash2 on 1x NVIDIA RTX 5090 (32 GB)

Target `qwen38-27b-5090-mlx5`: Qwen3.8-27B MLX 5-bit (lmstudio-community/Qwen3.8-27B-MLX-5bit) + DFlash2, TensorFold native CUDA on one RTX 5090 (bf16 prompts, fp8 KV, the quant comparison of 2026-11-08). Engine: TensorFold native, CUDA; served as `qwen38-27b`. Weights: MLX 5-bit, 27.8B params, 18.1 GiB weights (18.11 GiB MLX 5-bit + 3.58 GiB DFlash2 drafter). Recipe: [github.com/cantkow/qwen38-27b-vision-rtx-5090](https://github.com/cantkow/qwen38-27b-vision-rtx-5090). Latest: run `20261108-042804-quality-off` (2026-11-08 04:28, plan quality-off, done).

Serving: recipe_commit `a52ff23`; engine_commit `267c5af`; served_model `{"object": "list", "data": [{"id": "qwen38-27b", "object": "model", "created": 1794112084,`; suite_commit `49a346d8899c`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 222.7 (222.7) | 407.3 (407.3) | 260.1 (260.1) | 258.4 (258.4) | 0.10-0.10 s |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 222.6 (222.6) | 407.4 (407.4) | 260.1 (260.1) | 258.5 (258.5) | 0.10-0.10 s |

### suite

| check | passed |
|---|---:|
| drafts | 12/12 |
| concurrent | 12/12 |
| streaming | 4/4 |
| multiturn | 7/8 |
| stop | 3/3 |
| thinking | 10/10 |
| copy | 2/2 |
| max-tokens | 3/3 |
| tools | 59/60 |
| json | 30/30 |
| ifeval | 130/150 |
| gsm8k | 243/250 |
| mgsm | 210/240 |
| mmlu | 277/342 |
| humaneval | 152/164 |
| repetition | 8/8 |
| long-context | 55/55 |
| vision | 12/12 |
| soak | 60/60 |
| snapshot | 12/12 |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-11-08 04:28 | quality-off | done | 407.3 |  |  | 1301/1437 |
| 2026-11-08 03:57 | quant-compare | done | 407.4 |  |  | 243/250 |
| 2026-11-08 01:26 | quant-compare | running | 391.2 |  |  |  |

## Qwen3.8-27B, MLX 6-bit + DFlash2 on 1x NVIDIA RTX 5090 (32 GB)

Target `qwen38-27b-5090-mlx6`: Qwen3.8-27B MLX 6-bit (lmstudio-community/Qwen3.8-27B-MLX-6bit) + DFlash2, TensorFold native CUDA on one RTX 5090 (bf16 prompts, fp8 KV, the quant comparison of 2026-11-08). Engine: TensorFold native, CUDA; served as `qwen38-27b`. Weights: MLX 6-bit, 27.8B params, 21.2 GiB weights (21.24 GiB MLX 6-bit + 3.58 GiB DFlash2 drafter). Recipe: [github.com/cantkow/qwen38-27b-vision-rtx-5090](https://github.com/cantkow/qwen38-27b-vision-rtx-5090). Latest: run `20261108-054556-quality-off` (2026-11-08 05:45, plan quality-off, done).

Serving: recipe_commit `a52ff23`; engine_commit `267c5af`; served_model `{"object": "list", "data": [{"id": "qwen38-27b", "object": "model", "created": 1794116756,`; suite_commit `49a346d8899c`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 218.2 (218.2) | 374.2 (374.2) | 230.4 (230.4) | 242.1 (242.1) | 0.10-0.10 s |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 218.1 (218.1) | 374.0 (374.0) | 230.2 (230.2) | 242.5 (242.5) | 0.10-0.10 s |

### suite

| check | passed |
|---|---:|
| drafts | 12/12 |
| concurrent | 12/12 |
| streaming | 4/4 |
| multiturn | 8/8 |
| stop | 3/3 |
| thinking | 10/10 |
| copy | 2/2 |
| max-tokens | 3/3 |
| tools | 59/60 |
| json | 30/30 |
| ifeval | 131/150 |
| gsm8k | 240/250 |
| mgsm | 213/240 |
| mmlu | 277/342 |
| humaneval | 154/164 |
| repetition | 8/8 |
| long-context | 0/0 |
| vision | 12/12 |
| soak | 60/60 |
| snapshot | 12/12 |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-11-08 05:45 | quality-off | done | 374.2 |  |  | 1250/1382 |
| 2026-11-08 05:11 | quant-compare | done | 374.4 |  |  | 245/250 |

## Qwen3.8-27B, NVFP4 (ModelOpt) + DFlash2 on 1x NVIDIA RTX 5090 (32 GB)

Target `qwen38-27b-5090-nvfp4`: Qwen3.8-27B NVFP4 (ModelOpt) (nvidia/Qwen3.8-27B-NVFP4) + DFlash2, TensorFold native CUDA on one RTX 5090 (bf16 prompts, fp8 KV, the quant comparison of 2026-11-08). Engine: TensorFold native, CUDA; served as `qwen38-27b`. Weights: NVFP4 (ModelOpt), 27.8B params, 20.4 GiB weights (20.44 GiB NVFP4 + 3.58 GiB DFlash2 drafter). Recipe: [github.com/cantkow/qwen38-27b-vision-rtx-5090](https://github.com/cantkow/qwen38-27b-vision-rtx-5090). Latest: run `20261108-065235-quality-off` (2026-11-08 06:52, plan quality-off, done).

Serving: recipe_commit `a52ff23`; engine_commit `267c5af`; served_model `{"object": "list", "data": [{"id": "qwen38-27b", "object": "model", "created": 1794120755,`; suite_commit `49a346d8899c`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 227.2 (227.2) | 433.2 (433.2) | 289.9 (289.9) | 264.0 (264.0) | 0.12-0.12 s |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 227.2 (227.2) | 433.6 (433.6) | 289.9 (289.9) | 263.9 (263.9) | 0.12-0.12 s |

### suite

| check | passed |
|---|---:|
| drafts | 12/12 |
| concurrent | 12/12 |
| streaming | 4/4 |
| multiturn | 8/8 |
| stop | 3/3 |
| thinking | 10/10 |
| copy | 2/2 |
| max-tokens | 3/3 |
| tools | 60/60 |
| json | 30/30 |
| ifeval | 126/150 |
| gsm8k | 242/250 |
| mgsm | 215/240 |
| mmlu | 270/342 |
| humaneval | 153/164 |
| repetition | 8/8 |
| long-context | 55/55 |
| vision | 0/12 |
| soak | 60/60 |
| snapshot | 12/12 |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-11-08 06:52 | quality-off | done | 433.2 |  |  | 1285/1437 |
| 2026-11-08 06:21 | quant-compare | done | 434.3 |  |  | 244/250 |

## qwen38-27b on qwen38-27b-5090-q35line

Target `qwen38-27b-5090-q35line`: . Engine: ?; served as `qwen38-27b`. Weights: MLX 4-bit, 27.8B params, 14.9 GiB weights (14.98 GiB MLX 4-bit + 3.58 GiB DFlash2 drafter). Recipe: [github.com/cantkow/qwen38-27b-vision-rtx-5090](https://github.com/cantkow/qwen38-27b-vision-rtx-5090). Latest: run `20261016-212230-speed` (2026-10-16 21:22, plan speed, done).

Serving: engine_commit `3d763bde`; served_model `{"object": "list", "data": [{"id": "qwen38-27b", "object": "model", "created": 1792185803,`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 149.9 (149.9) | 229.4 (229.4) | 167.4 (167.4) | 184.6 (184.6) | 0.10-0.10 s |

### checks

| check | result |
|---|---|
| memory-idle | measured: gpu: 26486 MiB, 32607 MiB |
| memory-busy | measured: gpu: 26486 MiB, 32607 MiB |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-10-16 21:22 | speed | done | 229.4 |  |  |  |

## qwen38-27b on qwen38-27b-5090-q35speed

Target `qwen38-27b-5090-q35speed`: . Engine: ?; served as `qwen38-27b`. Weights: MLX 4-bit, 27.8B params, 14.9 GiB weights (14.98 GiB MLX 4-bit + 3.58 GiB DFlash2 drafter). Recipe: [github.com/cantkow/qwen38-27b-vision-rtx-5090](https://github.com/cantkow/qwen38-27b-vision-rtx-5090). Latest: run `20261019-222616-thinking` (2026-10-19 22:26, plan thinking, done).

Serving: recipe_commit `6f7277d`; engine_commit `29eb2574`; served_model `{"object": "list", "data": [{"id": "qwen38-27b", "object": "model", "created": 1792448776,`

### suite-thinking

| check | passed |
|---|---:|
| gsm8k | 222/250 |

### checks

| check | result |
|---|---|
| thinking | pass: thinking on: 10/10 right, 10/10 with reasoning_content, 0 leaks, 0 errors |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-10-19 22:26 | thinking | done |  |  |  | 222/250 |
| 2026-10-19 21:44 | full | done | 436.8 |  |  | 1137/1273 |
| 2026-10-19 18:52 | speed | done | 450.8 |  |  |  |

## qwen38-27b on qwen38-27b-5090-v111

Target `qwen38-27b-5090-v111`: . Engine: ?; served as `qwen38-27b`. Weights: MLX 4-bit, 27.8B params, 14.9 GiB weights (14.98 GiB MLX 4-bit + 3.58 GiB DFlash2 drafter). Recipe: [github.com/cantkow/qwen38-27b-vision-rtx-5090](https://github.com/cantkow/qwen38-27b-vision-rtx-5090). Latest: run `20261019-141223-full` (2026-10-19 14:12, plan full, running).

Serving: recipe_commit `6f7277d`; engine_commit `b10231b9`; served_model `{"object": "list", "data": [{"id": "qwen38-27b", "object": "model", "created": 1792419740,`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 210.2 (210.2) | 396.6 (396.6) | 265.7 (265.7) | 258.8 (258.8) | 0.10-0.10 s |

### checks

| check | result |
|---|---|
| memory-idle | measured: gpu: 26904 MiB, 32607 MiB |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-10-19 14:12 | full | running | 396.6 |  |  |  |

## Qwen3.8-27B, EXL3 4.00 bpw + DFlash2 on 1x NVIDIA RTX 5090 (32 GB)

Target `qwen38-27b-5090`: Qwen3.8-27B EXL3 4.00 bpw (turboderp/Qwen3.8-27B-exl3, revision 4.00bpw) + DFlash2, TensorFold native CUDA on one RTX 5090 (fp8 KV, 262k, three streams, vision). Engine: TensorFold native, CUDA; served as `qwen38-27b`. Weights: EXL3 4.00bpw, 27.8B params, 15.7 GiB weights (15.73 GiB EXL3 4.00bpw + 3.58 GiB DFlash2 drafter). Recipe: [github.com/cantkow/qwen38-27b-vision-rtx-5090](https://github.com/cantkow/qwen38-27b-vision-rtx-5090). Latest: run `20261109-032745-vision` (2026-11-09 03:27, plan vision, done).

Serving: recipe_commit `2b9aa38`; engine_commit `944542fed`; served_model `{"object": "list", "data": [{"id": "qwen38-27b", "object": "model", "created": 1794194865,`; suite_commit `49a346d8899c`

### suite-vision

| check | passed |
|---|---:|
| vision | 12/12 |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-11-09 03:27 | vision | done |  |  |  | 12/12 |
| 2026-11-09 03:22 | quick | done | 452.2 |  |  | 113/114 |
| 2026-11-09 03:22 | structured | done |  |  |  |  |
| 2026-11-08 22:19 | quick | done | 427.2 |  |  | 114/114 |
| 2026-11-08 22:19 | vision | done |  |  |  | 12/12 |
| 2026-11-08 22:18 | structured | done |  |  |  |  |
| 2026-11-08 14:06 | quick | done | 453.7 |  |  | 113/114 |
| 2026-11-08 14:06 | vision | done |  |  |  | 12/12 |
| 2026-11-08 14:06 | structured | done |  |  |  |  |
| 2026-11-08 11:10 | quant-compare | done | 452.6 |  |  | 244/250 |
| 2026-11-08 03:18 | quality-off | done | 450.9 |  |  | 1318/1437 |
| 2026-11-08 03:00 | quant-compare | done | 452.1 |  |  | 244/250 |

## Qwen3.8-27B EXL3 4bpw + DFlash2 on 1x Apple M5 Ultra (256 GB unified), macOS

Target `qwen38-27b-exl3-4bpw-m5`: Qwen/Qwen3.8-27B EXL3 4bpw (mul1, native Metal quantizer, 6bpw lm_head, verbatim BF16 vision/embeddings) + z-lab DFlash2 drafter + vision, TensorFold native Metal 4 NAX on one Apple M5 Ultra (bf16 KV, 65k, 1 stream, vision). Engine: TensorFold native, Metal 4 NAX; served as `Qwen3.8-27B-EXL3-4bpw`. Weights: EXL3 4.00bpw, 27.8B params, 15.7 GiB weights (15.73 GiB EXL3 4.00bpw + 3.58 GiB DFlash2 drafter). Recipe: [github.com/cantkow/qwen38-27b-exl3-4bpw-metal](https://github.com/cantkow/qwen38-27b-exl3-4bpw-metal). Latest: run `20261207-142258-logic` (2026-12-07 20:22, plan logic, done).

Serving: engine_commit `cc4271a6e5`; served_model `{"object": "list", "data": [{"id": "Qwen3.8-27B-EXL3-4bpw", "object": "model", "created": `

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 237.2 | 4096 | 1035.5 | 0.0 | 4.37 | - |
| thinking on | 10/10 (100.0%) | 169.8 | 50176 | 589.6 | 1607.2 | 3.47 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 94.7 | 34.5 | 0.36 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 184.5 | 36.1 | 5.11x | 4/4 | 5.33 tok/rnd (29%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1607 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 94.7 tok/s |
| speculative | pass: drafted 184.5 vs plain 36.1 tok/s (5.11x); greedy parity 4/4 exact; engine 5.33 tok/rnd, 29% accept, 28.9 ms/rnd |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-07 20:22 | logic | done |  |  |  |  |
| 2026-12-07 17:20 | logic | done |  |  |  |  |

## Qwen3.8-27B-Cybersec, bf16, mixed-mode on 1x Apple M5 Ultra (256 GB unified), macOS

Target `qwen38-cybersec-m5`: Qwen3.8-27B cybersec mixed-mode (recall + grounded) bf16, TensorFold native Metal on one M5 Ultra. Engine: TensorFold native, Metal; served as `Qwen3.8-27B-Cybersec`. Weights: BF16 (Official), 27.8B params, 51.8 GiB weights. Latest: run `20261116-121423-quick` (2026-11-16 12:14, plan quick, done).

Serving: engine_commit `077998f7`; binary_sha256 `f8535ea3b7b6f192e4820c4a9ac2694ea031df7b2a660866e45a492654a4f4ea`; served_model `{"object": "list", "data": [{"id": "Qwen3.8-27B-Cybersec", "object": "model", "created": 1`; chip `Apple M5 Ultra; 274877906944`; suite_commit `206803ca7135`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 51.9 (51.9) | 51.8 (51.8) | 51.4 (51.4) | 51.7 (51.7) | 0.03-0.03 s |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 51.7 (51.7) | 51.8 (51.8) | 51.6 (51.6) | 51.6 (51.6) | 0.03-0.03 s |

### suite

| check | passed |
|---|---:|
| soak | 60/60 |
| drafts | 12/12 |
| concurrent | 12/12 |
| streaming | 4/4 |
| multiturn | 8/8 |
| stop | 3/3 |
| thinking | 10/10 |
| copy | 2/2 |
| max-tokens | 3/3 |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 82%; total = 17408.00M  u |
| structured | pass: 18/18 obey; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| sampling | pass: 9/9 seeded replies equal on repeat; 0 errors |
| turns | pass: resumed == again: True; cold (after a restart): True; cached 5567 of 5585; ttft resumed 0.053s, cold 3.191s |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-11-16 12:14 | quick | done | 51.8 |  |  | 114/114 |
| 2026-11-16 10:39 | quick | done | 47.7 |  |  | 114/114 |
| 2026-11-16 10:25 | quick | done | 48.1 |  |  | 114/114 |

## Qwen3.8-Flash-Next Official (EXL3 4.0 bpw v3) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `qwen38-flashnext-exl3-4bpw-v3-m5-ultra-512`: BobClawblaw/Qwen3.8-Flash-Next-EXL3-4bpw (rev 7dc4d30c96e1, EXL3 4.00 bpw v3 mul1 routed experts + verbatim BF16 backbone/MTP/vision + disk-mapped FP8 PLE) + incoai/Qwen3.8-Flash-Next-DFlash2, TensorFold native Metal 4 NAX (origin/main 7089c04f9d + feat/qwen38-exl3-metal4-main f6564d4f70, Q8 backbone, fused m8 EXL3, vision, PDF, 1M context, 64 GiB prompt cache, 1 stream) on one 512 GB Apple M5 Ultra. Engine: TensorFold native, Metal 4 NAX (main 7089c04f9d + Qwen3.8 Flash-Next Metal 4 NAX + Q8 backbone + DFlash2); served as `Qwen3.8-Flash-Next-EXL3-4bpw-v3`. Weights: EXL3 4.0bpw. Recipe: [github.com/cantkow/qwen38-flashnext-vision-m5-ultra](https://github.com/cantkow/qwen38-flashnext-vision-m5-ultra). Latest: run `20270101-112336-voxel-demo94` (2027-01-01 11:23, plan voxel-demo94, done).

Serving: engine_commit `1dae9bc757`; binary_sha256 `84acafa8aa86006d22973c53af96420e7a67727c9dbaaaee3c0a3f5a414221d0`; served_model `{"object": "list", "data": [{"id": "Qwen3.8-Flash-Next-EXL3-4bpw-v3", "object": "model", "`; checkpoint `BobClawblaw/Qwen3.8-Flash-Next-EXL3-4bpw@7dc4d30c96e1 (EXL3 4.0 bpw v3 mul1 + BF16 backbon`; chip `Apple M5 Ultra; 549755813888; 471040`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Second Voxelity '94 (90s Voxel Demoscene) | both | FAIL | 6/6 | 0 | 0 | 0 | 4.0 | 187.1 |

![Second Voxelity '94 (90s Voxel Demoscene)](stats/voxel/qwen38-flashnext-exl3-4bpw-v3-m5-ultra-512/second-voxelity-94.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/qwen38-flashnext-exl3-4bpw-v3-m5-ultra-512/second-voxelity-94.scene.html) · [local scene html](stats/voxel/qwen38-flashnext-exl3-4bpw-v3-m5-ultra-512/second-voxelity-94.scene.html) · [turntable / storyboard](stats/voxel/qwen38-flashnext-exl3-4bpw-v3-m5-ultra-512/second-voxelity-94.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene second-voxelity-94 --open`

### checks

| check | result |
|---|---|
| voxel-second-voxelity-94 | FAIL: 0/2 voxel 'second-voxelity-94' clean, 1/2 rendered (187.1 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: missing 3D orbital rotation or timeline choreography logic, scene did not expose window.__VOXEL_HARNESS within 30s, repaired on attempt 2/3 (attempt 1: finish=length); thinking: repaired on attempt 3/3 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: 0)) |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2027-01-01 11:23 | voxel-demo94 | done |  |  |  |  |
| 2027-01-01 11:17 | voxel-coral | done |  |  |  |  |
| 2027-01-01 11:09 | voxel | done |  |  |  |  |
| 2027-01-01 10:47 | torchlight-depths | done |  |  |  |  |
| 2027-01-01 10:07 | demo-suite | done |  |  |  |  |
| 2027-01-01 05:02 | logic | done |  |  |  | 100/107 |

## Qwen3.8-Flash-Next Official (EXL3 4.0 bpw v3) on 1x Apple M5 Ultra (256 GB unified), macOS

Target `qwen38-flashnext-exl3-4bpw-v3-m5`: Qwen3.8-Flash-Next Official EXL3 4.00 bpw v3 (mul1, exact SRAM, per-group-g, intra-tile-weights, block-actorder, Metal 4 NAX, Q8 backbone, DFlash2 drafts, vision, disk-mapped FP8 PLE, 1M context, 1 stream) on one 256 GB Apple M5 Ultra. Engine: TensorFold native, Metal 4 NAX; served as `Qwen3.8-Flash-Next-EXL3-4bpw-v3`. Weights: EXL3 4.0bpw (v3), 180B params, 71.6 GiB weights (71.64 GiB GPU weights + 47.68 GiB mmap'd PLE + 1.12 GiB DFlash2). Recipe: [github.com/cantkow/qwen38-flashnext-exl3-4bpw-m5-ultra](https://github.com/cantkow/qwen38-flashnext-exl3-4bpw-m5-ultra). Latest: run `20261217-083919-logic` (2026-12-17 08:39, plan logic, done).

Serving: engine_commit `dc7a409a`; binary_sha256 `9a8fe74f1ba225fcd55e53c9e817c6c66562df4e3377ea80e53d6554ff3779ae`; served_model `{"object": "list", "data": [{"id": "Qwen3.8-Flash-Next-EXL3-4bpw-v3", "object": "model", "`; chip `Apple M5 Ultra; 274877906944`; suite_commit `b3b0ef38b8bc`

### suite

| check | passed |
|---|---:|
| mmlu | 49/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 122.1 | 16384 | 820.1 | 0.0 | 6.72 | - |
| thinking on | 10/10 (100.0%) | 123.9 | 50176 | 539.8 | 1431.9 | 4.36 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 74.6 | 48.5 | 0.65 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 138.5 | 77.0 | 1.80x | 4/4 | 3.38 tok/rnd (59%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1431 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 49/57 (86.0%, 57 subj x 1); 0 errors, 5 cut, 121.5 tok/s (209s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 156.7 tok/s (112s) |
| prefill | pass: 4440 tokens 3259.9 tok/s (1.362 s), 17480 tokens 3078.5 tok/s (5.678 s), 34989 tokens 2969.2 tok/s (11.784 s) |
| agentic-hermes | pass: right; 7 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 23719 tokens; turn1 13156 tok @ 2684.9 tok/s (4.9s), warm cache 90.2% (avg ttft 0.85s), 11.3 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 74.6 tok/s |
| speculative | pass: drafted 138.5 vs plain 77.0 tok/s (1.80x); greedy parity 4/4 exact; engine 3.38 tok/rnd, 59% accept, 24.4 ms/rnd |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-17 08:39 | logic | done |  |  |  | 98/107 |
| 2026-12-14 23:58 | voxel-coral | done |  |  |  |  |
| 2026-12-14 23:49 | voxel | done |  |  |  |  |
| 2026-12-14 13:20 | quick | done | 183.0 |  |  | 98/107 |
| 2026-12-14 00:22 | quick | done | 168.0 |  |  | 98/107 |
| 2026-12-13 23:15 | quick | done | 150.8 |  |  | 98/107 |
| 2026-12-13 21:57 | quick | done | 128.1 |  |  | 98/107 |

## Qwen3.8-Flash-Next, MLX 6-bit on 1x Apple M5 Ultra (256 GB unified), macOS

Target `qwen38-flashnext-mlx6bit-m5`: Qwen3.8-Flash-Next MLX 6-bit, TensorFold native on one M5 Ultra. Engine: TensorFold native, Metal; served as `Qwen3.8-Flash-Next-MLX-6bit`. Weights: MLX 6-bit (g32), 180B params, 147.2 GiB weights. Recipe: [github.com/cantkow/qwen38-flashnext-mlx6bit-m5-ultra](https://github.com/cantkow/qwen38-flashnext-mlx6bit-m5-ultra). Latest: run `evidence/2026-10-11-suite-rest` (2026-10-11 00:00, plan published evidence, published).

### suite

| check | passed |
|---|---:|
| ifeval | 134/150 |
| gsm8k | 242/250 |
| mgsm | 225/240 |
| mmlu | 282/342 |
| repetition | 8/8 |
| long-context | 55/55 |
| concurrent | 12/12 |
| snapshot | 12/12 |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-10-11 00:00 | published evidence | published |  |  |  | 970/1069 |
| 2026-10-11 00:00 | published evidence | published | 205.9 |  |  | 24/24 |
| 2026-10-11 00:00 | published evidence | published |  |  |  | 157/164 |
| 2026-10-11 00:00 | published evidence | published | 199.8 |  |  |  |
| 2026-10-11 00:00 | published evidence | published |  |  |  | 131/132 |
| 2026-10-11 00:00 | published evidence | published | 206.2 |  |  |  |

## Qwen3.8-Flash-Next Uncensored (EXL3 4.0 bpw v3) on 1x Apple M5 Ultra (256 GB unified), macOS

Target `qwen38-flashnext-uncensored-exl3-m5`: Qwen3.8-Flash-Next Uncensored EXL3 4.00 bpw v3 (cab1fa66, mul1, exact SRAM, per-group-g, intra-tile-weights, block-actorder, Metal 4 NAX, concurrent encoders, unfused m8 EXL3, Q4_g32 NAX backbone (sk16/sk8, Q8 head/routers), DFlash2 Q4_g32 NAX drafts (98k vocab cap), vision, disk-mapped FP8 PLE, 1M context, 1 stream) on one 256 GB Apple M5 Ultra. Engine: TensorFold native, Metal 4 NAX; served as `Qwen3.8-Flash-Next-Uncensored-EXL3-4bpw-v3`. Weights: EXL3 4.0bpw (v3), 180B params, 71.6 GiB weights (71.64 GiB GPU weights + 47.68 GiB mmap'd PLE + 1.12 GiB DFlash2). Recipe: [github.com/cantkow/qwen38-flashnext-uncensored-exl3-m5-ultra](https://github.com/cantkow/qwen38-flashnext-uncensored-exl3-m5-ultra). Latest: run `20261217-153802-voxel-coral` (2026-12-17 15:38, plan voxel-coral, done).

Serving: engine_commit `0c19d7c5`; binary_sha256 `6602ea7214484b7d104530e857699b9adb717efd5d16c7271fb498758fb9b08b`; served_model `{"object": "list", "data": [{"id": "Qwen3.8-Flash-Next-Uncensored-EXL3-4bpw-v3", "object":`; chip `Apple M5 Ultra; 274877906944`; suite_commit `b3b0ef38b8bc`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Sunken Coral Metro Station | both | FAIL | 2/6 | 0 | 0 | 0 | - | 191.4 |

Artifacts: [run live demo](https://recipes.c21r.com/voxel/qwen38-flashnext-uncensored-exl3-m5/sunken-coral-metro.scene.html) · [local scene html](stats/voxel/qwen38-flashnext-uncensored-exl3-m5/sunken-coral-metro.scene.html).

Run yourself: `python3 -m harness voxel <target-or-url> --scene sunken-coral-metro --open`

### checks

| check | result |
|---|---|
| voxel-sunken-coral-metro | FAIL: 0/2 voxel 'sunken-coral-metro' clean (191.4 tok/s); live WebGL render skipped; failed: direct: repetition loop in content, missing 3D voxel/mesh geometry, missing procedural pixel/canvas textures; thinking: scene did not expose window.__VOXEL_HARNESS within 18s (exceptions: ReferenceError: x0 is not defined; at voxel-sunken-coral-metro.thinking.scene.html:508:16) |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-17 15:38 | voxel-coral | done |  |  |  |  |
| 2026-12-17 15:30 | voxel | done |  |  |  |  |
| 2026-12-17 14:18 | logic | done |  |  |  | 97/107 |
| 2026-12-17 10:57 | logic | done |  |  |  | 99/107 |
| 2026-12-17 08:56 | logic | done |  |  |  | 100/107 |
| 2026-12-13 19:06 | voxel | failed |  |  |  |  |
| 2026-12-13 18:19 | after-long | done | 121.5 |  |  |  |
| 2026-12-13 17:00 | voxel-coral | done |  |  |  |  |
| 2026-12-13 15:43 | full | aborted: the server died during suite; its result is discarded | 119.5 |  |  |  |
| 2026-12-13 03:18 | quick | done | 122.7 |  |  |  |
| 2026-12-13 02:50 | quick | running |  |  |  |  |

## Qwen3.8-Flash-Next, 6-bit with vision on 1x Apple M5 Ultra (256 GB unified), macOS

Target `qwen38-flashnext-vision-m5`: Qwen3.8-Flash-Next 6-bit MTP with images and video (1M YaRN x4, 1 stream, --ple-on-ssd, 8 GiB cache), TensorFold native Metal 4 (97e033e666) on one 256 GB Apple M5 Ultra. Engine: TensorFold native, Metal; served as `Qwen3.8-Flash-Next-MLX-6bit`. Weights: MLX 6-bit (g32), 180B params, 147.2 GiB weights. Recipe: [github.com/cantkow/qwen38-flashnext-vision-m5-ultra](https://github.com/cantkow/qwen38-flashnext-vision-m5-ultra). Latest: run `20261213-001945-quick` (2026-12-13 00:19, plan quick, done).

Serving: engine_commit `97e033e6`; binary_sha256 `03694974ae2979b82606a877c272a01c90f8131b048145ebbfc0b519d72b9ad6`; served_model `{"object": "list", "data": [{"id": "Qwen3.8-Flash-Next-MLX-6bit", "object": "model", "crea`; chip `Apple M5 Ultra; 274877906944`; suite_commit `291734b3cf5a`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 121.9 (121.9) | 165.8 (165.8) | 140.0 (140.0) | 172.7 (172.7) | 0.07-0.12 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 4.571 | 5.551 | 65% | 30.45 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 121.1 (121.1) | 166.7 (166.7) | 141.2 (141.2) | 169.2 (169.2) | 0.07-0.12 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 4.571 | 5.551 | 65% | 30.56 | 1 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 157.2 | 4096 | 973.0 | 0.0 | 6.19 | - |
| thinking on | 10/10 (100.0%) | 131.0 | 50176 | 449.6 | 1146.3 | 3.43 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 74.9 | 48.2 | 0.64 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 154.7 | 85.4 | 1.81x | 4/4 | 3.58 tok/rnd (60%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 30%; total = 4096.00M  us |
| ttft-hello | pass: cold-direct: 123ms (cached=0/35) [OK]; hello-direct: 75ms (cached=0/14) [OK]; warm-direct: 65ms (cached=7/14) [OK]; hello-thinking: 119ms (content 325ms) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1146 chars), 0 leaks |
| prefill | pass: 4394 tokens 2565.1 tok/s (1.713 s), 8789 tokens 2741.4 tok/s (3.206 s), 17576 tokens 3082.4 tok/s (5.702 s), 35032 tokens 3141.6 tok/s (11.151 s) |
| agentic-hermes | pass: right; 7 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 23680 tokens; turn1 13126 tok @ 2719.3 tok/s (4.827s), warm cache 90.0% (avg ttft 0.83s), 11.3 s |
| story | pass: direct: 114.3 tok/s, 587w, ttft=0.12s [OK]; thinking: 192.2 tok/s, 500w, rt=13001, ttft=69.08s [OK] |
| asm | FAIL: 1/4 ASM checks right (138.4 tok/s); failed: apple-silicon-asm(direct): missing macOS Apple Silicon syscall (x16 + svc #0x80) or Mach-O libc call (bl _printf/_puts/_write); linux-x86-asm(thinking): finish=length, missing fenced code block; apple-silicon-asm(thinking): finish=length, missing fenced code block |
| chain | FAIL: 3/4 chained turns; hello: ttft=259ms, cached=0/54 [OK]; gay-frogs-story: 199w @ 121.7 tok/s, ttft=109ms [FAIL(finish=length,too short (199w < 250w))]; linux-x86-asm: ttft=378ms, cached=69/410 [OK]; baker-fisherman-breakup: ttft=210ms, cached=405/591 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 74.9 tok/s |
| speculative | pass: drafted 154.7 vs plain 85.4 tok/s (1.81x); greedy parity 4/4 exact; engine 3.58 tok/rnd, 60% accept, 23.1 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | pass: resumed == again: True; cold (padded): True; cached 5561 of 5643; ttft resumed 0.23s, cold 0.153s |
| urls | pass: public 200; loopback 400; http 400 |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-13 00:19 | quick | done | 165.8 |  |  |  |
| 2026-10-17 12:44 | fn-structured | done |  |  |  |  |
| 2026-10-17 12:09 | fn-speed | done | 209.5 |  |  | 24/24 |
| 2026-10-17 12:06 | fn-speed | done | 209.8 |  |  | 24/24 |
| 2026-10-17 11:34 | fn-1m | done | 197.4 |  |  | 24/24 |
| 2026-10-17 11:31 | fn-media | done | 208.9 |  |  | 24/24 |
| 2026-10-17 08:04 | fn-speed | done | 206.1 |  |  | 24/24 |
| 2026-10-17 08:02 | fn-speed | done | 204.3 |  |  | 24/24 |
| 2026-10-17 05:58 | fn-speed | done | 208.0 |  |  | 24/24 |
| 2026-10-17 01:00 | fn-speed | done | 202.8 |  |  | 24/24 |
| 2026-10-17 00:57 | fn-speed | done | 207.3 |  |  | 24/24 |
| 2026-10-16 19:29 | fn-speed | done | 201.8 |  |  | 24/24 |
| 2026-10-16 19:26 | fn-speed | done | 207.3 |  |  | 24/24 |
| 2026-10-12 00:00 | published evidence | published | 174.1 |  |  |  |
| 2026-10-12 00:00 | published evidence | published | 202.7 |  |  |  |
| 2026-10-12 00:00 | published evidence | published | 176.6 |  |  |  |
| 2026-10-11 00:00 | published evidence | published | 205.6 |  |  | 131/132 |
| 2026-10-11 00:00 | published evidence | published | 178.9 |  |  | 513/544 |

## Qwen3.8-Flash-Next INT4-Mixed (AutoRound) on 2x NVIDIA DGX Spark (GB10, 128 GB unified each), TP=2 over RoCE

Target `qwen38-int4mixed`: Qwen3.8-Flash-Next INT4-Mixed, TensorFold native, TP=2 on two DGX Sparks. Engine: TensorFold native, CUDA; served as `Qwen3.8-Flash-Next-INT4-Mixed`. Weights: INT4-Mixed (AutoRound), 180B params, 118.8 GiB weights. Recipe: [github.com/cantkow/qwen38-flashnext-int4mixed-2x-dgx-sparks](https://github.com/cantkow/qwen38-flashnext-int4mixed-2x-dgx-sparks). Latest: run `evidence/2026-10-27-native-v1.1.6` (2026-10-27 00:00, plan published evidence, published).

### ruler

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 78.2 (78.2) | 127.1 (127.1) | 102.5 (102.5) | 130.6 (130.6) | 0.04-0.04 s |
| 4 | 161.1 (40.4) | 257.2 (66.7) | 205.2 (50.9) | 293.5 (69.7) | 0.08-0.10 s |
| 16 | 305.1 (19.0) | 516.3 (31.0) | 393.1 (23.9) | 526.9 (32.0) | 0.46-0.51 s |

### suite

| check | passed |
|---|---:|
| drafts | 12/12 |
| concurrent | 12/12 |
| streaming | 4/4 |
| multiturn | 8/8 |
| stop | 3/3 |
| thinking | 10/10 |
| copy | 2/2 |
| max-tokens | 3/3 |
| tools | 60/60 |
| json | 30/30 |
| ifeval | 130/150 |
| gsm8k | 241/250 |
| mgsm | 219/240 |
| mmlu | 283/342 |
| humaneval | 157/164 |
| repetition | 8/8 |
| long-context | 55/55 |
| vision | 12/12 |
| soak | 60/60 |
| snapshot | 12/12 |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-10-27 00:00 | published evidence | published | 127.1 | 516.3 | 0.46-0.51 s | 1321/1437 |
| 2026-10-17 07:25 | rebase | done | 127.0 | 516.3 | 0.45-0.54 s | 114/114 |
| 2026-10-15 17:13 | full | done | 127.0 | 509.8 | 0.44-0.55 s | 1321/1437 |
| 2026-10-15 00:00 | published evidence | published | 123.4 | 472.9 | 0.52-0.74 s | 1321/1437 |
| 2026-10-15 00:00 | published evidence | published |  |  |  | 1321/1437 |
| 2026-10-11 00:00 | published evidence | published | 120.1 | 507.2 | 0.54-0.62 s | 1321/1437 |
| 2026-10-11 00:00 | published evidence | published | 120.4 | 507.1 | 0.50-0.59 s |  |
| 2026-10-10 09:45 | quick | done | 105.3 |  |  | 54/54 |
| 2026-10-10 00:00 | published evidence | published | 122.0 | 510.3 | 0.40-0.49 s | 114/114 |
| 2026-10-10 00:00 | published evidence | published | 125.9 | 510.9 | 0.44-0.49 s | 1261/1377 |
| 2026-10-10 00:00 | published evidence | published | 125.7 | 506.7 | 0.42-0.49 s | 54/54 |
| 2026-10-10 00:00 | published evidence | published | 106.1 | 506.1 | 0.42-0.51 s | 54/54 |
| 2026-10-10 00:00 | published evidence | published | 110.0 | 511.8 | 0.41-0.55 s | 1261/1377 |
| 2026-10-10 00:00 | published evidence | published | 105.8 | 505.5 | 0.41-0.46 s | 1261/1377 |
| 2026-10-09 00:00 | published evidence | published | 105.2 | 412.2 | 0.78-0.98 s | 1260/1377 |
| 2026-10-09 00:00 | published evidence | published |  |  |  | 1256/1377 |
| 2026-10-08 00:00 | published evidence | published | 107.1 | 519.4 | 0.44-0.56 s |  |
| 2026-10-08 00:00 | published evidence | published | 107.7 | 474.0 | 0.52-0.66 s | 145/145 |
| 2026-10-08 00:00 | published evidence | published | 107.6 | 442.6 | 0.44-0.58 s | 36/36 |
| 2026-10-08 00:00 | published evidence | published | 107.6 | 441.7 | 0.45-0.58 s |  |
| 2026-10-07 00:00 | published evidence | published |  |  |  | 12/12 |

## Qwen4-35B-A3B EXL3 4bpw + DFlash2 on 1x NVIDIA RTX 5090 (32 GB)

Target `qwen4-35b-a3b-exl3-5090`: Qwen/Qwen4-35B-A3B EXL3 4bpw (mul1 routed experts, lossless BF16 backbone/vision/MTP, FP8 PLE) + RadixArk DFlash2 block-8 drafter (default, optional Blackfrost/MTP) + vision, TensorFold native CUDA on one RTX 5090 (bf16 KV, 262k, 1 stream, vision). Engine: TensorFold native, CUDA; served as `Qwen4-35B-A3B-EXL3-4bpw`. Weights: EXL3 4.0bpw, 35B-A3B params, 22.9 GiB weights (22.85 GiB GPU weights + 38.15 GiB mmap'd BF16 PLE + 0.74 GiB DFlash2). Recipe: [github.com/cantkow/qwen4-35b-a3b-exl3-5090](https://github.com/cantkow/qwen4-35b-a3b-exl3-5090). Latest: run `20261209-170755-logic` (2026-12-09 17:07, plan logic, done).

Serving: recipe_commit `c8d31c8`; engine_commit `1821594263`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-EXL3-4bpw", "object": "model", "created"`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 471.6 | 4096 | 501.4 | 0.0 | 1.06 | - |
| thinking on | 10/10 (100.0%) | 479.0 | 50176 | 554.2 | 635.4 | 1.16 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 308.7 | 53.7 | 0.17 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 354.4 | 170.8 | 2.07x | 4/4 | 3.03 tok/rnd (31%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 635 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 308.7 tok/s |
| speculative | pass: drafted 354.4 vs plain 170.8 tok/s (2.07x); greedy parity 4/4 exact; engine 3.03 tok/rnd, 31% accept, 8.6 ms/rnd |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-09 17:07 | logic | done |  |  |  |  |
| 2026-12-09 17:04 | logic | done |  |  |  |  |
| 2026-12-07 19:44 | full | done |  |  |  |  |
| 2026-12-07 07:29 | logic | done |  |  |  |  |
| 2026-12-07 05:19 | logic | done |  |  |  |  |

## Qwen4-35B-A3B EXL3 8bpw + DFlash2 on 1x Apple M5 Ultra (512 GB unified), macOS

Target `qwen4-35b-a3b-exl3-8bpw-m5`: Qwen/Qwen4-35B-A3B EXL3 8bpw (mul1 routed experts, 65K-tok Hessian calibrated, BF16/OTF-Q8 decode backbone, verbatim BF16 NAX prefill/vision/MTP, FP8 PLE) + RadixArk DFlash2 block-8 drafter (OTF Q8) + vision, TensorFold native Metal 4 NAX (7387aba30, gu_fused + TF_QWEN4_Q8_BACKBONE=1, 10,066 tok/s warm HTTP prefill + 220.2 tok/s drafted / 137.0 tok/s plain decode) on one Apple M5 Ultra (bf16 KV, 65k, vision). Engine: TensorFold native, Metal 4 NAX; served as `Qwen4-35B-A3B-EXL3-8bpw`. Weights: EXL3 8.0bpw, 35B-A3B params, 37.9 GiB weights (37.86 GiB GPU weights + 19.07 GiB FP8 PLE + 0.74 GiB DFlash2). Recipe: [github.com/cantkow/qwen4-35b-a3b-exl3-8bpw-metal](https://github.com/cantkow/qwen4-35b-a3b-exl3-8bpw-metal). Latest: run `20261209-001234-logic` (2026-12-09 06:12, plan logic, done).

Serving: engine_commit `7387aba30`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-EXL3-8bpw", "object": "model", "created"`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 154.8 | 4096 | 530.5 | 0.0 | 3.43 | - |
| thinking on | 10/10 (100.0%) | 155.2 | 50176 | 617.2 | 756.8 | 3.98 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 145.4 | 64.2 | 0.44 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 220.2 | 137.0 | 1.61x | 4/4 | 2.97 tok/rnd (44%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 756 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 145.4 tok/s |
| speculative | pass: drafted 220.2 vs plain 137.0 tok/s (1.61x); greedy parity 4/4 exact; engine 2.97 tok/rnd, 44% accept, 13.5 ms/rnd |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-09 06:12 | logic | done |  |  |  |  |
| 2026-12-09 04:46 | logic | done |  |  |  |  |
| 2026-12-09 04:14 | logic | done |  |  |  |  |
| 2026-12-09 01:14 | logic | done |  |  |  |  |
| 2026-12-08 23:35 | logic | done |  |  |  |  |
| 2026-12-07 21:11 | logic | done |  |  |  |  |
| 2026-12-07 20:46 | logic | done |  |  |  |  |
| 2026-12-07 15:16 | logic | done |  |  |  |  |

## Qwen4-35B-A3B EXL3 4bpw v2 + DFlash2 on 1x Apple M5 Ultra (512 GB unified), macOS

Target `qwen4-35b-a3b-exl3-m5`: Qwen/Qwen4-35B-A3B EXL3 4bpw v2 (Empirical Bayes shrunk-Hessian mul1 routed experts, L24..L39 BF16 Sponge Healing, BF16/OTF-Q8 decode backbone, verbatim BF16 PLE/vision/MTP) + RadixArk DFlash2 block-8 drafter (OTF Q8) + vision, TensorFold native Metal 4 NAX (7387aba30, gu_fused + TF_QWEN4_Q8_BACKBONE=1, 10,137 tok/s warm HTTP prefill + 231.8 tok/s drafted / 145.4 tok/s plain decode) on one Apple M5 Ultra (bf16 KV, 65k, vision). Engine: TensorFold native, Metal 4 NAX; served as `Qwen4-35B-A3B-EXL3-4bpw`. Weights: EXL3 4.0bpw (v2), 35B-A3B params, 22.9 GiB weights (22.85 GiB GPU weights + 38.15 GiB mmap'd BF16 PLE + 0.74 GiB DFlash2). Recipe: [github.com/cantkow/qwen4-35b-a3b-exl3-metal](https://github.com/cantkow/qwen4-35b-a3b-exl3-metal). Latest: run `20261209-001415-logic` (2026-12-09 06:14, plan logic, done).

Serving: engine_commit `7387aba30`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-EXL3-4bpw", "object": "model", "created"`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 167.1 | 4096 | 431.0 | 0.0 | 2.58 | river-capacity |
| thinking on | 10/10 (100.0%) | 166.2 | 50176 | 605.5 | 849.4 | 3.64 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 165.2 | 62.0 | 0.38 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 231.8 | 145.4 | 1.59x | 4/4 | 2.86 tok/rnd (40%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: river-capacity); 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 849 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 165.2 tok/s |
| speculative | pass: drafted 231.8 vs plain 145.4 tok/s (1.59x); greedy parity 4/4 exact; engine 2.86 tok/rnd, 40% accept, 12.3 ms/rnd |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-09 06:14 | logic | done |  |  |  |  |
| 2026-12-09 04:13 | logic | done |  |  |  |  |
| 2026-12-09 01:12 | logic | done |  |  |  |  |
| 2026-12-08 23:32 | logic | done |  |  |  |  |
| 2026-12-08 14:38 | logic | done |  |  |  |  |
| 2026-12-08 14:15 | speculative | done |  |  |  |  |
| 2026-12-07 21:09 | logic | done |  |  |  |  |
| 2026-12-07 20:44 | logic | done |  |  |  |  |
| 2026-12-07 15:21 | logic | done |  |  |  |  |

## Qwen4-35B-A3B FITQ 2.0 (3.0 bpw mixed) on 1x NVIDIA RTX 5090 (32 GB)

Target `qwen4-35b-a3b-fitq2-3bpw-mixed-5090`: Qwen/Qwen4-35B-A3B FITQ 2.0 3.00 bpw mixed (20,480 Hessian-allocated fq2..fq4 routed experts + fq6 dense/attention/shared/lm_head, verbatim BF16 vision/MTP and host-mmap'd BF16 PLE; 55.06 GiB on disk), TensorFold native CUDA FITQ 2.0 on one RTX 5090 (64K BF16 KV, 1 stream, vision, thinking). Engine: TensorFold native, CUDA (FITQ 2.0); served as `Qwen4-35B-A3B-FITQ2-3bpw-mixed`. Weights: FITQ 2.0 3.0bpw mixed, 35B-A3B params, 13.7 GiB weights (13.72 GiB active GPU weights + 41.3 GiB mmap'd BF16 PLE). Latest: run `20261223-004902-logic` (2026-12-23 00:49, plan logic, done).

Serving: engine_commit `30e0724896`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-FITQ2-3bpw-mixed", "object": "model", "c`

### suite

| check | passed |
|---|---:|
| mmlu | 50/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 218.8 | 16384 | 451.3 | 0.0 | 2.06 | - |
| thinking on | 10/10 (100.0%) | 215.5 | 50176 | 594.2 | 690.3 | 2.76 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 157.2 | 53.7 | 0.34 | - |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 690 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 50/57 (87.7%, 57 subj x 1); 0 errors, 0 cut, 213.1 tok/s (48s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 215.8 tok/s (44s) |
| prefill | pass: 4426 tokens 13291.3 tok/s (0.333 s), 17544 tokens 14345.1 tok/s (1.223 s), 35098 tokens 13391.1 tok/s (2.621 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 23483 tokens; turn1 13031 tok @ 9805.1 tok/s (1.329s), warm cache 88.7% (avg ttft 0.27s), 3.4 s |
| structured | pass: 18/18 obey; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 157.2 tok/s |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-23 00:49 | logic | done |  |  |  | 99/107 |

## Qwen4-35B-A3B FITQ 2.0 (3.0 bpw mixed) on 1x Apple M5 Ultra (256 GB unified), macOS

Target `qwen4-35b-a3b-fitq2-3bpw-mixed-m5`: Qwen/Qwen4-35B-A3B FITQ 2.0 3.00 bpw mixed (20,480 Hessian-allocated fq2..fq4 routed experts + fq6 dense/attention/shared/lm_head, verbatim BF16 vision/MTP and host-mmap'd BF16 PLE; 55.06 GiB on disk, 13.72 GiB active GPU weights), TensorFold native Metal 4 NAX (TF_QWEN4_NAX_KERNELS=1, TF_QWEN4_Q8_BACKBONE=1) on one Apple M5 Ultra (64K BF16 KV, 1 stream, vision, thinking). Engine: TensorFold native, Metal 4 NAX (FITQ 2.0); served as `Qwen4-35B-A3B-FITQ2-3bpw-mixed`. Weights: FITQ 2.0 3.0bpw mixed, 35B-A3B params, 13.7 GiB weights (13.72 GiB active GPU weights + 41.3 GiB mmap'd BF16 PLE). Latest: run `20261223-004130-logic` (2026-12-23 00:41, plan logic, done).

Serving: engine_commit `30e0724896`; binary_sha256 `d1cff898e771ac93c71ed8f3b2acb3b561e7e3456a32c008f5fa3a9768429017`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-FITQ2-3bpw-mixed", "object": "model", "c`; chip `Apple M5 Ultra; 274877906944`

### suite

| check | passed |
|---|---:|
| mmlu | 49/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 94.4 | 16384 | 489.9 | 0.0 | 5.19 | - |
| thinking on | 10/10 (100.0%) | 86.9 | 50176 | 641.7 | 931.6 | 7.38 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 54.0 | 64.2 | 1.19 | - |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 931 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 49/57 (86.0%, 57 subj x 1); 0 errors, 0 cut, 79.2 tok/s (140s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 85.0 tok/s (124s) |
| prefill | pass: 4406 tokens 6737.0 tok/s (0.654 s), 17498 tokens 7033.0 tok/s (2.488 s), 35012 tokens 7113.4 tok/s (4.922 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 23492 tokens; turn1 13040 tok @ 4612.7 tok/s (2.827s), warm cache 88.7% (avg ttft 0.82s), 9.9 s |
| structured | pass: 18/18 obey; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 54.0 tok/s |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-23 00:41 | logic | done |  |  |  | 98/107 |
| 2026-12-22 20:36 | logic | running |  |  |  |  |

## Qwen4-35B-A3B FITQ 2.0 (4.0 bpw fq4) on 1x NVIDIA RTX 5090 (32 GB)

Target `qwen4-35b-a3b-fitq2-4bpw-5090`: Qwen/Qwen4-35B-A3B FITQ 2.0 fq4 4.00 bpw (20,480 fq4 routed experts with Empirical Bayes shrunk causal Hessians, verbatim BF16 dense/attention/shared/lm_head/MTP/vision, verbatim host-mmap'd BF16 PLE; 61.03 GiB on disk), TensorFold native CUDA FITQ 2.0 on one RTX 5090 (64K BF16 KV, 1 stream, vision, thinking). Engine: TensorFold native, CUDA (FITQ 2.0); served as `Qwen4-35B-A3B-FITQ2-4bpw`. Weights: FITQ 2.0 4.0bpw (fq4), 35B-A3B params, 19.7 GiB weights (19.68 GiB active GPU weights + 41.3 GiB mmap'd BF16 PLE). Latest: run `20261223-004414-logic` (2026-12-23 00:44, plan logic, done).

Serving: engine_commit `30e0724896`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-FITQ2-4bpw", "object": "model", "created`

### suite

| check | passed |
|---|---:|
| mmlu | 50/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 169.8 | 16384 | 539.0 | 0.0 | 3.17 | - |
| thinking on | 10/10 (100.0%) | 165.3 | 50176 | 573.8 | 605.4 | 3.47 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 126.3 | 53.7 | 0.43 | - |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 605 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 50/57 (87.7%, 57 subj x 1); 0 errors, 0 cut, 164.3 tok/s (65s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 165.4 tok/s (58s) |
| prefill | pass: 4423 tokens 10456.3 tok/s (0.423 s), 17539 tokens 12247.9 tok/s (1.432 s), 35027 tokens 12872.8 tok/s (2.721 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 23524 tokens; turn1 13072 tok @ 9090.4 tok/s (1.438s), warm cache 88.8% (avg ttft 0.31s), 4.9 s |
| structured | pass: 18/18 obey; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 126.3 tok/s |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-23 00:44 | logic | done |  |  |  | 99/107 |

## Qwen4-35B-A3B FITQ 2.0 (4.0 bpw fq4) on 1x Apple M5 Ultra (256 GB unified), macOS

Target `qwen4-35b-a3b-fitq2-4bpw-m5`: Qwen/Qwen4-35B-A3B FITQ 2.0 fq4 4.00 bpw (20,480 fq4 routed experts with Empirical Bayes shrunk causal Hessians, verbatim BF16 dense/attention/shared/lm_head/MTP/vision, verbatim host-mmap'd BF16 PLE; 61.03 GiB on disk, 19.68 GiB active GPU weights), TensorFold native Metal 4 NAX (TF_QWEN4_NAX_KERNELS=1, TF_QWEN4_Q8_BACKBONE=1) on one Apple M5 Ultra (64K BF16 KV, 1 stream, vision, thinking). Engine: TensorFold native, Metal 4 NAX (FITQ 2.0); served as `Qwen4-35B-A3B-FITQ2-4bpw`. Weights: FITQ 2.0 4.0bpw (fq4), 35B-A3B params, 19.7 GiB weights (19.68 GiB active GPU weights + 41.3 GiB mmap'd BF16 PLE). Latest: run `20261223-003351-logic` (2026-12-23 00:33, plan logic, done).

Serving: engine_commit `30e0724896`; binary_sha256 `d1cff898e771ac93c71ed8f3b2acb3b561e7e3456a32c008f5fa3a9768429017`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-FITQ2-4bpw", "object": "model", "created`; chip `Apple M5 Ultra; 274877906944`

### suite

| check | passed |
|---|---:|
| mmlu | 51/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 111.5 | 16384 | 586.7 | 0.0 | 5.26 | - |
| thinking on | 10/10 (100.0%) | 114.3 | 50176 | 571.8 | 599.3 | 5.0 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 56.3 | 51.5 | 0.91 | - |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 599 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 51/57 (89.5%, 57 subj x 1); 0 errors, 0 cut, 98.9 tok/s (118s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 95.5 tok/s (102s) |
| prefill | pass: 4411 tokens 4609.2 tok/s (0.957 s), 17477 tokens 6982.4 tok/s (2.503 s), 35029 tokens 7668.3 tok/s (4.568 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 23560 tokens; turn1 13043 tok @ 5877.9 tok/s (2.219s), warm cache 88.7% (avg ttft 0.76s), 7.1 s |
| structured | pass: 18/18 obey; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 56.3 tok/s |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-23 00:33 | logic | done |  |  |  | 100/107 |
| 2026-12-22 19:37 | logic | done |  |  |  | 96/107 |

## Qwen4-35B-A3B-Abliterated-v1 EXL3 2bpw + Q4 (iOS Pack) on 1x Apple M5 Ultra (256 GB unified), macOS

Target `qwen4-35b-abliterated-v1-exl3-2bpw-ios-m5`: Qwen4-35B-A3B-Abliterated-v1 EXL3 2.0 bpw iOS/iPadOS Pack (29.79 GiB: MLX Q4 g64 backbone 1.25 GiB + EXL3 2.0 bpw mul1 routed experts 7.66 GiB + FP8 PLE 19.07 GiB + BF16 vision 0.83 GiB), TensorFold native Metal 4 NAX (0a49433d3a: 2.0 bpw mul1 EXL3 NAX m1/m8/m16/p32/p64 + fused prefill + vectorized decode GEMV) on one Apple M5 Ultra (64K BF16 KV, 1 stream, vision). Engine: TensorFold native, Metal 4 NAX; served as `Qwen4-35B-A3B-Abliterated-v1-EXL3-2bpw-iOS`. Weights: EXL3 2.0bpw + Q4 (iOS), 35B-A3B params, 9.74 GiB weights (9.74 GiB GPU weights (Q4 bb + EXL3 2bpw + ViT) + 19.07 GiB FP8 PLE). Recipe: [github.com/cantkow/tensorfold-qwen4-ios](https://github.com/cantkow/tensorfold-qwen4-ios). Latest: run `20261222-190632-quick` (2026-12-22 19:06, plan quick, done).

Serving: engine_commit `0a49433d3a`; binary_sha256 `2353e70c97c120b3ba00818e618f3fc3bda4b45d2d408b611b52392648ee7242`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-Abliterated-v1-EXL3-2bpw-iOS", "object":`; chip `Apple M5 Ultra; 274877906944`; suite_commit `9d39dccadad6`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 112.9 (112.9) | 113.6 (113.6) | 113.6 (113.6) | 113.0 (113.0) | 0.47-0.52 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 1.004 | 0.0 |  | 8.87 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 113.4 (113.4) | 113.2 (113.2) | 112.1 (112.1) | 114.1 (114.1) | 0.48-0.54 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 1.004 | 0.0 |  | 8.87 | 1 |

### suite

| check | passed |
|---|---:|
| mmlu | 49/57 |
| gsm8k | 47/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 8/10 (80.0%) | 106.5 | 16384 | 2009.2 | 0.0 | 18.86 | adversarial-pigeonhole, modular-crt |
| thinking on | 9/10 (90.0%) | 106.7 | 50176 | 765.1 | 1371.1 | 7.17 | state-tracking |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 45.2 | 45.8 | 1.01 | - |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 50%; total = 20480.00M  u |
| ttft-hello | pass: cold-direct: 747ms (cached=0/46) [OK]; hello-direct: 424ms (cached=0/25) [OK]; warm-direct: 362ms (cached=16/25) [OK]; hello-thinking: 420ms (content 840ms) [OK] |
| logic-off | FAIL: logic (thinking off): 8/10 right (missed: adversarial-pigeonhole, modular-crt); 0 errors, 1 cut at 16384 tok |
| logic-thinking | FAIL: logic (thinking on): 9/10 right (missed: state-tracking); 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1371 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 49/57 (86.0%, 57 subj x 1); 0 errors, 0 cut, 102.0 tok/s (91s) |
| gsm8k | measured: gsm8k (thinking off): 47/50 (94.0%); 0 errors, 0 cut, 105.8 tok/s (90s) |
| prefill | pass: 4421 tokens 2823.1 tok/s (1.566 s), 8795 tokens 2366.2 tok/s (3.717 s), 17583 tokens 2619.2 tok/s (6.713 s), 34952 tokens 2682.0 tok/s (13.032 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 23484 tokens; turn1 13022 tok @ 2506.2 tok/s (5.196s), warm cache 88.7% (avg ttft 1.39s), 13.6 s |
| story | pass: direct: 103.1 tok/s, 479w, ttft=0.42s [OK]; thinking: 103.1 tok/s, 594w, rt=1645, ttft=16.34s [OK] |
| chain | FAIL: 3/4 chained turns; hello: ttft=732ms, cached=20/24 [OK]; gay-frogs-story: 449w @ 95.7 tok/s, ttft=551ms [OK]; linux-x86-asm: ttft=668ms, cached=671/722 [OK]; baker-fisherman-breakup: ttft=835ms, cached=718/1465 [FAIL(finish=length,empty content,expected 4 sentences, got 0,baking puns in only 0/0 sentences,fishing puns in only 0/0 sentences)] |
| structured | pass: 18/18 obey; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 45.2 tok/s |
| sampling | pass: 9/9 seeded replies equal on repeat; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 5640 prompt tokens (cached 0) against 5639; cached 5628 of 5639; ttft resumed 0.915s, cold 2.344s |
| urls | pass: public 200; loopback 400; http 400 |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-22 19:06 | quick | done | 113.6 |  |  | 96/107 |

## Qwen4-35B-A3B-Abliterated-v1 EXL3 2.5bpw + Q4 (iOS Pack) on 1x Apple M5 Ultra (256 GB unified), macOS

Target `qwen4-35b-abliterated-v1-exl3-2p5bpw-ios-m5`: Qwen4-35B-A3B-Abliterated-v1 EXL3 2.5 bpw iOS/iPadOS Pack (31.66 GiB: MLX Q4 g64 backbone 1.25 GiB + EXL3 2.5 bpw mul1 routed experts 9.53 GiB + FP8 PLE 19.07 GiB + BF16 vision 0.83 GiB), TensorFold native Metal 4 NAX (8957066113: fused Q4 HC/shared, mixed-format projectPacked, NAX16 + wide dispatch, vectorized 2.5 bpw decode GEMV, 8192-row prefill) on one Apple M5 Ultra (64K BF16 KV, 1 stream, vision). Engine: TensorFold native, Metal 4 NAX; served as `Qwen4-35B-A3B-Abliterated-v1-EXL3-2p5bpw-iOS`. Weights: EXL3 2.5bpw + Q4 (iOS), 35B-A3B params, 11.6 GiB weights (11.61 GiB GPU weights (Q4 bb + EXL3 2.5bpw + ViT) + 19.07 GiB FP8 PLE). Recipe: [github.com/cantkow/tensorfold-qwen4-ios](https://github.com/cantkow/tensorfold-qwen4-ios). Latest: run `20261209-144801-quick` (2026-12-09 20:48, plan quick, done).

Serving: engine_commit `8957066113`; binary_sha256 `de2301dca54c9f5a834d9b76f6b3b89e0f01596897f883d803cfc4626db34a0b`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-Abliterated-v1-EXL3-2p5bpw-iOS", "object`; chip `Apple M5 Ultra; 274877906944`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 142.9 (142.9) | 143.4 (143.4) | 142.5 (142.5) | 143.0 (143.0) | 0.12-0.14 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 1.004 | 0.0 |  | 7.03 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 143.3 (143.3) | 143.3 (143.3) | 143.3 (143.3) | 143.1 (143.1) | 0.12-0.14 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 1.004 | 0.0 |  | 7.01 | 1 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 119.7 | 4096 | 551.4 | 0.0 | 4.61 | adversarial-pigeonhole |
| thinking on | 9/10 (90.0%) | 125.2 | 50176 | 648.7 | 897.5 | 5.18 | state-tracking |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 91.0 | 72.7 | 0.8 | - |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 93%; total = 5120.00M  us |
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: adversarial-pigeonhole); 0 errors, 0 cut at 4096 tok |
| logic-thinking | FAIL: logic (thinking on): 9/10 right (missed: state-tracking); 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 897 chars), 0 leaks |
| structured | pass: 18/18 obey; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 91.0 tok/s |
| sampling | pass: 9/9 seeded replies equal on repeat; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 5651 prompt tokens (cached 4995) against 5650; cached 5573 of 5650; ttft resumed 0.132s, cold 0.331s |
| urls | pass: public 200; loopback 400; http 400 |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-09 20:48 | quick | done | 143.4 |  |  |  |

## Qwen4-35B-A3B-Abliterated-v1 EXL3 4bpw + DFlash2 on 1x NVIDIA RTX 5090 (32 GB)

Target `qwen4-35b-abliterated-v1-exl3-5090`: Qwen4-35B-A3B-Abliterated-v1 EXL3 4.00 bpw (mul1 routed experts, 2D biprojected norm-preserving abliteration L11..L39, fresh 65K Hessians, 4-domain KL 0.05305, 4.7%/2.5% Brutal Sweep refusal, verbatim BF16 backbone/vision/MTP, FP8 PLE) + RadixArk DFlash2 block-8 drafter + vision, TensorFold native CUDA on one RTX 5090 (bf16 KV, 262k, 1 stream, chunk=1024, vision). Engine: TensorFold native, CUDA; served as `Qwen4-35B-A3B-Abliterated-v1-EXL3-4bpw`. Weights: EXL3 4.0bpw, 35B-A3B params, 22.9 GiB weights (22.86 GiB GPU weights + 19.07 GiB FP8 PLE + 0.74 GiB DFlash2). Recipe: [github.com/cantkow/qwen4-35b-abliterated-v1-exl3-5090](https://github.com/cantkow/qwen4-35b-abliterated-v1-exl3-5090). Latest: run `20261209-212922-logic` (2026-12-09 21:29, plan logic, done).

Serving: recipe_commit `3945a09`; engine_commit `4b8aae643`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-Abliterated-v1-EXL3-4bpw", "object": "mo`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 434.7 | 4096 | 522.1 | 0.0 | 1.2 | river-capacity |
| thinking on | 10/10 (100.0%) | 435.8 | 50176 | 637.4 | 834.4 | 1.46 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 264.5 | 64.0 | 0.24 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 338.0 | 176.6 | 1.91x | 4/4 | 3.03 tok/rnd (34%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: river-capacity); 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 834 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 264.5 tok/s |
| speculative | pass: drafted 338.0 vs plain 176.6 tok/s (1.91x); greedy parity 4/4 exact; engine 3.03 tok/rnd, 34% accept, 9.0 ms/rnd |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-09 21:29 | logic | done |  |  |  |  |
| 2026-12-09 18:01 | logic | done |  |  |  |  |

## Qwen4-35B-A3B-Abliterated-v1 EXL3 4bpw + DFlash2, 1M on 1x Apple M5 Ultra (256 GB unified), macOS

Target `qwen4-35b-abliterated-v1-exl3-m5`: Qwen4-35B-A3B-Abliterated-v1 EXL3 4.00 bpw (mul1 routed experts, 2D biprojected norm-preserving abliteration L11..L39, fresh 65K Hessians, 4-domain KL 0.05305, 4.7%/2.5% Brutal Sweep refusal, verbatim BF16 backbone/vision/MTP, FP8 PLE) + RadixArk DFlash2 block-8 drafter (OTF Q8) + vision, TensorFold native Metal 4 NAX (d9e384fb6e, gu_fused + TF_QWEN4_Q8_BACKBONE=1) on one Apple M5 Ultra (1M native BF16 KV, 2 streams, 16 GiB cache, vision). Engine: TensorFold native, Metal 4 NAX; served as `Qwen4-35B-A3B-Abliterated-v1-EXL3-4bpw`. Weights: EXL3 4.0bpw, 35B-A3B params, 22.9 GiB weights (22.86 GiB GPU weights + 19.07 GiB FP8 PLE + 0.74 GiB DFlash2). Recipe: [github.com/cantkow/qwen4-35b-abliterated-v1-exl3-metal](https://github.com/cantkow/qwen4-35b-abliterated-v1-exl3-metal). Latest: run `20261209-081358-quick` (2026-12-09 14:13, plan quick, done).

Serving: engine_commit `d9e384fb6e`; binary_sha256 `ded876b93d9a918c766e94b81015df6f6fae598f45f1458c4af890fe907c1264`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-Abliterated-v1-EXL3-4bpw", "object": "mo`; chip `Apple M5 Ultra; 274877906944`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 234.8 (234.8) | 383.2 (383.2) | 307.9 (307.9) | 330.7 (330.7) | 0.16-0.18 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 3.587 | 4.921 | 52% | 11.42 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 234.8 (234.8) | 384.5 (384.5) | 307.3 (307.3) | 331.6 (331.6) | 0.15-0.19 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 3.587 | 4.921 | 52% | 11.41 | 1 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 176.7 | 4096 | 542.5 | 0.0 | 3.07 | - |
| thinking on | 10/10 (100.0%) | 190.4 | 50176 | 596.4 | 700.1 | 3.13 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 139.9 | 52.7 | 0.38 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 288.8 | 154.8 | 1.87x | 4/4 | 1.09 tok/rnd (53%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 93%; total = 38912.00M  u |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 700 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 139.9 tok/s |
| speculative | pass: drafted 288.8 vs plain 154.8 tok/s (1.87x); greedy parity 4/4 exact; engine 1.09 tok/rnd, 53% accept, 3.8 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 5651 prompt tokens (cached 4995) against 5650; cached 5639 of 5650; ttft resumed 0.158s, cold 0.292s |
| urls | pass: public 200; loopback 400; http 400 |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-09 14:13 | quick | done | 383.2 |  |  |  |
| 2026-12-09 13:47 | quick | done | 342.2 |  |  |  |

## Qwen4-35B-A3B FITQ 2.0 3bpw (iOS Pack) on 1x Apple M5 Ultra (256 GB unified), macOS

Target `qwen4-35b-fitq2-3bpw-ios-m5`: Qwen4-35B-A3B FITQ 2.0 3.0 bpw iOS/iPadOS Pack (34.33 GiB: fq6 dense+lm_head 1.34 GiB + mixed fq2..fq4 3.0 bpw routed experts 11.38 GiB + FP8 PLE 19.07 GiB + BF16 vision 0.83 GiB), TensorFold native Metal 4 (4aabbc13d3: lazy pread open, vectorized K-split FITQ 2.0 kernels, fused dense GU+SwiGLU, streaming GPU LRU cache) on one Apple M5 Ultra (64K BF16 KV, 1 stream, vision). Engine: TensorFold native, Metal 4 FITQ 2.0; served as `Qwen4-35B-A3B-FITQ2-3bpw-iOS`. Weights: FITQ 2.0 3.0bpw (iOS), 35B-A3B params, 13.6 GiB weights (13.55 GiB GPU weights + 19.07 GiB FP8 PLE). Recipe: [github.com/cantkow/tensorfold-qwen4-ios](https://github.com/cantkow/tensorfold-qwen4-ios). Latest: run `20261222-200440-quick` (2026-12-22 20:04, plan quick, done).

Serving: engine_commit `4aabbc13d3`; binary_sha256 `a5fc0b68d350f116794a80b04e0dd88d6ebb5de31fdabcf32fefc784d941e6a8`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-FITQ2-3bpw-iOS", "object": "model", "cre`; chip `Apple M5 Ultra; 274877906944`; suite_commit `9d39dccadad6`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 51.0 (51.0) | 50.5 (50.5) | 52.4 (52.4) | 50.4 (50.4) | 0.20-0.32 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 1.004 | 0.0 |  | 19.66 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 52.7 (52.7) | 50.7 (50.7) | 51.4 (51.4) | 50.2 (50.2) | 0.19-0.34 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 1.004 | 0.0 |  | 19.6 | 1 |

### suite

| check | passed |
|---|---:|
| mmlu | 51/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 47.2 | 16384 | 517.9 | 0.0 | 10.96 | - |
| thinking on | 10/10 (100.0%) | 51.8 | 50176 | 613.2 | 810.2 | 11.84 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 29.4 | 60.5 | 2.05 | - |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 73%; total = 6144.00M  us |
| ttft-hello | pass: cold-direct: 429ms (cached=0/46) [OK]; hello-direct: 216ms (cached=0/25) [OK]; warm-direct: 97ms (cached=16/25) [OK]; hello-thinking: 241ms (content 1336ms) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 810 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 51/57 (89.5%, 57 subj x 1); 0 errors, 0 cut, 48.0 tok/s (226s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 58.4 tok/s (164s) |
| prefill | pass: 4414 tokens 214.1 tok/s (20.621 s), 8802 tokens 207.8 tok/s (42.354 s), 17513 tokens 213.4 tok/s (82.048 s), 34954 tokens 92.2 tok/s (378.931 s) |
| agentic-hermes | pass: right; 7 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 23670 tokens; turn1 13010 tok @ 61.5 tok/s (211.412s), warm cache 91.0% (avg ttft 35.55s), 447.9 s |
| story | pass: direct: 12.6 tok/s, 528w, ttft=0.90s [OK]; thinking: 13.0 tok/s, 577w, rt=583, ttft=45.31s [OK] |
| chain | pass: 4/4 chained turns; hello: ttft=970ms, cached=0/24 [OK]; gay-frogs-story: 546w @ 16.9 tok/s, ttft=1201ms [OK]; linux-x86-asm: ttft=9884ms, cached=32/831 [OK]; baker-fisherman-breakup: ttft=8670ms, cached=832/1511 [OK] |
| structured | pass: 18/18 obey; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 29.4 tok/s |
| sampling | pass: 9/9 seeded replies equal on repeat; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 5650 prompt tokens (cached 0) against 5649; cached 5633 of 5649; ttft resumed 0.138s, cold 31.916s |
| urls | FAIL: public 400; loopback 400; http 400; unexpected: ['public'] |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-22 20:04 | quick | done | 50.5 |  |  | 100/107 |

## Qwen4-35B-A3B-OBLITERATED EXL3 3.5bpw + DFlash2 on 1x NVIDIA RTX 5090 (32 GB)

Target `qwen4-35b-obliterated-exl3-3p5bpw-5090`: Qwen4-35B-A3B-OBLITERATED EXL3 3.50 bpw (mixed 3/4 bpw mcg routed experts via TensorFold CUDA quantizer, BF16 backbone/MTP/vision, FP8 PLE) + RadixArk DFlash2 block-8 drafter + 262k BF16 KV + 1.2 GiB VRAM prompt cache on one RTX 5090. Engine: TensorFold native, CUDA; served as `Qwen4-35B-A3B-OBLITERATED-EXL3-3.5bpw`. Weights: EXL3 3.5bpw, 35B-A3B params, 20.1 GiB weights (EXL3 3.5bpw GPU weights + 19.07 GiB FP8 PLE + 0.74 GiB DFlash2). Recipe: [github.com/cantkow/qwen4-35b-obliterated-exl3-5090](https://github.com/cantkow/qwen4-35b-obliterated-exl3-5090). Latest: run `20261215-210547-logic` (2026-12-15 21:05, plan logic, done).

Serving: recipe_commit `9e4d241`; engine_commit `ba3d9f987`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-OBLITERATED-EXL3-3.5bpw", "object": "mod`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 349.3 | 4096 | 442.0 | 0.0 | 1.27 | - |
| thinking on | 10/10 (100.0%) | 151.7 | 50176 | 533.2 | 642.3 | 3.52 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 259.3 | 53.3 | 0.21 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 326.6 | 171.1 | 1.91x | 4/4 | 2.92 tok/rnd (36%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 642 chars), 0 leaks |
| prefill | pass: 4457 tokens 3071.7 tok/s (1.451 s), 17505 tokens 6556.2 tok/s (2.67 s), 34955 tokens 10719.1 tok/s (3.261 s) |
| agentic-hermes | pass: right; 7 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 23545 tokens; turn1 13046 tok @ 3546.1 tok/s (3.679s), warm cache 88.5% (avg ttft 1.13s), 11.5 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 259.3 tok/s |
| speculative | pass: drafted 326.6 vs plain 171.1 tok/s (1.91x); greedy parity 4/4 exact; engine 2.92 tok/rnd, 36% accept, 8.9 ms/rnd |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-15 21:05 | logic | done |  |  |  |  |

## Qwen4-35B-A3B-OBLITERATED EXL3 4bpw + DFlash2 on 1x NVIDIA RTX 5090 (32 GB)

Target `qwen4-35b-obliterated-exl3-5090`: Qwen4-35B-A3B-OBLITERATED EXL3 4bpw (mul1 routed experts, BF16 backbone, FP8 PLE) + Cyber-Frost-35B-DFlash2 block-8 drafter + vision, TensorFold native CUDA on one RTX 5090 (bf16 KV, 262k, 1 stream, vision). Engine: TensorFold native, CUDA; served as `Qwen4-35B-A3B-OBLITERATED-EXL3-4bpw`. Weights: EXL3 4.0bpw, 35B-A3B params, 21.3 GiB weights (21.26 GiB GPU weights + 19.07 GiB FP8 PLE + 0.74 GiB DFlash2). Recipe: [github.com/cantkow/qwen4-35b-obliterated-exl3-5090](https://github.com/cantkow/qwen4-35b-obliterated-exl3-5090). Latest: run `20261209-171712-logic` (2026-12-09 17:17, plan logic, done).

Serving: recipe_commit `c39dbb4`; engine_commit `1821594263`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-OBLITERATED-EXL3-4bpw", "object": "model`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 444.0 | 4096 | 485.2 | 0.0 | 1.09 | - |
| thinking on | 10/10 (100.0%) | 433.0 | 50176 | 558.5 | 683.1 | 1.29 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 264.4 | 52.8 | 0.2 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 335.3 | 170.7 | 1.96x | 4/4 | 3.12 tok/rnd (37%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 683 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 264.4 tok/s |
| speculative | pass: drafted 335.3 vs plain 170.7 tok/s (1.96x); greedy parity 4/4 exact; engine 3.12 tok/rnd, 37% accept, 9.3 ms/rnd |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-09 17:17 | logic | done |  |  |  |  |
| 2026-12-06 23:05 | logic | done |  |  |  |  |
| 2026-12-06 22:24 | logic | done |  |  |  |  |

## Qwen4-35B-A3B-OBLITERATED EXL3 8bpw + DFlash2 on 1x Apple M5 Ultra (512 GB unified), macOS

Target `qwen4-35b-obliterated-exl3-8bpw-m5`: Qwen4-35B-A3B-OBLITERATED EXL3 8bpw (mul1 routed experts, 65K-tok Hessian calibrated, BF16/OTF-Q8 decode backbone, verbatim BF16 NAX prefill/vision, FP8 PLE) + RadixArk DFlash2 block-8 drafter (OTF Q8) + vision, TensorFold native Metal 4 NAX (7387aba30, gu_fused + TF_QWEN4_Q8_BACKBONE=1, 9,971 tok/s warm HTTP prefill + 209.2 tok/s drafted / 136.6 tok/s plain decode) on one Apple M5 Ultra (bf16 KV, 65k, vision). Engine: TensorFold native, Metal 4 NAX; served as `Qwen4-35B-A3B-OBLITERATED-EXL3-8bpw`. Weights: EXL3 8.0bpw, 35B-A3B params, 36.3 GiB weights (36.26 GiB GPU weights + 19.07 GiB FP8 PLE + 0.74 GiB DFlash2). Recipe: [github.com/cantkow/qwen4-35b-obliterated-exl3-8bpw-metal](https://github.com/cantkow/qwen4-35b-obliterated-exl3-8bpw-metal). Latest: run `20261209-001601-logic` (2026-12-09 06:16, plan logic, done).

Serving: engine_commit `7387aba30`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-OBLITERATED-EXL3-8bpw", "object": "model`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 142.0 | 4096 | 449.7 | 0.0 | 3.17 | - |
| thinking on | 10/10 (100.0%) | 143.1 | 50176 | 655.9 | 921.3 | 4.58 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 132.1 | 49.2 | 0.37 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 209.2 | 136.6 | 1.53x | 4/4 | 2.89 tok/rnd (44%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 921 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 132.1 tok/s |
| speculative | pass: drafted 209.2 vs plain 136.6 tok/s (1.53x); greedy parity 4/4 exact; engine 2.89 tok/rnd, 44% accept, 13.8 ms/rnd |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-09 06:16 | logic | done |  |  |  |  |
| 2026-12-09 04:16 | logic | done |  |  |  |  |
| 2026-12-09 01:17 | logic | done |  |  |  |  |
| 2026-12-08 23:40 | logic | done |  |  |  |  |
| 2026-12-07 21:13 | logic | done |  |  |  |  |
| 2026-12-07 20:49 | logic | done |  |  |  |  |
| 2026-12-07 15:19 | logic | done |  |  |  |  |

## Qwen4-35B-A3B-OBLITERATED EXL3 4bpw + DFlash2 on 1x Apple M5 Ultra (512 GB unified), macOS

Target `qwen4-35b-obliterated-exl3-m5`: Qwen4-35B-A3B-OBLITERATED EXL3 4bpw (mul1 routed experts, 250x2048 Hessian calibrated, lossless BF16 backbone/vision/MTP, FP8 PLE) + RadixArk DFlash2 block-8 drafter (OTF Q8) + vision, TensorFold native Metal 4 NAX (52df8ca5e2, 2048-row NAX prefill + fused HC down+inject + GDN-v3 + GQA-8 sparse QSA) on one Apple M5 Ultra (bf16 KV, 65k, vision). Engine: TensorFold native, Metal 4 NAX; served as `Qwen4-35B-A3B-OBLITERATED-EXL3-4bpw`. Weights: EXL3 4.0bpw, 35B-A3B params, 21.3 GiB weights (21.26 GiB GPU weights + 19.07 GiB FP8 PLE + 0.74 GiB DFlash2). Recipe: [github.com/cantkow/qwen4-35b-obliterated-exl3-metal](https://github.com/cantkow/qwen4-35b-obliterated-exl3-metal). Latest: run `20261208-163903-logic` (2026-12-08 22:39, plan logic, done).

Serving: served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-OBLITERATED-EXL3-4bpw", "object": "model`; engine_commit `52df8ca5e2`; recipe_commit `7a11396`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 208.6 | 4096 | 482.1 | 0.0 | 2.31 | adversarial-pigeonhole |
| thinking on | 10/10 (100.0%) | 226.5 | 50176 | 568.7 | 640.0 | 2.51 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 109.3 | 58.8 | 0.54 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 171.2 | 106.9 | 1.60x | 4/4 | 3.00 tok/rnd (35%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: adversarial-pigeonhole); 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 640 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 109.3 tok/s |
| speculative | pass: drafted 171.2 vs plain 106.9 tok/s (1.60x); greedy parity 4/4 exact; engine 3.00 tok/rnd, 35% accept, 17.5 ms/rnd |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-08 22:39 | logic | done |  |  |  |  |

## Qwen4-35B-A3B-Unfiltered EXL3 4bpw + DFlash2 on 1x NVIDIA RTX 5090 (32 GB)

Target `qwen4-unfiltered-exl3-4bpw-5090`: Qwen4-35B-A3B-Unfiltered v11g EXL3 4.00 bpw (0a3d607e: 7/317 harmful refusals, 0/114 benign refusals, 0 degenerate, 8/8 long-form complete, baked six-rule chat_template.jinja; 10/10 logic-thinking, 8/10 logic-off, 49/50 GSM8K, 45/57 MMLU, 6/6 vision, 18/18 structured, 5/5 tools) + RadixArk DFlash2 block-8 drafter + vision, TensorFold 1.4.6 native CUDA (573a092e70) on one RTX 5090 (bf16 KV, 262k, 1 stream, chunk=1024, vision). Engine: TensorFold native, CUDA; served as `Qwen4-35B-A3B-Unfiltered-EXL3-4bpw`. Weights: EXL3 4.0bpw, 35B-A3B params, 21.3 GiB weights (21.26 GiB GPU weights + 19.07 GiB FP8 PLE + 0.74 GiB DFlash2). Recipe: [github.com/cantkow/qwen4-35b-unfiltered-exl3-5090](https://github.com/cantkow/qwen4-35b-unfiltered-exl3-5090). Latest: run `20261219-121612-quick` (2026-12-19 12:16, plan quick, done).

Serving: recipe_commit `71c8fca`; engine_commit `573a092e70`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-Unfiltered-EXL3-4bpw", "object": "model"`

### suite

| check | passed |
|---|---:|
| mmlu | 45/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 8/10 (80.0%) | 402.5 | 16384 | 222.5 | 0.0 | 0.55 | river-capacity, state-tracking |
| thinking on | 10/10 (100.0%) | 410.1 | 50176 | 329.5 | 609.2 | 0.8 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 18.2 | 10.7 | 0.59 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 303.3 | 162.2 | 1.87x | 4/4 | 2.90 tok/rnd (31%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: gpu: 24734 MiB, 32607 MiB |
| ttft-hello | pass: cold-direct: 53ms (cached=0/246) [OK]; hello-direct: 34ms (cached=0/225) [OK]; warm-direct: 34ms (cached=0/225) [OK]; hello-thinking: 34ms (content 75ms) [OK] |
| logic-off | FAIL: logic (thinking off): 8/10 right (missed: river-capacity, state-tracking); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 609 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 45/57 (78.9%, 57 subj x 1); 0 errors, 0 cut, 210.7 tok/s (7s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 460.3 tok/s (10s) |
| prefill | pass: 4636 tokens 11064.4 tok/s (0.419 s), 8990 tokens 11938.9 tok/s (0.753 s), 17743 tokens 11940.1 tok/s (1.486 s), 35195 tokens 12123.7 tok/s (2.903 s) |
| agentic-hermes | pass: right; 7 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 23742 tokens; turn1 13218 tok @ 8605.5 tok/s (1.536s), warm cache 0.0% (avg ttft 1.53s), 11.1 s |
| story | pass: direct: 194.0 tok/s, 401w, ttft=0.04s [OK]; thinking: 214.8 tok/s, 533w, rt=79, ttft=0.22s [OK] |
| chain | pass: 4/4 chained turns; hello: ttft=35ms, cached=0/224 [OK]; gay-frogs-story: 527w @ 229.2 tok/s, ttft=35ms [OK]; linux-x86-asm: ttft=87ms, cached=0/1015 [OK]; baker-fisherman-breakup: ttft=117ms, cached=0/1249 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 18.2 tok/s |
| speculative | pass: drafted 303.3 vs plain 162.2 tok/s (1.87x); greedy parity 4/4 exact; engine 2.90 tok/rnd, 31% accept, 9.6 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-19 12:16 | quick | done |  |  |  | 94/107 |
| 2026-12-12 17:22 | quick | done |  |  |  |  |
| 2026-12-12 10:58 | quick | done |  |  |  |  |
| 2026-12-12 07:51 | quick | done |  |  |  |  |
| 2026-12-12 03:45 | quick | done |  |  |  |  |
| 2026-12-12 01:40 | quick | done |  |  |  |  |
| 2026-12-12 00:12 | quick | done |  |  |  |  |

## Qwen4-35B-A3B-Unfiltered EXL3 4bpw + DFlash2, 1M on 1x Apple M5 Ultra (512 GB unified), macOS

Target `qwen4-unfiltered-exl3-4bpw-m5`: Qwen4-35B-A3B-Unfiltered EXL3 4.00 bpw (Tier C v5 KL-distilled + Theorem-Verified RFT late_writers, ae2c8d7f: 10/10 logic-off + 10/10 logic-thinking on both M5 Ultra and RTX 5090, zero decode router required, 3/3 off + 3/3 high@512 + 5/5 hardened protected safety veto, 0/13 near-miss false refusals, dPPL -0.2699) + RadixArk DFlash2 block-8 drafter (OTF Q8) + vision, TensorFold native Metal 4 NAX (d9e384fb6e, gu_fused + TF_QWEN4_Q8_BACKBONE=1) on one Apple M5 Ultra (1M native BF16 KV, 2 streams, 16 GiB cache, vision). Engine: TensorFold native, Metal 4 NAX; served as `Qwen4-35B-A3B-Unfiltered-EXL3-4bpw`. Weights: EXL3 4.0bpw, 35B-A3B params, 21.3 GiB weights (21.26 GiB GPU weights + 19.07 GiB FP8 PLE + 0.74 GiB DFlash2). Recipe: [github.com/cantkow/qwen4-35b-unfiltered-exl3-metal](https://github.com/cantkow/qwen4-35b-unfiltered-exl3-metal). Latest: run `20261212-171726-quick` (2026-12-12 17:17, plan quick, done).

Serving: engine_commit `d9e384fb`; binary_sha256 `ded876b93d9a918c766e94b81015df6f6fae598f45f1458c4af890fe907c1264`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-Unfiltered-EXL3-4bpw", "object": "model"`; chip `Apple M5 Ultra; 549755813888`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 221.6 (221.6) | 375.7 (375.7) | 338.4 (338.4) | 348.5 (348.5) | 0.21-0.24 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 3.881 | 4.746 | 60% | 12.09 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 221.6 (221.6) | 375.4 (375.4) | 343.2 (343.2) | 347.7 (347.7) | 0.22-0.24 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 3.881 | 4.746 | 60% | 12.06 | 1 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 170.6 | 4096 | 616.7 | 0.0 | 3.62 | - |
| thinking on | 10/10 (100.0%) | 175.0 | 50176 | 512.6 | 537.8 | 2.93 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 112.3 | 43.0 | 0.38 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 268.4 | 147.3 | 1.82x | 4/4 | 3.10 tok/rnd (46%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 83%; total = 2048.00M  us |
| ttft-hello | pass: cold-direct: 107ms (cached=0/46) [OK]; hello-direct: 190ms (cached=0/25) [OK]; warm-direct: 158ms (cached=16/25) [OK]; hello-thinking: 168ms (content 250ms) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 537 chars), 0 leaks |
| prefill | pass: 4421 tokens 7467.9 tok/s (0.592 s), 8748 tokens 8299.8 tok/s (1.054 s), 17475 tokens 9334.9 tok/s (1.872 s), 35044 tokens 9893.8 tok/s (3.542 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 23477 tokens; turn1 13025 tok @ 8110.2 tok/s (1.606s), warm cache 88.5% (avg ttft 0.48s), 4.4 s |
| story | pass: direct: 159.0 tok/s, 534w, ttft=0.22s [OK]; thinking: 294.0 tok/s, 494w, rt=4449, ttft=16.35s [OK] |
| asm | pass: 4/4 ASM checks right (292.5 tok/s) |
| chain | pass: 4/4 chained turns; hello: ttft=191ms, cached=16/24 [OK]; gay-frogs-story: 492w @ 320.4 tok/s, ttft=156ms [OK]; linux-x86-asm: ttft=246ms, cached=698/749 [OK]; baker-fisherman-breakup: ttft=315ms, cached=1270/1314 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 112.3 tok/s |
| speculative | pass: drafted 268.4 vs plain 147.3 tok/s (1.82x); greedy parity 4/4 exact; engine 3.10 tok/rnd, 46% accept, 11.6 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 5593 prompt tokens (cached 3459) against 5592; cached 5581 of 5592; ttft resumed 0.191s, cold 0.524s |
| urls | pass: public 200; loopback 400; http 400 |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-12-12 17:17 | quick | done | 375.7 |  |  |  |
| 2026-12-12 14:44 | quick | done | 375.2 |  |  |  |
| 2026-12-12 10:49 | quick | done | 337.8 |  |  |  |
| 2026-12-12 05:55 | quick | done | 363.5 |  |  |  |
| 2026-12-12 03:33 | quick | done | 328.4 |  |  |  |
| 2026-12-12 01:26 | quick | done | 409.3 |  |  |  |
| 2026-12-11 23:36 | quick | done | 321.1 |  |  |  |
| 2026-12-11 21:53 | logic | done |  |  |  |  |

## ricursiveAI Ripple-65B-Preview (bf16) + DFlash2 drafter on 1x Apple M5 Ultra (256 GB unified), macOS

Target `ripple-65b-dflash2-m5`: ricursiveAI Ripple-65B-Preview (bf16 release) + its DFlash2 drafter (bf16), TensorFold native Metal on one M5 Ultra. Engine: TensorFold native, Metal; served as `ripple`. Weights: BF16 (Official), 64.8B params, 120.7 GiB weights (120.67 GiB BF16 model + 7.52 GiB DFlash2 drafter). Latest: run `20261110-105238-structured` (2026-11-10 10:52, plan structured, done).

Serving: engine_commit `25d92c5e5`; binary_sha256 `779ab73c9981a7ed6188feee9fbf45dd72b78fa3897b813304869ca6ffd8167e`; served_model `{"object": "list", "data": [{"id": "ripple", "object": "model", "created": 1794329558, "ow`; chip `Apple M5 Ultra; 274877906944`; suite_commit `b3b0ef38b8bc`

### checks

| check | result |
|---|---|
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-11-10 10:52 | structured | done |  |  |  |  |
| 2026-11-06 05:15 | speed | running | 30.7 |  |  |  |
| 2026-11-06 05:08 | together | done |  |  |  | 24/24 |

## ricursiveAI Ripple-65B-Preview (bf16) on 1x Apple M5 Ultra (256 GB unified), macOS

Target `ripple-65b-m5`: ricursiveAI Ripple-65B-Preview, bf16 release, TensorFold native Metal on one M5 Ultra. Engine: TensorFold native, Metal; served as `ripple`. Weights: BF16 (Official), 64.8B params, 120.7 GiB weights. Latest: run `20261106-045115-speed` (2026-11-06 04:51, plan speed, done).

Serving: engine_commit `b7ff7854f`; binary_sha256 `40cade17c2254999237c082761470cdf70982a6a02e5ec3658fdb6fe9bc17016`; served_model `{"object": "list", "data": [{"id": "ripple", "object": "model", "created": 1793962340, "ow`; chip `Apple M5 Ultra; 274877906944`; suite_commit `21db9b23f7be`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 6.4 (6.4) | 6.4 (6.4) | 6.4 (6.4) | 6.4 (6.4) | 0.52-1.20 s |
| 2 | 13.6 (6.8) | 13.6 (6.8) | 13.4 (6.7) | 13.7 (6.9) | 0.79-1.78 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 1.007 | 0.0 |  | 157.24 | 12 |
| 2 | 1.007 | 0.01 | 8% | 148.42 | 25 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 6.4 (6.4) | 6.4 (6.4) | 6.5 (6.5) | 6.4 (6.4) | 0.52-1.18 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 1.007 | 0.0 |  | 156.64 | 13 |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 27%; total = 6144.00M  us |
| turns | pass: resumed == again: True; cold (after a restart): True; cached 4513 of 4597; ttft resumed 0.626s, cold 7.541s |
| memory-busy | measured: mac: System-wide memory free percentage: 25%; total = 6144.00M  us |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-11-06 04:51 | speed | done | 6.4 |  |  |  |
| 2026-11-05 02:52 | speed | done | 5.0 |  |  |  |
| 2026-11-04 16:37 | quick | running | 6.5 |  |  |  |

## ricursiveAI Ripple-65B-Preview-NVFP4 (NVFP4 MLPs, bf16 attention) + DFlash2 drafter on 1x Apple M5 Ultra (256 GB unified), macOS

Target `ripple-65b-nvfp4-dflash2-m5`: ricursiveAI Ripple-65B-Preview-NVFP4 + its DFlash2 drafter (bf16), TensorFold native Metal on one M5 Ultra. Engine: TensorFold native, Metal; served as `ripple`. Weights: NVFP4 MLPs + BF16 attn, 64.8B params, 53.3 GiB weights (53.29 GiB NVFP4 model + 7.52 GiB DFlash2 drafter). Recipe: [github.com/cantkow/ripple-65b-nvfp4-m5-ultra](https://github.com/cantkow/ripple-65b-nvfp4-m5-ultra). Latest: run `20261110-104937-structured` (2026-11-10 10:49, plan structured, done).

Serving: engine_commit `25d92c5e5`; binary_sha256 `779ab73c9981a7ed6188feee9fbf45dd72b78fa3897b813304869ca6ffd8167e`; served_model `{"object": "list", "data": [{"id": "ripple", "object": "model", "created": 1794329377, "ow`; chip `Apple M5 Ultra; 274877906944`; suite_commit `b3b0ef38b8bc`

### checks

| check | result |
|---|---|
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-11-10 10:49 | structured | done |  |  |  |  |
| 2026-11-06 04:31 | speed | done | 26.3 |  |  |  |
| 2026-11-06 04:04 | quick | done | 29.1 |  |  | 109/114 |
| 2026-11-06 03:30 | streams7 | done | 27.3 |  |  |  |
| 2026-11-05 19:09 | speed | done | 27.5 |  |  |  |
| 2026-11-05 17:58 | speed | contended (another job held ~12 cores; rerun 20261105-190943-speed) | 22.8 |  |  |  |
| 2026-11-05 17:31 | quick | done | 27.3 |  |  | 109/114 |
| 2026-11-05 07:41 | speed | done | 27.5 |  |  |  |
| 2026-11-05 07:01 | quick | done | 16.7 |  |  | 109/114 |
| 2026-11-05 05:37 | speed | done | 27.6 |  |  |  |
| 2026-11-05 05:34 | structured | done |  |  |  |  |
| 2026-11-05 05:10 | quick | done | 25.3 |  |  | 109/114 |

## ricursiveAI Ripple-65B-Preview-NVFP4 (NVFP4 MLPs, bf16 attention) on 1x Apple M5 Ultra (256 GB unified), macOS

Target `ripple-65b-nvfp4-m5`: ricursiveAI Ripple-65B-Preview-NVFP4 (MLPs NVFP4, attention bf16; activations bf16), TensorFold native Metal on one M5 Ultra. Engine: TensorFold native, Metal; served as `ripple`. Weights: NVFP4 MLPs + BF16 attn, 64.8B params, 53.3 GiB weights. Recipe: [github.com/cantkow/ripple-65b-nvfp4-m5-ultra](https://github.com/cantkow/ripple-65b-nvfp4-m5-ultra). Latest: run `20261106-113054-structured` (2026-11-06 11:30, plan structured, done).

Serving: engine_commit `630f1fc4f`; binary_sha256 `6b1b9effeda7340e68e54acb0662e7db8f3825208ced316c1e4644233d6950df`; served_model `{"object": "list", "data": [{"id": "ripple", "object": "model", "created": 1793986254, "ow`; chip `Apple M5 Ultra; 274877906944`; suite_commit `21db9b23f7be`

### checks

| check | result |
|---|---|
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-11-06 11:30 | structured | done |  |  |  |  |
| 2026-11-06 04:39 | speed | done | 10.1 |  |  |  |
| 2026-11-06 03:10 | streams7 | done | 10.2 |  |  |  |
| 2026-11-05 08:06 | speed | done | 10.2 |  |  |  |
| 2026-11-05 07:55 | speed | done | 10.2 |  |  |  |
| 2026-11-05 05:02 | structured | done |  |  |  |  |
| 2026-11-05 00:17 | structured | done |  |  |  |  |
| 2026-11-04 23:29 | quick | done | 10.1 |  |  | 109/114 |
| 2026-11-04 21:23 | quick | done | 10.2 |  |  | 109/114 |
| 2026-11-04 20:25 | speed | done | 10.1 |  |  |  |
| 2026-11-04 19:42 | quick | done | 10.2 |  |  | 109/114 |

## Spark-X2.6-4B, MLX 8-bit on 1x NVIDIA RTX 4090 (24 GB), Windows

Target `spark-x26-4b-4090`: Spark-X2.6-4B MLX 8-bit, TensorFold native CUDA (spark2_5) on one RTX 4090, Windows (32768-token window, 4 streams). Engine: TensorFold native, CUDA; served as `spark`. Weights: MLX 8-bit, 4.1B params, 4.1 GiB weights. Latest: run `20261025-041904-full` (2026-10-25 04:19, plan full, done).

Serving: engine_commit `9d352b66`; binary_sha256 `978f64996b777498553acd0672b167a0730b20c0b46635ac0ceb88ede4ed0b7f`; served_model `{"object": "list", "data": [{"id": "spark", "object": "model", "created": 1792919956, "own`; gpu `NVIDIA GeForce RTX 4090, 616.56`; suite_commit `e91d8816c7e8`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 145.9 (145.9) | 144.0 (144.0) | 147.3 (147.3) | 146.3 (146.3) | 0.03-0.05 s |
| 4 | 547.6 (137.0) | 547.0 (136.8) | 551.8 (137.5) | 550.1 (137.6) | 0.07-0.07 s |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 145.5 (145.5) | 143.8 (143.8) | 147.2 (147.2) | 146.1 (146.1) | 0.04-0.05 s |

### suite

| check | passed |
|---|---:|
| drafts | 12/12 |
| concurrent | 12/12 |
| streaming | 4/4 |
| multiturn | 8/8 |
| stop | 3/3 |
| thinking | 10/10 |
| copy | 2/2 |
| max-tokens | 3/3 |
| tools | 53/60 |
| json | 30/30 |
| ifeval | 117/150 |
| gsm8k | 232/250 |
| mgsm | 175/240 |
| mmlu | 257/342 |
| humaneval | 0/0 |
| repetition | 7/8 |
| long-context | 16/16 |
| vision | 0/12 |
| soak | 60/60 |
| snapshot | 12/12 |

### checks

| check | result |
|---|---|
| memory-idle | measured: gpu: 10674 MiB, 24564 MiB |
| tools | pass: 1/1 tool cases right; not tested (features.structured = false): required, named, named/thinking, named/stream |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | pass: resumed == again: True; cold (after a restart): True; cached 5568 of 5630; ttft resumed 0.383s, cold 0.885s |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-10-25 04:19 | full | done | 144.0 |  |  | 1013/1234 |
| 2026-10-25 04:00 | full | done | 144.2 |  |  | 997/1218 |

## Spark-X2.6-4B, MLX 8-bit on 1x NVIDIA RTX 5090 (32 GB)

Target `spark-x26-4b-5090`: Spark-X2.6-4B MLX 8-bit, TensorFold native CUDA (main), one RTX 5090, 32k window, 4 streams, no drafter. Engine: TensorFold native, CUDA (main); served as `spark`. Weights: MLX 8-bit, 4.1B params, 4.1 GiB weights. Latest: run `20261026-044629-streams` (2026-10-26 04:46, plan streams, done).

Serving: engine_commit `31a864f13`; model `ca74508b40984452`; suite_commit `49a346d8899c`

### ruler-streams

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 199.1 (199.1) | 190.9 (190.9) | 202.7 (202.7) | 203.7 (203.7) | 0.03-0.03 s |
| 2 | 375.0 (187.5) | 376.5 (188.2) | 376.0 (188.0) | 389.1 (194.5) | 0.04-0.04 s |
| 4 | 716.4 (178.9) | 708.9 (178.9) | 725.8 (182.7) | 728.9 (182.2) | 0.06-0.06 s |

### suite-together

| check | passed |
|---|---:|
| concurrent | 12/12 |
| drafts | 12/12 |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-10-26 04:46 | streams | done | 190.9 |  |  | 24/24 |
| 2026-10-26 04:45 | exact | done |  |  |  | 12/12 |
| 2026-10-26 04:42 | speed | done | 191.2 |  |  |  |

## Spark-X2.6-4B, MLX 8-bit on 1x Apple M5 Ultra (256 GB unified), macOS

Target `spark-x26-4b-8bit-m5`: Spark-X2.6-4B MLX affine 8-bit (a lossy conversion of the release), TensorFold native Metal (spark2_5) on one M5 Ultra (262144-token window, 4 streams). Engine: TensorFold native, Metal; served as `spark`. Weights: MLX 8-bit, 4.1B params, 4.1 GiB weights (MLX affine 8-bit conversion of 4.1B checkpoint). Recipe: [github.com/cantkow/spark-x26-4b-bf16-m5-ultra](https://github.com/cantkow/spark-x26-4b-bf16-m5-ultra). Latest: run `20261030-102337-mlx-speed` (2026-10-30 10:23, plan mlx-speed, done).

Serving: engine_commit `abf822585`; binary_sha256 `e247c861a8095bc38f326a3741ee88854b32e3ec23235a1e6bb4fb08bb75276e`; served_model `{"object": "list", "data": [{"id": "spark", "object": "model", "created": 1793373817, "own`; chip `Apple M5 Ultra; 274877906944`; suite_commit `21db9b23f7be`

### ruler-streams

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 165.8 (165.8) | 165.9 (165.9) | 165.9 (165.9) | 165.7 (165.7) | 0.04-0.06 s |
| 2 | 261.7 (130.9) | 259.2 (129.6) | 267.9 (133.9) | 263.3 (131.6) | 0.05-0.08 s |
| 4 | 366.5 (91.2) | 353.4 (88.4) | 368.0 (92.1) | 362.5 (90.2) | 0.09-0.13 s |

Engine rounds (ruler-streams):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 1.005 | 0.0 |  | 6.06 | 13 |
| 2 | 1.01 | 0.034 | 15% | 7.68 | 25 |
| 4 | 1.008 | 0.021 | 15% | 11.13 | 50 |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 89%; total = 3072.00M  us |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-10-30 10:23 | mlx-speed | done | 165.9 |  |  |  |
| 2026-10-30 10:20 | speed | done | 166.3 |  |  |  |
| 2026-10-30 10:17 | quick | done | 165.6 |  |  | 114/114 |
| 2026-10-25 18:00 | mlx-speed | done | 167.0 |  |  |  |
| 2026-10-25 17:57 | speed | done | 166.6 |  |  |  |
| 2026-10-25 17:54 | quick | done | 167.7 |  |  | 114/114 |

## Spark-X2.6-4B, bf16 on 1x Apple M5 Ultra (256 GB unified), macOS

Target `spark-x26-4b-m5`: Spark-X2.6-4B bf16 as released, TensorFold native Metal (spark2_5) on one M5 Ultra (262144-token window, 4 streams). Engine: TensorFold native, Metal; served as `spark`. Weights: BF16 (Official), 4.1B params, 7.66 GiB weights. Recipe: [github.com/cantkow/spark-x26-4b-bf16-m5-ultra](https://github.com/cantkow/spark-x26-4b-bf16-m5-ultra). Latest: run `20261030-101524-mlx-speed` (2026-10-30 10:15, plan mlx-speed, done).

Serving: engine_commit `abf822585`; binary_sha256 `e247c861a8095bc38f326a3741ee88854b32e3ec23235a1e6bb4fb08bb75276e`; served_model `{"object": "list", "data": [{"id": "spark", "object": "model", "created": 1793373324, "own`; chip `Apple M5 Ultra; 274877906944`; suite_commit `21db9b23f7be`

### ruler-streams

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 105.6 (105.6) | 104.7 (104.7) | 104.6 (104.6) | 105.0 (105.0) | 0.06-0.07 s |
| 2 | 186.8 (93.4) | 176.4 (88.2) | 186.9 (93.4) | 183.7 (91.9) | 0.08-0.10 s |
| 4 | 317.9 (79.9) | 293.6 (73.3) | 320.5 (80.5) | 313.5 (78.2) | 0.13-0.17 s |

Engine rounds (ruler-streams):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 1.005 | 0.0 |  | 9.57 | 13 |
| 2 | 1.009 | 0.032 | 15% | 11.0 | 25 |
| 4 | 1.008 | 0.024 | 12% | 12.93 | 50 |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 88%; total = 4096.00M  us |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-10-30 10:15 | mlx-speed | done | 104.7 |  |  |  |
| 2026-10-30 10:06 | speed | done | 104.6 |  |  |  |
| 2026-10-30 10:00 | quick | done | 105.1 |  |  | 113/114 |
| 2026-10-25 17:21 | quick | done | 106.1 |  |  | 113/114 |
| 2026-10-25 17:04 | mlx-speed | done | 105.3 |  |  |  |
| 2026-10-25 16:22 | speed | done | 106.0 |  |  |  |
| 2026-10-25 16:16 | quick | done | 106.1 |  |  | 113/114 |
| 2026-10-25 15:41 | speed | done | 165.9 |  |  |  |
| 2026-10-25 15:36 | quick | done | 166.5 |  |  | 114/114 |
| 2026-10-25 15:00 | speed | done | 165.9 |  |  |  |
| 2026-10-25 14:55 | quick | done | 166.8 |  |  | 114/114 |

## Step-5-Preview, MLX 2-bit experts (8-bit rest) + MTP on 1x Apple M5 Ultra (256 GB unified), macOS

Target `step5-m5`: Step-5-Preview 2-bit (experts 2/128, rest 8/64, MTP, images), TensorFold native Metal on one M5 Ultra. Engine: TensorFold native, Metal; served as `step5-preview`. Weights: MLX 2-bit experts + 8-bit rest, 604B params, 167.0 GiB weights. Latest: run `20261016-102144-pr903-final` (2026-10-16 10:21, plan pr903-final, done).

Serving: engine_commit `e2bb58db`; binary_sha256 `61059a383f74fd363f17527526fdc7de028fe624d40e59e3238d20e4925bfef5`; served_model `{"object": "list", "data": [{"id": "step5-preview", "object": "model", "created": 17921641`; chip `Apple M5 Ultra; 274877906944`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 38.5 (38.5) | 50.4 (50.4) | 40.5 (40.5) | 47.9 (47.9) | 0.24-0.28 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.381 | 2.072 | 67% | 53.72 | 12 |

### suite

| check | passed |
|---|---:|
| vision | 12/12 |
| drafts | 12/12 |
| concurrent | 12/12 |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 27%; total = 4096.00M  us |
| turns | pass: resumed == again == cold: True; cached 4514 of 4618; ttft resumed 0.353s, cold 3.21s |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-10-16 10:21 | pr903-final | done | 50.4 |  |  | 36/36 |
| 2026-10-16 09:23 | pr903 | done | 50.4 |  |  | 156/156 |
| 2026-10-15 19:44 | one-stream | done | 50.9 |  |  | 220/232 |
| 2026-10-15 19:28 | quick | done | 50.5 |  |  | 114/114 |
| 2026-10-15 18:52 | quick | done | 50.6 |  |  | 114/114 |
| 2026-10-15 13:43 | one-stream | done | 50.6 |  |  | 220/232 |
| 2026-10-15 12:43 | quick | done | 50.6 |  |  |  |

## Unlimited-OCR-2, bf16 on 1x NVIDIA RTX 4080 SUPER (16 GB), Windows 11

Target `unlimited-ocr-2-4080`: Unlimited-OCR-2 bf16 as released, TensorFold native CUDA (unlimited-ocr) on one RTX 4080 SUPER (98304-token window, one stream). Engine: TensorFold native, CUDA; served as `Unlimited-OCR-2`. Weights: BF16 (Official), 3.3B params, 6.23 GiB weights. Recipe: [github.com/cantkow/unlimited-ocr-2-rtx-4080](https://github.com/cantkow/unlimited-ocr-2-rtx-4080). Latest: run `20261103-180047-ocr` (2026-11-03 18:00, plan ocr, done).

Serving: engine_commit `5be83bba7`; binary_sha256 `ca344b3798d371d3540258b1a9505ac13dbfa4dd14c771cd0c1c4829360c4d02`; served_model `{"object": "list", "data": [{"id": "Unlimited-OCR-2", "object": "model", "created": 179375`; gpu `NVIDIA GeForce RTX 4080 SUPER, 610.88, 16376 MiB`

### checks

| check | result |
|---|---|
| memory-idle | measured: gpu: 15016 MiB, 16376 MiB |
| ocr | pass: 6/6 cases answered; decode 241-244 tok/s, first token 0.36-1.73 s; 2 at once 157-233 tok/s in all; vs reference: identical 3/6, similarity 0.9965-1.0000, text without boxes identical 5/6, box coords moved 13/284 (at most 5) |
| memory-after | measured: gpu: 15022 MiB, 16376 MiB |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-11-03 18:00 | ocr | done |  |  |  |  |
| 2026-11-03 17:29 | ocr | done |  |  |  |  |

## Unlimited-OCR-2, bf16 on 1x NVIDIA RTX 5090 (32 GB), Linux

Target `unlimited-ocr-2-5090`: Unlimited-OCR-2 bf16 as released, TensorFold native CUDA (unlimited-ocr) on one RTX 5090 (131072-token window, one stream). Engine: TensorFold native, CUDA; served as `Unlimited-OCR-2`. Weights: BF16 (Official), 3.3B params, 6.23 GiB weights. Latest: run `20261117-211939-ocr-match` (2026-11-17 21:19, plan ocr-match, done).

Serving: engine_commit `9662fcdb2`; binary_sha256 `fa81a87fd06cdf83b83e295473db1b179ea77c399bd2fc9595cc6077890e6093`; served_model `{"object": "list", "data": [{"id": "Unlimited-OCR-2", "object": "model", "created": 179495`; gpu `NVIDIA GeForce RTX 5090, 615.71.09, 32607 MiB`

### checks

| check | result |
|---|---|
| memory-idle | measured: gpu: 19769 MiB, 32607 MiB |
| ocr | pass: 7/7 cases answered; decode 507-518 tok/s, first token 0.26-10.37 s; vs reference: identical 1/6, similarity 0.9941-1.0000, text without boxes identical 5/6, box coords moved 30/284 (at most 3) |
| memory-after | measured: gpu: 19775 MiB, 32607 MiB |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-11-17 21:19 | ocr-match | done |  |  |  |  |
| 2026-11-17 21:16 | ocr | done |  |  |  |  |
| 2026-11-06 10:17 | ocr-match | done |  |  |  |  |
| 2026-11-06 10:15 | ocr | done |  |  |  |  |
| 2026-11-06 09:01 | ocr-match | done |  |  |  |  |
| 2026-11-06 08:59 | ocr | done |  |  |  |  |
| 2026-11-06 07:45 | ocr-match | done |  |  |  |  |
| 2026-11-06 06:06 | ocr | done |  |  |  |  |
| 2026-11-05 00:28 | ocr-match | done |  |  |  |  |
| 2026-11-05 00:21 | ocr-match | done |  |  |  |  |
| 2026-11-04 18:38 | ocr-match | done |  |  |  |  |
| 2026-11-04 16:28 | ocr-match | done |  |  |  |  |
| 2026-11-04 15:43 | ocr-match | done |  |  |  |  |
| 2026-11-04 10:51 | ocr-match | done |  |  |  |  |
| 2026-11-04 00:18 | ocr | done |  |  |  |  |
| 2026-11-03 23:56 | ocr | done |  |  |  |  |

## Unlimited-OCR-2, bf16 on 1x NVIDIA GB10 (DGX Spark class, 128 GB unified)

Target `unlimited-ocr-2-gb10`: Unlimited-OCR-2 bf16 as released, TensorFold native CUDA (unlimited-ocr) on one GB10 (131072-token window, one stream). Engine: TensorFold native, CUDA; served as `Unlimited-OCR-2`. Weights: BF16 (Official), 3.3B params, 6.23 GiB weights. Recipe: [github.com/cantkow/unlimited-ocr-2-gb10](https://github.com/cantkow/unlimited-ocr-2-gb10). Latest: run `20261104-220009-ocr-match` (2026-11-04 22:00, plan ocr-match, done).

Serving: engine_commit `e1e345a25`; binary_sha256 `6fba85d1e2683085d0dcacd0aac9cd55e148706a257495969c4b8d4b2274a07b`; served_model `{"object": "list", "data": [{"id": "Unlimited-OCR-2", "object": "model", "created": 179382`; gpu `NVIDIA GB10, 580.178.04`

### checks

| check | result |
|---|---|
| memory-idle | measured: server: 15375 MiB; system 98.2 GiB available |
| ocr | pass: 7/7 cases answered; decode 110-117 tok/s, first token 0.62-26.64 s; vs reference: identical 2/6, similarity 0.9960-1.0000, text without boxes identical 6/6, box coords moved 10/288 (at most 5) |
| memory-after | measured: server: 15377 MiB; system 98.0 GiB available |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-11-04 22:00 | ocr-match | done |  |  |  |  |
| 2026-11-04 01:33 | ocr-long | done |  |  |  |  |
| 2026-11-04 01:29 | ocr | done |  |  |  |  |
| 2026-11-04 00:45 | ocr-long | done |  |  |  |  |
| 2026-11-04 00:40 | ocr | done |  |  |  |  |

## Unlimited-OCR-2, bf16 on 1x Apple M5 Ultra (256 GB unified), macOS

Target `unlimited-ocr-2-m5`: Unlimited-OCR-2 bf16 as released, TensorFold native Metal (unlimited-ocr) on one M5 Ultra (131072-token window, one stream). Engine: TensorFold native, Metal; served as `Unlimited-OCR-2`. Weights: BF16 (Official), 3.3B params, 6.23 GiB weights. Recipe: [github.com/cantkow/unlimited-ocr-2-m5-ultra](https://github.com/cantkow/unlimited-ocr-2-m5-ultra). Latest: run `20261106-104202-ocr` (2026-11-06 10:42, plan ocr, done).

Serving: engine_commit `f7c686f36`; binary_sha256 `adf4f3c4bb9f45a1501bbf5d41b1bfc1821284d2cb5b7e484846840046c72313`; served_model `{"object": "list", "data": [{"id": "Unlimited-OCR-2", "object": "model", "created": 179398`; chip `Apple M5 Ultra; 274877906944`

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 88% |
| ocr | pass: 6/6 cases answered; decode 303-308 tok/s, first token 0.27-1.45 s; 2 at once 200-296 tok/s in all; vs reference: identical 1/6, similarity 0.9844-1.0000, text without boxes identical 3/6, box coords moved 102/284 (at most 824) |
| memory-after | measured: mac: System-wide memory free percentage: 83% |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-11-06 10:42 | ocr | done |  |  |  |  |
| 2026-11-06 10:18 | ocr | done |  |  |  |  |
| 2026-11-05 08:26 | ocr | done |  |  |  |  |
| 2026-11-05 06:51 | ocr | done |  |  |  |  |
| 2026-11-04 09:57 | ocr | done |  |  |  |  |
| 2026-11-04 09:39 | ocr-match | done |  |  |  |  |
| 2026-11-04 05:28 | ocr | done |  |  |  |  |
| 2026-11-04 05:07 | ocr | done |  |  |  |  |
| 2026-11-04 04:32 | ocr-match | done |  |  |  |  |
| 2026-11-03 22:37 | ocr | done |  |  |  |  |
| 2026-11-03 17:51 | ocr | done |  |  |  |  |
| 2026-11-03 17:17 | ocr | done |  |  |  |  |
| 2026-11-03 17:03 | ocr | done |  |  |  |  |
| 2026-11-03 16:40 | ocr | done |  |  |  |  |
| 2026-11-03 15:27 | ocr | done |  |  |  |  |
| 2026-11-03 15:19 | ocr | done |  |  |  |  |

## ZONOS3 Mini on 1x NVIDIA RTX 5090 (32 GB), Linux

Target `zonos3-mini-5090`: ZONOS3 Mini as released, fp32 arithmetic, TensorFold native CUDA (zonos3) on one RTX 5090 (text to speech, four requests at once). Engine: TensorFold native, CUDA; served as `zonos3-mini`. Weights: FP32 / BF16 (Official), 0.9B + codecs params, 30.4 GiB weights. Recipe: [github.com/cantkow/zonos3-mini-rtx-5090](https://github.com/cantkow/zonos3-mini-rtx-5090). Latest: run `20261118-183525-speech-concurrent` (2026-11-18 18:35, plan speech-concurrent, done).

Serving: engine_commit `0829d0907`; binary_sha256 `366b2bc0be5c19b28e01088e0a87c7769764f68a3e50de2229bd4b13ace75f21`; served_model `{"object": "list", "data": [{"id": "zonos3-mini", "object": "model", "created": 1795026925`; gpu `NVIDIA GeForce RTX 5090, 615.71.09, 32607 MiB`

### checks

| check | result |
|---|---|
| memory-idle | measured: gpu: 18786 MiB, 32607 MiB; engine: {"schema_version": 1, "context_window": 4096, "context_fitte |
| speech | pass: 6/6 cases spoken; 4.5-37.0 times real time (41.3 s of audio), streamed first byte 0.04-0.55 s; repeats identical 6/6, streamed identical 6/6; WER 0.000-0.200; 6 at once: statuses [200, 200, 200, 503, 200, 503]; at once: 18/18 equal to alone in 5 mixes, 12.9-60.6 times real time in total |
| memory-after | measured: gpu: 18798 MiB, 32607 MiB; engine: {"schema_version": 1, "context_window": 4096, "context_fitte |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-11-18 18:35 | speech-concurrent | done |  |  |  |  |
| 2026-11-18 18:34 | speech-controls | done |  |  |  |  |
| 2026-11-18 18:34 | speech | done |  |  |  |  |
| 2026-11-18 16:40 | speech-laci | done |  |  |  |  |
| 2026-11-18 16:40 | speech-steer | done |  |  |  |  |
| 2026-11-18 16:39 | speech-concurrent | done |  |  |  |  |
| 2026-11-18 16:38 | speech-controls | done |  |  |  |  |
| 2026-11-18 16:38 | speech-normalize | done |  |  |  |  |
| 2026-11-18 16:37 | speech | done |  |  |  |  |
| 2026-11-18 14:55 | speech-laci | done |  |  |  |  |
| 2026-11-18 14:55 | speech-steer | done |  |  |  |  |
| 2026-11-18 14:54 | speech-concurrent | done |  |  |  |  |
| 2026-11-18 14:53 | speech-controls | done |  |  |  |  |
| 2026-11-18 14:52 | speech-normalize | done |  |  |  |  |
| 2026-11-18 14:52 | speech | done |  |  |  |  |
| 2026-11-18 12:17 | speech-laci | done |  |  |  |  |
| 2026-11-18 12:16 | speech-steer | done |  |  |  |  |
| 2026-11-18 12:15 | speech-concurrent | done |  |  |  |  |
| 2026-11-18 12:15 | speech-controls | done |  |  |  |  |
| 2026-11-18 12:14 | speech-normalize | done |  |  |  |  |
| 2026-11-18 12:14 | speech | done |  |  |  |  |
| 2026-11-18 10:39 | speech-laci | done |  |  |  |  |
| 2026-11-18 10:38 | speech-steer | done |  |  |  |  |
| 2026-11-18 10:37 | speech-concurrent | done |  |  |  |  |
| 2026-11-18 10:36 | speech-controls | done |  |  |  |  |
| 2026-11-18 10:36 | speech-normalize | done |  |  |  |  |
| 2026-11-18 10:35 | speech | done |  |  |  |  |
| 2026-11-18 06:28 | speech-laci | done |  |  |  |  |
| 2026-11-18 06:27 | speech-steer | done |  |  |  |  |
| 2026-11-18 06:26 | speech-concurrent | done |  |  |  |  |
| 2026-11-18 06:25 | speech-controls | done |  |  |  |  |
| 2026-11-18 06:25 | speech-normalize | done |  |  |  |  |
| 2026-11-18 06:24 | speech | done |  |  |  |  |
| 2026-11-18 04:38 | speech-steer | done |  |  |  |  |
| 2026-11-18 04:37 | speech-concurrent | done |  |  |  |  |
| 2026-11-18 04:37 | speech-controls | done |  |  |  |  |
| 2026-11-18 04:36 | speech-normalize | done |  |  |  |  |
| 2026-11-18 04:35 | speech | done |  |  |  |  |
| 2026-11-18 02:53 | speech-concurrent | done |  |  |  |  |
| 2026-11-18 02:53 | speech-controls | done |  |  |  |  |
| 2026-11-18 02:53 | speech-normalize | done |  |  |  |  |
| 2026-11-18 02:52 | speech | done |  |  |  |  |
| 2026-11-18 00:36 | speech | done |  |  |  |  |
| 2026-11-18 00:35 | speech-concurrent | done |  |  |  |  |
| 2026-11-18 00:34 | speech-controls | done |  |  |  |  |
| 2026-11-18 00:34 | speech-normalize | done |  |  |  |  |
| 2026-11-17 23:34 | speech | done |  |  |  |  |
| 2026-11-17 23:33 | speech-concurrent | done |  |  |  |  |
| 2026-11-17 23:32 | speech-controls | done |  |  |  |  |
| 2026-11-17 23:32 | speech-normalize | done |  |  |  |  |
| 2026-11-17 22:54 | speech | done |  |  |  |  |
| 2026-11-17 22:53 | speech-controls | done |  |  |  |  |
| 2026-11-17 22:52 | speech-normalize | done |  |  |  |  |
| 2026-11-17 22:11 | speech | done |  |  |  |  |
| 2026-11-17 22:11 | speech-normalize | done |  |  |  |  |
| 2026-11-17 22:10 | speech | done |  |  |  |  |
| 2026-11-17 19:41 | speech | done |  |  |  |  |
| 2026-11-17 18:13 | speech | done |  |  |  |  |
| 2026-11-17 18:03 | speech | done |  |  |  |  |

## ZONOS3 Mini on 1x Apple M5 Ultra (256 GB), macOS

Target `zonos3-mini-m5`: ZONOS3 Mini as released, fp32 arithmetic, TensorFold native Metal (zonos3) on one M5 Ultra (text to speech, four requests at once). Engine: TensorFold native, Metal; served as `zonos3-mini`. Weights: FP32 / BF16 (Official), 0.9B + codecs params, 30.4 GiB weights. Recipe: [github.com/cantkow/zonos3-mini-m5-ultra](https://github.com/cantkow/zonos3-mini-m5-ultra). Latest: run `20261119-162845-speech-laci` (2026-11-19 16:28, plan speech-laci, done).

Serving: engine_commit `ef38d3707`; binary_sha256 `5fa056fab0985183e9161d80706e3d7ed39c55f766fca5fe40bb14d47cac5c39`; served_model `{"object": "list", "data": [{"id": "zonos3-mini", "object": "model", "created": 1795127339`; chip `Apple M5 Ultra; 274877906944; 27.2`

### checks

| check | result |
|---|---|
| speech | pass: 9/9 cases spoken; 9.0-18.4 times real time (42.4 s of audio), streamed first byte 0.03-0.38 s; repeats identical 9/9, streamed identical 9/9; same audio 4/4; refusals 10/10 |

### history

| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |
|---|---|---|---:|---:|---:|---|
| 2026-11-19 16:28 | speech-laci | done |  |  |  |  |
| 2026-11-19 16:28 | speech-steer | done |  |  |  |  |
| 2026-11-19 16:27 | speech-concurrent | done |  |  |  |  |
| 2026-11-19 16:26 | speech-controls | done |  |  |  |  |
| 2026-11-19 16:26 | speech-normalize | done |  |  |  |  |
| 2026-11-19 16:25 | speech | done |  |  |  |  |
| 2026-11-17 15:53 | speech | done |  |  |  |  |
| 2026-11-17 13:45 | speech | done |  |  |  |  |
| 2026-11-17 13:19 | speech | done |  |  |  |  |

## Served earlier, numbers in their READMEs only

These recipes predate the ruler's JSON, so their measurements are not in the ledger; their READMEs hold them.

| model | hardware | engine | recipe |
|---|---|---|---|
| Qwen3.8-Flash-Next, turboderp EXL3 4.05 bpw | 2x NVIDIA DGX Spark (GB10), TP=2 | TensorFold 0.6.6 (Python) with an EXL3 patch | github.com/BobClawblaw/qwen38-flashnext-exl3-2x-dgx-sparks |
| Qwen3.8-Flash-Next (TensorFold 0.6.6 recipe) | 2x NVIDIA DGX Spark (GB10), TP=2 | TensorFold 0.6.6 (Python) | github.com/BobClawblaw/qwen38-flashnext-tensorfold-2x-dgx-sparks |

## Step-5-Preview on one M5 Ultra, final build: measured outside the harness

TensorFold native Metal, branch `step5-native` at engine `6e791da6`: 2,048-row prompt chunks, the prompt cache and the
idle keepalive's kernel tick. Greedy unless said; served with `--parallel 2 --vision` at the default context (227,025).

| what | measured |
|---|---|
| prompt, 4k / 8k / 16k / 32k tokens | 868 / 863 / 840 / 800 tok/s (a 4k prompt right after a pause was 580 before the keepalive fix) |
| 212k-token chat question, one record's code of 10,500 | 2 of 3 right (records 3,000 and 9,800; missed 777), 376 s each, at least 19% of memory free |
| 129k-token chat question | 2 of 2 right (records 777 and 5,000), about 200 s each |
| MTP drafts against `"draft": false`, 200-400-token replies timed with their prompt | identical; code 25.8 to 41.2 tok/s, prose 27.0 to 36.6, math 26.9 to 48.8 |
| prompt cache, an 11.6k-token chat sent again, then two more turns | 15.3 s fresh, 1.8 s again, turns resumed at 11,601; replies identical to `--prompt-cache-gib 0` |
| prompt cache, images (1200 x 800 PNG, 688 tokens) | resent in 2.15 s instead of 3.8 s; replies identical to the cache off |
| a kept state that cannot sit beside its stream (2.4 GiB cache budget) | dropped before the pass; the prompt read again with the same reply |
| a 1-token reply after 2 / 6 / 30 / 120 s idle | 0.17 / 0.18 / 0.18 / 0.19 s (about 3 s before the kernel tick and residency set) |
| two 18k/31k-token chats at once | both right |

## Step-5-Preview on one M5 Ultra, first build (512-row chunks): measured outside the harness

TensorFold native Metal, branch `step5-native` (engine `5ad7660c`, images `aa221b11`), MLX 2-bit experts with the rest
8-bit, greedy, one stream. The harness's `step5-m5` runs hold the ruler and the suite; these are the rest.

| what | measured |
|---|---|
| prompt, 4k / 8k / 16k / 32k tokens | 690 / 668 / 647 / 622 tok/s (the sparse indexer caps each row's keys past 4k) |
| 131,016-token chat question about its first page | answered exactly, 264 s end to end, at least 23% of memory free |
| decode without drafts, 20 / 600 / 4,200 / 32,768 tokens of context | 29.6 / 21.9 / 14.7 / 14.5 tok/s |
| MTP drafts against `"draft": false` (replies token-identical) | code 25.7 to 44.6 tok/s (70% accepted), prose 26.4 to 34.8 (56%), math 26.2 to 46.0 (75%) |
| an image, 1200 x 800 PNG (six 504-px crops and the overview, 692 prompt tokens) | 2.1 s to a 4-token answer |
| an image, 600 x 400 PNG (overview only, 193 prompt tokens) | 0.7 s |

## DeepSeek-V4.1-Flash on one M5 Ultra: which checkpoint each run served

The `deepseek-v41-m5` runs from `20261017-145733` to `20261019-090829` served the public pack,
`BobClawblaw/DeepSeek-V4.1-Flash-1017-TensorFold-e2e3-p4-h8`. Every run from `20261020-042547` on served a local
modified checkpoint instead (not published; the same formats and shapes, with some attention weights changed). Its
`checkpoint` identity reads the same as the public pack's because the probe read `recipe.toml`, not the folder the
server loaded, and the modified folder keeps the base's `config.json` and index. Prompt speed has the same shapes and
formats on both; decode (draft acceptance) and quality are the modified checkpoint's and were not measured on the
public pack.

