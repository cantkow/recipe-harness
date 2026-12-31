# Qwen4-35B-A3B EXL3 4bpw + DFlash2 on 1x NVIDIA RTX 5090 (32 GB)

Target `qwen4-35b-a3b-exl3-5090`: Qwen/Qwen4-35B-A3B EXL3 4bpw (mul1 routed experts, lossless BF16 backbone/vision/MTP, FP8 PLE) + RadixArk DFlash2 block-8 drafter (default, optional Blackfrost/MTP) + vision, TensorFold native CUDA on one RTX 5090 (bf16 KV, 262k, 1 stream, vision). Engine: TensorFold native, CUDA. Weights: EXL3 4.0bpw, 35B-A3B params, 22.9 GiB weights, 61.8 GiB disk (22.85 GiB GPU weights + 38.15 GiB mmap'd BF16 PLE + 0.74 GiB DFlash2). Recipe: [github.com/cantkow/qwen4-35b-a3b-exl3-5090](https://github.com/cantkow/qwen4-35b-a3b-exl3-5090). Rendered from `stats/qwen4-35b-a3b-exl3-5090.json` (7 runs); aggregate tok/s, total (a stream).

## 2026-12-09 17:08: run `20261209-170850-prefill-32k`

Plan prefill-32k, done; served as `Qwen4-35B-A3B-EXL3-4bpw`.

Serving: recipe_commit `c8d31c8`; engine_commit `1821594263`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-EXL3-4bpw", "object": "model", "created"`

### checks

| check | result |
|---|---|
| memory-idle | measured: gpu: 24808 MiB, 32607 MiB |
| prefill-off | measured: 2219 tokens 12680.0 tok/s (0.175 s), 8773 tokens 13496.9 tok/s (0.65 s), 17489 tokens 13599.5 tok/s (1.286 s), 32819 tokens 13411.9 tok/s (2.447 s) |
| prefill-thinking | measured: 2232 tokens 12754.3 tok/s (0.175 s), 8769 tokens 13553.3 tok/s (0.647 s), 17517 tokens 13589.6 tok/s (1.289 s), 32824 tokens 13535.7 tok/s (2.425 s) |
| memory-busy | measured: gpu: 24808 MiB, 32607 MiB |

## 2026-12-09 17:07: run `20261209-170755-logic`

Plan logic, done; served as `Qwen4-35B-A3B-EXL3-4bpw`.

Serving: recipe_commit `c8d31c8`; engine_commit `1821594263`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-EXL3-4bpw", "object": "model", "created"`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 471.6 | 4096 | 501.4 | 0.0 | 1.06 | - |
| thinking on | 10/10 (100.0%) | 479.0 | 50176 | 554.2 | 635.4 | 1.16 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 308.7 | 53.7 | 0.17 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 354.4 | 170.8 | 2.07x | 4/4 | 3.03 tok/rnd (31%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 635 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 308.7 tok/s |
| speculative | pass: drafted 354.4 vs plain 170.8 tok/s (2.07x); greedy parity 4/4 exact; engine 3.03 tok/rnd, 31% accept, 8.6 ms/rnd |

## 2026-12-09 17:05: run `20261209-170523-prefill-32k`

Plan prefill-32k, done; served as `Qwen4-35B-A3B-EXL3-4bpw`.

Serving: recipe_commit `ba32b36`; engine_commit `2e03d1263d`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-EXL3-4bpw", "object": "model", "created"`

### checks

| check | result |
|---|---|
| memory-idle | measured: gpu: 24808 MiB, 32607 MiB |
| prefill-off | measured: 2244 tokens 7684.9 tok/s (0.292 s), 8801 tokens 12378.3 tok/s (0.711 s), 17517 tokens 13537.1 tok/s (1.294 s), 32765 tokens 13281.3 tok/s (2.467 s) |
| prefill-thinking | measured: 2243 tokens 12530.7 tok/s (0.179 s), 8802 tokens 13625.4 tok/s (0.646 s), 17564 tokens 13583.9 tok/s (1.293 s), 32832 tokens 13308.5 tok/s (2.467 s) |
| memory-busy | measured: gpu: 24808 MiB, 32607 MiB |

## 2026-12-09 17:04: run `20261209-170414-logic`

Plan logic, done; served as `Qwen4-35B-A3B-EXL3-4bpw`.

Serving: recipe_commit `ba32b36`; engine_commit `2e03d1263d`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-EXL3-4bpw", "object": "model", "created"`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 434.0 | 4096 | 501.4 | 0.0 | 1.16 | - |
| thinking on | 10/10 (100.0%) | 440.6 | 50176 | 554.2 | 635.4 | 1.26 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 225.2 | 53.7 | 0.24 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 331.2 | 170.8 | 1.94x | 4/4 | 3.04 tok/rnd (33%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 635 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 225.2 tok/s |
| speculative | pass: drafted 331.2 vs plain 170.8 tok/s (1.94x); greedy parity 4/4 exact; engine 3.04 tok/rnd, 33% accept, 9.2 ms/rnd |

## 2026-12-07 19:44: run `20261207-194418-full`

Plan full, done; served as `Qwen4-35B-A3B-EXL3-4bpw`.

Serving: recipe_commit `ba32b36`; engine_commit `2e03d1263`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-EXL3-4bpw", "object": "model", "created"`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 366.2 | 4096 | 510.7 | 0.0 | 1.39 | - |
| thinking on | 10/10 (100.0%) | 401.5 | 50176 | 579.4 | 643.4 | 1.44 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 224.5 | 53.2 | 0.24 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 293.4 | 153.2 | 1.92x | 4/4 | 3.02 tok/rnd (32%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: gpu: 24594 MiB, 32607 MiB |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 643 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 224.5 tok/s |
| speculative | pass: drafted 293.4 vs plain 153.2 tok/s (1.92x); greedy parity 4/4 exact; engine 3.02 tok/rnd, 32% accept, 10.3 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |

## 2026-12-07 07:29: run `20261207-072937-logic`

Plan logic, done; served as `Qwen4-35B-A3B-EXL3-4bpw`.

Serving: recipe_commit `a29e1be`; engine_commit `2e03d1263`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-EXL3-4bpw", "object": "model", "created"`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 367.7 | 4096 | 510.7 | 0.0 | 1.39 | - |
| thinking on | 10/10 (100.0%) | 395.5 | 50176 | 579.4 | 643.4 | 1.47 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 244.4 | 53.2 | 0.22 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 292.8 | 153.2 | 1.91x | 4/4 | 3.01 tok/rnd (33%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 643 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 244.4 tok/s |
| speculative | pass: drafted 292.8 vs plain 153.2 tok/s (1.91x); greedy parity 4/4 exact; engine 3.01 tok/rnd, 33% accept, 10.3 ms/rnd |

## 2026-12-07 05:19: run `20261207-051917-logic`

Plan logic, done; served as `Qwen4-35B-A3B-EXL3-4bpw`.

Serving: recipe_commit `4afb014`; engine_commit `2e03d1263`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-EXL3-4bpw", "object": "model", "created"`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 369.4 | 4096 | 510.7 | 0.0 | 1.38 | - |
| thinking on | 10/10 (100.0%) | 403.5 | 50176 | 579.4 | 643.4 | 1.44 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 249.2 | 53.2 | 0.21 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 287.2 | 153.2 | 1.87x | 4/4 | 2.97 tok/rnd (31%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 643 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 249.2 tok/s |
| speculative | pass: drafted 287.2 vs plain 153.2 tok/s (1.87x); greedy parity 4/4 exact; engine 2.97 tok/rnd, 31% accept, 10.3 ms/rnd |

