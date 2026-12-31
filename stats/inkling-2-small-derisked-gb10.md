# Inkling-2-Small-DERISKED EXL3 2.55bpw on 2x NVIDIA DGX Spark (GB10, 128 GB unified each), TP=2 over RoCE

Target `inkling-2-small-derisked-gb10`: Inkling-2-Small-DERISKED (512k context, vision + reasoning + structured output), TensorFold native CUDA v1.2 (0001-0089) on 2x NVIDIA DGX Spark (TP=2 over dual-rail RoCE, 2350 MHz cap). Engine: TensorFold native (Zig, CUDA): Inkling-2-Small EXL3 2.55bpw v1.2 (patches 0001-0089), DSpark drafts, libtfgrammar, vision, 4 slots. Weights: EXL3 2.55bpw, 187.1 GiB weights, 187.1 GiB disk. Rendered from `stats/inkling-2-small-derisked-gb10.json` (3 runs); aggregate tok/s, total (a stream).

## 2026-12-07 16:19: run `20261207-101935-dsv41-speed`

Plan dsv41-speed, done; served as `Inkling-2-Small-DERISKED`.

Serving: image `0cd9211448c7f024`; patches `9cca3ac84a84`; suite_commit `b3b0ef38b8bc`

### ruler-streams

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 41.1 (41.1) | 67.9 (67.9) | 43.3 (43.3) | 54.6 (54.6) | 0.10-0.16 s |
| 2 | 51.0 (25.5) | 103.6 (51.8) | 55.4 (27.7) | 96.8 (48.4) | 0.17-0.43 s |
| 4 | 78.8 (19.5) | 123.8 (32.0) | 77.0 (19.1) | 117.8 (29.0) | 0.64-0.77 s |

Engine rounds (ruler-streams):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.77 | 3.149 | 56% | 53.56 | 12 |
| 2 | 1.809 | 1.176 | 68% | 47.18 | 24 |
| 4 | 1.948 | 1.477 | 64% | 78.29 | 50 |

### checks

| check | result |
|---|---|
| memory-idle | measured: head 7.9 GiB available; worker 11.0 GiB available |

## 2026-12-07 16:13: run `20261207-101334-logic`

Plan logic, done; served as `Inkling-2-Small-DERISKED`.

Serving: image `0cd9211448c7f024`; patches `9cca3ac84a84`; suite_commit `b3b0ef38b8bc`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 56.3 | 4096 | 527.0 | 0.0 | 9.37 | - |
| thinking on | 10/10 (100.0%) | 56.2 | 50176 | 608.0 | 1752.1 | 10.82 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 5/6 (83.3%) | 51.5 | 214.3 | 4.16 | ocr-code |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 53.7 | 29.4 | 1.83x | 0/4 | 1.60 tok/rnd (62%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1752 chars), 0 leaks |
| structured | FAIL: 18/18 obey, drafted == plain 6/12; a bad regex -> 400; failed json_object/greedy drafted != plain, json_object/sampled drafted != plain, json_schema/greedy drafted != plain, guided_json/greedy drafted != plain, guided_json/sampled drafted != plain, grammar/sampled drafted != plain |
| tools | pass: 5/5 tool cases right |
| vision | FAIL: vision: 5/6 right (missed: ocr-code); 0 errors, 1 cut, 51.5 tok/s |
| speculative | FAIL: drafted 53.7 vs plain 29.4 tok/s (1.83x); greedy parity 0/4 (diff: prose, code, structured, list); engine 1.60 tok/rnd, 62% accept, 29.8 ms/rnd |

## 2026-12-05 22:46: run `20261205-164648-logic`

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

