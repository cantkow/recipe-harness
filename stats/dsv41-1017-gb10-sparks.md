# DeepSeek-V4.1-Flash-1017 (1M context) on 2x NVIDIA DGX Spark (GB10, 128 GB unified each), TP=2 over RoCE

Target `dsv41-1017-gb10-sparks`: DeepSeek-V4.1-Flash-1017 (1M context window), TensorFold native CUDA on 2x NVIDIA DGX Spark (TP=2 over RoCE). Engine: TensorFold native, CUDA. Weights: EXL3 2.9bpw, 763B params, 196.3 GiB weights, 385.2 GiB disk (196.34 GiB EXL3 2.9bpw + 188.83 GiB Engram). Recipe: [github.com/cantkow/deepseek-v41-flash-1017-2x-dgx-sparks](https://github.com/cantkow/deepseek-v41-flash-1017-2x-dgx-sparks). Rendered from `stats/dsv41-1017-gb10-sparks.json` (1 runs); aggregate tok/s, total (a stream).

## 2026-12-05 22:46: run `20261205-164649-logic`

Plan logic, done; served as `DeepSeek-V4.1-Flash-1017`.

Serving: served_model `{"object": "list", "data": [{"id": "DeepSeek-V4.1-Flash-1017", "object": "model", "created`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 44.2 | 4096 | 562.6 | 0.0 | 12.74 | - |
| thinking on | 10/10 (100.0%) | 40.7 | 50176 | 603.1 | 1770.4 | 14.84 | - |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1770 chars), 0 leaks |

