# Hy4.1-flash EXL3 2.5bpw dense4 (mul1 + DFly2.1, 1x Spark) on 1x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified), Ubuntu Linux

Target `hy41-flash-exl3-2p5bpw-dense4bpw-1x-dgx-spark`: tencent/Hy4.1-flash EXL3 mul1 (2.5 bpw routed experts, 4-bit MLX affine backbone g64 packed to SM12.1 FP8G + 4-bit Engram g32 resident RAM + 5L DFly2.1 drafter + 27L BF16 SigLIP2 ViT, 86.75 GiB total, from official BF16 rev e08355106a42), TensorFold native CUDA SM12.1 (single-node TP=1, --context 131072 --parallel 1 --vision) on 1x NVIDIA DGX Spark (GB10, 128 GB unified). Engine: TensorFold native, CUDA SM12.1 (hy4_flash EXL3 mul1 2.5bpw + 4-bit affine->FP8G backbone + 4-bit Engram resident RAM + DFly2.1 + single-GPU TP=1 + vision). Weights: EXL3 2.5bpw + 4-bit dense, 220.3B params, 86.8 GiB weights, 86.8 GiB disk (49.87 GiB backbone/MoE/ViT/DFly2.1 + 36.88 GiB resident 4-bit Engram). Recipe: [github.com/cantkow/hy41-flash-exl3-2p5bpw-dgx-spark](https://github.com/cantkow/hy41-flash-exl3-2p5bpw-dgx-spark). Rendered from `stats/hy41-flash-exl3-2p5bpw-dense4bpw-1x-dgx-spark.json` (1 runs); aggregate tok/s, total (a stream).

## 2026-12-29 22:48: run `20261229-224853-logic`

Plan logic, done; served as `Hy4.1-flash-EXL3-2.5bpw-dense4bpw`.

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

