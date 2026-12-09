# Ornith-1.5-122B-OBLITERATED EXL3 4bpw + DFlash2 on 1x Apple M5 Ultra (512 GB unified), macOS

Target `ornith-15-122b-obliterated-exl3-m5`: Ornith-1.5-122B-OBLITERATED EXL3 4bpw (mul1 routed experts, 128x1024 Hessian calibrated, lossless BF16 backbone & vision, R6_L20_42_s2_45 norm-preserving biprojected abliteration) + Ornith-1.5-122B-DFlash2 (4-bit), TensorFold native Metal 4 NAX on one Apple M5 Ultra. Engine: TensorFold native, Metal 4 NAX. Recipe: [github.com/BobClawblaw/ornith-15-122b-mlx-m5-ultra](https://github.com/BobClawblaw/ornith-15-122b-mlx-m5-ultra). Rendered from `stats/ornith-15-122b-obliterated-exl3-m5.json` (1 runs); aggregate tok/s, total (a stream).

## 2026-12-09 05:01: run `20261209-050130-quick`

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

