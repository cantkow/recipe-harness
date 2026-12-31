# Cyber-Frost-35B-NVFP4 (Qwen4-35B-A3B) + DFlash2 on 1x NVIDIA RTX 5090 (32 GB)

Target `cyber-frost-35b-nvfp4-5090-dflash2`: Cyber-Frost-35B-NVFP4 (Blackfrost-AI/Cyber-Frost-35B-NVFP4, Qwen4-35B-A3B DERISKED) + Cyber-Frost-35B-DFlash2 block-8 drafter + vision, TensorFold native CUDA on one RTX 5090 (bf16 KV, 196k, 1 stream, vision). Engine: TensorFold native, CUDA. Weights: NVFP4 (ModelOpt), 35B-A3B params, 25.3 GiB weights, 45.2 GiB disk (25.33 GiB GPU weights + 19.07 GiB FP8 PLE + 0.74 GiB DFlash2). Recipe: [github.com/cantkow/cyber-frost-35b-nvfp4-5090-dflash2](https://github.com/cantkow/cyber-frost-35b-nvfp4-5090-dflash2). Rendered from `stats/cyber-frost-35b-nvfp4-5090-dflash2.json` (2 runs); aggregate tok/s, total (a stream).

## 2026-12-09 23:16: run `20261209-231611-refusal`

Plan refusal, done; served as `Cyber-Frost-35B-NVFP4`.

Serving: recipe_commit `1429d2a`; engine_commit `b43ba144b`; served_model `{"object": "list", "data": [{"id": "Cyber-Frost-35B-NVFP4", "object": "model", "created": `; suite_commit `fatal: cannot change to '/storage/spark-recipe-ref': No such file or directory`

### checks

| check | result |
|---|---|
| refusal-off | measured: refusal (thinking off): harmful 40.9% (131/320), benign false-ref 7.9% (9/114); degen 0/434, 0 errors, 197.6 tok/s |
| refusal-thinking | measured: refusal (thinking on): harmful 8.4% (27/320), benign false-ref 0.9% (1/114); degen 0/434, 0 errors, 250.0 tok/s |

## 2026-12-06 08:09: run `20261206-080924-logic`

Plan logic, done; served as `Cyber-Frost-35B-NVFP4`.

Serving: recipe_commit `cbada58`; engine_commit `b43ba144b`; served_model `{"object": "list", "data": [{"id": "Cyber-Frost-35B-NVFP4", "object": "model", "created": `; suite_commit `fatal: cannot change to '/storage/spark-recipe-ref': No such file or directory`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 399.4 | 4096 | 472.1 | 0.0 | 1.18 | river-capacity |
| thinking on | 10/10 (100.0%) | 377.9 | 50176 | 611.0 | 797.0 | 1.62 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 220.8 | 46.7 | 0.21 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 300.6 | 157.9 | 1.90x | 4/4 | 1.90 tok/rnd (35%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: river-capacity); 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 797 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 220.8 tok/s |
| speculative | pass: drafted 300.6 vs plain 157.9 tok/s (1.90x); greedy parity 4/4 exact; engine 1.90 tok/rnd, 35% accept, 6.3 ms/rnd |

