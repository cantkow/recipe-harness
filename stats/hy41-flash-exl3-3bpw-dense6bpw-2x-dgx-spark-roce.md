# Hy4.1-flash EXL3 3.0bpw dense6 (mul1 + DFly2.1) on 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), TP=2 over dual-rail 200 GbE RoCE RDMA, Ubuntu Linux

Target `hy41-flash-exl3-3bpw-dense6bpw-2x-dgx-spark-roce`: tencent/Hy4.1-flash EXL3 mul1 (3.0 bpw routed experts, 6-bit MLX affine backbone g64 packed to SM12.1 FP8G + 6-bit Engram g32 resident RAM + 5L DFly2.1 drafter + 27L BF16 SigLIP2 ViT, from official BF16 rev e08355106a42), TensorFold native CUDA SM12.1 (TP=2 dual-rail 200 GbE RoCE RDMA, --context 131072 --parallel 1 --vision) on 2x NVIDIA DGX Spark (GB10, 128 GB unified each). Engine: TensorFold native, CUDA SM12.1 (hy4_flash EXL3 mul1 expert-parallel + 6-bit affine->FP8G backbone + 6-bit Engram resident RAM + DFly2.1 + TP=2 dual-rail RoCE RDMA + vision). Weights: EXL3 3.0bpw + 6-bit dense, 220.3B params. Recipe: [github.com/cantkow/hy41-flash-exl3-3bpw-2x-dgx-sparks](https://github.com/cantkow/hy41-flash-exl3-3bpw-2x-dgx-sparks). Rendered from `stats/hy41-flash-exl3-3bpw-dense6bpw-2x-dgx-spark-roce.json` (2 runs); aggregate tok/s, total (a stream).

## 2026-12-29 23:41: run `20261229-234136-logic`

Plan logic, done; served as `Hy4.1-flash-EXL3-3.0bpw-dense6bpw`.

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

## 2026-12-29 14:53: run `20261229-145314-logic`

Plan logic, done; served as `Hy4.1-flash-EXL3-3.0bpw-dense6bpw`.

Serving: engine_commit `25f2142880`; binary_sha256 `b37055d35a0cd132f5b90879c4c7cf06dc44570785395acb7c7181fe8114caac`; served_model `{"object": "list", "data": [{"id": "Hy4.1-flash-EXL3-3.0bpw-dense6bpw", "object": "model",`; checkpoint `Hy4.1-flash-EXL3-3.0bpw-dense6bpw (3.0bpw mul1 experts + 6-bit MLX affine backbone from te`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 49/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 32.5 | 16384 | 681.7 | 0.0 | 21.0 | adversarial-pigeonhole |
| thinking on | 10/10 (100.0%) | 29.9 | 50176 | 770.7 | 2250.4 | 25.74 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 26.0 | 64.8 | 2.5 | - |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: adversarial-pigeonhole); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2250 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 49/57 (86.0%, 57 subj x 1); 0 errors, 0 cut, 28.6 tok/s (272s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 30.0 tok/s (381s) |
| prefill | pass: 4704 tokens 1257.1 tok/s (3.742 s), 18619 tokens 1270.7 tok/s (14.653 s), 37208 tokens 1143.3 tok/s (32.544 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21512 tokens; turn1 11733 tok @ 648.3 tok/s (18.098s), warm cache 0.0% (avg ttft 18.37s), 117.9 s |
| structured | pass: 18/18 obey; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 26.0 tok/s |

