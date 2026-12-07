# Qwen4-35B-A3B-OBLITERATED EXL3 8bpw + DFlash2 on 1x Apple M5 Ultra (512 GB unified), macOS

Target `qwen4-35b-obliterated-exl3-8bpw-m5`: Qwen4-35B-A3B-OBLITERATED EXL3 8bpw (mul1 routed experts, 65K-tok Hessian calibrated, lossless BF16 backbone/vision, FP8 PLE) + RadixArk DFlash2 block-8 drafter (OTF Q8) + vision, TensorFold native Metal 4 NAX on one Apple M5 Ultra (bf16 KV, 65k, vision). Engine: TensorFold native, Metal 4 NAX. Recipe: [github.com/BobClawblaw/qwen4-35b-obliterated-exl3-8bpw-metal](https://github.com/BobClawblaw/qwen4-35b-obliterated-exl3-8bpw-metal). Rendered from `stats/qwen4-35b-obliterated-exl3-8bpw-m5.json` (1 runs); aggregate tok/s, total (a stream).

## 2026-12-07 09:19: run `20261207-091909-logic`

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

