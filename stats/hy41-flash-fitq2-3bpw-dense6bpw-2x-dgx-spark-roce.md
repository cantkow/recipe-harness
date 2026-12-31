# Hy4.1-flash FITQ 2.0 3.0bpw dense6 (fq3 + DFly2.1) on 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), TP=2 over dual-rail 200 GbE RoCE RDMA, Ubuntu Linux

Target `hy41-flash-fitq2-3bpw-dense6bpw-2x-dgx-spark-roce`: tencent/Hy4.1-flash FITQ 2.0 fq3 (3.0 bpw routed experts, 6-bit MLX affine backbone g64 packed to SM12.1 FP8G + 6-bit Engram g32 resident RAM + 5L DFly2.1 drafter + 27L BF16 SigLIP2 ViT, from official BF16 rev e08355106a42), TensorFold native CUDA SM12.1 (TP=2 dual-rail 200 GbE RoCE RDMA, --context 131072 --parallel 1 --vision) on 2x NVIDIA DGX Spark (GB10, 128 GB unified each). Engine: TensorFold native, CUDA SM12.1 (hy4_flash FITQ 2.0 fq3 expert-parallel + 6-bit affine->FP8G backbone + 6-bit Engram resident RAM + DFly2.1 + TP=2 dual-rail RoCE RDMA + vision). Weights: FITQ 2.0 3.0bpw + 6-bit dense, 220.3B params. Recipe: [github.com/cantkow/hy41-flash-fitq2-3bpw-2x-dgx-sparks](https://github.com/cantkow/hy41-flash-fitq2-3bpw-2x-dgx-sparks). Rendered from `stats/hy41-flash-fitq2-3bpw-dense6bpw-2x-dgx-spark-roce.json` (2 runs); aggregate tok/s, total (a stream).

## 2026-12-30 00:02: run `20261230-000251-logic`

Plan logic, done; served as `Hy4.1-flash-FITQ2-3.0bpw-dense6bpw`.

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

