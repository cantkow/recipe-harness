# Ling-3.2-flash EXL3 4bpw on 1x Apple M5 Ultra (512 GB unified), macOS

Target `ling-32-flash-exl3-m5`: Ling-3.2-flash (inclusionAI/Ling-3.2-flash, 72L hybrid 7:1 KDA+MLA, 512E top-8 MoE + Layer 72 native MTP + BF16 Qwen3-VL Vision) EXL3 4.00 bpw (mul1 routed experts, streaming 65,536-token multi-domain Hessian calibration, q4_g64 OTF backbone / Q8 lm_head, SwiGLU limit=10 on L64..L71), TensorFold native Metal 4 NAX on one Apple M5 Ultra (512 GB unified, macOS). Engine: TensorFold native, Metal 4 NAX. Recipe: [github.com/BobClawblaw/ling-32-flash-exl3-m5-ultra](https://github.com/BobClawblaw/ling-32-flash-exl3-m5-ultra). Rendered from `stats/ling-32-flash-exl3-m5.json` (7 runs); aggregate tok/s, total (a stream).

## 2026-12-10 03:13: run `20261210-031324-quick`

Plan quick, done; served as `Ling-3.2-flash-EXL3-4bpw-metal`.

Serving: engine_commit `e653285a`; binary_sha256 `7dbef85a5c8199610ef521367d6fcbae4a860b1bfa0c2346638a4b12920af4f0`; served_model `{"object": "list", "data": [{"id": "Ling-3.2-flash-EXL3-4bpw-metal", "object": "model", "c`; chip `Apple M5 Ultra; 549755813888`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 56.5 (56.5) | 63.1 (63.1) | 62.8 (62.8) | 60.0 (60.0) | 0.51-0.63 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 1.004 | 0.0 |  | 16.57 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 56.5 (56.5) | 63.0 (63.0) | 62.7 (62.7) | 59.7 (59.7) | 0.50-0.62 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 1.004 | 0.0 |  | 16.59 | 1 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 35.4 | 4096 | 700.8 | 0.0 | 19.81 | - |
| thinking on | 10/10 (100.0%) | 39.4 | 50176 | 1183.1 | 2642.6 | 30.03 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 34.0 | 49.5 | 1.46 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 60.3 | 38.0 | 1.59x | 4/4 |  |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 27%; total = 1024.00M  us |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2642 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 34.0 tok/s |
| speculative | pass: drafted 60.3 vs plain 38.0 tok/s (1.59x); greedy parity 4/4 exact; engine 1.00 tok/rnd, 16.6 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 5590 prompt tokens (cached 0) against 5589; cached 5576 of 5589; ttft resumed 0.339s, cold 5.119s |

## 2026-12-10 02:57: run `20261210-025706-quick`

Plan quick, done; served as `Ling-3.2-flash-EXL3-4bpw-metal`.

Serving: engine_commit `6542a822`; binary_sha256 `d4e58ca1c5a9452b55f633b54e89fec0946344d3269f3ebd775923284b6b7cdc`; served_model `{"object": "list", "data": [{"id": "Ling-3.2-flash-EXL3-4bpw-metal", "object": "model", "c`; chip `Apple M5 Ultra; 549755813888`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 56.5 (56.5) | 62.9 (62.9) | 62.7 (62.7) | 59.9 (59.9) | 0.51-0.64 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 1.004 | 0.0 |  | 16.59 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 56.4 (56.4) | 63.0 (63.0) | 62.7 (62.7) | 59.9 (59.9) | 0.50-0.62 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 1.004 | 0.0 |  | 16.6 | 1 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 34.8 | 4096 | 694.3 | 0.0 | 19.97 | - |
| thinking on | 10/10 (100.0%) | 37.5 | 50176 | 978.0 | 2022.0 | 26.07 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 33.9 | 49.5 | 1.46 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 59.0 | 38.0 | 1.55x | 2/4 |  |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 27%; total = 1024.00M  us |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2022 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 33.9 tok/s |
| speculative | FAIL: drafted 59.0 vs plain 38.0 tok/s (1.55x); greedy parity 2/4 (diff: code, structured); engine 1.00 tok/rnd, 17.0 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 5590 prompt tokens (cached 0) against 5589; cached 5576 of 5589; ttft resumed 0.339s, cold 10.116s |

## 2026-12-10 02:31: run `20261210-023135-quick`

Plan quick, done; served as `Ling-3.2-flash-EXL3-4bpw-metal`.

Serving: engine_commit `1cd85d84`; binary_sha256 `43e72daee8548cdf3d741ae9f57a9e92be0020c6ece70e9b339bffb66bbafedc`; served_model `{"object": "list", "data": [{"id": "Ling-3.2-flash-EXL3-4bpw-metal", "object": "model", "c`; chip `Apple M5 Ultra; 549755813888`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 55.8 (55.8) | 58.4 (58.4) | 60.5 (60.5) | 56.1 (56.1) | 0.52-0.67 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 1.004 | 0.0 |  | 17.4 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 56.6 (56.6) | 63.0 (63.0) | 62.6 (62.6) | 60.0 (60.0) | 0.50-0.62 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 1.004 | 0.0 |  | 16.58 | 1 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 32.6 | 4096 | 488.9 | 0.0 | 14.98 | - |
| thinking on | 10/10 (100.0%) | 32.0 | 50176 | 973.1 | 1975.1 | 30.44 | - |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 26%; total = 1024.00M  us |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1975 chars), 0 leaks |
| structured | pass: 18/18 obey; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | measured: vision skipped: model advertises capabilities.vision = false (text-only) |
| sampling | FAIL: 2/9 seeded replies equal on repeat; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 5590 prompt tokens (cached 0) against 5589; cached 5576 of 5589; ttft resumed 0.339s, cold 11.283s |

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

