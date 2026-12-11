# Ling-3.2-flash EXL3 5bpw-h8 on 1x Apple M5 Ultra (512 GB unified), macOS

Target `ling-32-flash-exl3-5bpw-h8-m5`: Ling-3.2-flash (inclusionAI/Ling-3.2-flash, 72L hybrid 7:1 KDA+MLA, 512E top-8 MoE + Layer 72 native MTP + BF16 Qwen3-VL Vision, native 262K context) EXL3 5bpw-h8 (5.0 bpw mul1 L4..L63 + 8.0 bpw mul1 L64..L71 & L72 MTP, 98,304-token tool-calibrated streaming Hessian calibration, verbatim BF16 backbones, SwiGLU limit=10 on L64..L71), TensorFold native Metal 4 NAX on one Apple M5 Ultra (512 GB unified, macOS). Engine: TensorFold native, Metal 4 NAX. Recipe: [github.com/BobClawblaw/ling-32-flash-exl3-m5-ultra](https://github.com/BobClawblaw/ling-32-flash-exl3-m5-ultra). Rendered from `stats/ling-32-flash-exl3-5bpw-h8-m5.json` (5 runs); aggregate tok/s, total (a stream).

## 2026-12-11 04:43: run `20261211-044309-quick`

Plan quick, done; served as `Ling-3.2-flash`.

Serving: engine_commit `03d01957`; binary_sha256 `da1155604b10b15e9841fc230371452ae48c89e1f40eb74b6002688a174f59db`; served_model `{"object": "list", "data": [{"id": "Ling-3.2-flash", "object": "model", "created": 1796964`; chip `Apple M5 Ultra; 549755813888`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 48.0 (48.0) | 65.5 (65.5) | 66.3 (66.3) | 72.8 (72.8) | 0.58-0.70 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.51 | 2.49 | 60% | 39.75 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 48.5 (48.5) | 65.5 (65.5) | 66.2 (66.2) | 72.8 (72.8) | 0.40-0.70 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.51 | 2.49 | 60% | 39.69 | 1 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 41.5 | 4096 | 613.0 | 0.0 | 14.77 | - |
| thinking on | 10/10 (100.0%) | 40.9 | 50176 | 789.3 | 1832.1 | 19.29 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 34.2 | 46.5 | 1.36 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 64.8 | 32.0 | 2.02x | 4/4 | 2.51 tok/rnd (60%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 18%; total = 2048.00M  us |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1832 chars), 0 leaks |
| prefill | pass: 4141 tokens 1037.1 tok/s (3.993 s), 8235 tokens 1152.6 tok/s (7.145 s), 16432 tokens 1119.9 tok/s (14.673 s), 32815 tokens 988.8 tok/s (33.188 s) |
| agentic-hermes | pass: right; 8 replies, 4/4 trail modules read, 2 repeat reads, longest identical run 1, peak prompt 40087 tokens; turn1 13159 tok @ 1048.4 tok/s (12.551s), warm cache 84.0% (avg ttft 5.58s), 63.7 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 34.2 tok/s |
| speculative | pass: drafted 64.8 vs plain 32.0 tok/s (2.02x); greedy parity 4/4 exact; engine 2.51 tok/rnd, 60% accept, 38.7 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 5591 prompt tokens (cached 0) against 5590; cached 5577 of 5590; ttft resumed 0.455s, cold 5.026s |

## 2026-12-11 04:32: run `20261211-043245-speculative`

Plan speculative, done; served as `Ling-3.2-flash`.

Serving: engine_commit `310e1e44`; binary_sha256 `6b33a3caf7f13f900dfdcd44e5bc8fc74ae69852eab1cb101827eed6871c4d25`; served_model `{"object": "list", "data": [{"id": "Ling-3.2-flash", "object": "model", "created": 1796963`; chip `Apple M5 Ultra; 549755813888`; suite_commit `b3b0ef38b8bc`

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 66.4 | 32.1 | 2.07x | 4/4 | 2.51 tok/rnd (60%) |

### checks

| check | result |
|---|---|
| speculative | pass: drafted 66.4 vs plain 32.1 tok/s (2.07x); greedy parity 4/4 exact; engine 2.51 tok/rnd, 60% accept, 37.8 ms/rnd |

## 2026-12-11 03:13: run `20261211-031318-quick`

Plan quick, done; served as `Ling-3.2-flash`.

Serving: engine_commit `310e1e44`; binary_sha256 `8015b82e9c73f93b04c119206d5f561ea3cbe0ac7c2ef859fa7a270b7ca7309f`; served_model `{"object": "list", "data": [{"id": "Ling-3.2-flash", "object": "model", "created": 1796958`; chip `Apple M5 Ultra; 549755813888`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 48.6 (48.6) | 51.3 (51.3) | 56.8 (56.8) | 54.5 (54.5) | 0.58-0.71 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.415 | 2.132 | 66% | 45.71 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 48.5 (48.5) | 51.3 (51.3) | 56.8 (56.8) | 54.6 (54.6) | 0.42-0.70 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.415 | 2.132 | 66% | 45.73 | 1 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 32.4 | 4096 | 613.0 | 0.0 | 18.93 | - |
| thinking on | 10/10 (100.0%) | 35.2 | 50176 | 789.3 | 1832.1 | 22.43 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 29.2 | 46.5 | 1.59 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 55.2 | 32.1 | 1.72x | 4/4 | 1.07 tok/rnd (67%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 24%; total = 2048.00M  us |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1832 chars), 0 leaks |
| prefill | pass: 4144 tokens 1065.0 tok/s (3.891 s), 8239 tokens 1158.5 tok/s (7.112 s), 16430 tokens 1101.5 tok/s (14.916 s), 32814 tokens 954.5 tok/s (34.379 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 24193 tokens; turn1 13181 tok @ 1026.8 tok/s (12.837s), warm cache 88.3% (avg ttft 3.24s), 37.4 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 29.2 tok/s |
| speculative | pass: drafted 55.2 vs plain 32.1 tok/s (1.72x); greedy parity 4/4 exact; engine 1.07 tok/rnd, 67% accept, 19.5 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 5591 prompt tokens (cached 0) against 5590; cached 5577 of 5590; ttft resumed 0.462s, cold 4.975s |

## 2026-12-11 00:19: run `20261211-001946-quick`

Plan quick, done; served as `Ling-3.2-flash`.

Serving: engine_commit `cff1252e`; binary_sha256 `606e30e77705648d813ee7a865fec2b4123329f04e5d70527c41f5583dee2576`; served_model `{"object": "list", "data": [{"id": "Ling-3.2-flash", "object": "model", "created": 1796948`; chip `Apple M5 Ultra; 549755813888`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 33.3 (33.3) | 37.1 (37.1) | 36.4 (36.4) | 36.7 (36.7) | 0.60-0.71 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 9.846 | 10.096 | 88% | 274.45 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 33.4 (33.4) | 37.5 (37.5) | 36.5 (36.5) | 36.7 (36.7) | 0.46-0.71 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 9.846 | 10.096 | 88% | 273.28 | 1 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 27.0 | 4096 | 670.6 | 0.0 | 24.87 | - |
| thinking on | 10/10 (100.0%) | 28.8 | 50176 | 1034.6 | 2530.1 | 35.87 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 21.6 | 43.5 | 2.02 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 36.4 | 15.1 | 2.41x | 4/4 | 9.85 tok/rnd (88%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 18%; total = 2048.00M  us |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2530 chars), 0 leaks |
| prefill | pass: 4143 tokens 1039.1 tok/s (3.987 s), 8238 tokens 1194.4 tok/s (6.897 s), 16430 tokens 1121.0 tok/s (14.657 s), 32814 tokens 964.9 tok/s (34.007 s) |
| agentic-hermes | pass: right; 7 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 34767 tokens; turn1 13140 tok @ 1044.3 tok/s (12.583s), warm cache 83.2% (avg ttft 5.33s), 60.7 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 21.6 tok/s |
| speculative | pass: drafted 36.4 vs plain 15.1 tok/s (2.41x); greedy parity 4/4 exact; engine 9.85 tok/rnd, 88% accept, 270.5 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 5609 prompt tokens (cached 0) against 5608; cached 5595 of 5608; ttft resumed 0.586s, cold 5.105s |

## 2026-12-10 22:44: run `20261210-224418-quick`

Plan quick, done; served as `Ling-3.2-flash`.

Serving: engine_commit `c7023f1f`; binary_sha256 `d402fff564311f790a0acb69106914ba006b33683327f39d9c0c1458fcfeccbd`; served_model `{"object": "list", "data": [{"id": "Ling-3.2-flash", "object": "model", "created": 1796942`; chip `Apple M5 Ultra; 549755813888`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 35.3 (35.3) | 37.5 (37.5) | 37.6 (37.6) | 33.9 (33.9) | 0.60-0.72 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.306 | 2.315 | 56% | 63.93 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 35.0 (35.0) | 37.4 (37.4) | 37.4 (37.4) | 34.0 (34.0) | 0.46-0.70 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.286 | 2.241 | 57% | 63.57 | 1 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 25.6 | 4096 | 595.3 | 0.0 | 23.27 | - |
| thinking on | 10/10 (100.0%) | 28.3 | 50176 | 2100.3 | 7035.3 | 74.27 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 18.4 | 48.5 | 2.63 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 35.5 | 15.1 | 2.35x | 4/4 | 1.08 tok/rnd (63%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 18%; total = 3072.00M  us |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 7035 chars), 0 leaks |
| prefill | pass: 4141 tokens 1107.8 tok/s (3.738 s), 8239 tokens 1177.3 tok/s (6.998 s), 16427 tokens 1114.9 tok/s (14.734 s), 32815 tokens 960.3 tok/s (34.171 s) |
| agentic-hermes | FAIL: FAILED: read jobs/queue_packet.py 48 times; 4 replies, 4/4 trail modules read, 47 repeat reads, longest identical run 1, peak prompt 21436 tokens; turn1 13209 tok @ 1043.9 tok/s (12.654s), warm cache 83.8% (avg ttft 3.73s), 40.3 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 18.4 tok/s |
| speculative | pass: drafted 35.5 vs plain 15.1 tok/s (2.35x); greedy parity 4/4 exact; engine 1.08 tok/rnd, 63% accept, 30.5 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 5591 prompt tokens (cached 0) against 5590; cached 5577 of 5590; ttft resumed 0.484s, cold 4.998s |

