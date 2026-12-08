# Amazon Ergo (1.1T / 55B active), EXL3 3.0 bpw mul1 + 5.0 bpw EXL3 dense + Ergo-dspark on 1x Apple M5 Ultra (512 GB unified), macOS

Target `ergo-exl3-3bpw-m5-ultra`: Amazon Ergo 1.1T EXL3 3.0 bpw mul1 + 5.0 bpw EXL3 dense + Ergo-dspark, TensorFold native Metal 4 on 1x M5 Ultra 512 GB (1M context, INT8 global KV). Engine: TensorFold native, Metal 4 (families/ergo MTL4CommandQueue + BK=64 cooperative NAX EXL3 + SLC-slab BQ32xBKV128 global prefill + TG-shared split-K + Ergo-dspark). Rendered from `stats/ergo-exl3-3bpw-m5-ultra.json` (9 runs); aggregate tok/s, total (a stream).

## 2026-12-08 16:48: run `20261208-164839-logic`

Plan logic, done; served as `amazon-ergo`.

Serving: served_model `{"object": "list", "data": [{"id": "amazon-ergo", "object": "model", "created": 1796770119`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 6/10 (60.0%) | 26.9 | 4096 | 212.2 | 0.0 | 7.87 | river-capacity, knights-knaves, adversarial-pigeonhole, modular-crt |
| thinking on | 10/10 (100.0%) | 30.4 | 50176 | 591.0 | 1575.9 | 19.44 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 30.3 | 21.6 | 1.40x | 4/4 | 2.32 tok/rnd (56%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 6/10 right (missed: river-capacity, knights-knaves, adversarial-pigeonhole, modular-crt); 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1575 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | FAIL: 3/5 tool cases right; failed named (calls ['book_flight', 'book_flight']); named/stream (calls ['book_flight', 'book_flight']) |
| vision | measured: vision skipped: model advertises capabilities.vision = false (text-only) |
| speculative | pass: drafted 30.3 vs plain 21.6 tok/s (1.40x); greedy parity 4/4 exact; engine 2.32 tok/rnd, 56% accept, 76.6 ms/rnd |

## 2026-12-08 16:45: run `20261208-164536-speed`

Plan speed, done; served as `amazon-ergo`.

Serving: engine_commit `6aeed05aa`; binary_sha256 `c6be221a45a87aec8fda4dc13dd521f285d277ef10163cd38edcf369c726881d`; served_model `{"object": "list", "data": [{"id": "amazon-ergo", "object": "model", "created": 1796769936`; chip `Apple M5 Ultra; 549755813888; 491520`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 30.0 (30.0) | 38.8 (38.8) | 35.8 (35.8) | 28.4 (28.4) | 0.14-0.42 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.5 | 3.571 | 42% | 75.21 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 30.0 (30.0) | 37.9 (37.9) | 34.9 (34.9) | 28.0 (28.0) | 0.14-0.44 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.561 | 3.585 | 43% | 78.34 | 1 |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 8%; total = 2048.00M  use |
| turns | measured: resumed == again: True; cold (padded) not compared: 5571 prompt tokens (cached 0) against 5570; cached 5491 of 5570; ttft resumed 0.467s, cold 8.063s |
| memory-busy | measured: mac: System-wide memory free percentage: 8%; total = 2048.00M  use |

## 2026-12-08 16:30: run `20261208-163014-speed`

Plan speed, running; served as `amazon-ergo`.

Serving: engine_commit `40ccb1a0e`; binary_sha256 `43bd38547c04f333851e19d06f9f2a9d72bde02f00823593e0e0c82c0a678b49`; served_model `{"object": "list", "data": [{"id": "amazon-ergo", "object": "model", "created": 1796769014`; chip `Apple M5 Ultra; 549755813888; 491520`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 29.7 (29.7) | 35.0 (35.0) | 33.9 (33.9) | 27.6 (27.6) | 0.14-0.43 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.5 | 3.607 | 41% | 79.24 | 1 |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 7%; total = 2048.00M  use |
| turns | measured: resumed == again: True; cold (padded) not compared: 5576 prompt tokens (cached 0) against 5575; cached 5491 of 5575; ttft resumed 0.477s, cold 7.684s |

## 2026-12-08 14:39: run `20261208-143953-logic`

Plan logic, done; served as `amazon-ergo`.

Serving: engine_commit `31c94fd55`; binary_sha256 `ce65ea690b30e87044fb5bc127e77afef35f0dbdc4d10a65a142f1e306b19877`; served_model `{"object": "list", "data": [{"id": "amazon-ergo", "object": "model", "created": 1796762394`; chip `Apple M5 Ultra; 549755813888; 491520`; suite_commit `b3b0ef38b8bc`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 8/10 (80.0%) | 15.9 | 4096 | 337.3 | 0.0 | 21.23 | river-capacity, adversarial-pigeonhole |
| thinking on | 10/10 (100.0%) | 15.1 | 50176 | 723.9 | 2090.1 | 47.8 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 25.6 | 19.2 | 1.33x | 3/4 | 2.27 tok/rnd (50%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 8/10 right (missed: river-capacity, adversarial-pigeonhole); 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2090 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | measured: vision skipped: model advertises capabilities.vision = false (text-only) |
| speculative | FAIL: drafted 25.6 vs plain 19.2 tok/s (1.33x); greedy parity 3/4 (diff: structured); engine 2.27 tok/rnd, 50% accept, 88.7 ms/rnd |

## 2026-12-08 14:33: run `20261208-143322-speed`

Plan speed, done; served as `amazon-ergo`.

Serving: engine_commit `31c94fd55`; binary_sha256 `ce65ea690b30e87044fb5bc127e77afef35f0dbdc4d10a65a142f1e306b19877`; served_model `{"object": "list", "data": [{"id": "amazon-ergo", "object": "model", "created": 1796762003`; chip `Apple M5 Ultra; 549755813888; 491520`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 27.0 (27.0) | 29.5 (29.5) | 29.9 (29.9) | 29.8 (29.8) | 0.19-0.42 s |
| 2 | 31.8 (15.9) | 31.2 (15.6) | 30.4 (15.2) | 32.5 (16.2) | 0.29-0.69 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.828 | 3.736 | 49% | 97.37 | 1 |
| 2 | 1.5 | 0.976 | 51% | 95.38 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 26.4 (26.4) | 28.2 (28.2) | 29.1 (29.1) | 30.2 (30.2) | 0.20-0.45 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 3.049 | 3.914 | 52% | 107.18 | 1 |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 10%; total = 2048.00M  us |
| turns | measured: resumed == again: True; cold (padded) not compared: 5569 prompt tokens (cached 0) against 5568; cached 5491 of 5568; ttft resumed 0.46s, cold 8.465s |
| memory-busy | measured: mac: System-wide memory free percentage: 10%; total = 2048.00M  us |

## 2026-12-08 14:19: run `20261208-141924-logic`

Plan logic, done; served as `amazon-ergo`.

Serving: engine_commit `31c94fd55`; binary_sha256 `ce65ea690b30e87044fb5bc127e77afef35f0dbdc4d10a65a142f1e306b19877`; served_model `{"object": "list", "data": [{"id": "amazon-ergo", "object": "model", "created": 1796761164`; chip `Apple M5 Ultra; 549755813888; 491520`; suite_commit `b3b0ef38b8bc`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 7/10 (70.0%) | 18.6 | 4096 | 427.8 | 0.0 | 23.05 | river-capacity, knights-knaves, scheduling-csp |
| thinking on | 10/10 (100.0%) | 15.3 | 50176 | 577.3 | 1560.9 | 37.64 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 28.1 | 19.8 | 1.42x | 3/4 | 2.31 tok/rnd (52%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 7/10 right (missed: river-capacity, knights-knaves, scheduling-csp); 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1560 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | FAIL: 3/5 tool cases right; failed named (calls ['book_flight', 'book_flight']); named/stream (calls ['book_flight', 'book_flight']) |
| vision | measured: vision skipped: model advertises capabilities.vision = false (text-only) |
| speculative | FAIL: drafted 28.1 vs plain 19.8 tok/s (1.42x); greedy parity 3/4 (diff: structured); engine 2.31 tok/rnd, 52% accept, 82.3 ms/rnd |

## 2026-12-08 14:13: run `20261208-141325-speed`

Plan speed, done; served as `amazon-ergo`.

Serving: engine_commit `31c94fd55`; binary_sha256 `ce65ea690b30e87044fb5bc127e77afef35f0dbdc4d10a65a142f1e306b19877`; served_model `{"object": "list", "data": [{"id": "amazon-ergo", "object": "model", "created": 1796760805`; chip `Apple M5 Ultra; 549755813888; 491520`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 26.7 (26.7) | 36.8 (36.8) | 30.2 (30.2) | 29.4 (29.4) | 0.19-0.42 s |
| 2 | 30.5 (15.2) | 32.2 (16.1) | 33.0 (16.5) | 33.6 (16.8) | 0.28-0.67 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.795 | 3.795 | 47% | 90.87 | 1 |
| 2 | 1.509 | 1.031 | 49% | 93.37 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 26.5 (26.5) | 35.3 (35.3) | 30.1 (30.1) | 28.1 (28.1) | 0.19-0.45 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.828 | 3.92 | 46% | 94.24 | 1 |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 10%; total = 2048.00M  us |
| turns | measured: resumed == again: True; cold (padded) not compared: 5571 prompt tokens (cached 0) against 5570; cached 5491 of 5570; ttft resumed 0.469s, cold 8.583s |
| memory-busy | measured: mac: System-wide memory free percentage: 9%; total = 2048.00M  use |

## 2026-12-08 13:53: run `20261208-135338-logic`

Plan logic, done; served as `amazon-ergo`.

Serving: engine_commit `6f9c4c2ce`; binary_sha256 `a29ba8bdea00b507beff5282b702a5e040e81759a0fc6e9cc5bc2440c183f1bc`; served_model `{"object": "list", "data": [{"id": "amazon-ergo", "object": "model", "created": 1796759618`; chip `Apple M5 Ultra; 549755813888; 491520`; suite_commit `b3b0ef38b8bc`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 6/10 (60.0%) | 14.0 | 4096 | 144.9 | 0.0 | 10.33 | river-capacity, state-tracking, adversarial-pigeonhole, modular-crt |
| thinking on | 9/10 (90.0%) | 16.7 | 50176 | 676.1 | 1774.8 | 40.44 | adversarial-pigeonhole |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 30.0 | 24.2 | 1.24x | 0/4 | 2.26 tok/rnd (52%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 6/10 right (missed: river-capacity, state-tracking, adversarial-pigeonhole, modular-crt); 0 errors, 0 cut at 4096 tok |
| logic-thinking | FAIL: logic (thinking on): 9/10 right (missed: adversarial-pigeonhole); 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1774 chars), 0 leaks |
| structured | FAIL: 18/18 obey, drafted == plain 10/12; a bad regex -> 400; failed json_object/greedy drafted != plain, json_object/sampled drafted != plain |
| tools | pass: 5/5 tool cases right |
| vision | measured: vision skipped: model advertises capabilities.vision = false (text-only) |
| speculative | FAIL: drafted 30.0 vs plain 24.2 tok/s (1.24x); greedy parity 0/4 (diff: prose, code, structured, list); engine 2.26 tok/rnd, 52% accept, 75.2 ms/rnd |

## 2026-12-08 13:48: run `20261208-134815-speed`

Plan speed, done; served as `amazon-ergo`.

Serving: engine_commit `6f9c4c2ce`; binary_sha256 `a29ba8bdea00b507beff5282b702a5e040e81759a0fc6e9cc5bc2440c183f1bc`; served_model `{"object": "list", "data": [{"id": "amazon-ergo", "object": "model", "created": 1796759295`; chip `Apple M5 Ultra; 549755813888; 491520`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 33.5 (33.5) | 38.4 (38.4) | 37.8 (37.8) | 33.3 (33.3) | 0.18-0.41 s |
| 2 | 36.2 (18.1) | 35.9 (17.9) | 34.7 (17.3) | 36.2 (18.1) | 0.27-0.67 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.816 | 3.575 | 50% | 78.82 | 1 |
| 2 | 1.437 | 0.989 | 44% | 80.43 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 32.8 (32.8) | 34.4 (34.4) | 37.9 (37.9) | 29.8 (29.8) | 0.19-0.45 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.831 | 3.921 | 47% | 83.93 | 1 |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 12%; total = 2048.00M  us |
| turns | measured: resumed == again: True; cold (padded) not compared: 5586 prompt tokens (cached 0) against 5585; cached 5491 of 5585; ttft resumed 0.523s, cold 8.523s |
| memory-busy | measured: mac: System-wide memory free percentage: 11%; total = 2048.00M  us |

