# Ling-3.3-flash (EXL3 2.5bpw mul1 + DSpark) on 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), TP=2 over dual-rail 200 GbE RoCE RDMA, Ubuntu Linux

Target `ling-33-flash-exl3-2p5bpw-dspark-2x-dgx-spark-roce`: inclusionAI/Ling-3.3-flash EXL3 2.5 bpw (mul1 routed MoE + verbatim official FP8 backbone/CSA + BF16 vision, 178.08 GiB) + official inclusionAI/Ling-3.3-flash-dspark BF16 drafter (clean weights rev 5f452e1905d3, config rev 209b980dcb8f), TensorFold native CUDA SM12.1 (TP=2 dual-rail 200 GbE RoCE RDMA, --context 262144 --parallel 1 --vision --drafter) on 2x NVIDIA DGX Spark (GB10, 128 GB unified each). Engine: TensorFold native, CUDA SM12.1 (Ling-3.3 EXL3 2.5bpw mul1 + official FP8 backbone + BailingCSAIndexer + TP=2 dual-rail RoCE RDMA + DSpark + vision). Recipe: [github.com/cantkow/ling-33-flash-exl3-2p5bpw-2x-dgx-sparks](https://github.com/cantkow/ling-33-flash-exl3-2p5bpw-2x-dgx-sparks). Rendered from `stats/ling-33-flash-exl3-2p5bpw-dspark-2x-dgx-spark-roce.json` (2 runs); aggregate tok/s, total (a stream).

## 2026-12-26 08:23: run `20261226-082329-logic`

Plan logic, done; served as `Ling-3.3-flash-EXL3-2.5bpw-fp8bb`.

Serving: engine_commit `b73f0d4996`; binary_sha256 `75831134477f39dcdc9a187da06197e3a7c96b027f49e7b07fae03c97c20ddbb`; served_model `{"object": "list", "data": [{"id": "Ling-3.3-flash-EXL3-2.5bpw-fp8bb", "object": "model", `; checkpoint `Ling-3.3-flash-EXL3-2.5bpw-fp8bb (mul1 routed MoE + verbatim official FP8 backbone, 178.08`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 51/57 |
| gsm8k | 48/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 38.4 | 16384 | 703.1 | 0.0 | 18.29 | - |
| thinking on | 10/10 (100.0%) | 30.0 | 50176 | 1306.9 | 3654.1 | 43.57 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 26.7 | 44.5 | 1.67 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 33.0 | 14.8 | 2.23x | 4/4 | 3.18 tok/rnd (56%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 3654 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 51/57 (89.5%, 57 subj x 1); 0 errors, 2 cut, 31.0 tok/s (530s) |
| gsm8k | measured: gsm8k (thinking off): 48/50 (96.0%); 0 errors, 0 cut, 39.1 tok/s (280s) |
| prefill | pass: 4140 tokens 550.3 tok/s (7.523 s), 16428 tokens 411.7 tok/s (39.898 s), 32814 tokens 335.7 tok/s (97.735 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 24047 tokens; turn1 13198 tok @ 347.1 tok/s (38.027s), warm cache 0.0% (avg ttft 55.27s), 314.4 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 26.7 tok/s |
| speculative | pass: drafted 33.0 vs plain 14.8 tok/s (2.23x); greedy parity 4/4 exact; engine 3.18 tok/rnd, 56% accept, 96.4 ms/rnd |

## 2026-12-26 07:29: run `20261226-072941-logic`

Plan logic, done; served as `Ling-3.3-flash-EXL3-2.5bpw-fp8bb`.

Serving: engine_commit `4740f5b1bc`; binary_sha256 `bbe727955843ce4fe5457712823bde1f67d72d06037a8170edc5482a3ba79acb`; served_model `{"object": "list", "data": [{"id": "Ling-3.3-flash-EXL3-2.5bpw-fp8bb", "object": "model", `; checkpoint `Ling-3.3-flash-EXL3-2.5bpw-fp8bb (mul1 routed MoE + verbatim official FP8 backbone, 178.08`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 51/57 |
| gsm8k | 48/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 39.2 | 16384 | 703.1 | 0.0 | 17.92 | - |
| thinking on | 10/10 (100.0%) | 30.3 | 50176 | 1306.9 | 3654.1 | 43.18 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 23.5 | 44.5 | 1.9 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 32.7 | 14.6 | 2.24x | 4/4 | 3.18 tok/rnd (56%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 3654 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 51/57 (89.5%, 57 subj x 1); 0 errors, 2 cut, 28.6 tok/s (574s) |
| gsm8k | measured: gsm8k (thinking off): 48/50 (96.0%); 0 errors, 0 cut, 38.9 tok/s (282s) |
| prefill | pass: 4142 tokens 506.1 tok/s (8.184 s), 16431 tokens 452.1 tok/s (36.345 s), 32811 tokens 361.9 tok/s (90.674 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 24073 tokens; turn1 13224 tok @ 390.0 tok/s (33.904s), warm cache 0.0% (avg ttft 51.55s), 291.6 s |
| structured | FAIL: 0/18 obey, drafted == plain 12/12; a bad regex -> 400; failed json_object/greedy, json_object/sampled, json_object/thinking, json_schema/greedy, json_schema/sampled, json_schema/thinking, guided_json/greedy, guided_json/sampled, guided_json/thinking, regex/greedy, regex/sampled, regex/thinking, choice/greedy, choice/sampled, choice/thinking, grammar/greedy, grammar/sampled, grammar/thinking |
| tools | FAIL: 1/5 tool cases right; failed required (400 {"error": {"message": "backend 'cuda' cannot enforce tool_choice \"required\" or a named function: it has no token grammar support; send \"auto\" or \"none\"", "type": "invalid_request_error"}}); named (400 {"error": {"message": "backend 'cuda' cannot enforce tool_choice \"required\" or a named function: it has no token grammar support; send \"auto\" or \"none\"", "type": "invalid_request_error"}}); named/thinking (400 {"error": {"message": "backend 'cuda' cannot enforce tool_choice \"required\" or a named function: it has no token grammar support; send \"auto\" or \"none\"", "type": "invalid_request_error"}}); named/stream (400 {"error": {"message": "backend 'cuda' cannot enforce tool_choice \"required\" or a named function: it has no token grammar support; send \"auto\" or \"none\"", "type": "invalid_request_error"}}) |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 23.5 tok/s |
| speculative | pass: drafted 32.7 vs plain 14.6 tok/s (2.24x); greedy parity 4/4 exact; engine 3.18 tok/rnd, 56% accept, 97.2 ms/rnd |

