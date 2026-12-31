# GLM-5.4 FITQ 2.0 (2.0bpw MoE + 3bpw Dense + DFlash2) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `glm54-fitq2-2p0bpw-dense3bpw-dflash2-m5-ultra`: BobClawblaw/GLM-5.4-FITQ2-2.0bpw-dense3bpw (rev c01575decf15, FITQ 2.0 fq2 2.00 bpw uniform routed MoE + fq3 3.0 bpw dense/attention/shared + fq6 6.0 bpw lm_head + load-time OCP MXFP8 kv_b + verbatim BF16 vision/kv_a/indexer, 184.04 GiB on disk / 184.63 GiB wired, from zai-org/GLM-5.4-BF16@a546af7b525a) + Inferact/GLM-5.4-DFlash2 Q8 SK=4 confidence-gated 2-step chained speculative drafter (rev 395bae955efe), K-contiguous Metal 4 NAX Split-K m8/m16 dense + direct-to-register NAX MoE SK=4/SK=2 + Metal 4 NAX INT8 p128 MoE R=4096 prefill + Q64 NAX DSA indexer + M64 NAX Flash-MLA + DFlash2-compatible prefix KV cache, BF16 KV, TensorFold native Metal 4 NAX (--context 131072 --parallel 1 --vision --drafter) on one Apple M5 Ultra (512 GB). Engine: TensorFold native, Metal 4 NAX (glm_loop FITQ 2.0 fq2/fq3 + Split-K m8/m16 NAX decode + NAX INT8 p128 MoE R=4096 prefill + M64 Flash-MLA + Q64 NAX DSA indexer + 2-step DFlash2 Q8 + prefix KV cache + BF16 KV + vision). Weights: FITQ 2.0 2.0bpw + 3bpw dense, 754B params, 184.1 GiB weights, 187.7 GiB disk (184.14 GiB FITQ 2.0 checkpoint + 3.58 GiB DFlash2 drafter). Recipe: [github.com/cantkow/glm54-fitq2-2p0bpw-m5-ultra](https://github.com/cantkow/glm54-fitq2-2p0bpw-m5-ultra). Rendered from `stats/glm54-fitq2-2p0bpw-dense3bpw-dflash2-m5-ultra.json` (5 runs); aggregate tok/s, total (a stream).

## 2026-12-31 14:16: run `20261231-141642-logic`

Plan logic, done; served as `GLM-5.4`.

Serving: engine_commit `f45779f447`; binary_sha256 `b3a921624368c53281241ce32f9318a207fa7d0354661c50542c0e0a817a080c`; served_model `{"object": "list", "data": [{"id": "GLM-5.4-FITQ2-2.0bpw-dense3bpw", "object": "model", "c`; checkpoint `BobClawblaw/GLM-5.4-FITQ2-2.0bpw-dense3bpw@c01575decf15 (FITQ 2.0 fq2 2.00 bpw uniform rou`; chip `Apple M5 Ultra; 549755813888; 471040`

### suite

| check | passed |
|---|---:|
| mmlu | 48/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 55.0 | 16384 | 334.5 | 0.0 | 6.08 | - |
| thinking on | 10/10 (100.0%) | 56.6 | 50176 | 583.6 | 1201.5 | 10.31 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 7.5 | 11.0 | 1.46 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 56.8 | 24.9 | 2.28x | 4/4 | 3.66 tok/rnd (69%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1201 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 48/57 (84.2%, 57 subj x 1); 0 errors, 1 cut, 40.4 tok/s (208s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 54.2 tok/s (147s) |
| prefill | pass: 4384 tokens 575.8 tok/s (7.614 s), 17473 tokens 570.2 tok/s (30.642 s), 35063 tokens 564.7 tok/s (62.091 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21517 tokens; turn1 12020 tok @ 550.1 tok/s (21.85s), warm cache 88.7% (avg ttft 4.16s), 49.7 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 7.5 tok/s |
| speculative | pass: drafted 56.8 vs plain 24.9 tok/s (2.28x); greedy parity 4/4 exact; engine 3.66 tok/rnd, 69% accept, 64.4 ms/rnd |

## 2026-12-31 11:31: run `20261231-113117-logic`

Plan logic, done; served as `GLM-5.4`.

Serving: engine_commit `e81de4c39a`; binary_sha256 `3b414a8272293a7fad3b7c7b64be1b38ea63ba169fd4005d71ce19f5b9d026f3`; served_model `{"object": "list", "data": [{"id": "GLM-5.4-FITQ2-2.0bpw-dense3bpw", "object": "model", "c`; checkpoint `BobClawblaw/GLM-5.4-FITQ2-2.0bpw-dense3bpw@c01575decf15 (FITQ 2.0 fq2 2.00 bpw uniform rou`; chip `Apple M5 Ultra; 549755813888; 471040`

### suite

| check | passed |
|---|---:|
| mmlu | 50/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 52.8 | 16384 | 299.9 | 0.0 | 5.68 | - |
| thinking on | 10/10 (100.0%) | 58.2 | 50176 | 758.9 | 1490.1 | 13.04 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 13.3 | 22.0 | 1.66 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 57.3 | 25.0 | 2.29x | 4/4 | 3.66 tok/rnd (69%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1490 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 50/57 (87.7%, 57 subj x 1); 0 errors, 0 cut, 41.4 tok/s (209s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 54.9 tok/s (146s) |
| prefill | pass: 4423 tokens 507.1 tok/s (8.723 s), 17503 tokens 487.2 tok/s (35.925 s), 34973 tokens 472.6 tok/s (73.997 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21566 tokens; turn1 12068 tok @ 470.9 tok/s (25.625s), warm cache 88.7% (avg ttft 4.88s), 56.4 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 13.3 tok/s |
| speculative | pass: drafted 57.3 vs plain 25.0 tok/s (2.29x); greedy parity 4/4 exact; engine 3.66 tok/rnd, 69% accept, 63.8 ms/rnd |

## 2026-12-31 10:56: run `20261231-105631-logic`

Plan logic, done; served as `GLM-5.4`.

Serving: engine_commit `36c9bf1d67`; binary_sha256 `b7ed4d128bf3ec47bb9040e3f0ec13caf0936d284b15f71fd00e8196330a95a5`; served_model `{"object": "list", "data": [{"id": "GLM-5.4", "object": "model", "created": 1798714592, "o`; checkpoint `BobClawblaw/GLM-5.4-FITQ2-2.0bpw-dense3bpw@c01575decf15 (FITQ 2.0 fq2 2.00 bpw uniform rou`; chip `Apple M5 Ultra; 549755813888; 471040`

### suite

| check | passed |
|---|---:|
| mmlu | 48/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 55.4 | 16384 | 287.8 | 0.0 | 5.19 | river-capacity |
| thinking on | 10/10 (100.0%) | 56.9 | 50176 | 706.4 | 1452.5 | 12.41 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 9.5 | 15.8 | 1.66 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 55.5 | 24.9 | 2.23x | 4/4 | 3.58 tok/rnd (69%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: river-capacity); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1452 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 48/57 (84.2%, 57 subj x 1); 0 errors, 0 cut, 40.1 tok/s (211s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 53.6 tok/s (145s) |
| prefill | pass: 4387 tokens 505.2 tok/s (8.683 s), 17523 tokens 488.2 tok/s (35.894 s), 35012 tokens 472.3 tok/s (74.133 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21471 tokens; turn1 12008 tok @ 463.7 tok/s (25.895s), warm cache 88.7% (avg ttft 5.02s), 56.1 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 9.5 tok/s |
| speculative | pass: drafted 55.5 vs plain 24.9 tok/s (2.23x); greedy parity 4/4 exact; engine 3.58 tok/rnd, 69% accept, 64.5 ms/rnd |

## 2026-12-31 10:24: run `20261231-102401-logic`

Plan logic, done; served as `GLM-5.4`.

Serving: engine_commit `e2ed200571`; binary_sha256 `4863116c604dbc75e17a693477fa52573e7136ff621a78df1ca2f3108dad8516`; served_model `{"object": "list", "data": [{"id": "GLM-5.4", "object": "model", "created": 1798712642, "o`; checkpoint `BobClawblaw/GLM-5.4-FITQ2-2.0bpw-dense3bpw@c01575decf15 (FITQ 2.0 fq2 2.00 bpw uniform rou`; chip `Apple M5 Ultra; 549755813888; 471040`

### suite

| check | passed |
|---|---:|
| mmlu | 50/57 |
| gsm8k | 48/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 44.6 | 16384 | 334.7 | 0.0 | 7.5 | bayes-base-rate |
| thinking on | 10/10 (100.0%) | 49.3 | 50176 | 630.6 | 1407.1 | 12.78 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 4.4 | 12.8 | 2.89 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 55.5 | 24.9 | 2.23x | 4/4 | 3.58 tok/rnd (69%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: bayes-base-rate); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1407 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 50/57 (87.7%, 57 subj x 1); 0 errors, 0 cut, 29.9 tok/s (269s) |
| gsm8k | measured: gsm8k (thinking off): 48/50 (96.0%); 0 errors, 0 cut, 39.5 tok/s (205s) |
| prefill | pass: 4403 tokens 489.3 tok/s (8.999 s), 17484 tokens 484.6 tok/s (36.078 s), 35032 tokens 469.6 tok/s (74.597 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21482 tokens; turn1 12014 tok @ 472.9 tok/s (25.404s), warm cache 88.7% (avg ttft 5.66s), 60.2 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 4.4 tok/s |
| speculative | pass: drafted 55.5 vs plain 24.9 tok/s (2.23x); greedy parity 4/4 exact; engine 3.58 tok/rnd, 69% accept, 64.5 ms/rnd |

## 2026-12-31 07:38: run `20261231-073830-logic`

Plan logic, done; served as `GLM-5.4`.

Serving: engine_commit `5b5e1d1763`; binary_sha256 `e2275150586db5607e4426e9e888b508ff1ce947c1c8bbafa76119f12f28adeb`; served_model `{"object": "list", "data": [{"id": "GLM-5.4", "object": "model", "created": 1798702711, "o`; checkpoint `BobClawblaw/GLM-5.4-FITQ2-2.0bpw-dense3bpw (FITQ 2.0 fq2 2.00 bpw uniform routed MoE + fq3`; chip `Apple M5 Ultra; 549755813888; 491520`

### suite

| check | passed |
|---|---:|
| mmlu | 50/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 52.3 | 16384 | 299.9 | 0.0 | 5.73 | - |
| thinking on | 10/10 (100.0%) | 58.2 | 50176 | 661.1 | 1354.3 | 11.35 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 13.1 | 22.0 | 1.68 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 57.2 | 24.8 | 2.31x | 4/4 | 3.67 tok/rnd (69%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1354 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 50/57 (87.7%, 57 subj x 1); 0 errors, 0 cut, 41.4 tok/s (214s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 54.7 tok/s (146s) |
| prefill | pass: 4396 tokens 394.9 tok/s (11.133 s), 17517 tokens 340.9 tok/s (51.388 s), 34963 tokens 297.7 tok/s (117.436 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21562 tokens; turn1 12060 tok @ 341.7 tok/s (35.297s), warm cache 0.0% (avg ttft 51.68s), 300.6 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 13.1 tok/s |
| speculative | pass: drafted 57.2 vs plain 24.8 tok/s (2.31x); greedy parity 4/4 exact; engine 3.67 tok/rnd, 69% accept, 64.2 ms/rnd |

