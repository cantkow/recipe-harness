# GLM-5.4 EXL3 (2.0bpw MoE + 3bpw Dense + DFlash2) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `glm54-exl3-2p0bpw-dense3bpw-dflash2-m5-ultra`: BobClawblaw/GLM-5.4-EXL3-2.0bpw-dense3bpw-mcg (rev cc16377f5af5, EXL3 2.00 bpw uniform routed MoE + 3.0 bpw dense/attention/shared + 6.0 bpw lm_head + load-time OCP MXFP8 kv_b + verbatim BF16 vision/kv_a/indexer, mcg codebook, 184.46 GiB, from zai-org/GLM-5.4-BF16@a546af7b525a) + Inferact/GLM-5.4-DFlash2 Q8 SK=4 confidence-gated 2-step chained speculative drafter (rev 395bae955efe), K-repacked Metal 4 NAX Split-K m8/m16 dense + single-class NAX MoE SK=4/SK=2 + Metal 4 NAX INT8 p128 h4_mcg MoE R=4096 prefill + Q64 NAX DSA indexer + M64 NAX Flash-MLA + DFlash2-compatible prefix KV cache, BF16 KV, TensorFold native Metal 4 NAX (--context 131072 --parallel 1 --vision --drafter) on one Apple M5 Ultra (512 GB). Engine: TensorFold native, Metal 4 NAX (glm_loop EXL3 mcg + Split-K m8/m16 NAX decode + NAX INT8 p128 h4_mcg MoE R=4096 prefill + M64 Flash-MLA + Q64 NAX DSA indexer + 2-step DFlash2 Q8 + prefix KV cache + BF16 KV + vision). Weights: EXL3 2.0bpw + 3bpw dense (mcg), 754B params, 184.2 GiB weights, 187.8 GiB disk (184.24 GiB EXL3 checkpoint + 3.58 GiB DFlash2 drafter). Recipe: [github.com/cantkow/glm54-exl3-2p0bpw-m5-ultra](https://github.com/cantkow/glm54-exl3-2p0bpw-m5-ultra). Rendered from `stats/glm54-exl3-2p0bpw-dense3bpw-dflash2-m5-ultra.json` (5 runs); aggregate tok/s, total (a stream).

## 2026-12-31 14:33: run `20261231-143304-logic`

Plan logic, done; served as `GLM-5.4`.

Serving: engine_commit `f45779f447`; binary_sha256 `b3a921624368c53281241ce32f9318a207fa7d0354661c50542c0e0a817a080c`; served_model `{"object": "list", "data": [{"id": "GLM-5.4-EXL3-2.0bpw-dense3bpw-mcg", "object": "model",`; checkpoint `BobClawblaw/GLM-5.4-EXL3-2.0bpw-dense3bpw-mcg@cc16377f5af5 (mcg, 2.00 bpw uniform routed M`; chip `Apple M5 Ultra; 549755813888; 471040`

### suite

| check | passed |
|---|---:|
| mmlu | 49/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 53.7 | 16384 | 322.0 | 0.0 | 6.0 | - |
| thinking on | 10/10 (100.0%) | 56.6 | 50176 | 691.6 | 1191.1 | 12.22 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 14.8 | 25.8 | 1.75 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 51.3 | 23.8 | 2.16x | 4/4 | 3.51 tok/rnd (63%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1191 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 49/57 (86.0%, 57 subj x 1); 0 errors, 0 cut, 36.2 tok/s (160s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 55.4 tok/s (152s) |
| prefill | pass: 4411 tokens 541.4 tok/s (8.148 s), 17530 tokens 533.8 tok/s (32.842 s), 34925 tokens 530.6 tok/s (65.822 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21495 tokens; turn1 12017 tok @ 511.4 tok/s (23.496s), warm cache 88.7% (avg ttft 4.39s), 51.0 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 14.8 tok/s |
| speculative | pass: drafted 51.3 vs plain 23.8 tok/s (2.16x); greedy parity 4/4 exact; engine 3.51 tok/rnd, 63% accept, 68.4 ms/rnd |

## 2026-12-31 11:48: run `20261231-114836-logic`

Plan logic, done; served as `GLM-5.4`.

Serving: engine_commit `e81de4c39a`; binary_sha256 `3b414a8272293a7fad3b7c7b64be1b38ea63ba169fd4005d71ce19f5b9d026f3`; served_model `{"object": "list", "data": [{"id": "GLM-5.4-EXL3-2.0bpw-dense3bpw-mcg", "object": "model",`; checkpoint `BobClawblaw/GLM-5.4-EXL3-2.0bpw-dense3bpw-mcg@cc16377f5af5 (mcg, 2.00 bpw uniform routed M`; chip `Apple M5 Ultra; 549755813888; 471040`

### suite

| check | passed |
|---|---:|
| mmlu | 50/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 51.7 | 16384 | 307.7 | 0.0 | 5.96 | modular-crt |
| thinking on | 10/10 (100.0%) | 58.7 | 50176 | 675.8 | 1173.0 | 11.51 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 14.7 | 25.8 | 1.76 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 51.6 | 23.9 | 2.16x | 4/4 | 3.46 tok/rnd (64%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: modular-crt); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1173 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 50/57 (87.7%, 57 subj x 1); 0 errors, 0 cut, 36.9 tok/s (173s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 56.0 tok/s (151s) |
| prefill | pass: 4414 tokens 457.6 tok/s (9.647 s), 17533 tokens 438.7 tok/s (39.967 s), 34941 tokens 424.5 tok/s (82.309 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21495 tokens; turn1 12015 tok @ 426.3 tok/s (28.184s), warm cache 88.7% (avg ttft 5.24s), 60.2 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 14.7 tok/s |
| speculative | pass: drafted 51.6 vs plain 23.9 tok/s (2.16x); greedy parity 4/4 exact; engine 3.46 tok/rnd, 64% accept, 67.0 ms/rnd |

## 2026-12-31 00:17: run `20261231-001707-logic`

Plan logic, done; served as `GLM-5.4`.

Serving: engine_commit `e5f1109a4b`; binary_sha256 `a8061cde0b009c8918a2ffefa4771a5ec5bf19db2e276d4311ac1face0f7838a`; served_model `{"object": "list", "data": [{"id": "GLM-5.4", "object": "model", "created": 1798676228, "o`; checkpoint `BobClawblaw/GLM-5.4-EXL3-2.0bpw-dense3bpw-mcg@cc16377f5af5 (mcg, 2.00 bpw uniform routed M`; chip `Apple M5 Ultra; 549755813888; 491520`

### suite

| check | passed |
|---|---:|
| mmlu | 50/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 51.7 | 16384 | 307.7 | 0.0 | 5.96 | modular-crt |
| thinking on | 10/10 (100.0%) | 58.2 | 50176 | 627.2 | 1057.6 | 10.77 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 14.3 | 25.8 | 1.8 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 51.2 | 23.9 | 2.14x | 4/4 | 3.46 tok/rnd (64%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: modular-crt); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1057 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 50/57 (87.7%, 57 subj x 1); 0 errors, 0 cut, 35.2 tok/s (179s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 53.1 tok/s (159s) |
| prefill | pass: 4392 tokens 379.9 tok/s (11.562 s), 17538 tokens 329.2 tok/s (53.282 s), 34980 tokens 284.0 tok/s (123.169 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21455 tokens; turn1 11977 tok @ 318.9 tok/s (37.555s), warm cache 0.0% (avg ttft 55.46s), 320.9 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 14.3 tok/s |
| speculative | pass: drafted 51.2 vs plain 23.9 tok/s (2.14x); greedy parity 4/4 exact; engine 3.46 tok/rnd, 64% accept, 67.6 ms/rnd |

## 2026-12-30 18:03: run `20261230-180340-logic`

Plan logic, done; served as `GLM-5.4`.

Serving: engine_commit `4714e97d04`; binary_sha256 `bfe39b1a2b4656879e6fa0a0554de1fb1dc869355a561619e6270d743cf906f8`; served_model `{"object": "list", "data": [{"id": "GLM-5.4", "object": "model", "created": 1798653821, "o`; checkpoint `GLM-5.4-EXL3-2.0bpw-dense3bpw-mcg (mcg, 2.00 bpw uniform routed MoE + 3.0 bpw dense + 6.0 `; chip `Apple M5 Ultra; 549755813888; 491520`

### suite

| check | passed |
|---|---:|
| mmlu | 48/57 |
| gsm8k | 48/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 46.0 | 16384 | 298.3 | 0.0 | 6.48 | - |
| thinking on | 10/10 (100.0%) | 51.4 | 50176 | 633.1 | 1061.9 | 12.32 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 13.7 | 25.3 | 1.84 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 47.0 | 20.1 | 2.34x | 4/4 | 3.91 tok/rnd (56%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1061 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 48/57 (84.2%, 57 subj x 1); 0 errors, 0 cut, 32.0 tok/s (189s) |
| gsm8k | measured: gsm8k (thinking off): 48/50 (96.0%); 0 errors, 0 cut, 50.4 tok/s (170s) |
| prefill | pass: 4418 tokens 336.1 tok/s (13.145 s), 17558 tokens 289.5 tok/s (60.643 s), 34997 tokens 256.9 tok/s (136.206 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21531 tokens; turn1 12049 tok @ 290.4 tok/s (41.488s), warm cache 0.0% (avg ttft 60.46s), 350.3 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 13.7 tok/s |
| speculative | pass: drafted 47.0 vs plain 20.1 tok/s (2.34x); greedy parity 4/4 exact; engine 3.91 tok/rnd, 56% accept, 83.2 ms/rnd |

## 2026-12-30 17:20: run `20261230-172031-logic`

Plan logic, done; served as `GLM-5.4`.

Serving: engine_commit `4884aaf9b6`; binary_sha256 `8a3761f5beec9b94227a0be7c8404171c1fd1207317e76cd28382a0cae82e3ac`; served_model `{"object": "list", "data": [{"id": "GLM-5.4", "object": "model", "created": 1798651232, "o`; checkpoint `GLM-5.4-EXL3-2.0bpw-dense3bpw-mcg (mcg, 2.00 bpw uniform routed MoE + 3.0 bpw dense + 6.0 `; chip `Apple M5 Ultra; 549755813888; 491520`

### suite

| check | passed |
|---|---:|
| mmlu | 49/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 39.5 | 16384 | 282.6 | 0.0 | 7.16 | - |
| thinking on | 10/10 (100.0%) | 40.4 | 50176 | 656.5 | 1097.2 | 16.26 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 13.6 | 26.0 | 1.91 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 42.2 | 17.3 | 2.44x | 4/4 | 3.94 tok/rnd (53%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1097 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 49/57 (86.0%, 57 subj x 1); 0 errors, 0 cut, 28.6 tok/s (218s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 46.8 tok/s (179s) |
| prefill | pass: 4398 tokens 333.3 tok/s (13.197 s), 17539 tokens 289.0 tok/s (60.693 s), 34986 tokens 256.7 tok/s (136.315 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21432 tokens; turn1 11954 tok @ 289.0 tok/s (41.357s), warm cache 0.0% (avg ttft 60.01s), 352.0 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 13.6 tok/s |
| speculative | pass: drafted 42.2 vs plain 17.3 tok/s (2.44x); greedy parity 4/4 exact; engine 3.94 tok/rnd, 53% accept, 93.3 ms/rnd |

