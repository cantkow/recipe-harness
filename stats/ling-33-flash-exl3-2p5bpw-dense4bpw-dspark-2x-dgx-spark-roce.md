# Ling-3.3-flash (EXL3 2.5bpw + 4bpw dense + DSpark) on 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), TP=2 over dual-rail 200 GbE RoCE RDMA, Ubuntu Linux

Target `ling-33-flash-exl3-2p5bpw-dense4bpw-dspark-2x-dgx-spark-roce`: BobClawblaw/Ling-3.3-flash-EXL3-2.5bpw-dense4bpw (rev d312456a8629, EXL3 2.5 bpw routed MoE + 4.0 bpw mul1 backbone, lossless BF16 router/CSA/vision, 171.26 GiB, from inclusionAI/Ling-3.3-flash@dc830a57e4d0) + official inclusionAI/Ling-3.3-flash-dspark BF16 drafter (clean weights rev 5f452e1905d3, config rev 209b980dcb8f), TensorFold native CUDA SM12.1 (TP=2 dual-rail 200 GbE RoCE RDMA, --context 262144 --parallel 1 --vision --drafter) on 2x NVIDIA DGX Spark (GB10, 128 GB unified each). Engine: TensorFold native, CUDA SM12.1 (Ling-3.3 EXL3 2.5bpw mul1 routed + 4.0bpw mul1 backbone + BailingCSAIndexer + TP=2 dual-rail RoCE RDMA + DSpark + vision). Weights: EXL3 2.5bpw + 4bpw dense, 564.5B params, 171.2 GiB weights, 183.2 GiB disk (171.26 GiB EXL3 checkpoint + 11.97 GiB BF16 DSpark drafter). Recipe: [github.com/cantkow/ling-33-flash-exl3-2p5bpw-2x-dgx-sparks](https://github.com/cantkow/ling-33-flash-exl3-2p5bpw-2x-dgx-sparks). Rendered from `stats/ling-33-flash-exl3-2p5bpw-dense4bpw-dspark-2x-dgx-spark-roce.json` (1 runs); aggregate tok/s, total (a stream).

## 2026-12-30 16:09: run `20261230-160927-logic`

Plan logic, done; served as `Ling-3.3-flash-EXL3-2.5bpw-dense4bpw`.

Serving: engine_commit `f829d19029`; binary_sha256 `b419dbd5e9ea969d54eed5f6485ba5eee45922d3c8acea62ac08ca03509d9561`; served_model `{"object": "list", "data": [{"id": "Ling-3.3-flash-EXL3-2.5bpw-dense4bpw", "object": "mode`; checkpoint `BobClawblaw/Ling-3.3-flash-EXL3-2.5bpw-dense4bpw@d312456a8629 (mul1 2.5bpw routed + 4.0bpw`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 51/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 40.2 | 16384 | 857.7 | 0.0 | 21.34 | - |
| thinking on | 10/10 (100.0%) | 37.0 | 50176 | 1247.3 | 3450.9 | 33.68 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 31.3 | 45.5 | 1.46 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 37.6 | 18.9 | 1.99x | 4/4 | 3.11 tok/rnd (56%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 3450 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 51/57 (89.5%, 57 subj x 1); 0 errors, 3 cut, 34.4 tok/s (520s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 42.6 tok/s (273s) |
| prefill | pass: 4143 tokens 534.6 tok/s (7.749 s), 16431 tokens 453.7 tok/s (36.213 s), 32815 tokens 420.1 tok/s (78.112 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 24081 tokens; turn1 13232 tok @ 411.7 tok/s (32.141s), warm cache 0.0% (avg ttft 50.26s), 283.5 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 31.3 tok/s |
| speculative | pass: drafted 37.6 vs plain 18.9 tok/s (1.99x); greedy parity 4/4 exact; engine 3.11 tok/rnd, 56% accept, 82.8 ms/rnd |

