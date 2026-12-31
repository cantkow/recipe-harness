# Qwen3.8-27B EXL3 4bpw + DFlash2 on 1x Apple M5 Ultra (256 GB unified), macOS

Target `qwen38-27b-exl3-4bpw-m5`: Qwen/Qwen3.8-27B EXL3 4bpw (mul1, native Metal quantizer, 6bpw lm_head, verbatim BF16 vision/embeddings) + z-lab DFlash2 drafter + vision, TensorFold native Metal 4 NAX on one Apple M5 Ultra (bf16 KV, 65k, 1 stream, vision). Engine: TensorFold native, Metal 4 NAX. Weights: EXL3 4.00bpw, 27.8B params, 15.7 GiB weights, 19.3 GiB disk (15.73 GiB EXL3 4.00bpw + 3.58 GiB DFlash2 drafter). Recipe: [github.com/cantkow/qwen38-27b-exl3-4bpw-metal](https://github.com/cantkow/qwen38-27b-exl3-4bpw-metal). Rendered from `stats/qwen38-27b-exl3-4bpw-m5.json` (2 runs); aggregate tok/s, total (a stream).

## 2026-12-07 20:22: run `20261207-142258-logic`

Plan logic, done; served as `Qwen3.8-27B-EXL3-4bpw`.

Serving: engine_commit `cc4271a6e5`; served_model `{"object": "list", "data": [{"id": "Qwen3.8-27B-EXL3-4bpw", "object": "model", "created": `

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 237.2 | 4096 | 1035.5 | 0.0 | 4.37 | - |
| thinking on | 10/10 (100.0%) | 169.8 | 50176 | 589.6 | 1607.2 | 3.47 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 94.7 | 34.5 | 0.36 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 184.5 | 36.1 | 5.11x | 4/4 | 5.33 tok/rnd (29%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1607 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 94.7 tok/s |
| speculative | pass: drafted 184.5 vs plain 36.1 tok/s (5.11x); greedy parity 4/4 exact; engine 5.33 tok/rnd, 29% accept, 28.9 ms/rnd |

## 2026-12-07 17:20: run `20261207-112052-logic`

Plan logic, done; served as `Qwen3.8-27B-EXL3-4bpw`.

Serving: engine_commit `751e3f2f70`; served_model `{"object": "list", "data": [{"id": "Qwen3.8-27B-EXL3-4bpw", "object": "model", "created": `

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 15.1 | 4096 | 1025.0 | 0.0 | 67.83 | - |
| thinking on | 10/10 (100.0%) | 10.3 | 50176 | 639.6 | 1806.3 | 62.11 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 5.8 | 34.5 | 5.96 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 11.4 | 5.6 | 2.04x | 4/4 | 5.25 tok/rnd (28%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1806 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 5.8 tok/s |
| speculative | pass: drafted 11.4 vs plain 5.6 tok/s (2.04x); greedy parity 4/4 exact; engine 5.25 tok/rnd, 28% accept, 460.6 ms/rnd |

