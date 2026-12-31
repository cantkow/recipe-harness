# Qwen4-35B-A3B EXL3 4bpw v2 + DFlash2 on 1x Apple M5 Ultra (512 GB unified), macOS

Target `qwen4-35b-a3b-exl3-m5`: Qwen/Qwen4-35B-A3B EXL3 4bpw v2 (Empirical Bayes shrunk-Hessian mul1 routed experts, L24..L39 BF16 Sponge Healing, BF16/OTF-Q8 decode backbone, verbatim BF16 PLE/vision/MTP) + RadixArk DFlash2 block-8 drafter (OTF Q8) + vision, TensorFold native Metal 4 NAX (7387aba30, gu_fused + TF_QWEN4_Q8_BACKBONE=1, 10,137 tok/s warm HTTP prefill + 231.8 tok/s drafted / 145.4 tok/s plain decode) on one Apple M5 Ultra (bf16 KV, 65k, vision). Engine: TensorFold native, Metal 4 NAX. Weights: EXL3 4.0bpw (v2), 35B-A3B params, 22.9 GiB weights, 61.8 GiB disk (22.85 GiB GPU weights + 38.15 GiB mmap'd BF16 PLE + 0.74 GiB DFlash2). Recipe: [github.com/cantkow/qwen4-35b-a3b-exl3-metal](https://github.com/cantkow/qwen4-35b-a3b-exl3-metal). Rendered from `stats/qwen4-35b-a3b-exl3-m5.json` (9 runs); aggregate tok/s, total (a stream).

## 2026-12-09 06:14: run `20261209-001415-logic`

Plan logic, done; served as `Qwen4-35B-A3B-EXL3-4bpw`.

Serving: engine_commit `7387aba30`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-EXL3-4bpw", "object": "model", "created"`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 167.1 | 4096 | 431.0 | 0.0 | 2.58 | river-capacity |
| thinking on | 10/10 (100.0%) | 166.2 | 50176 | 605.5 | 849.4 | 3.64 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 165.2 | 62.0 | 0.38 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 231.8 | 145.4 | 1.59x | 4/4 | 2.86 tok/rnd (40%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: river-capacity); 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 849 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 165.2 tok/s |
| speculative | pass: drafted 231.8 vs plain 145.4 tok/s (1.59x); greedy parity 4/4 exact; engine 2.86 tok/rnd, 40% accept, 12.3 ms/rnd |

## 2026-12-09 04:13: run `20261208-221318-logic`

Plan logic, done; served as `Qwen4-35B-A3B-EXL3-4bpw`.

Serving: engine_commit `5c0d6d280`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-EXL3-4bpw", "object": "model", "created"`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 185.5 | 4096 | 676.8 | 0.0 | 3.65 | river-capacity |
| thinking on | 10/10 (100.0%) | 161.7 | 50176 | 571.7 | 771.5 | 3.54 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 164.8 | 61.2 | 0.37 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 232.8 | 112.1 | 2.08x | 4/4 | 3.02 tok/rnd (40%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: river-capacity); 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 771 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 164.8 tok/s |
| speculative | pass: drafted 232.8 vs plain 112.1 tok/s (2.08x); greedy parity 4/4 exact; engine 3.02 tok/rnd, 40% accept, 13.0 ms/rnd |

## 2026-12-09 01:12: run `20261208-191242-logic`

Plan logic, done; served as `Qwen4-35B-A3B-EXL3-4bpw`.

Serving: engine_commit `c012818ec`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-EXL3-4bpw", "object": "model", "created"`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 166.2 | 4096 | 676.8 | 0.0 | 4.07 | river-capacity |
| thinking on | 10/10 (100.0%) | 153.4 | 50176 | 571.7 | 771.5 | 3.73 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 150.0 | 61.2 | 0.41 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 209.8 | 106.9 | 1.96x | 4/4 | 3.02 tok/rnd (38%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: river-capacity); 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 771 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 150.0 tok/s |
| speculative | pass: drafted 209.8 vs plain 106.9 tok/s (1.96x); greedy parity 4/4 exact; engine 3.02 tok/rnd, 38% accept, 14.4 ms/rnd |

## 2026-12-08 23:32: run `20261208-173257-logic`

Plan logic, done; served as `Qwen4-35B-A3B-EXL3-4bpw`.

Serving: engine_commit `52df8ca5e`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-EXL3-4bpw", "object": "model", "created"`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 125.1 | 4096 | 448.7 | 0.0 | 3.59 | - |
| thinking on | 10/10 (100.0%) | 134.1 | 50176 | 573.4 | 774.6 | 4.28 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 101.9 | 51.7 | 0.51 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 179.4 | 106.1 | 1.69x | 4/4 | 3.02 tok/rnd (39%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 774 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 101.9 tok/s |
| speculative | pass: drafted 179.4 vs plain 106.1 tok/s (1.69x); greedy parity 4/4 exact; engine 3.02 tok/rnd, 39% accept, 16.8 ms/rnd |

## 2026-12-08 14:38: run `20261208-083844-logic`

Plan logic, done; served as `Qwen4-35B-A3B-EXL3-4bpw`.

Serving: engine_commit `c64096cd10`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-EXL3-4bpw", "object": "model", "created"`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 125.2 | 4096 | 530.4 | 0.0 | 4.24 | - |
| thinking on | 10/10 (100.0%) | 135.7 | 50176 | 604.6 | 654.1 | 4.45 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 76.0 | 47.8 | 0.63 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 216.7 | 116.2 | 1.86x | 4/4 | 2.93 tok/rnd (38%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 654 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 76.0 tok/s |
| speculative | pass: drafted 216.7 vs plain 116.2 tok/s (1.86x); greedy parity 4/4 exact; engine 2.93 tok/rnd, 38% accept, 13.5 ms/rnd |

## 2026-12-08 14:15: run `20261208-141545-speculative`

Plan speculative, done; served as `Qwen4-35B-A3B-EXL3-4bpw`.

Serving: engine_commit `38b93e9847`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-EXL3-4bpw", "object": "model", "created"`

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 112.9 | 54.2 | 2.08x | 4/4 | 3.14 tok/rnd (33%) |

### checks

| check | result |
|---|---|
| speculative | pass: drafted 112.9 vs plain 54.2 tok/s (2.08x); greedy parity 4/4 exact; engine 3.14 tok/rnd, 33% accept, 27.8 ms/rnd |

## 2026-12-07 21:09: run `20261207-150929-logic`

Plan logic, done; served as `Qwen4-35B-A3B-EXL3-4bpw`.

Serving: engine_commit `cf51e8072c`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-EXL3-4bpw", "object": "model", "created"`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 105.6 | 4096 | 455.8 | 0.0 | 4.31 | - |
| thinking on | 10/10 (100.0%) | 116.3 | 50176 | 576.4 | 756.9 | 4.95 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 83.3 | 61.5 | 0.74 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 188.2 | 113.8 | 1.65x | 4/4 | 2.99 tok/rnd (38%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 756 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 83.3 tok/s |
| speculative | pass: drafted 188.2 vs plain 113.8 tok/s (1.65x); greedy parity 4/4 exact; engine 2.99 tok/rnd, 38% accept, 15.9 ms/rnd |

## 2026-12-07 20:44: run `20261207-144416-logic`

Plan logic, done; served as `Qwen4-35B-A3B-EXL3-4bpw`.

Serving: engine_commit `69bfb503bf`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-EXL3-4bpw", "object": "model", "created"`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 105.4 | 4096 | 455.8 | 0.0 | 4.33 | - |
| thinking on | 10/10 (100.0%) | 115.1 | 50176 | 576.4 | 756.9 | 5.01 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 82.3 | 61.5 | 0.75 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 191.4 | 115.4 | 1.66x | 4/4 | 2.99 tok/rnd (39%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 756 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 82.3 tok/s |
| speculative | pass: drafted 191.4 vs plain 115.4 tok/s (1.66x); greedy parity 4/4 exact; engine 2.99 tok/rnd, 39% accept, 15.6 ms/rnd |

## 2026-12-07 15:21: run `20261207-092135-logic`

Plan logic, done; served as `Qwen4-35B-A3B-EXL3-4bpw`.

Serving: engine_commit `9149110fa8`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-EXL3-4bpw", "object": "model", "created"`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 101.7 | 4096 | 455.8 | 0.0 | 4.48 | - |
| thinking on | 10/10 (100.0%) | 105.3 | 50176 | 576.4 | 756.9 | 5.47 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 73.8 | 61.5 | 0.83 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 187.8 | 106.0 | 1.77x | 4/4 |  |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 756 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 73.8 tok/s |
| speculative | pass: drafted 187.8 vs plain 106.0 tok/s (1.77x); greedy parity 4/4 exact |

