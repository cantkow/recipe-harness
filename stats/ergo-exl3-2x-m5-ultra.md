# Amazon Ergo (1.1T / 55B active), EXL3 4.0 bpw mcg + Q4_64 dense + Ergo-dspark on 2x Apple M5 Ultra (512 GB unified each), Thunderbolt 5 RDMA (MCDMA), macOS

Target `ergo-exl3-2x-m5-ultra`: Amazon Ergo 1.1T EXL3 4.0 bpw mcg + Q4_64 dense + Ergo-dspark, TensorFold native Metal TP=2+EP=2 over TB5 RDMA on 2x M5 Ultra 512 GB. Engine: TensorFold native, Metal 4 (families/ergo MTL4CommandQueue + A/B ping-pong INT8 RDMA + EXL3 4.0bpw + Ergo-dspark). Weights: EXL3 4.0bpw mcg + Q4 dense, 1.1T / 55B params, 552.3 GiB weights, 558.3 GiB disk (552.30 GiB EXL3 4.0bpw checkpoint + 6.03 GiB Ergo-dspark). Recipe: [github.com/cantkow/ergo-exl3-2x-m5-ultra](https://github.com/cantkow/ergo-exl3-2x-m5-ultra). Rendered from `stats/ergo-exl3-2x-m5-ultra.json` (22 runs); aggregate tok/s, total (a stream).

## 2026-12-08 03:00: run `20261207-210000-speed`

Plan speed, done; served as `amazon-ergo`.

Serving: engine_commit `437821fd2`; binary_sha256 `5db3ba700be630cb7f1a32de2be66da947dbe19990abceb9c18bc69bff8dbcc5`; served_model `{"object": "list", "data": [{"id": "amazon-ergo", "object": "model", "created": 1796698800`; chip `Apple M5 Ultra; 549755813888; 491520`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 33.5 (33.5) | 37.0 (37.0) | 40.2 (40.2) | 33.0 (33.0) | 0.15-0.28 s |
| 2 | 40.1 (20.0) | 43.0 (21.5) | 41.2 (20.6) | 43.3 (21.6) | 0.23-0.41 s |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 33.6 (33.6) | 37.0 (37.0) | 40.4 (40.4) | 33.7 (33.7) | 0.16-0.29 s |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac_rank0: System-wide memory free percentage: 28%; total = 1024.00M  us |
| turns | measured: resumed == again: True; cold (padded) not compared: 5576 prompt tokens (cached 0) against 5575; cached 5491 of 5575; ttft resumed 0.32s, cold 4.417s |
| memory-busy | measured: mac_rank0: System-wide memory free percentage: 28%; total = 1024.00M  us |

## 2026-12-08 02:52: run `20261207-205221-logic`

Plan logic, done; served as `amazon-ergo`.

Serving: engine_commit `5743ce6ff`; binary_sha256 `5db3ba700be630cb7f1a32de2be66da947dbe19990abceb9c18bc69bff8dbcc5`; served_model `{"object": "list", "data": [{"id": "amazon-ergo", "object": "model", "created": 1796698341`; chip `Apple M5 Ultra; 549755813888; 491520`; suite_commit `b3b0ef38b8bc`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 22.6 | 4096 | 340.8 | 0.0 | 15.08 | adversarial-pigeonhole |
| thinking on | 10/10 (100.0%) | 20.0 | 50176 | 645.9 | 1765.8 | 32.25 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 35.9 | 26.2 | 1.37x | 4/4 |  |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: adversarial-pigeonhole); 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1765 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | FAIL: 3/5 tool cases right; failed named (calls ['book_flight', 'book_flight', 'book_flight', 'book_flight']); named/stream (calls ['book_flight', 'book_flight', 'book_flight', 'book_flight']) |
| vision | measured: vision skipped: model advertises capabilities.vision = false (text-only) |
| speculative | pass: drafted 35.9 vs plain 26.2 tok/s (1.37x); greedy parity 4/4 exact |

## 2026-12-06 12:50: run `20261206-065035-logic`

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

## 2026-12-06 12:43: run `20261206-064331-speculative`

Plan speculative, done; served as `amazon-ergo`.

Serving: engine_commit `f870e3fbc`; binary_sha256 `f89d8b3e983cf806cd95a53bc9507517cd2b8c4eb946d34860ee3cfb938feaf2`; served_model `{"object": "list", "data": [{"id": "amazon-ergo", "object": "model", "created": 1796561011`; chip `Apple M5 Ultra; 549755813888; 491520`; suite_commit `b3b0ef38b8bc`

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 23.8 | 13.6 | 1.75x | 4/4 |  |

### checks

| check | result |
|---|---|
| speculative | pass: drafted 23.8 vs plain 13.6 tok/s (1.75x); greedy parity 4/4 exact |

## 2026-12-06 12:35: run `20261206-063504-tools`

Plan tools, done; served as `amazon-ergo`.

Serving: engine_commit `f870e3fbc`; binary_sha256 `d5b841df9eedd579f1306470ac0488a1501de45fe867733d86c8d37662d8add9`; served_model `{"object": "list", "data": [{"id": "amazon-ergo", "object": "model", "created": 1796560504`; chip `Apple M5 Ultra; 549755813888; 491520`; suite_commit `b3b0ef38b8bc`

### checks

| check | result |
|---|---|
| tools | pass: 5/5 tool cases right |

## 2026-12-06 12:31: run `20261206-063155-structured`

Plan structured, done; served as `amazon-ergo`.

Serving: engine_commit `f870e3fbc`; binary_sha256 `d5b841df9eedd579f1306470ac0488a1501de45fe867733d86c8d37662d8add9`; served_model `{"object": "list", "data": [{"id": "amazon-ergo", "object": "model", "created": 1796560316`; chip `Apple M5 Ultra; 549755813888; 491520`; suite_commit `b3b0ef38b8bc`

### checks

| check | result |
|---|---|
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |

## 2026-12-06 12:28: run `20261206-062853-speculative`

Plan speculative, done; served as `amazon-ergo`.

Serving: engine_commit `f870e3fbc`; binary_sha256 `d5b841df9eedd579f1306470ac0488a1501de45fe867733d86c8d37662d8add9`; served_model `{"object": "list", "data": [{"id": "amazon-ergo", "object": "model", "created": 1796560133`; chip `Apple M5 Ultra; 549755813888; 491520`; suite_commit `b3b0ef38b8bc`

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 22.6 | 9.9 | 2.28x | 4/4 |  |

### checks

| check | result |
|---|---|
| speculative | pass: drafted 22.6 vs plain 9.9 tok/s (2.28x); greedy parity 4/4 exact |

## 2026-12-06 12:16: run `20261206-061626-speculative`

Plan speculative, done; served as `amazon-ergo`.

Serving: engine_commit `f870e3fbc`; binary_sha256 `5357cc97eacbe6c3bba0389852cf0c5af27e307eafa259db01395826ca626953`; served_model `{"object": "list", "data": [{"id": "amazon-ergo", "object": "model", "created": 1796559386`; chip `Apple M5 Ultra; 549755813888; 491520`; suite_commit `b3b0ef38b8bc`

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 23.0 | 10.2 | 2.25x | 2/4 |  |

### checks

| check | result |
|---|---|
| speculative | FAIL: drafted 23.0 vs plain 10.2 tok/s (2.25x); greedy parity 2/4 (diff: code, list) |

## 2026-12-06 11:47: run `20261206-054743-logic-only`

Plan logic-only, done; served as `amazon-ergo`.

Serving: engine_commit `f870e3fbc`; binary_sha256 `8ac173b0075b4af77e31300dc15c4a78ef9057f6b7dc06ff7c176a99285953be`; served_model `{"object": "list", "data": [{"id": "amazon-ergo", "object": "model", "created": 1796557663`; chip `Apple M5 Ultra; 549755813888; 491520`; suite_commit `b3b0ef38b8bc`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 6/10 (60.0%) | 12.2 | 4096 | 252.8 | 0.0 | 20.67 | river-capacity, knights-knaves, state-tracking, adversarial-pigeonhole |
| thinking on | 10/10 (100.0%) | 9.4 | 50176 | 614.2 | 1770.4 | 65.15 | - |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 6/10 right (missed: river-capacity, knights-knaves, state-tracking, adversarial-pigeonhole); 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1770 chars), 0 leaks |

## 2026-12-06 11:45: run `20261206-054508-speculative`

Plan speculative, done; served as `amazon-ergo`.

Serving: engine_commit `f870e3fbc`; binary_sha256 `8ac173b0075b4af77e31300dc15c4a78ef9057f6b7dc06ff7c176a99285953be`; served_model `{"object": "list", "data": [{"id": "amazon-ergo", "object": "model", "created": 1796557508`; chip `Apple M5 Ultra; 549755813888; 491520`; suite_commit `b3b0ef38b8bc`

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 21.0 | 10.2 | 2.06x | 4/4 |  |

### checks

| check | result |
|---|---|
| speculative | pass: drafted 21.0 vs plain 10.2 tok/s (2.06x); greedy parity 4/4 exact |

## 2026-12-06 11:29: run `20261206-052940-structured`

Plan structured, done; served as `amazon-ergo`.

Serving: engine_commit `f870e3fbc`; binary_sha256 `6973fbf202cad9d277f162ef66b50c0e1df7f50e7056acdadd649a657c6f6954`; served_model `{"object": "list", "data": [{"id": "amazon-ergo", "object": "model", "created": 1796556580`; chip `Apple M5 Ultra; 549755813888; 491520`; suite_commit `b3b0ef38b8bc`

### checks

| check | result |
|---|---|
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |

## 2026-12-06 11:29: run `20261206-052900-tools`

Plan tools, done; served as `amazon-ergo`.

Serving: engine_commit `f870e3fbc`; binary_sha256 `6973fbf202cad9d277f162ef66b50c0e1df7f50e7056acdadd649a657c6f6954`; served_model `{"object": "list", "data": [{"id": "amazon-ergo", "object": "model", "created": 1796556540`; chip `Apple M5 Ultra; 549755813888; 491520`; suite_commit `b3b0ef38b8bc`

### checks

| check | result |
|---|---|
| tools | pass: 5/5 tool cases right |

## 2026-12-06 11:26: run `20261206-052627-speculative`

Plan speculative, done; served as `amazon-ergo`.

Serving: engine_commit `f870e3fbc`; binary_sha256 `6973fbf202cad9d277f162ef66b50c0e1df7f50e7056acdadd649a657c6f6954`; served_model `{"object": "list", "data": [{"id": "amazon-ergo", "object": "model", "created": 1796556387`; chip `Apple M5 Ultra; 549755813888; 491520`; suite_commit `b3b0ef38b8bc`

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 21.4 | 10.2 | 2.10x | 4/4 |  |

### checks

| check | result |
|---|---|
| speculative | pass: drafted 21.4 vs plain 10.2 tok/s (2.10x); greedy parity 4/4 exact |

## 2026-12-06 08:22: run `20261206-022208-logic`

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

## 2026-12-06 08:00: run `20261206-020001-logic`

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

## 2026-12-06 07:46: run `20261206-014643-speculative`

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

## 2026-12-06 07:28: run `20261206-012835-speculative`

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

## 2026-12-06 07:20: run `20261206-012047-speculative`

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

## 2026-12-06 05:26: run `20261205-232640-logic`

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

## 2026-12-06 05:10: run `20261205-231007-logic`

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

## 2026-12-06 04:20: run `20261205-222024-logic`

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

## 2026-12-06 02:40: run `20261205-204039-logic`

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

