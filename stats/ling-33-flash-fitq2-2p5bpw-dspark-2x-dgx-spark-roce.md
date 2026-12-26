# Ling-3.3-flash (FITQ2 2.5bpw fq2p5 + DSpark) on 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), TP=2 over dual-rail 200 GbE RoCE RDMA, Ubuntu Linux

Target `ling-33-flash-fitq2-2p5bpw-dspark-2x-dgx-spark-roce`: inclusionAI/Ling-3.3-flash FITQ 2.0 2.5 bpw (fq2p5 routed MoE + verbatim official FP8 backbone/CSA + BF16 vision, 177.92 GiB) + official inclusionAI/Ling-3.3-flash-dspark BF16 drafter (clean weights rev 5f452e1905d3, config rev 209b980dcb8f), TensorFold native CUDA SM12.1 (TP=2 dual-rail 200 GbE RoCE RDMA, --context 262144 --parallel 1 --vision --drafter) on 2x NVIDIA DGX Spark (GB10, 128 GB unified each). Engine: TensorFold native, CUDA SM12.1 (Ling-3.3 FITQ2 2.5bpw fq2p5 + official FP8 backbone + BailingCSAIndexer + TP=2 dual-rail RoCE RDMA + DSpark + vision). Recipe: [github.com/cantkow/ling-33-flash-fitq2-2p5bpw-2x-dgx-sparks](https://github.com/cantkow/ling-33-flash-fitq2-2p5bpw-2x-dgx-sparks). Rendered from `stats/ling-33-flash-fitq2-2p5bpw-dspark-2x-dgx-spark-roce.json` (1 runs); aggregate tok/s, total (a stream).

## 2026-12-26 11:59: run `20261226-115909-logic`

Plan logic, done; served as `Ling-3.3-flash-FITQ2-2.5bpw-fp8bb`.

Serving: engine_commit `b73f0d4996`; binary_sha256 `75831134477f39dcdc9a187da06197e3a7c96b027f49e7b07fae03c97c20ddbb`; served_model `{"object": "list", "data": [{"id": "Ling-3.3-flash-FITQ2-2.5bpw-fp8bb", "object": "model",`; checkpoint `Ling-3.3-flash-FITQ2-2.5bpw-fp8bb (fq2p5 routed MoE + verbatim official FP8 backbone, 177.`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 50/57 |
| gsm8k | 48/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 29.5 | 16384 | 701.5 | 0.0 | 23.74 | - |
| thinking on | 10/10 (100.0%) | 25.7 | 50176 | 806.6 | 1836.0 | 31.41 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 21.0 | 51.8 | 2.47 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 30.6 | 13.8 | 2.22x | 4/4 | 3.21 tok/rnd (56%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1836 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 50/57 (87.7%, 57 subj x 1); 0 errors, 2 cut, 27.6 tok/s (642s) |
| gsm8k | measured: gsm8k (thinking off): 48/50 (96.0%); 0 errors, 1 cut, 37.1 tok/s (330s) |
| prefill | pass: 4143 tokens 178.6 tok/s (23.194 s), 16430 tokens 149.2 tok/s (110.146 s), 32813 tokens 157.2 tok/s (208.685 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 24014 tokens; turn1 13165 tok @ 182.9 tok/s (71.983s), warm cache 0.0% (avg ttft 105.18s), 602.4 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 21.0 tok/s |
| speculative | pass: drafted 30.6 vs plain 13.8 tok/s (2.22x); greedy parity 4/4 exact; engine 3.21 tok/rnd, 56% accept, 104.9 ms/rnd |

