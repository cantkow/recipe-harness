# Amazon Ergo (1.1T / 55B active), EXL3 mul1 5.0 bpw + Ergo-dspark on 2x Apple M5 Ultra (512 GB unified each), Thunderbolt 5 RDMA (MCDMA), macOS

Target `ergo-exl3-2x-m5-ultra`: Amazon Ergo 1.1T EXL3 5.0 bpw + Ergo-dspark, TensorFold native Metal TP=2+EP=2 over TB5 RDMA on 2x M5 Ultra 512 GB. Engine: TensorFold native, Metal 4 (families/ergo MTL4CommandQueue + async SharedEvent RDMA + EXL3 mul1 + Ergo-dspark). Recipe: [github.com/BobClawblaw/ergo-exl3-2x-m5-ultra](https://github.com/BobClawblaw/ergo-exl3-2x-m5-ultra). Rendered from `stats/ergo-exl3-2x-m5-ultra.json` (10 runs); aggregate tok/s, total (a stream).

## 2026-12-06 06:50: run `20261206-065035-logic`

Plan logic, done; served as `amazon-ergo`.

Serving: engine_commit `3f6c93580`; binary_sha256 `f89d8b3e983cf806cd95a53bc9507517cd2b8c4eb946d34860ee3cfb938feaf2`; served_model `{"object": "list", "data": [{"id": "amazon-ergo", "object": "model", "created": 1796561435`; chip `Apple M5 Ultra; 549755813888; 491520`; suite_commit `b3b0ef38b8bc`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 6/10 (60.0%) | 17.0 | 4096 | 221.4 | 0.0 | 13.03 | river-capacity, knights-knaves, state-tracking, adversarial-pigeonhole |
| thinking on | 10/10 (100.0%) | 15.7 | 50176 | 605.3 | 1593.5 | 38.53 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 22.2 | 10.2 | 2.18x | 4/4 |  |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 6/10 right (missed: river-capacity, knights-knaves, state-tracking, adversarial-pigeonhole); 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1593 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | measured: vision skipped: model advertises capabilities.vision = false (text-only) |
| speculative | pass: drafted 22.2 vs plain 10.2 tok/s (2.18x); greedy parity 4/4 exact |

## 2026-12-06 02:22: run `20261206-022208-logic`

Plan logic, done; served as `amazon-ergo`.

Serving: engine_commit `f870e3fbc`; binary_sha256 `24a46fc30d68af604a1ccf496906f4c2059cea5a96158b73b8c199937c3eb409`; served_model `{"object": "list", "data": [{"id": "amazon-ergo", "object": "model", "created": 1796545328`; chip `Apple M5 Ultra; 549755813888; 491520`; suite_commit `b3b0ef38b8bc`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 7/10 (70.0%) | 10.2 | 4096 | 182.8 | 0.0 | 17.89 | knights-knaves, adversarial-pigeonhole, modular-crt |
| thinking on | 10/10 (100.0%) | 8.5 | 50176 | 851.2 | 1745.6 | 100.55 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 21.2 | 10.0 | 2.12x | 4/4 |  |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 7/10 right (missed: knights-knaves, adversarial-pigeonhole, modular-crt); 0 errors, 0 cut at 4096 tok |
| logic-thinking | FAIL: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1745 chars), 1 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | measured: vision skipped: model advertises capabilities.vision = false (text-only) |
| speculative | pass: drafted 21.2 vs plain 10.0 tok/s (2.12x); greedy parity 4/4 exact |

## 2026-12-06 02:00: run `20261206-020001-logic`

Plan logic, done; served as `amazon-ergo`.

Serving: engine_commit `01eed5e91`; binary_sha256 `d80a439d573b27d4fb27e6b696d00b99305a9a255b8d8e383e171b0e1ee77107`; served_model `{"object": "list", "data": [{"id": "amazon-ergo", "object": "model", "created": 1796544002`; chip `Apple M5 Ultra; 549755813888; 491520`; suite_commit `b3b0ef38b8bc`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 6/10 (60.0%) | 10.4 | 4096 | 148.7 | 0.0 | 14.31 | river-capacity, knights-knaves, state-tracking, adversarial-pigeonhole |
| thinking on | 8/10 (80.0%) | 8.8 | 50176 | 642.4 | 1745.7 | 73.01 | syllogism, state-tracking |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 19.9 | 10.4 | 1.91x | 4/4 |  |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 6/10 right (missed: river-capacity, knights-knaves, state-tracking, adversarial-pigeonhole); 0 errors, 0 cut at 4096 tok |
| logic-thinking | FAIL: logic (thinking on): 8/10 right (missed: syllogism, state-tracking); 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1745 chars), 1 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | FAIL: 2/5 tool cases right; failed named (calls ['book_flight', 'book_flight']); named/thinking (finish stop); named/stream (calls ['book_flight', 'book_flight']) |
| vision | measured: vision skipped: model advertises capabilities.vision = false (text-only) |
| speculative | pass: drafted 19.9 vs plain 10.4 tok/s (1.91x); greedy parity 4/4 exact |

## 2026-12-06 01:46: run `20261206-014643-speculative`

Plan speculative, done; served as `amazon-ergo`.

Serving: engine_commit `44a6fb403`; binary_sha256 `d80a439d573b27d4fb27e6b696d00b99305a9a255b8d8e383e171b0e1ee77107`; served_model `{"object": "list", "data": [{"id": "amazon-ergo", "object": "model", "created": 1796543203`; chip `Apple M5 Ultra; 549755813888; 491520`; suite_commit `b3b0ef38b8bc`

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 19.2 | 10.4 | 1.85x | 4/4 |  |

### checks

| check | result |
|---|---|
| speculative | pass: drafted 19.2 vs plain 10.4 tok/s (1.85x); greedy parity 4/4 exact |

## 2026-12-06 01:28: run `20261206-012835-speculative`

Plan speculative, done; served as `amazon-ergo`.

Serving: engine_commit `44a6fb403`; binary_sha256 `d80a439d573b27d4fb27e6b696d00b99305a9a255b8d8e383e171b0e1ee77107`; served_model `{"object": "list", "data": [{"id": "amazon-ergo", "object": "model", "created": 1796542115`; chip `Apple M5 Ultra; 549755813888; 491520`; suite_commit `b3b0ef38b8bc`

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 21.0 | 10.4 | 2.02x | 4/4 |  |

### checks

| check | result |
|---|---|
| speculative | pass: drafted 21.0 vs plain 10.4 tok/s (2.02x); greedy parity 4/4 exact |

## 2026-12-06 01:20: run `20261206-012047-speculative`

Plan speculative, done; served as `amazon-ergo`.

Serving: engine_commit `44a6fb403`; binary_sha256 `d80a439d573b27d4fb27e6b696d00b99305a9a255b8d8e383e171b0e1ee77107`; served_model `{"object": "list", "data": [{"id": "amazon-ergo", "object": "model", "created": 1796541647`; chip `Apple M5 Ultra; 549755813888; 491520`; suite_commit `b3b0ef38b8bc`

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 20.8 | 10.3 | 2.02x | 4/4 |  |

### checks

| check | result |
|---|---|
| speculative | pass: drafted 20.8 vs plain 10.3 tok/s (2.02x); greedy parity 4/4 exact |

## 2026-12-05 23:26: run `20261205-232640-logic`

Plan logic, done; served as `amazon-ergo`.

Serving: engine_commit `44a6fb403`; binary_sha256 `402ee1fc676be075209db2ed9dd87cca76e3637b9f45f141f1305e450e693861`; served_model `{"object": "list", "data": [{"id": "amazon-ergo", "object": "model", "created": 1796534800`; chip `Apple M5 Ultra; 549755813888; 491520`; suite_commit `b3b0ef38b8bc`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 7/10 (70.0%) | 9.6 | 4096 | 173.2 | 0.0 | 17.97 | knights-knaves, adversarial-pigeonhole, modular-crt |
| thinking on | 10/10 (100.0%) | 7.7 | 50176 | 597.4 | 1575.6 | 77.29 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 19.6 | 10.2 | 1.92x | 4/4 |  |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 7/10 right (missed: knights-knaves, adversarial-pigeonhole, modular-crt); 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1575 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | measured: vision skipped: model advertises capabilities.vision = false (text-only) |
| speculative | pass: drafted 19.6 vs plain 10.2 tok/s (1.92x); greedy parity 4/4 exact |

## 2026-12-05 23:10: run `20261205-231007-logic`

Plan logic, done; served as `amazon-ergo`.

Serving: engine_commit `44a6fb403`; binary_sha256 `402ee1fc676be075209db2ed9dd87cca76e3637b9f45f141f1305e450e693861`; served_model `{"object": "list", "data": [{"id": "amazon-ergo", "object": "model", "created": 1796533807`; chip `Apple M5 Ultra; 549755813888; 491520`; suite_commit `b3b0ef38b8bc`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 7/10 (70.0%) | 8.3 | 4096 | 200.7 | 0.0 | 24.25 | knights-knaves, adversarial-pigeonhole, modular-crt |
| thinking on | 10/10 (100.0%) | 8.0 | 50176 | 705.6 | 1852.3 | 88.07 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 19.8 | 10.1 | 1.96x | 4/4 |  |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 7/10 right (missed: knights-knaves, adversarial-pigeonhole, modular-crt); 0 errors, 0 cut at 4096 tok |
| logic-thinking | FAIL: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1852 chars), 1 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | measured: vision skipped: model advertises capabilities.vision = false (text-only) |
| speculative | pass: drafted 19.8 vs plain 10.1 tok/s (1.96x); greedy parity 4/4 exact |

## 2026-12-05 22:20: run `20261205-222024-logic`

Plan logic, done; served as `amazon-ergo`.

Serving: engine_commit `765a92ed3`; binary_sha256 `e8f7fa1a8d87430116dc01ad802462f6fb8a113bbc3d1c83a6cb9c54f8a19507`; served_model `{"object": "list", "data": [{"id": "amazon-ergo", "object": "model", "created": 1796530824`; chip `Apple M5 Ultra; 549755813888; 491520`; suite_commit `b3b0ef38b8bc`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 7/10 (70.0%) | 6.7 | 4096 | 186.2 | 0.0 | 27.71 | knights-knaves, adversarial-pigeonhole, modular-crt |
| thinking on | 10/10 (100.0%) | 6.3 | 50176 | 595.7 | 1689.0 | 95.22 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 14.8 | 9.6 | 1.54x | 4/4 |  |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 7/10 right (missed: knights-knaves, adversarial-pigeonhole, modular-crt); 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1689 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | measured: vision skipped: model advertises capabilities.vision = false (text-only) |
| speculative | pass: drafted 14.8 vs plain 9.6 tok/s (1.54x); greedy parity 4/4 exact |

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

