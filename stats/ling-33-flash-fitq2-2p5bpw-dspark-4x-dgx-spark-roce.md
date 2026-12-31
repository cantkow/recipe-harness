# Ling-3.3-flash (FITQ2 2.5bpw fq2p5 + DSpark) on 4x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), TP=4/EP=4 over dual-rail 200 GbE RoCE RDMA, Ubuntu Linux

Target `ling-33-flash-fitq2-2p5bpw-dspark-4x-dgx-spark-roce`: inclusionAI/Ling-3.3-flash FITQ 2.0 2.5 bpw (fq2p5 routed MoE + verbatim official FP8 backbone/CSA + BF16 vision, 177.92 GiB) + official inclusionAI/Ling-3.3-flash-dspark BF16 drafter (clean weights rev 5f452e1905d3, config rev 209b980dcb8f), TensorFold native CUDA SM12.1 (TP=4/EP=4 dual-rail 200 GbE RoCE RDMA, fused KDA/MLP projections, graphed DSpark RoCE, Tensor Core FITQ2+CSA MMA, --context 262144 --parallel 1 --prompt-cache-gib 16 --vision --drafter) on 4x NVIDIA DGX Spark (GB10, 128 GB unified each). Engine: TensorFold native, CUDA SM12.1 (Ling-3.3 FITQ2 2.5bpw fq2p5 + Tensor Core FITQ2+CSA MMA + official FP8 backbone + TP=4/EP=4 dual-rail RoCE RDMA + graphed DSpark + 16 GiB prompt cache + vision). Weights: FITQ 2.0 2.5bpw (FP8 backbone), 564.5B params, 177.9 GiB weights, 190.0 GiB disk (178.01 GiB FITQ 2.0 checkpoint + 11.97 GiB BF16 DSpark drafter). Rendered from `stats/ling-33-flash-fitq2-2p5bpw-dspark-4x-dgx-spark-roce.json` (1 runs); aggregate tok/s, total (a stream).

## 2026-12-28 02:33: run `20261228-023354-logic`

Plan logic, done; served as `Ling-3.3-flash-FITQ2-2.5bpw-fp8bb`.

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

