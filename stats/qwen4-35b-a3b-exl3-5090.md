# Qwen4-35B-A3B EXL3 4bpw + DFlash2 on 1x NVIDIA RTX 5090 (32 GB)

Target `qwen4-35b-a3b-exl3-5090`: Qwen/Qwen4-35B-A3B EXL3 4bpw (mul1 routed experts, lossless BF16 backbone/vision/MTP, FP8 PLE) + Cyber-Frost-35B-DFlash2 block-8 drafter + vision, TensorFold native CUDA on one RTX 5090 (bf16 KV, 262k, 1 stream, vision). Engine: TensorFold native, CUDA. Recipe: [github.com/BobClawblaw/qwen4-35b-a3b-exl3-5090](https://github.com/BobClawblaw/qwen4-35b-a3b-exl3-5090). Rendered from `stats/qwen4-35b-a3b-exl3-5090.json` (1 runs); aggregate tok/s, total (a stream).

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

