# Qwen4-35B-A3B-OBLITERATED EXL3 4bpw + DFlash2 on 1x Apple M5 Ultra (512 GB unified), macOS

Target `qwen4-35b-obliterated-exl3-m5`: Qwen4-35B-A3B-OBLITERATED EXL3 4bpw (mul1 routed experts, 250x2048 Hessian calibrated, lossless BF16 backbone/vision/MTP, FP8 PLE) + RadixArk DFlash2 block-8 drafter (OTF Q8) + vision, TensorFold native Metal 4 NAX (52df8ca5e2, 2048-row NAX prefill + fused HC down+inject + GDN-v3 + GQA-8 sparse QSA) on one Apple M5 Ultra (bf16 KV, 65k, vision). Engine: TensorFold native, Metal 4 NAX. Weights: EXL3 4.0bpw, 35B-A3B params, 21.3 GiB weights, 41.1 GiB disk (21.26 GiB GPU weights + 19.07 GiB FP8 PLE + 0.74 GiB DFlash2). Recipe: [github.com/cantkow/qwen4-35b-obliterated-exl3-metal](https://github.com/cantkow/qwen4-35b-obliterated-exl3-metal). Rendered from `stats/qwen4-35b-obliterated-exl3-m5.json` (1 runs); aggregate tok/s, total (a stream).

## 2026-12-08 22:39: run `20261208-163903-logic`

Plan logic, done; served as `Qwen4-35B-A3B-OBLITERATED-EXL3-4bpw`.

Serving: served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-OBLITERATED-EXL3-4bpw", "object": "model`; engine_commit `52df8ca5e2`; recipe_commit `7a11396`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 208.6 | 4096 | 482.1 | 0.0 | 2.31 | adversarial-pigeonhole |
| thinking on | 10/10 (100.0%) | 226.5 | 50176 | 568.7 | 640.0 | 2.51 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 109.3 | 58.8 | 0.54 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 171.2 | 106.9 | 1.60x | 4/4 | 3.00 tok/rnd (35%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: adversarial-pigeonhole); 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 640 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 109.3 tok/s |
| speculative | pass: drafted 171.2 vs plain 106.9 tok/s (1.60x); greedy parity 4/4 exact; engine 3.00 tok/rnd, 35% accept, 17.5 ms/rnd |

