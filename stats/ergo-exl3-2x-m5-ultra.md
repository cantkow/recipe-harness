# Amazon Ergo (1.1T / 55B active), EXL3 mul1 5.0 bpw + Ergo-dspark on 2x Apple M5 Ultra (512 GB unified each), Thunderbolt 5 RDMA (MCDMA), macOS

Target `ergo-exl3-2x-m5-ultra`: Amazon Ergo 1.1T EXL3 5.0 bpw + Ergo-dspark, TensorFold native Metal TP=2+EP=2 over TB5 RDMA on 2x M5 Ultra 512 GB. Engine: TensorFold native, Metal 4 (families/ergo MTL4CommandQueue + async SharedEvent RDMA + EXL3 mul1 + Ergo-dspark). Rendered from `stats/ergo-exl3-2x-m5-ultra.json` (1 runs); aggregate tok/s, total (a stream).

## 2026-12-05 20:40: run `20261205-204039-logic`

Plan logic, done; served as `amazon-ergo`.

Serving: engine_commit `4984a6cd5`; binary_sha256 `d3dd582e50ee833d94cb3c50f4b25152768c6cd9cb4d3a491f9c035339174dfb`; served_model `{"object": "list", "data": [{"id": "amazon-ergo", "object": "model", "created": 1796524839`; chip `Apple M5 Ultra; 549755813888; 491520`; suite_commit `b3b0ef38b8bc`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 7/10 (70.0%) | 9.7 | 4096 | 167.0 | 0.0 | 17.19 | knights-knaves, adversarial-pigeonhole, modular-crt |
| thinking on | 10/10 (100.0%) | 7.7 | 50176 | 654.2 | 1772.1 | 84.47 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 21.4 | 10.5 | 2.04x | 1/4 |  |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 7/10 right (missed: knights-knaves, adversarial-pigeonhole, modular-crt); 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1772 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | measured: vision skipped: model advertises capabilities.vision = false (text-only) |
| speculative | FAIL: drafted 21.4 vs plain 10.5 tok/s (2.04x); greedy parity 1/4 (diff: prose, code, list) |

