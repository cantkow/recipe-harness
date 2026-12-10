# Ling-3.2-flash EXL3 4bpw on 1x Apple M5 Ultra (512 GB unified), macOS

Target `ling-32-flash-exl3-m5`: Ling-3.2-flash (inclusionAI/Ling-3.2-flash, 72L hybrid 7:1 KDA+MLA, 512E top-8 MoE) EXL3 4.00 bpw (mul1 routed experts, streaming 65,536-token multi-domain Hessian calibration, BF16 text backbone, SwiGLU limit=10 on L64..L71), TensorFold native Metal 4 NAX on one Apple M5 Ultra (512 GB unified, macOS). Engine: TensorFold native, Metal 4 NAX. Rendered from `stats/ling-32-flash-exl3-m5.json` (4 runs); aggregate tok/s, total (a stream).

## 2026-12-10 01:48: run `20261210-014822-quick`

Plan quick, done; served as `Ling-3.2-flash-EXL3-4bpw-metal`.

Serving: engine_commit `1cd85d84`; binary_sha256 `3bb02edf45916b4c602aa9b6ab8f451132dae2630fb7f830ef5118d578e09ed2`; served_model `{"object": "list", "data": [{"id": "Ling-3.2-flash-EXL3-4bpw-metal", "object": "model", "c`; chip `Apple M5 Ultra; 549755813888`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 20.5 (20.5) | 37.7 (37.7) | 37.8 (37.8) | 34.8 (34.8) | 0.51-3.88 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 1.004 | 0.0 |  | 30.68 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 34.8 (34.8) | 34.7 (34.7) | 34.3 (34.3) | 34.8 (34.8) | 0.26-0.63 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 1.004 | 0.0 |  | 28.98 | 1 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 26.3 | 4096 | 725.8 | 0.0 | 27.56 | - |
| thinking on | 10/10 (100.0%) | 26.8 | 50176 | 1704.8 | 4500.2 | 63.59 | - |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 29%; total = 1024.00M  us |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 4500 chars), 0 leaks |
| structured | pass: 18/18 obey; a bad regex -> 400 |
| tools | FAIL: 4/5 tool cases right; failed auto (finish length) |
| vision | measured: vision skipped: model advertises capabilities.vision = false (text-only) |
| sampling | pass: 9/9 seeded replies equal on repeat; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 5590 prompt tokens (cached 0) against 5589; cached 5576 of 5589; ttft resumed 0.354s, cold 19.768s |

## 2026-12-09 23:22: run `20261209-232239-quick`

Plan quick, done; served as `Ling-3.2-flash-EXL3-4bpw-metal`.

Serving: engine_commit `abf78d74`; binary_sha256 `99750754e35d1e50bb2b357ea2d4a73d4cfe999e14838308b929485702d21778`; served_model `{"object": "list", "data": [{"id": "Ling-3.2-flash-EXL3-4bpw-metal", "object": "model", "c`; chip `Apple M5 Ultra; 549755813888`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 33.5 (33.5) | 33.0 (33.0) | 33.4 (33.4) | 33.4 (33.4) | 0.88-1.25 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 1.004 | 0.0 |  | 30.12 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 33.5 (33.5) | 33.0 (33.0) | 33.4 (33.4) | 33.4 (33.4) | 0.86-1.25 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 1.004 | 0.0 |  | 30.13 | 1 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 19.4 | 4096 | 484.2 | 0.0 | 24.93 | - |
| thinking on | 10/10 (100.0%) | 24.4 | 50176 | 1196.6 | 2879.8 | 48.96 | - |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 96%; total = 1024.00M  us |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2879 chars), 0 leaks |
| structured | pass: 18/18 obey; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | measured: vision skipped: model advertises capabilities.vision = false (text-only) |
| sampling | pass: 9/9 seeded replies equal on repeat; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 5640 prompt tokens (cached 0) against 5639; cached 5626 of 5639; ttft resumed 0.476s, cold 17.401s |

## 2026-12-09 23:06: run `20261209-230608-quick`

Plan quick, done; served as `Ling-3.2-flash-EXL3-4bpw-metal`.

Serving: engine_commit `97a846d1`; binary_sha256 `99750754e35d1e50bb2b357ea2d4a73d4cfe999e14838308b929485702d21778`; served_model `{"object": "list", "data": [{"id": "Ling-3.2-flash-EXL3-4bpw-metal", "object": "model", "c`; chip `Apple M5 Ultra; 549755813888`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 26.6 (26.6) | 26.3 (26.3) | 26.5 (26.5) | 26.5 (26.5) | 0.95-1.25 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 1.004 | 0.0 |  | 37.93 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 26.5 (26.5) | 26.3 (26.3) | 26.5 (26.5) | 26.5 (26.5) | 0.92-1.25 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 1.004 | 0.0 |  | 37.91 | 1 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 17.0 | 4096 | 392.1 | 0.0 | 23.13 | - |
| thinking on | 10/10 (100.0%) | 21.4 | 50176 | 1014.1 | 2237.3 | 47.46 | - |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 96%; total = 1024.00M  us |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2237 chars), 0 leaks |
| structured | pass: 18/18 obey; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | measured: vision skipped: model advertises capabilities.vision = false (text-only) |
| sampling | pass: 9/9 seeded replies equal on repeat; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 5616 prompt tokens (cached 0) against 5615; cached 5602 of 5615; ttft resumed 0.543s, cold 17.44s |

## 2026-12-09 16:03: run `20261209-160322-quick`

Plan quick, done; served as `Ling-3.2-flash-EXL3-4bpw-metal`.

Serving: engine_commit `97a846d1`; binary_sha256 `54a421273fd7b5df7e35450ec70c55c1b492fe9d0a1d0f44bd3758fb7d930885`; served_model `{"object": "list", "data": [{"id": "Ling-3.2-flash-EXL3-4bpw-metal", "object": "model", "c`; chip `Apple M5 Ultra; 549755813888`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 9.9 (9.9) | 10.4 (10.4) | 10.0 (10.0) | 10.0 (10.0) | 0.92-1.29 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 1.004 | 0.0 |  | 99.69 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 10.0 (10.0) | 10.2 (10.2) | 10.0 (10.0) | 10.5 (10.5) | 0.90-1.30 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 1.004 | 0.0 |  | 98.65 | 1 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 12.1 | 4096 | 418.6 | 0.0 | 34.66 | - |
| thinking on | 10/10 (100.0%) | 13.1 | 50176 | 1005.6 | 2419.0 | 76.61 | - |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 96%; total = 1024.00M  us |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2419 chars), 0 leaks |
| structured | pass: 18/18 obey; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | measured: vision skipped: model advertises capabilities.vision = false (text-only) |
| sampling | pass: 9/9 seeded replies equal on repeat; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 5634 prompt tokens (cached 0) against 5633; cached 5620 of 5633; ttft resumed 0.61s, cold 17.803s |

