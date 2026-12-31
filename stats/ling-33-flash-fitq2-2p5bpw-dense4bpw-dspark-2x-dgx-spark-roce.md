# Ling-3.3-flash (FITQ2 2.5bpw + 4bpw dense + DSpark) on 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), TP=2 over dual-rail 200 GbE RoCE RDMA, Ubuntu Linux

Target `ling-33-flash-fitq2-2p5bpw-dense4bpw-dspark-2x-dgx-spark-roce`: BobClawblaw/Ling-3.3-flash-FITQ2-2.5bpw-dense4bpw (rev de9b009509b8, FITQ 2.0 2.5 bpw fq2p5 routed MoE + 4.0 bpw fq4 + plain8 backbone, lossless BF16 router/CSA/vision, 171.82 GiB, from inclusionAI/Ling-3.3-flash@dc830a57e4d0) + official inclusionAI/Ling-3.3-flash-dspark BF16 drafter (clean weights rev 5f452e1905d3, config rev 209b980dcb8f), TensorFold native CUDA SM12.1 (TP=2 dual-rail 200 GbE RoCE RDMA, --context 262144 --parallel 1 --vision --drafter) on 2x NVIDIA DGX Spark (GB10, 128 GB unified each). Engine: TensorFold native, CUDA SM12.1 (Ling-3.3 FITQ2 2.5bpw fq2p5 routed + 4.0bpw fq4 backbone + MMA prefill + BailingCSAIndexer + TP=2 dual-rail RoCE RDMA + DSpark + vision). Weights: FITQ 2.0 2.5bpw + 4bpw dense, 564.5B params, 171.7 GiB weights, 183.8 GiB disk (171.82 GiB FITQ 2.0 checkpoint + 11.97 GiB BF16 DSpark drafter). Recipe: [github.com/cantkow/ling-33-flash-fitq2-2p5bpw-2x-dgx-sparks](https://github.com/cantkow/ling-33-flash-fitq2-2p5bpw-2x-dgx-sparks). Rendered from `stats/ling-33-flash-fitq2-2p5bpw-dense4bpw-dspark-2x-dgx-spark-roce.json` (1 runs); aggregate tok/s, total (a stream).

## 2026-12-30 15:22: run `20261230-152246-logic`

Plan logic, done; served as `Ling-3.3-flash-FITQ2-2.5bpw-dense4bpw`.

Serving: engine_commit `f829d19029`; binary_sha256 `b419dbd5e9ea969d54eed5f6485ba5eee45922d3c8acea62ac08ca03509d9561`; served_model `{"object": "list", "data": [{"id": "Ling-3.3-flash-FITQ2-2.5bpw-dense4bpw", "object": "mod`; checkpoint `BobClawblaw/Ling-3.3-flash-FITQ2-2.5bpw-dense4bpw@de9b009509b8 (fq2p5 2.5bpw routed + fq4 `; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 51/57 |
| gsm8k | 48/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 30.9 | 16384 | 607.0 | 0.0 | 19.62 | adversarial-pigeonhole |
| thinking on | 10/10 (100.0%) | 26.5 | 50176 | 1419.6 | 3959.7 | 53.64 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 27.3 | 54.2 | 1.99 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 31.5 | 18.4 | 1.71x | 4/4 | 3.28 tok/rnd (57%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: adversarial-pigeonhole); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 3959 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 51/57 (89.5%, 57 subj x 1); 0 errors, 1 cut, 23.3 tok/s (699s) |
| gsm8k | measured: gsm8k (thinking off): 48/50 (96.0%); 0 errors, 0 cut, 26.1 tok/s (437s) |
| prefill | pass: 4143 tokens 523.3 tok/s (7.917 s), 16430 tokens 483.3 tok/s (33.998 s), 32816 tokens 456.5 tok/s (71.88 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 24072 tokens; turn1 13223 tok @ 274.9 tok/s (48.094s), warm cache 0.0% (avg ttft 53.43s), 321.2 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 27.3 tok/s |
| speculative | pass: drafted 31.5 vs plain 18.4 tok/s (1.71x); greedy parity 4/4 exact; engine 3.28 tok/rnd, 57% accept, 104.2 ms/rnd |

