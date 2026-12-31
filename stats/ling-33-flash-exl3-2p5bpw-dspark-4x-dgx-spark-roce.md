# Ling-3.3-flash (EXL3 2.5bpw mul1 + DSpark) on 4x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), TP=4/EP=4 over dual-rail 200 GbE RoCE RDMA, Ubuntu Linux

Target `ling-33-flash-exl3-2p5bpw-dspark-4x-dgx-spark-roce`: inclusionAI/Ling-3.3-flash EXL3 2.5 bpw (mul1 routed MoE + verbatim official FP8 backbone/CSA + BF16 vision, 178.08 GiB) + official inclusionAI/Ling-3.3-flash-dspark BF16 drafter (clean weights rev 5f452e1905d3, config rev 209b980dcb8f), TensorFold native CUDA SM12.1 (TP=4/EP=4 dual-rail 200 GbE RoCE RDMA, fused KDA/MLP projections, graphed DSpark RoCE, Tensor Core CSA MMA, --context 262144 --parallel 1 --prompt-cache-gib 16 --vision --drafter) on 4x NVIDIA DGX Spark (GB10, 128 GB unified each). Engine: TensorFold native, CUDA SM12.1 (Ling-3.3 EXL3 2.5bpw mul1 + official FP8 backbone + Tensor Core CSA MMA + TP=4/EP=4 dual-rail RoCE RDMA + graphed DSpark + 16 GiB prompt cache + vision). Weights: EXL3 2.5bpw (FP8 backbone), 564.5B params, 178.1 GiB weights, 190.1 GiB disk (178.12 GiB EXL3 checkpoint + 11.97 GiB BF16 DSpark drafter). Rendered from `stats/ling-33-flash-exl3-2p5bpw-dspark-4x-dgx-spark-roce.json` (1 runs); aggregate tok/s, total (a stream).

## 2026-12-28 02:08: run `20261228-020819-logic`

Plan logic, done; served as `Ling-3.3-flash-EXL3-2.5bpw-fp8bb`.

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

