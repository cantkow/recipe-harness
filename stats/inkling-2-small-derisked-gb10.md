# Inkling-2-Small-DERISKED on 2x NVIDIA DGX Spark (GB10, 128 GB unified each), TP=2 over RoCE

Target `inkling-2-small-derisked-gb10`: Inkling-2-Small-DERISKED (512k context, vision + reasoning), TensorFold native CUDA on 2x NVIDIA DGX Spark (TP=2 over RoCE). Engine: TensorFold native, CUDA. Rendered from `stats/inkling-2-small-derisked-gb10.json` (1 runs); aggregate tok/s, total (a stream).

## 2026-12-05 16:46: run `20261205-164648-logic`

Plan logic, done; served as `Inkling-2-Small-DERISKED`.

Serving: served_model `{"object": "list", "data": [{"id": "Inkling-2-Small-DERISKED", "object": "model", "created`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 29.3 | 4096 | 561.7 | 0.0 | 19.15 | - |
| thinking on | 10/10 (100.0%) | 32.3 | 50176 | 599.0 | 1704.8 | 18.56 | - |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1704 chars), 0 leaks |

