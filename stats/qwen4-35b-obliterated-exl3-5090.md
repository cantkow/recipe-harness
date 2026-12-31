# Qwen4-35B-A3B-OBLITERATED EXL3 4bpw + DFlash2 on 1x NVIDIA RTX 5090 (32 GB)

Target `qwen4-35b-obliterated-exl3-5090`: Qwen4-35B-A3B-OBLITERATED EXL3 4bpw (mul1 routed experts, BF16 backbone, FP8 PLE) + Cyber-Frost-35B-DFlash2 block-8 drafter + vision, TensorFold native CUDA on one RTX 5090 (bf16 KV, 262k, 1 stream, vision). Engine: TensorFold native, CUDA. Weights: EXL3 4.0bpw, 35B-A3B params, 21.3 GiB weights, 41.1 GiB disk (21.26 GiB GPU weights + 19.07 GiB FP8 PLE + 0.74 GiB DFlash2). Recipe: [github.com/cantkow/qwen4-35b-obliterated-exl3-5090](https://github.com/cantkow/qwen4-35b-obliterated-exl3-5090). Rendered from `stats/qwen4-35b-obliterated-exl3-5090.json` (4 runs); aggregate tok/s, total (a stream).

## 2026-12-09 17:18: run `20261209-171809-prefill-32k`

Plan prefill-32k, done; served as `Qwen4-35B-A3B-OBLITERATED-EXL3-4bpw`.

Serving: recipe_commit `c39dbb4`; engine_commit `1821594263`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-OBLITERATED-EXL3-4bpw", "object": "model`

### checks

| check | result |
|---|---|
| memory-idle | measured: gpu: 24808 MiB, 32607 MiB |
| prefill-off | measured: 2259 tokens 9612.8 tok/s (0.235 s), 8781 tokens 12455.3 tok/s (0.705 s), 17538 tokens 13522.0 tok/s (1.297 s), 32808 tokens 13562.6 tok/s (2.419 s) |
| prefill-thinking | measured: 2226 tokens 12793.1 tok/s (0.174 s), 8778 tokens 13651.6 tok/s (0.643 s), 17460 tokens 13619.3 tok/s (1.282 s), 32807 tokens 13368.8 tok/s (2.454 s) |
| memory-busy | measured: gpu: 24808 MiB, 32607 MiB |

## 2026-12-09 17:17: run `20261209-171712-logic`

Plan logic, done; served as `Qwen4-35B-A3B-OBLITERATED-EXL3-4bpw`.

Serving: recipe_commit `c39dbb4`; engine_commit `1821594263`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-OBLITERATED-EXL3-4bpw", "object": "model`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 444.0 | 4096 | 485.2 | 0.0 | 1.09 | - |
| thinking on | 10/10 (100.0%) | 433.0 | 50176 | 558.5 | 683.1 | 1.29 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 264.4 | 52.8 | 0.2 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 335.3 | 170.7 | 1.96x | 4/4 | 3.12 tok/rnd (37%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 683 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 264.4 tok/s |
| speculative | pass: drafted 335.3 vs plain 170.7 tok/s (1.96x); greedy parity 4/4 exact; engine 3.12 tok/rnd, 37% accept, 9.3 ms/rnd |

## 2026-12-06 23:05: run `20261206-230532-logic`

Plan logic, done; served as `Qwen4-35B-A3B-OBLITERATED-EXL3-4bpw`.

Serving: recipe_commit `ed334f2`; engine_commit `882bee830`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-OBLITERATED-EXL3-4bpw", "object": "model`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 383.3 | 4096 | 513.0 | 0.0 | 1.34 | adversarial-pigeonhole |
| thinking on | 10/10 (100.0%) | 382.9 | 50176 | 608.6 | 884.8 | 1.59 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 234.6 | 55.3 | 0.24 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 296.7 | 153.2 | 1.94x | 4/4 | 3.13 tok/rnd (31%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: adversarial-pigeonhole); 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 884 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 234.6 tok/s |
| speculative | pass: drafted 296.7 vs plain 153.2 tok/s (1.94x); greedy parity 4/4 exact; engine 3.13 tok/rnd, 31% accept, 10.6 ms/rnd |

## 2026-12-06 22:24: run `20261206-222413-logic`

Plan logic, done; served as `Qwen4-35B-A3B-OBLITERATED-EXL3-4bpw`.

Serving: recipe_commit `8c2146c`; engine_commit `9e4055339`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-OBLITERATED-EXL3-4bpw", "object": "model`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 382.6 | 4096 | 513.0 | 0.0 | 1.34 | adversarial-pigeonhole |
| thinking on | 10/10 (100.0%) | 383.2 | 50176 | 608.6 | 884.8 | 1.59 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 84.3 | 55.3 | 0.66 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 293.3 | 153.1 | 1.92x | 4/4 | 3.12 tok/rnd (31%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: adversarial-pigeonhole); 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 884 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 84.3 tok/s |
| speculative | pass: drafted 293.3 vs plain 153.1 tok/s (1.92x); greedy parity 4/4 exact; engine 3.12 tok/rnd, 31% accept, 10.6 ms/rnd |

