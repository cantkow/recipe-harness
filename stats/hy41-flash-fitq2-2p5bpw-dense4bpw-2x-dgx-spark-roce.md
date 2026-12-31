# Hy4.1-flash FITQ 2.0 2.5bpw dense4 (fq2p5 + DFly2.1, 2x Spark) on 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), TP=2 over dual-rail 200 GbE RoCE RDMA, Ubuntu Linux

Target `hy41-flash-fitq2-2p5bpw-dense4bpw-2x-dgx-spark-roce`: tencent/Hy4.1-flash FITQ 2.0 fq2p5 (2.5 bpw routed experts, 4-bit MLX affine backbone g64 packed to SM12.1 FP8G + 4-bit Engram g32 resident RAM + 5L DFly2.1 drafter + 27L BF16 SigLIP2 ViT, from official BF16 rev e08355106a42), TensorFold native CUDA SM12.1 (TP=2 dual-rail 200 GbE RoCE RDMA, --context 131072 --parallel 1 --vision) on 2x NVIDIA DGX Spark (GB10, 128 GB unified each). Engine: TensorFold native, CUDA SM12.1 (hy4_flash FITQ 2.0 fq2p5 2.5bpw expert-parallel + 4-bit affine->FP8G backbone + 4-bit Engram resident RAM + DFly2.1 + TP=2 dual-rail RoCE RDMA + vision). Weights: FITQ 2.0 2.5bpw + 4-bit dense, 220.3B params, 86.8 GiB weights, 86.8 GiB disk (49.88 GiB backbone/MoE/ViT/DFly2.1 + 36.88 GiB resident 4-bit Engram). Recipe: [github.com/cantkow/hy41-flash-fitq2-2p5bpw-dgx-spark](https://github.com/cantkow/hy41-flash-fitq2-2p5bpw-dgx-spark). Rendered from `stats/hy41-flash-fitq2-2p5bpw-dense4bpw-2x-dgx-spark-roce.json` (1 runs); aggregate tok/s, total (a stream).

## 2026-12-30 01:25: run `20261230-012547-logic`

Plan logic, done; served as `Hy4.1-flash-FITQ2-2.5bpw-dense4bpw`.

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

