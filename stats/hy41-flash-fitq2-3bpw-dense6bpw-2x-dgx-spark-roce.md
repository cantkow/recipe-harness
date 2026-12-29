# Hy4.1-flash FITQ 2.0 3.0bpw dense6 (fq3) on 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), TP=2 over dual-rail 200 GbE RoCE RDMA, Ubuntu Linux

Target `hy41-flash-fitq2-3bpw-dense6bpw-2x-dgx-spark-roce`: tencent/Hy4.1-flash FITQ 2.0 fq3 (3.0 bpw routed experts, 6-bit MLX affine backbone g64 packed to SM12.1 FP8G + 6-bit Engram g32 resident RAM + 27L BF16 SigLIP2 ViT, from official BF16 rev e08355106a42), TensorFold native CUDA SM12.1 (TP=2 dual-rail 200 GbE RoCE RDMA, --context 131072 --parallel 1 --vision) on 2x NVIDIA DGX Spark (GB10, 128 GB unified each). Engine: TensorFold native, CUDA SM12.1 (hy4_flash FITQ 2.0 fq3 expert-parallel + 6-bit affine->FP8G backbone + 6-bit Engram resident RAM + TP=2 dual-rail RoCE RDMA + vision). Rendered from `stats/hy41-flash-fitq2-3bpw-dense6bpw-2x-dgx-spark-roce.json` (1 runs); aggregate tok/s, total (a stream).

## 2026-12-29 15:30: run `20261229-153001-logic`

Plan logic, done; served as `Hy4.1-flash-FITQ2-3.0bpw-dense6bpw`.

Serving: engine_commit `25f2142880`; binary_sha256 `b37055d35a0cd132f5b90879c4c7cf06dc44570785395acb7c7181fe8114caac`; served_model `{"object": "list", "data": [{"id": "Hy4.1-flash-FITQ2-3.0bpw-dense6bpw", "object": "model"`; checkpoint `Hy4.1-flash-FITQ2-3.0bpw-dense6bpw (3.0bpw fq3 experts + 6-bit MLX affine backbone from te`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 49/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 8/10 (80.0%) | 28.0 | 16384 | 668.3 | 0.0 | 23.83 | river-capacity, adversarial-pigeonhole |
| thinking on | 10/10 (100.0%) | 28.8 | 50176 | 761.8 | 2304.4 | 26.46 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 23.4 | 73.8 | 3.15 | - |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 8/10 right (missed: river-capacity, adversarial-pigeonhole); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2304 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 49/57 (86.0%, 57 subj x 1); 0 errors, 0 cut, 26.3 tok/s (262s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 26.7 tok/s (429s) |
| prefill | pass: 4679 tokens 358.7 tok/s (13.045 s), 18659 tokens 334.7 tok/s (55.753 s), 37238 tokens 345.7 tok/s (107.71 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21551 tokens; turn1 11763 tok @ 288.0 tok/s (40.841s), warm cache 0.0% (avg ttft 48.18s), 289.7 s |
| structured | pass: 18/18 obey; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 23.4 tok/s |

