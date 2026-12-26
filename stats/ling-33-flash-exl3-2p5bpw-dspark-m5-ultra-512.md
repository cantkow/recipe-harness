# Ling-3.3-flash (EXL3 2.5bpw mul1 + DSpark) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `ling-33-flash-exl3-2p5bpw-dspark-m5-ultra-512`: inclusionAI/Ling-3.3-flash EXL3 2.5 bpw (mul1 routed MoE, lossless BF16 backbone/CSA/vision via TF_LING_BACKBONE=bf16, 191.86 GiB) + official inclusionAI/Ling-3.3-flash-dspark BF16 drafter (clean weights rev 5f452e1905d3, config rev 209b980dcb8f), TensorFold native Metal (--context 1048576 --parallel 1 --vision --drafter) on 1x Apple M5 Ultra (512 GB unified, macOS). Engine: TensorFold native, Metal (Ling-3.3 EXL3 2.5bpw mul1 + BF16 backbone + Metal 4 NAX + BailingCSAIndexer + DSpark + vision). Recipe: [github.com/cantkow/ling-33-flash-exl3-2p5bpw-m5-ultra](https://github.com/cantkow/ling-33-flash-exl3-2p5bpw-m5-ultra). Rendered from `stats/ling-33-flash-exl3-2p5bpw-dspark-m5-ultra-512.json` (2 runs); aggregate tok/s, total (a stream).

## 2026-12-26 06:36: run `20261226-063631-logic`

Plan logic, done; served as `Ling-3.3-flash-EXL3-2.5bpw`.

Serving: engine_commit `7ce16ac88c`; binary_sha256 `1ab79406035c3a7fef6be8a062e01ab2a63ffc263d4fbb52fbd45d06b8d98733`; served_model `{"object": "list", "data": [{"id": "Ling-3.3-flash-EXL3-2.5bpw", "object": "model", "creat`; checkpoint `Ling-3.3-flash-EXL3-2.5bpw (mul1, 191.86 GiB, from inclusionAI/Ling-3.3-flash@dc830a57e4d0`; chip `Apple M5 Ultra; 549755813888; 471040`

### suite

| check | passed |
|---|---:|
| mmlu | 50/57 |
| gsm8k | 48/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 47.9 | 16384 | 963.8 | 0.0 | 20.14 | adversarial-pigeonhole |
| thinking on | 10/10 (100.0%) | 44.3 | 50176 | 1369.1 | 3711.8 | 30.93 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 33.0 | 48.3 | 1.47 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 47.0 | 15.2 | 3.09x | 4/4 | 3.39 tok/rnd (48%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: adversarial-pigeonhole); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 3711 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 50/57 (87.7%, 57 subj x 1); 0 errors, 2 cut, 41.6 tok/s (382s) |
| gsm8k | measured: gsm8k (thinking off): 48/50 (96.0%); 0 errors, 1 cut, 52.8 tok/s (244s) |
| prefill | pass: 4142 tokens 997.6 tok/s (4.152 s), 16428 tokens 1014.6 tok/s (16.192 s), 32813 tokens 975.2 tok/s (33.648 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 24025 tokens; turn1 13176 tok @ 905.3 tok/s (14.555s), warm cache 88.4% (avg ttft 3.42s), 31.7 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 33.0 tok/s |
| speculative | pass: drafted 47.0 vs plain 15.2 tok/s (3.09x); greedy parity 4/4 exact; engine 3.39 tok/rnd, 48% accept, 72.1 ms/rnd |

## 2026-12-26 06:15: run `20261226-061510-logic`

Plan logic, done; served as `Ling-3.3-flash-EXL3-2.5bpw`.

Serving: engine_commit `7ce16ac88c`; binary_sha256 `1ab79406035c3a7fef6be8a062e01ab2a63ffc263d4fbb52fbd45d06b8d98733`; served_model `{"object": "list", "data": [{"id": "Ling-3.3-flash-EXL3-2.5bpw", "object": "model", "creat`; checkpoint `Ling-3.3-flash-EXL3-2.5bpw (mul1, 191.86 GiB, from inclusionAI/Ling-3.3-flash@dc830a57e4d0`; chip `Apple M5 Ultra; 549755813888; 471040`

### suite

| check | passed |
|---|---:|
| mmlu | 48/57 |
| gsm8k | 48/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 67.6 | 16384 | 876.3 | 0.0 | 12.96 | adversarial-pigeonhole |
| thinking on | 10/10 (100.0%) | 53.0 | 50176 | 1562.1 | 4506.0 | 29.49 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 37.1 | 45.5 | 1.23 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 60.8 | 31.2 | 1.95x | 4/4 | 3.34 tok/rnd (47%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: adversarial-pigeonhole); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 4506 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 48/57 (84.2%, 57 subj x 1); 0 errors, 1 cut, 52.5 tok/s (308s) |
| gsm8k | measured: gsm8k (thinking off): 48/50 (96.0%); 0 errors, 1 cut, 65.3 tok/s (185s) |
| prefill | pass: 4144 tokens 1003.1 tok/s (4.131 s), 16431 tokens 1010.3 tok/s (16.264 s), 32816 tokens 978.7 tok/s (33.531 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 24046 tokens; turn1 13197 tok @ 907.6 tok/s (14.541s), warm cache 88.4% (avg ttft 3.29s), 31.1 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 37.1 tok/s |
| speculative | pass: drafted 60.8 vs plain 31.2 tok/s (1.95x); greedy parity 4/4 exact; engine 3.34 tok/rnd, 47% accept, 54.9 ms/rnd |

