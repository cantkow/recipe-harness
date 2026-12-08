# Amazon Ergo (1.1T / 55B active), EXL3 2.5 bpw mul1 + 5.0 bpw dense + Q8_64 lm_head + Ergo-dspark on 1x Apple M5 Ultra (512 GB unified), macOS

Target `ergo-exl3-2p5bpw-m5-ultra`: Amazon Ergo 1.1T EXL3 2.5 bpw mul1 + 5.0 bpw dense + Q8_64 lm_head + Ergo-dspark, TensorFold native Metal 4 on 1x M5 Ultra 512 GB (2x 512K context, BF16 KV). Engine: TensorFold native, Metal 4 (families/ergo MTL4CommandQueue + NAX dense/routed EXL3 + L1 sub-4bpw + Ergo-dspark). Rendered from `stats/ergo-exl3-2p5bpw-m5-ultra.json` (11 runs); aggregate tok/s, total (a stream).

## 2026-12-08 14:23: run `20261208-142331-speed`

Plan speed, done; served as `amazon-ergo`.

Serving: engine_commit `a4462edbd`; binary_sha256 `27bf9315307d34adef96c08bd5ab8257072ad927ac15fb2b37446a040e7d558d`; served_model `{"object": "list", "data": [{"id": "amazon-ergo", "object": "model", "created": 1796761411`; chip `Apple M5 Ultra; 549755813888; 491520`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 25.7 (25.7) | 39.0 (39.0) | 34.5 (34.5) | 32.4 (32.4) | 0.14-0.44 s |
| 2 | 31.4 (15.7) | 31.4 (15.7) | 33.5 (16.8) | 34.7 (17.3) | 0.21-0.73 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 3.1 | 4.037 | 52% | 94.24 | 1 |
| 2 | 3.1 | 4.037 | 52% | 189.28 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 24.2 (24.2) | 34.7 (34.7) | 29.9 (29.9) | 30.9 (30.9) | 0.15-0.48 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 3.1 | 4.037 | 52% | 103.49 | 1 |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 10%; total = 0.00M  used |
| turns | measured: resumed == again: True; cold (padded) not compared: 5576 prompt tokens (cached 0) against 5575; cached 5491 of 5575; ttft resumed 0.524s, cold 8.393s |
| memory-busy | measured: mac: System-wide memory free percentage: 10%; total = 0.00M  used |

## 2026-12-08 14:15: run `20261208-141536-logic`

Plan logic, done; served as `amazon-ergo`.

Serving: engine_commit `a4462edbd`; binary_sha256 `27bf9315307d34adef96c08bd5ab8257072ad927ac15fb2b37446a040e7d558d`; served_model `{"object": "list", "data": [{"id": "amazon-ergo", "object": "model", "created": 1796760937`; chip `Apple M5 Ultra; 549755813888; 491520`; suite_commit `b3b0ef38b8bc`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 6/10 (60.0%) | 16.9 | 4096 | 150.6 | 0.0 | 8.92 | river-capacity, scheduling-csp, adversarial-pigeonhole, modular-crt |
| thinking on | 10/10 (100.0%) | 15.5 | 50176 | 614.3 | 1594.7 | 39.69 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 27.8 | 20.8 | 1.34x | 4/4 | 3.10 tok/rnd (52%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 6/10 right (missed: river-capacity, scheduling-csp, adversarial-pigeonhole, modular-crt); 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1594 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | measured: vision skipped: model advertises capabilities.vision = false (text-only) |
| speculative | pass: drafted 27.8 vs plain 20.8 tok/s (1.34x); greedy parity 4/4 exact; engine 3.10 tok/rnd, 52% accept, 111.5 ms/rnd |

## 2026-12-08 13:14: run `20261208-131437-speed`

Plan speed, done; served as `amazon-ergo`.

Serving: engine_commit `a4462edbd`; binary_sha256 `297165637c994417a4ca3f033f507bfc740dd25eb23bf1aeef2b1797387f9164`; served_model `{"object": "list", "data": [{"id": "amazon-ergo", "object": "model", "created": 1796757277`; chip `Apple M5 Ultra; 549755813888; 491520`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 26.6 (26.6) | 35.2 (35.2) | 35.8 (35.8) | 31.7 (31.7) | 0.14-0.43 s |
| 2 | 32.2 (16.1) | 33.3 (16.6) | 32.7 (16.3) | 35.0 (17.5) | 0.21-0.71 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 3.024 | 3.939 | 51% | 93.62 | 1 |
| 2 | 1.56 | 1.094 | 51% | 93.65 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 25.3 (25.3) | 32.2 (32.2) | 31.2 (31.2) | 30.1 (30.1) | 0.14-0.47 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 3.1 | 4.037 | 52% | 104.36 | 1 |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 13%; total = 0.00M  used |
| turns | measured: resumed == again: True; cold (padded) not compared: 5576 prompt tokens (cached 0) against 5575; cached 5491 of 5575; ttft resumed 0.503s, cold 7.976s |
| memory-busy | measured: mac: System-wide memory free percentage: 12%; total = 0.00M  used |

## 2026-12-08 13:05: run `20261208-130554-logic`

Plan logic, done; served as `amazon-ergo`.

Serving: engine_commit `a4462edbd`; binary_sha256 `297165637c994417a4ca3f033f507bfc740dd25eb23bf1aeef2b1797387f9164`; served_model `{"object": "list", "data": [{"id": "amazon-ergo", "object": "model", "created": 1796756754`; chip `Apple M5 Ultra; 549755813888; 491520`; suite_commit `b3b0ef38b8bc`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 7/10 (70.0%) | 18.6 | 4096 | 171.6 | 0.0 | 9.25 | river-capacity, scheduling-csp, adversarial-pigeonhole |
| thinking on | 10/10 (100.0%) | 15.5 | 50176 | 636.9 | 1636.0 | 41.19 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 29.3 | 21.3 | 1.38x | 4/4 | 2.40 tok/rnd (54%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 7/10 right (missed: river-capacity, scheduling-csp, adversarial-pigeonhole); 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1636 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | measured: vision skipped: model advertises capabilities.vision = false (text-only) |
| speculative | pass: drafted 29.3 vs plain 21.3 tok/s (1.38x); greedy parity 4/4 exact; engine 2.40 tok/rnd, 54% accept, 81.8 ms/rnd |

## 2026-12-08 10:55: run `20261208-105528-speed`

Plan speed, done; served as `amazon-ergo`.

Serving: engine_commit `b3467f627`; binary_sha256 `150369dd6dae354470c2e1de451140d6e362739c08bc5bd641e11533e61b01f8`; served_model `{"object": "list", "data": [{"id": "amazon-ergo", "object": "model", "created": 1796748929`; chip `Apple M5 Ultra; 549755813888; 491520`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 23.4 (23.4) | 31.9 (31.9) | 29.7 (29.7) | 28.5 (28.5) | 0.15-0.45 s |
| 2 | 28.4 (14.2) | 29.3 (14.7) | 29.9 (15.0) | 31.7 (15.8) | 0.23-0.70 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 3.182 | 4.286 | 51% | 112.1 | 1 |
| 2 | 1.551 | 1.07 | 52% | 103.98 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 22.7 (22.7) | 32.7 (32.7) | 29.2 (29.2) | 28.1 (28.1) | 0.16-0.46 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 3.182 | 4.273 | 51% | 112.83 | 1 |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 15%; total = 0.00M  used |
| turns | measured: resumed == again: True; cold (padded) not compared: 5576 prompt tokens (cached 0) against 5575; cached 5491 of 5575; ttft resumed 0.5s, cold 10.659s |
| memory-busy | measured: mac: System-wide memory free percentage: 15%; total = 0.00M  used |

## 2026-12-08 10:46: run `20261208-104646-logic`

Plan logic, done; served as `amazon-ergo`.

Serving: engine_commit `b3467f627`; binary_sha256 `150369dd6dae354470c2e1de451140d6e362739c08bc5bd641e11533e61b01f8`; served_model `{"object": "list", "data": [{"id": "amazon-ergo", "object": "model", "created": 1796748406`; chip `Apple M5 Ultra; 549755813888; 491520`; suite_commit `b3b0ef38b8bc`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 8/10 (80.0%) | 15.1 | 4096 | 152.9 | 0.0 | 10.13 | river-capacity, adversarial-pigeonhole |
| thinking on | 10/10 (100.0%) | 14.5 | 50176 | 653.3 | 1735.0 | 45.07 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 25.8 | 19.8 | 1.30x | 4/4 | 2.22 tok/rnd (51%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 8/10 right (missed: river-capacity, adversarial-pigeonhole); 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1735 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | measured: vision skipped: model advertises capabilities.vision = false (text-only) |
| speculative | pass: drafted 25.8 vs plain 19.8 tok/s (1.30x); greedy parity 4/4 exact; engine 2.22 tok/rnd, 51% accept, 85.9 ms/rnd |

## 2026-12-08 10:46: run `20261208-104609-tools`

Plan tools, done; served as `amazon-ergo`.

Serving: engine_commit `b3467f627`; binary_sha256 `150369dd6dae354470c2e1de451140d6e362739c08bc5bd641e11533e61b01f8`; served_model `{"object": "list", "data": [{"id": "amazon-ergo", "object": "model", "created": 1796748369`; chip `Apple M5 Ultra; 549755813888; 491520`; suite_commit `b3b0ef38b8bc`

### checks

| check | result |
|---|---|
| tools | pass: 5/5 tool cases right |

## 2026-12-08 10:43: run `20261208-104328-tools`

Plan tools, done; served as `amazon-ergo`.

Serving: engine_commit `1532f6a36`; binary_sha256 `150369dd6dae354470c2e1de451140d6e362739c08bc5bd641e11533e61b01f8`; served_model `{"object": "list", "data": [{"id": "amazon-ergo", "object": "model", "created": 1796748208`; chip `Apple M5 Ultra; 549755813888; 491520`; suite_commit `b3b0ef38b8bc`

### checks

| check | result |
|---|---|
| tools | FAIL: 3/5 tool cases right; failed named (finish length); named/stream (finish length) |

## 2026-12-08 10:24: run `20261208-102442-logic`

Plan logic, done; served as `amazon-ergo`.

Serving: engine_commit `1532f6a36`; binary_sha256 `7af02152d3211b0c6241bbec5a38faaf41bbd8b7e350ff870ef435d63c6a297a`; served_model `{"object": "list", "data": [{"id": "amazon-ergo", "object": "model", "created": 1796747082`; chip `Apple M5 Ultra; 549755813888; 491520`; suite_commit `b3b0ef38b8bc`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 8/10 (80.0%) | 15.5 | 4096 | 177.8 | 0.0 | 11.45 | river-capacity, adversarial-pigeonhole |
| thinking on | 10/10 (100.0%) | 14.7 | 50176 | 600.4 | 1564.7 | 40.97 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 27.6 | 20.0 | 1.38x | 4/4 | 2.40 tok/rnd (53%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 8/10 right (missed: river-capacity, adversarial-pigeonhole); 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1564 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | FAIL: 2/5 tool cases right; failed required (finish length); named (calls ['book_flight', 'book_flight', 'book_flight']); named/stream (calls ['book_flight', 'book_flight', 'book_flight']) |
| vision | measured: vision skipped: model advertises capabilities.vision = false (text-only) |
| speculative | pass: drafted 27.6 vs plain 20.0 tok/s (1.38x); greedy parity 4/4 exact; engine 2.40 tok/rnd, 53% accept, 86.9 ms/rnd |

## 2026-12-08 10:18: run `20261208-101816-speed`

Plan speed, done; served as `amazon-ergo`.

Serving: engine_commit `1532f6a36`; binary_sha256 `7af02152d3211b0c6241bbec5a38faaf41bbd8b7e350ff870ef435d63c6a297a`; served_model `{"object": "list", "data": [{"id": "amazon-ergo", "object": "model", "created": 1796746696`; chip `Apple M5 Ultra; 549755813888; 491520`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 25.2 (25.2) | 33.4 (33.4) | 33.7 (33.7) | 29.9 (29.9) | 0.14-0.40 s |
| 2 | 30.8 (15.4) | 30.9 (15.5) | 32.1 (16.1) | 33.9 (16.9) | 0.21-0.66 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 24.2 (24.2) | 31.1 (31.1) | 29.4 (29.4) | 28.0 (28.0) | 0.15-0.44 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 15%; total = 0.00M  used |
| turns | measured: resumed == again: True; cold (padded) not compared: 5576 prompt tokens (cached 0) against 5575; cached 5491 of 5575; ttft resumed 0.487s, cold 10.165s |
| memory-busy | measured: mac: System-wide memory free percentage: 15%; total = 0.00M  used |

## 2026-12-08 09:56: run `20261208-095608-logic`

Plan logic, done; served as `amazon-ergo`.

Serving: engine_commit `4e717403e`; binary_sha256 `b53338e6ab67941a12a66711389cbfe303ccc117b1bfb923769800c7331d4d9e`; served_model `{"object": "list", "data": [{"id": "amazon-ergo", "object": "model", "created": 1796745369`; chip `Apple M5 Ultra; 549755813888; 491520`; suite_commit `b3b0ef38b8bc`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 8/10 (80.0%) | 24.6 | 4096 | 152.9 | 0.0 | 6.22 | river-capacity, adversarial-pigeonhole |
| thinking on | 10/10 (100.0%) | 28.5 | 50176 | 653.3 | 1735.0 | 22.95 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 27.7 | 20.0 | 1.39x | 4/4 | 2.22 tok/rnd (53%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 8/10 right (missed: river-capacity, adversarial-pigeonhole); 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1735 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | measured: vision skipped: model advertises capabilities.vision = false (text-only) |
| speculative | pass: drafted 27.7 vs plain 20.0 tok/s (1.39x); greedy parity 4/4 exact; engine 2.22 tok/rnd, 53% accept, 80.0 ms/rnd |

