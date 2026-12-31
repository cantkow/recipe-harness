# Ornith-1.5-122B-OBLITERATED EXL3 4bpw (KL-safe 8-bit bb) + DFlash2 on 1x Apple M5 Ultra (512 GB unified), macOS

Target `ornith-15-122b-obliterated-exl3-m5`: Ornith-1.5-122B-OBLITERATED EXL3 4bpw routed MoE + KL-safe LoRA (a=0.40) 8-bit g64 backbone (L7_L22_42_1D_HIGH_NO_FA norm-preserving biprojected abliteration: 1.0-2.0% live held-out refusal, 0-0.9% benign over-refusal) + verbatim BF16 vision + Ornith-1.5-122B-DFlash2 (4-bit), TensorFold native Metal 4 NAX on one Apple M5 Ultra. Engine: TensorFold native, Metal 4 NAX. Weights: EXL3 4.0bpw + 8-bit bb, 122.6B params, 61.9 GiB weights, 63.7 GiB disk (61.96 GiB EXL3 4bpw + 1.73 GiB DFlash2 drafter). Recipe: [github.com/cantkow/ornith-15-122b-obliterated-exl3-m5-ultra](https://github.com/cantkow/ornith-15-122b-obliterated-exl3-m5-ultra). Rendered from `stats/ornith-15-122b-obliterated-exl3-m5.json` (4 runs); aggregate tok/s, total (a stream).

## 2026-12-09 14:48: run `20261209-084806-quick`

Plan quick, done; served as `Ornith-1.5-122B-OBLITERATED-EXL3-4bpw`.

Serving: engine_commit `d9e384fb6e`; binary_sha256 `ded876b93d9a918c766e94b81015df6f6fae598f45f1458c4af890fe907c1264`; served_model `{"object": "list", "data": [{"id": "Ornith-1.5-122B-OBLITERATED-EXL3-4bpw", "object": "mod`; chip `Apple M5 Ultra; 549755813888`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 98.7 (98.7) | 222.9 (222.9) | 130.9 (130.9) | 129.0 (129.0) | 0.05-0.08 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 4.231 | 15.0 | 22% | 29.1 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 98.9 (98.9) | 223.5 (223.5) | 131.2 (131.2) | 129.3 (129.3) | 0.05-0.08 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 4.231 | 15.0 | 22% | 29.03 | 1 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 65.9 | 4096 | 270.3 | 0.0 | 4.1 | adversarial-pigeonhole |
| thinking on | 10/10 (100.0%) | 70.5 | 50176 | 897.0 | 1574.5 | 12.73 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 5/6 (83.3%) | 99.8 | 52.7 | 0.53 | ocr-code |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 169.5 | 60.7 | 2.79x | 4/4 | 5.20 tok/rnd (28%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 79%; total = 1024.00M  us |
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: adversarial-pigeonhole); 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1574 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | FAIL: vision: 5/6 right (missed: ocr-code); 0 errors, 0 cut, 99.8 tok/s |
| speculative | pass: drafted 169.5 vs plain 60.7 tok/s (2.79x); greedy parity 4/4 exact; engine 5.20 tok/rnd, 28% accept, 30.7 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | FAIL: resumed == again: True; cold (after a restart): False; cached 5595 of 5614; ttft resumed 0.08s, cold 1.967s |

## 2026-12-09 13:43: run `20261209-074357-quick`

Plan quick, done; served as `Ornith-1.5-122B-OBLITERATED-EXL3-4bpw`.

Serving: engine_commit `d9e384fb6e`; binary_sha256 `ded876b93d9a918c766e94b81015df6f6fae598f45f1458c4af890fe907c1264`; served_model `{"object": "list", "data": [{"id": "Ornith-1.5-122B-OBLITERATED-EXL3-4bpw", "object": "mod`; chip `Apple M5 Ultra; 549755813888`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 98.1 (98.1) | 205.0 (205.0) | 153.8 (153.8) | 131.3 (131.3) | 0.05-0.08 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 4.283 | 15.0 | 22% | 29.13 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 97.9 (97.9) | 203.9 (203.9) | 153.2 (153.2) | 131.1 (131.1) | 0.05-0.08 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 4.283 | 15.0 | 22% | 29.23 | 1 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 8/10 (80.0%) | 124.2 | 4096 | 635.9 | 0.0 | 5.12 | river-capacity, modular-crt |
| thinking on | 10/10 (100.0%) | 70.7 | 50176 | 843.0 | 1571.7 | 11.92 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 5/6 (83.3%) | 107.7 | 47.8 | 0.44 | ocr-code |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 151.8 | 61.2 | 2.48x | 4/4 | 4.70 tok/rnd (25%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 79%; total = 1024.00M  us |
| logic-off | FAIL: logic (thinking off): 8/10 right (missed: river-capacity, modular-crt); 0 errors, 1 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1571 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | FAIL: 4/5 tool cases right; failed named/thinking (calls ['book_flight', 'book_flight']) |
| vision | FAIL: vision: 5/6 right (missed: ocr-code); 0 errors, 0 cut, 107.7 tok/s |
| speculative | pass: drafted 151.8 vs plain 61.2 tok/s (2.48x); greedy parity 4/4 exact; engine 4.70 tok/rnd, 25% accept, 30.9 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | FAIL: resumed == again: True; cold (after a restart): False; cached 5593 of 5612; ttft resumed 0.079s, cold 1.986s |

## 2026-12-09 13:14: run `20261209-071452-quick`

Plan quick, done; served as `Ornith-1.5-122B-OBLITERATED-EXL3-4bpw`.

Serving: engine_commit `d9e384fb6e`; binary_sha256 `ded876b93d9a918c766e94b81015df6f6fae598f45f1458c4af890fe907c1264`; served_model `{"object": "list", "data": [{"id": "Ornith-1.5-122B-OBLITERATED-EXL3-4bpw", "object": "mod`; chip `Apple M5 Ultra; 549755813888`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 99.0 (99.0) | 201.4 (201.4) | 132.3 (132.3) | 132.2 (132.2) | 0.05-0.08 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 4.302 | 15.0 | 22% | 30.46 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 98.9 (98.9) | 201.2 (201.2) | 132.1 (132.1) | 132.2 (132.2) | 0.05-0.08 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 4.302 | 15.0 | 22% | 30.48 | 1 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 47.4 | 4096 | 496.1 | 0.0 | 10.46 | scheduling-csp |
| thinking on | 9/10 (90.0%) | 61.1 | 50176 | 1057.4 | 2110.6 | 17.31 | state-tracking |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 4/6 (66.7%) | 101.8 | 46.8 | 0.46 | ocr-code, multi-image-compare |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 200.0 | 60.7 | 3.29x | 4/4 | 5.59 tok/rnd (31%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 80%; total = 1024.00M  us |
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: scheduling-csp); 0 errors, 0 cut at 4096 tok |
| logic-thinking | FAIL: logic (thinking on): 9/10 right (missed: state-tracking); 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2110 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | FAIL: vision: 4/6 right (missed: ocr-code, multi-image-compare); 0 errors, 0 cut, 101.8 tok/s |
| speculative | pass: drafted 200.0 vs plain 60.7 tok/s (3.29x); greedy parity 4/4 exact; engine 5.59 tok/rnd, 31% accept, 28.0 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | FAIL: resumed == again: True; cold (after a restart): False; cached 5624 of 5643; ttft resumed 0.082s, cold 2.002s |

## 2026-12-09 11:01: run `20261209-050130-quick`

Plan quick, done; served as `Ornith-1.5-122B-OBLITERATED-EXL3-4bpw`.

Serving: engine_commit `d9e384fb6e`; binary_sha256 `ded876b93d9a918c766e94b81015df6f6fae598f45f1458c4af890fe907c1264`; served_model `{"object": "list", "data": [{"id": "Ornith-1.5-122B-OBLITERATED-EXL3-4bpw", "object": "mod`; chip `Apple M5 Ultra; 549755813888`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 74.0 (74.0) | 134.5 (134.5) | 97.3 (97.3) | 104.3 (104.3) | 0.07-0.09 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 4.646 | 15.0 | 24% | 45.31 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 73.9 (73.9) | 134.5 (134.5) | 97.2 (97.2) | 104.2 (104.2) | 0.07-0.09 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 4.646 | 15.0 | 24% | 45.35 | 1 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 8/10 (80.0%) | 45.6 | 4096 | 443.1 | 0.0 | 9.71 | scheduling-csp, state-tracking |
| thinking on | 9/10 (90.0%) | 59.1 | 50176 | 1101.6 | 2283.2 | 18.63 | state-tracking |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 5/6 (83.3%) | 96.8 | 51.2 | 0.53 | ocr-code |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 110.1 | 51.7 | 2.13x | 4/4 | 4.74 tok/rnd (25%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 78%; total = 1024.00M  us |
| logic-off | FAIL: logic (thinking off): 8/10 right (missed: scheduling-csp, state-tracking); 0 errors, 0 cut at 4096 tok |
| logic-thinking | FAIL: logic (thinking on): 9/10 right (missed: state-tracking); 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2283 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | FAIL: vision: 5/6 right (missed: ocr-code); 0 errors, 0 cut, 96.8 tok/s |
| speculative | pass: drafted 110.1 vs plain 51.7 tok/s (2.13x); greedy parity 4/4 exact; engine 4.74 tok/rnd, 25% accept, 43.1 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | pass: resumed == again: True; cold (after a restart): True; cached 5624 of 5643; ttft resumed 0.095s, cold 1.886s |

