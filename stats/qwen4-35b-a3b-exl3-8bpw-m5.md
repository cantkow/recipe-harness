# Qwen4-35B-A3B EXL3 8bpw + DFlash2 on 1x Apple M5 Ultra (512 GB unified), macOS

Target `qwen4-35b-a3b-exl3-8bpw-m5`: Qwen/Qwen4-35B-A3B EXL3 8bpw (mul1 routed experts, 65K-tok Hessian calibrated, BF16/OTF-Q8 decode backbone, verbatim BF16 NAX prefill/vision/MTP, FP8 PLE) + RadixArk DFlash2 block-8 drafter (OTF Q8) + vision, TensorFold native Metal 4 NAX (7387aba30, gu_fused + TF_QWEN4_Q8_BACKBONE=1, 10,066 tok/s warm HTTP prefill + 220.2 tok/s drafted / 137.0 tok/s plain decode) on one Apple M5 Ultra (bf16 KV, 65k, vision). Engine: TensorFold native, Metal 4 NAX. Weights: EXL3 8.0bpw, 35B-A3B params, 37.9 GiB weights, 57.7 GiB disk (37.86 GiB GPU weights + 19.07 GiB FP8 PLE + 0.74 GiB DFlash2). Recipe: [github.com/cantkow/qwen4-35b-a3b-exl3-8bpw-metal](https://github.com/cantkow/qwen4-35b-a3b-exl3-8bpw-metal). Rendered from `stats/qwen4-35b-a3b-exl3-8bpw-m5.json` (8 runs); aggregate tok/s, total (a stream).

## 2026-12-09 06:12: run `20261209-001234-logic`

Plan logic, done; served as `Qwen4-35B-A3B-EXL3-8bpw`.

Serving: engine_commit `7387aba30`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-EXL3-8bpw", "object": "model", "created"`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 154.8 | 4096 | 530.5 | 0.0 | 3.43 | - |
| thinking on | 10/10 (100.0%) | 155.2 | 50176 | 617.2 | 756.8 | 3.98 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 145.4 | 64.2 | 0.44 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 220.2 | 137.0 | 1.61x | 4/4 | 2.97 tok/rnd (44%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 756 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 145.4 tok/s |
| speculative | pass: drafted 220.2 vs plain 137.0 tok/s (1.61x); greedy parity 4/4 exact; engine 2.97 tok/rnd, 44% accept, 13.5 ms/rnd |

## 2026-12-09 04:46: run `20261208-224647-logic`

Plan logic, done; served as `Qwen4-35B-A3B-EXL3-8bpw`.

Serving: engine_commit `044578755`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-EXL3-8bpw", "object": "model", "created"`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 128.3 | 4096 | 544.3 | 0.0 | 4.24 | - |
| thinking on | 10/10 (100.0%) | 132.3 | 50176 | 536.3 | 653.3 | 4.05 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 128.3 | 52.3 | 0.41 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 208.3 | 107.5 | 1.94x | 4/4 | 3.00 tok/rnd (43%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 653 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 128.3 tok/s |
| speculative | pass: drafted 208.3 vs plain 107.5 tok/s (1.94x); greedy parity 4/4 exact; engine 3.00 tok/rnd, 43% accept, 14.4 ms/rnd |

## 2026-12-09 04:14: run `20261208-221459-logic`

Plan logic, done; served as `Qwen4-35B-A3B-EXL3-8bpw`.

Serving: engine_commit `5c0d6d280`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-EXL3-8bpw", "object": "model", "created"`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 137.8 | 4096 | 544.3 | 0.0 | 3.95 | - |
| thinking on | 10/10 (100.0%) | 140.4 | 50176 | 536.3 | 653.3 | 3.82 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 118.0 | 52.3 | 0.44 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 203.2 | 103.4 | 1.97x | 4/4 | 2.99 tok/rnd (44%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 653 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 118.0 tok/s |
| speculative | pass: drafted 203.2 vs plain 103.4 tok/s (1.97x); greedy parity 4/4 exact; engine 2.99 tok/rnd, 44% accept, 14.7 ms/rnd |

## 2026-12-09 01:14: run `20261208-191457-logic`

Plan logic, done; served as `Qwen4-35B-A3B-EXL3-8bpw`.

Serving: engine_commit `c012818ec`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-EXL3-8bpw", "object": "model", "created"`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 113.6 | 4096 | 544.3 | 0.0 | 4.79 | - |
| thinking on | 10/10 (100.0%) | 126.2 | 50176 | 536.3 | 653.3 | 4.25 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 105.3 | 52.3 | 0.5 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 173.2 | 99.6 | 1.74x | 4/4 | 3.00 tok/rnd (43%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 653 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 105.3 tok/s |
| speculative | pass: drafted 173.2 vs plain 99.6 tok/s (1.74x); greedy parity 4/4 exact; engine 3.00 tok/rnd, 43% accept, 17.3 ms/rnd |

## 2026-12-08 23:35: run `20261208-173522-logic`

Plan logic, done; served as `Qwen4-35B-A3B-EXL3-8bpw`.

Serving: engine_commit `52df8ca5e`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-EXL3-8bpw", "object": "model", "created"`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 113.8 | 4096 | 606.0 | 0.0 | 5.33 | river-capacity |
| thinking on | 10/10 (100.0%) | 117.6 | 50176 | 602.1 | 698.6 | 5.12 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 88.8 | 49.0 | 0.55 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 160.4 | 99.8 | 1.61x | 4/4 | 3.09 tok/rnd (41%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: river-capacity); 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 698 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 88.8 tok/s |
| speculative | pass: drafted 160.4 vs plain 99.8 tok/s (1.61x); greedy parity 4/4 exact; engine 3.09 tok/rnd, 41% accept, 19.3 ms/rnd |

## 2026-12-07 21:11: run `20261207-151124-logic`

Plan logic, done; served as `Qwen4-35B-A3B-EXL3-8bpw`.

Serving: engine_commit `c64096cd10`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-EXL3-8bpw", "object": "model", "created"`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 94.1 | 4096 | 542.1 | 0.0 | 5.76 | river-capacity |
| thinking on | 10/10 (100.0%) | 106.9 | 50176 | 601.8 | 702.9 | 5.63 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 64.5 | 51.2 | 0.79 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 177.8 | 108.2 | 1.64x | 4/4 | 3.13 tok/rnd (42%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: river-capacity); 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 702 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 64.5 tok/s |
| speculative | pass: drafted 177.8 vs plain 108.2 tok/s (1.64x); greedy parity 4/4 exact; engine 3.13 tok/rnd, 42% accept, 17.6 ms/rnd |

## 2026-12-07 20:46: run `20261207-144638-logic`

Plan logic, done; served as `Qwen4-35B-A3B-EXL3-8bpw`.

Serving: engine_commit `69bfb503bf`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-EXL3-8bpw", "object": "model", "created"`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 93.9 | 4096 | 542.1 | 0.0 | 5.77 | river-capacity |
| thinking on | 10/10 (100.0%) | 104.9 | 50176 | 601.8 | 702.9 | 5.74 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 63.2 | 51.2 | 0.81 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 178.6 | 108.2 | 1.65x | 4/4 | 3.12 tok/rnd (43%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: river-capacity); 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 702 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 63.2 tok/s |
| speculative | pass: drafted 178.6 vs plain 108.2 tok/s (1.65x); greedy parity 4/4 exact; engine 3.12 tok/rnd, 43% accept, 17.5 ms/rnd |

## 2026-12-07 15:16: run `20261207-091648-logic`

Plan logic, done; served as `Qwen4-35B-A3B-EXL3-8bpw`.

Serving: engine_commit `9149110fa8`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-EXL3-8bpw", "object": "model", "created"`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 87.5 | 4096 | 542.1 | 0.0 | 6.2 | river-capacity |
| thinking on | 10/10 (100.0%) | 92.9 | 50176 | 601.8 | 702.9 | 6.48 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 56.9 | 51.2 | 0.9 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 171.7 | 99.5 | 1.73x | 4/4 |  |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: river-capacity); 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 702 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 56.9 tok/s |
| speculative | pass: drafted 171.7 vs plain 99.5 tok/s (1.73x); greedy parity 4/4 exact |

