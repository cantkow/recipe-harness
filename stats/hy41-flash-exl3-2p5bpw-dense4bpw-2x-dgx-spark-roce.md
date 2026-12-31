# Hy4.1-flash EXL3 2.5bpw dense4 (mul1 + DFly2.1, 2x Spark) on 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), TP=2 over dual-rail 200 GbE RoCE RDMA, Ubuntu Linux

Target `hy41-flash-exl3-2p5bpw-dense4bpw-2x-dgx-spark-roce`: tencent/Hy4.1-flash EXL3 mul1 (2.5 bpw routed experts, 4-bit MLX affine backbone g64 packed to SM12.1 FP8G + 4-bit Engram g32 resident RAM + 5L DFly2.1 drafter + 27L BF16 SigLIP2 ViT, 86.75 GiB total, from official BF16 rev e08355106a42), TensorFold native CUDA SM12.1 (TP=2 dual-rail 200 GbE RoCE RDMA, --context 131072 --parallel 1 --vision) on 2x NVIDIA DGX Spark (GB10, 128 GB unified each). Engine: TensorFold native, CUDA SM12.1 (hy4_flash EXL3 mul1 2.5bpw expert-parallel + 4-bit affine->FP8G backbone + 4-bit Engram resident RAM + DFly2.1 + TP=2 dual-rail RoCE RDMA + vision). Weights: EXL3 2.5bpw + 4-bit dense, 220.3B params, 86.8 GiB weights, 86.8 GiB disk (49.87 GiB backbone/MoE/ViT/DFly2.1 + 36.88 GiB resident 4-bit Engram). Recipe: [github.com/cantkow/hy41-flash-exl3-2p5bpw-dgx-spark](https://github.com/cantkow/hy41-flash-exl3-2p5bpw-dgx-spark). Rendered from `stats/hy41-flash-exl3-2p5bpw-dense4bpw-2x-dgx-spark-roce.json` (1 runs); aggregate tok/s, total (a stream).

## 2026-12-29 23:20: run `20261229-232046-logic`

Plan logic, done; served as `Hy4.1-flash-EXL3-2.5bpw-dense4bpw`.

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

