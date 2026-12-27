# Hy4.1-flash Official Weights (BF16) on 4x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), TP=4 over dual-rail 200 GbE RoCE RDMA, Ubuntu Linux

Target `hy41-flash-bf16-4x-dgx-spark-roce`: tencent/Hy4.1-flash Official Weights (verbatim lossless BF16, revision e08355106a42, 220.26B total, 42L hybrid sliding/sparse MLA + LatentMoE 512E top-16 + 4x BF16 Engram O_DIRECT + 27L SigLIP2 ViT), TensorFold native CUDA SM12.1 (TP=4 dual-rail 200 GbE RoCE RDMA, --context 131072 --parallel 1 --vision) on 4x NVIDIA DGX Spark (GB10, 128 GB unified each). Engine: TensorFold native, CUDA SM12.1 (hy4_flash lossless BF16 + grouped BF16 experts + O_DIRECT Engram + TP=4 dual-rail RoCE RDMA + vision). Rendered from `stats/hy41-flash-bf16-4x-dgx-spark-roce.json` (1 runs); aggregate tok/s, total (a stream).

## 2026-12-27 20:24: run `20261227-202419-logic`

Plan logic, done; served as `Hy4.1-flash`.

Serving: engine_commit `25f2142880`; binary_sha256 `8e0eb9dd19fb6ccde6fe3f3d79be057a3304640ed1a0741ecf3c2ac601957214`; served_model `{"object": "list", "data": [{"id": "Hy4.1-flash", "object": "model", "created": 1798403059`; checkpoint `tencent/Hy4.1-flash@e08355106a4203e212bc512c809912a28d2509ff (official lossless BF16)`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`; gpu_rank2 `NVIDIA GB10, 580.196.07`; gpu_rank3 `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 50/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 23.5 | 16384 | 680.5 | 0.0 | 28.96 | - |
| thinking on | 10/10 (100.0%) | 24.0 | 50176 | 762.7 | 2287.4 | 31.72 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 20.8 | 55.8 | 2.69 | - |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2287 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 50/57 (87.7%, 57 subj x 1); 0 errors, 0 cut, 20.6 tok/s (358s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 24.2 tok/s (502s) |
| prefill | pass: 4680 tokens 255.0 tok/s (18.351 s), 18656 tokens 1134.7 tok/s (16.441 s), 37209 tokens 1305.1 tok/s (28.51 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21513 tokens; turn1 11748 tok @ 302.6 tok/s (38.823s), warm cache 0.0% (avg ttft 14.13s), 119.0 s |
| structured | pass: 18/18 obey; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 20.8 tok/s |

