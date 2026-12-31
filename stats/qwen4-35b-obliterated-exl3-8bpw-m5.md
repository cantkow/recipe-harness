# Qwen4-35B-A3B-OBLITERATED EXL3 8bpw + DFlash2 on 1x Apple M5 Ultra (512 GB unified), macOS

Target `qwen4-35b-obliterated-exl3-8bpw-m5`: Qwen4-35B-A3B-OBLITERATED EXL3 8bpw (mul1 routed experts, 65K-tok Hessian calibrated, BF16/OTF-Q8 decode backbone, verbatim BF16 NAX prefill/vision, FP8 PLE) + RadixArk DFlash2 block-8 drafter (OTF Q8) + vision, TensorFold native Metal 4 NAX (7387aba30, gu_fused + TF_QWEN4_Q8_BACKBONE=1, 9,971 tok/s warm HTTP prefill + 209.2 tok/s drafted / 136.6 tok/s plain decode) on one Apple M5 Ultra (bf16 KV, 65k, vision). Engine: TensorFold native, Metal 4 NAX. Weights: EXL3 8.0bpw, 35B-A3B params, 36.3 GiB weights, 56.1 GiB disk (36.26 GiB GPU weights + 19.07 GiB FP8 PLE + 0.74 GiB DFlash2). Recipe: [github.com/cantkow/qwen4-35b-obliterated-exl3-8bpw-metal](https://github.com/cantkow/qwen4-35b-obliterated-exl3-8bpw-metal). Rendered from `stats/qwen4-35b-obliterated-exl3-8bpw-m5.json` (7 runs); aggregate tok/s, total (a stream).

## 2026-12-09 06:16: run `20261209-001601-logic`

Plan logic, done; served as `Qwen4-35B-A3B-OBLITERATED-EXL3-8bpw`.

Serving: engine_commit `7387aba30`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-OBLITERATED-EXL3-8bpw", "object": "model`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 142.0 | 4096 | 449.7 | 0.0 | 3.17 | - |
| thinking on | 10/10 (100.0%) | 143.1 | 50176 | 655.9 | 921.3 | 4.58 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 132.1 | 49.2 | 0.37 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 209.2 | 136.6 | 1.53x | 4/4 | 2.89 tok/rnd (44%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 921 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 132.1 tok/s |
| speculative | pass: drafted 209.2 vs plain 136.6 tok/s (1.53x); greedy parity 4/4 exact; engine 2.89 tok/rnd, 44% accept, 13.8 ms/rnd |

## 2026-12-09 04:16: run `20261208-221648-logic`

Plan logic, done; served as `Qwen4-35B-A3B-OBLITERATED-EXL3-8bpw`.

Serving: engine_commit `5c0d6d280`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-OBLITERATED-EXL3-8bpw", "object": "model`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 142.0 | 4096 | 679.9 | 0.0 | 4.79 | river-capacity |
| thinking on | 10/10 (100.0%) | 139.0 | 50176 | 594.7 | 709.8 | 4.28 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 128.3 | 61.7 | 0.48 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 197.9 | 103.5 | 1.91x | 4/4 | 3.01 tok/rnd (43%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: river-capacity); 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 709 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 128.3 tok/s |
| speculative | pass: drafted 197.9 vs plain 103.5 tok/s (1.91x); greedy parity 4/4 exact; engine 3.01 tok/rnd, 43% accept, 15.2 ms/rnd |

## 2026-12-09 01:17: run `20261208-191729-logic`

Plan logic, done; served as `Qwen4-35B-A3B-OBLITERATED-EXL3-8bpw`.

Serving: engine_commit `c012818ec`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-OBLITERATED-EXL3-8bpw", "object": "model`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 115.8 | 4096 | 679.9 | 0.0 | 5.87 | river-capacity |
| thinking on | 10/10 (100.0%) | 121.9 | 50176 | 594.7 | 709.8 | 4.88 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 109.6 | 61.7 | 0.56 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 162.8 | 99.8 | 1.63x | 4/4 | 2.98 tok/rnd (42%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: river-capacity); 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 709 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 109.6 tok/s |
| speculative | pass: drafted 162.8 vs plain 99.8 tok/s (1.63x); greedy parity 4/4 exact; engine 2.98 tok/rnd, 42% accept, 18.3 ms/rnd |

## 2026-12-08 23:40: run `20261208-174029-logic`

Plan logic, done; served as `Qwen4-35B-A3B-OBLITERATED-EXL3-8bpw`.

Serving: engine_commit `52df8ca5e`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-OBLITERATED-EXL3-8bpw", "object": "model`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 121.9 | 4096 | 504.5 | 0.0 | 4.14 | - |
| thinking on | 10/10 (100.0%) | 130.1 | 50176 | 569.2 | 621.6 | 4.38 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 95.5 | 54.7 | 0.57 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 168.1 | 99.9 | 1.68x | 4/4 | 2.89 tok/rnd (40%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 621 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 95.5 tok/s |
| speculative | pass: drafted 168.1 vs plain 99.9 tok/s (1.68x); greedy parity 4/4 exact; engine 2.89 tok/rnd, 40% accept, 17.2 ms/rnd |

## 2026-12-07 21:13: run `20261207-151337-logic`

Plan logic, done; served as `Qwen4-35B-A3B-OBLITERATED-EXL3-8bpw`.

Serving: engine_commit `c64096cd10`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-OBLITERATED-EXL3-8bpw", "object": "model`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 108.4 | 4096 | 446.4 | 0.0 | 4.12 | river-capacity |
| thinking on | 10/10 (100.0%) | 118.5 | 50176 | 574.8 | 606.7 | 4.85 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 80.5 | 68.2 | 0.85 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 217.7 | 107.3 | 2.03x | 4/4 | 3.14 tok/rnd (44%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: river-capacity); 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 606 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 80.5 tok/s |
| speculative | pass: drafted 217.7 vs plain 107.3 tok/s (2.03x); greedy parity 4/4 exact; engine 3.14 tok/rnd, 44% accept, 14.4 ms/rnd |

## 2026-12-07 20:49: run `20261207-144932-logic`

Plan logic, done; served as `Qwen4-35B-A3B-OBLITERATED-EXL3-8bpw`.

Serving: engine_commit `69bfb503bf`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-OBLITERATED-EXL3-8bpw", "object": "model`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 89.4 | 4096 | 446.4 | 0.0 | 4.99 | river-capacity |
| thinking on | 10/10 (100.0%) | 105.8 | 50176 | 574.8 | 606.7 | 5.43 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 71.6 | 68.2 | 0.95 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 181.5 | 108.9 | 1.67x | 4/4 | 3.15 tok/rnd (43%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: river-capacity); 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 606 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 71.6 tok/s |
| speculative | pass: drafted 181.5 vs plain 108.9 tok/s (1.67x); greedy parity 4/4 exact; engine 3.15 tok/rnd, 43% accept, 17.4 ms/rnd |

## 2026-12-07 15:19: run `20261207-091909-logic`

Plan logic, done; served as `Qwen4-35B-A3B-OBLITERATED-EXL3-8bpw`.

Serving: engine_commit `9149110fa8`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-OBLITERATED-EXL3-8bpw", "object": "model`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 85.7 | 4096 | 446.4 | 0.0 | 5.21 | river-capacity |
| thinking on | 10/10 (100.0%) | 96.2 | 50176 | 574.8 | 606.7 | 5.98 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 61.4 | 68.2 | 1.11 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 150.0 | 99.4 | 1.51x | 4/4 |  |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: river-capacity); 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 606 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 61.4 tok/s |
| speculative | pass: drafted 150.0 vs plain 99.4 tok/s (1.51x); greedy parity 4/4 exact |

