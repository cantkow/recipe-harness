# Ling-3.2-flash EXL3 4bpw on 1x Apple M5 Ultra (512 GB unified), macOS

Target `ling-32-flash-exl3-m5`: Ling-3.2-flash (inclusionAI/Ling-3.2-flash, 72L hybrid 7:1 KDA+MLA, 512E top-8 MoE + Layer 72 native MTP + BF16 Qwen3-VL Vision, native 262K context) EXL3 4.00 bpw (mul1 routed experts, streaming 65,536-token multi-domain Hessian calibration, verbatim BF16 backbones, SwiGLU limit=10 on L64..L71), TensorFold native Metal 4 NAX on one Apple M5 Ultra (512 GB unified, macOS). Engine: TensorFold native, Metal 4 NAX. Recipe: [github.com/BobClawblaw/ling-32-flash-exl3-m5-ultra](https://github.com/BobClawblaw/ling-32-flash-exl3-m5-ultra). Rendered from `stats/ling-32-flash-exl3-m5.json` (18 runs); aggregate tok/s, total (a stream).

## 2026-12-11 20:36: run `20261211-203637-quick`

Plan quick, done; served as `Ling-3.2-flash-EXL3-4bpw-metal`.

Serving: engine_commit `edc7ba76`; binary_sha256 `eede8215995f08c0666d81c79bf4ba63691cf0389c2d2e47b38ca4b053e7fea9`; served_model `{"object": "list", "data": [{"id": "Ling-3.2-flash", "object": "model", "created": 1797021`; chip `Apple M5 Ultra; 549755813888`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 61.4 (61.4) | 80.3 (80.3) | 69.7 (69.7) | 77.2 (77.2) | 0.18-0.60 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 3.765 | 5.941 | 46% | 52.18 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 62.0 (62.0) | 81.7 (81.7) | 70.0 (70.0) | 78.4 (78.4) | 0.18-0.59 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 3.765 | 5.912 | 46% | 51.56 | 1 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 45.6 | 4096 | 334.2 | 0.0 | 7.32 | - |
| thinking on | 10/10 (100.0%) | 47.1 | 50176 | 721.6 | 1572.0 | 15.32 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 51.1 | 50.8 | 0.99 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 76.4 | 34.3 | 2.23x | 4/4 | 1.10 tok/rnd (54%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 35%; total = 2048.00M  us |
| ttft-hello | pass: cold-direct: 166ms (cached=0/40) [OK]; hello-direct: 60ms (cached=12/23) [OK]; warm-direct: 60ms (cached=12/23) [OK]; hello-thinking: 60ms (content 1695ms) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1572 chars), 0 leaks |
| prefill | pass: 4143 tokens 1147.0 tok/s (3.612 s), 8240 tokens 1265.7 tok/s (6.51 s), 16429 tokens 1208.5 tok/s (13.595 s), 32816 tokens 1042.0 tok/s (31.494 s) |
| agentic-hermes | pass: right; 7 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 34833 tokens; turn1 13198 tok @ 1147.9 tok/s (11.498s), warm cache 83.2% (avg ttft 4.81s), 48.2 s |
| story | pass: direct: 47.1 tok/s, 516w, ttft=0.91s [OK]; thinking: 62.0 tok/s, 452w, rt=1641, ttft=33.55s [OK] |
| asm | pass: 4/4 ASM checks right (70.0 tok/s) |
| chain | pass: 4/4 chained turns; hello: ttft=593ms, cached=12/22 [OK]; gay-frogs-story: 497w @ 50.7 tok/s, ttft=160ms [OK]; linux-x86-asm: ttft=975ms, cached=716/769 [OK]; baker-fisherman-breakup: ttft=697ms, cached=1047/1092 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 51.1 tok/s |
| speculative | pass: drafted 76.4 vs plain 34.3 tok/s (2.23x); greedy parity 4/4 exact; engine 1.10 tok/rnd, 54% accept, 14.4 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 5591 prompt tokens (cached 0) against 5590; cached 5577 of 5590; ttft resumed 0.354s, cold 4.533s |

## 2026-12-11 13:38: run `20261211-133801-quick`

Plan quick, done; served as `Ling-3.2-flash-EXL3-4bpw-metal`.

Serving: engine_commit `6a77b3c2`; binary_sha256 `cfe8fdd878d43bc991aa367d79eb296493c5028b758b2715b2de83dc8c3e1892`; served_model `{"object": "list", "data": [{"id": "Ling-3.2-flash", "object": "model", "created": 1796996`; chip `Apple M5 Ultra; 549755813888`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 58.3 (58.3) | 85.1 (85.1) | 76.5 (76.5) | 76.9 (76.9) | 0.18-0.60 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 3.938 | 6.646 | 44% | 53.08 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 58.3 (58.3) | 85.2 (85.2) | 76.4 (76.4) | 76.9 (76.9) | 0.18-0.59 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 3.938 | 6.646 | 44% | 53.08 | 1 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 46.2 | 4096 | 397.2 | 0.0 | 8.6 | - |
| thinking on | 10/10 (100.0%) | 46.3 | 50176 | 710.1 | 1410.7 | 15.35 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 47.9 | 45.3 | 0.95 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 67.5 | 33.8 | 2.00x | 4/4 | 1.07 tok/rnd (55%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 35%; total = 2048.00M  us |
| ttft-hello | pass: cold-direct: 174ms (cached=0/40) [OK]; hello-direct: 62ms (cached=12/23) [OK]; warm-direct: 62ms (cached=12/23) [OK]; hello-thinking: 62ms (content 605ms) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1410 chars), 0 leaks |
| prefill | pass: 4141 tokens 1299.3 tok/s (3.187 s), 8233 tokens 1261.0 tok/s (6.529 s), 16431 tokens 1192.6 tok/s (13.777 s), 32815 tokens 1021.0 tok/s (32.141 s) |
| agentic-hermes | pass: right; 7 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 34813 tokens; turn1 13192 tok @ 1090.1 tok/s (12.102s), warm cache 83.2% (avg ttft 4.95s), 49.7 s |
| story | pass: direct: 46.4 tok/s, 553w, ttft=0.91s [OK]; thinking: 68.1 tok/s, 439w, rt=2018, ttft=35.21s [OK] |
| asm | pass: 4/4 ASM checks right (71.5 tok/s) |
| chain | pass: 4/4 chained turns; hello: ttft=582ms, cached=12/22 [OK]; gay-frogs-story: 549w @ 47.4 tok/s, ttft=166ms [OK]; linux-x86-asm: ttft=989ms, cached=780/833 [OK]; apple-silicon-asm: ttft=688ms, cached=1111/1161 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 47.9 tok/s |
| speculative | pass: drafted 67.5 vs plain 33.8 tok/s (2.00x); greedy parity 4/4 exact; engine 1.07 tok/rnd, 55% accept, 15.9 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 5590 prompt tokens (cached 0) against 5589; cached 5576 of 5589; ttft resumed 0.312s, cold 4.614s |

## 2026-12-11 12:30: run `20261211-123043-quick`

Plan quick, done; served as `Ling-3.2-flash-EXL3-4bpw-metal`.

Serving: engine_commit `fc7ac2bd`; binary_sha256 `a1b21fe3a461847614aac8c0091135d840e477f507babbb596dafde275ca4b06`; served_model `{"object": "list", "data": [{"id": "Ling-3.2-flash", "object": "model", "created": 1796992`; chip `Apple M5 Ultra; 549755813888`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 58.7 (58.7) | 76.3 (76.3) | 69.0 (69.0) | 75.7 (75.7) | 0.41-0.52 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 3.879 | 6.712 | 43% | 55.47 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 61.3 (61.3) | 81.6 (81.6) | 66.4 (66.4) | 74.5 (74.5) | 0.41-0.50 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 3.821 | 6.701 | 42% | 53.85 | 1 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 38.5 | 4096 | 392.7 | 0.0 | 10.2 | - |
| thinking on | 10/10 (100.0%) | 41.7 | 50176 | 721.6 | 1528.6 | 17.29 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 40.6 | 50.7 | 1.25 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 70.8 | 33.7 | 2.10x | 4/4 | 1.10 tok/rnd (52%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 35%; total = 2048.00M  us |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1528 chars), 0 leaks |
| prefill | pass: 4139 tokens 1039.2 tok/s (3.983 s), 8239 tokens 1167.5 tok/s (7.057 s), 16430 tokens 1149.0 tok/s (14.299 s), 32816 tokens 1017.0 tok/s (32.268 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 24218 tokens; turn1 13206 tok @ 1066.5 tok/s (12.382s), warm cache 88.3% (avg ttft 3.18s), 34.1 s |
| story | pass: direct: 44.3 tok/s, 477w, ttft=0.95s [OK]; thinking: 47.3 tok/s, 466w, rt=277, ttft=6.43s [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 40.6 tok/s |
| speculative | pass: drafted 70.8 vs plain 33.7 tok/s (2.10x); greedy parity 4/4 exact; engine 1.10 tok/rnd, 52% accept, 15.5 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 5619 prompt tokens (cached 0) against 5618; cached 5605 of 5618; ttft resumed 0.476s, cold 4.727s |

## 2026-12-11 11:48: run `20261211-114843-quick`

Plan quick, done; served as `Ling-3.2-flash-EXL3-4bpw-metal`.

Serving: engine_commit `2633269f`; binary_sha256 `6aafbc39ca6bcc1247e65f99854b7371426ae862601ef794c5d509b5c47404f4`; served_model `{"object": "list", "data": [{"id": "Ling-3.2-flash", "object": "model", "created": 1796989`; chip `Apple M5 Ultra; 549755813888`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 56.4 (56.4) | 86.5 (86.5) | 75.2 (75.2) | 78.1 (78.1) | 0.54-0.65 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 4.0 | 6.688 | 45% | 54.0 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 60.0 (60.0) | 86.5 (86.5) | 75.2 (75.2) | 78.1 (78.1) | 0.38-0.64 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 4.0 | 6.688 | 45% | 53.36 | 1 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 45.6 | 4096 | 392.7 | 0.0 | 8.61 | - |
| thinking on | 10/10 (100.0%) | 45.2 | 50176 | 721.6 | 1528.6 | 15.98 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 38.1 | 44.8 | 1.18 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 72.6 | 34.0 | 2.14x | 4/4 | 1.10 tok/rnd (53%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 35%; total = 2048.00M  us |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1528 chars), 0 leaks |
| prefill | pass: 4143 tokens 1131.0 tok/s (3.663 s), 8236 tokens 1260.7 tok/s (6.533 s), 16429 tokens 1203.9 tok/s (13.646 s), 32814 tokens 1041.4 tok/s (31.511 s) |
| agentic-hermes | pass: right; 9 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 34969 tokens; turn1 13236 tok @ 1129.4 tok/s (11.72s), warm cache 86.1% (avg ttft 3.75s), 51.1 s |
| story | pass: direct: 45.4 tok/s, 477w, ttft=1.05s [OK]; thinking: 48.7 tok/s, 466w, rt=277, ttft=6.10s [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 38.1 tok/s |
| speculative | pass: drafted 72.6 vs plain 34.0 tok/s (2.14x); greedy parity 4/4 exact; engine 1.10 tok/rnd, 53% accept, 15.2 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 5619 prompt tokens (cached 0) against 5618; cached 5605 of 5618; ttft resumed 0.483s, cold 4.609s |

## 2026-12-11 11:19: run `20261211-111933-quick`

Plan quick, done; served as `Ling-3.2-flash-EXL3-4bpw-metal`.

Serving: engine_commit `2c0c2228`; binary_sha256 `36196e3c916cb0d63573edaddeaf4c8aa3de120df7a13fde890b3212b54be351`; served_model `{"object": "list", "data": [{"id": "Ling-3.2-flash", "object": "model", "created": 1796987`; chip `Apple M5 Ultra; 549755813888`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 56.5 (56.5) | 86.8 (86.8) | 75.5 (75.5) | 78.5 (78.5) | 0.54-0.64 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 4.0 | 6.609 | 45% | 53.83 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 60.0 (60.0) | 86.6 (86.6) | 75.3 (75.3) | 78.3 (78.3) | 0.38-0.64 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 4.0 | 6.641 | 45% | 53.31 | 1 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 46.3 | 4096 | 429.2 | 0.0 | 9.28 | - |
| thinking on | 10/10 (100.0%) | 45.1 | 50176 | 761.0 | 1672.3 | 16.89 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 41.1 | 51.7 | 1.26 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 72.7 | 33.9 | 2.14x | 4/4 | 1.10 tok/rnd (47%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 35%; total = 2048.00M  us |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1672 chars), 0 leaks |
| prefill | pass: 4142 tokens 1172.4 tok/s (3.533 s), 8238 tokens 1299.8 tok/s (6.338 s), 16429 tokens 1233.5 tok/s (13.319 s), 32813 tokens 1062.7 tok/s (30.878 s) |
| agentic-hermes | pass: right; 7 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 34748 tokens; turn1 13102 tok @ 1152.8 tok/s (11.365s), warm cache 83.1% (avg ttft 4.78s), 49.1 s |
| story | pass: direct: 45.6 tok/s, 477w, ttft=1.01s [OK]; thinking: 48.7 tok/s, 466w, rt=277, ttft=6.08s [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | FAIL: 4/5 tool cases right; failed required (finish length) |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 41.1 tok/s |
| speculative | pass: drafted 72.7 vs plain 33.9 tok/s (2.14x); greedy parity 4/4 exact; engine 1.10 tok/rnd, 47% accept, 15.1 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 5616 prompt tokens (cached 0) against 5615; cached 5602 of 5615; ttft resumed 0.488s, cold 4.58s |

## 2026-12-11 04:56: run `20261211-045616-quick`

Plan quick, done; served as `Ling-3.2-flash-EXL3-4bpw-metal`.

Serving: engine_commit `03d01957`; binary_sha256 `da1155604b10b15e9841fc230371452ae48c89e1f40eb74b6002688a174f59db`; served_model `{"object": "list", "data": [{"id": "Ling-3.2-flash", "object": "model", "created": 1796964`; chip `Apple M5 Ultra; 549755813888`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 54.5 (54.5) | 78.4 (78.4) | 74.9 (74.9) | 73.8 (73.8) | 0.55-0.67 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.667 | 2.471 | 67% | 37.86 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 55.3 (55.3) | 78.6 (78.6) | 75.0 (75.0) | 73.9 (73.9) | 0.42-0.66 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.667 | 2.471 | 67% | 37.73 | 1 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 45.8 | 4096 | 465.8 | 0.0 | 10.16 | - |
| thinking on | 10/10 (100.0%) | 45.4 | 50176 | 697.9 | 1493.7 | 15.39 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 40.8 | 53.2 | 1.3 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 71.9 | 33.6 | 2.14x | 4/4 | 2.67 tok/rnd (67%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 36%; total = 2048.00M  us |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1493 chars), 0 leaks |
| prefill | pass: 4143 tokens 1070.5 tok/s (3.87 s), 8237 tokens 1186.5 tok/s (6.942 s), 16431 tokens 1141.9 tok/s (14.389 s), 32815 tokens 1005.2 tok/s (32.645 s) |
| agentic-hermes | pass: right; 7 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 34786 tokens; turn1 13162 tok @ 1080.2 tok/s (12.185s), warm cache 83.2% (avg ttft 4.96s), 51.1 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 40.8 tok/s |
| speculative | pass: drafted 71.9 vs plain 33.6 tok/s (2.14x); greedy parity 4/4 exact; engine 2.67 tok/rnd, 67% accept, 37.1 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 5590 prompt tokens (cached 0) against 5589; cached 5576 of 5589; ttft resumed 0.453s, cold 4.829s |

## 2026-12-11 03:00: run `20261211-030032-quick`

Plan quick, done; served as `Ling-3.2-flash-EXL3-4bpw-metal`.

Serving: engine_commit `310e1e44`; binary_sha256 `8015b82e9c73f93b04c119206d5f561ea3cbe0ac7c2ef859fa7a270b7ca7309f`; served_model `{"object": "list", "data": [{"id": "Ling-3.2-flash-EXL3-4bpw-metal", "object": "model", "c`; chip `Apple M5 Ultra; 549755813888`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 58.6 (58.6) | 57.7 (57.7) | 61.6 (61.6) | 62.2 (62.2) | 0.55-0.65 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.667 | 2.494 | 66% | 44.42 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 58.6 (58.6) | 57.7 (57.7) | 61.7 (61.7) | 62.3 (62.3) | 0.42-0.65 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.667 | 2.494 | 66% | 44.39 | 1 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 38.6 | 4096 | 465.8 | 0.0 | 12.07 | - |
| thinking on | 10/10 (100.0%) | 38.2 | 50176 | 695.5 | 1486.5 | 18.2 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 33.7 | 53.2 | 1.58 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 57.8 | 33.8 | 1.71x | 4/4 | 1.08 tok/rnd (67%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 35%; total = 2048.00M  us |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1486 chars), 0 leaks |
| prefill | pass: 4141 tokens 1139.8 tok/s (3.633 s), 8237 tokens 1213.1 tok/s (6.79 s), 16432 tokens 1141.2 tok/s (14.399 s), 32813 tokens 980.1 tok/s (33.479 s) |
| agentic-hermes | pass: right; 7 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 34704 tokens; turn1 13068 tok @ 1086.1 tok/s (12.032s), warm cache 83.1% (avg ttft 5.01s), 53.0 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 33.7 tok/s |
| speculative | pass: drafted 57.8 vs plain 33.8 tok/s (1.71x); greedy parity 4/4 exact; engine 1.08 tok/rnd, 67% accept, 18.7 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 5590 prompt tokens (cached 0) against 5589; cached 5576 of 5589; ttft resumed 0.393s, cold 4.77s |

## 2026-12-11 02:46: run `20261211-024652-quick`

Plan quick, done; served as `Ling-3.2-flash-EXL3-4bpw-metal`.

Serving: engine_commit `310e1e44`; binary_sha256 `8015b82e9c73f93b04c119206d5f561ea3cbe0ac7c2ef859fa7a270b7ca7309f`; served_model `{"object": "list", "data": [{"id": "Ling-3.2-flash-EXL3-4bpw-metal", "object": "model", "c`; chip `Apple M5 Ultra; 549755813888`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 33.7 (33.7) | 33.7 (33.7) | 36.9 (36.9) | 34.3 (34.3) | 0.86-1.07 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.343 | 1.788 | 75% | 67.63 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 58.5 (58.5) | 57.7 (57.7) | 61.7 (61.7) | 62.2 (62.2) | 0.42-0.65 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.667 | 2.471 | 67% | 44.42 | 1 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 22.9 | 4096 | 465.8 | 0.0 | 20.3 | - |
| thinking on | 10/10 (100.0%) | 22.5 | 50176 | 684.9 | 1455.3 | 30.49 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 33.7 | 53.2 | 1.58 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 57.7 | 33.8 | 1.71x | 4/4 | 1.08 tok/rnd (67%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 24%; total = 2048.00M  us |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1455 chars), 0 leaks |
| prefill | pass: 4143 tokens 762.8 tok/s (5.431 s), 8236 tokens 845.4 tok/s (9.742 s), 16432 tokens 807.2 tok/s (20.357 s), 32814 tokens 718.1 tok/s (45.696 s) |
| agentic-hermes | pass: right; 7 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 34776 tokens; turn1 13164 tok @ 750.2 tok/s (17.547s), warm cache 83.2% (avg ttft 6.93s), 77.7 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 33.7 tok/s |
| speculative | pass: drafted 57.7 vs plain 33.8 tok/s (1.71x); greedy parity 4/4 exact; engine 1.08 tok/rnd, 67% accept, 18.7 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 5590 prompt tokens (cached 0) against 5589; cached 5576 of 5589; ttft resumed 0.391s, cold 4.824s |

## 2026-12-11 02:09: run `20261211-020951-quick`

Plan quick, done; served as `Ling-3.2-flash-EXL3-4bpw-metal`.

Serving: engine_commit `cff1252e`; binary_sha256 `8015b82e9c73f93b04c119206d5f561ea3cbe0ac7c2ef859fa7a270b7ca7309f`; served_model `{"object": "list", "data": [{"id": "Ling-3.2-flash-EXL3-4bpw-metal", "object": "model", "c`; chip `Apple M5 Ultra; 549755813888`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 55.6 (55.6) | 53.3 (53.3) | 58.5 (58.5) | 55.8 (55.8) | 0.60-0.71 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.698 | 3.198 | 53% | 48.34 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 56.4 (56.4) | 55.1 (55.1) | 59.8 (59.8) | 57.9 (57.9) | 0.42-0.69 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.549 | 2.231 | 69% | 44.51 | 1 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 33.9 | 4096 | 469.6 | 0.0 | 13.87 | - |
| thinking on | 10/10 (100.0%) | 34.8 | 50176 | 711.2 | 1473.7 | 20.44 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 32.0 | 53.2 | 1.66 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 56.7 | 31.5 | 1.80x | 4/4 | 1.08 tok/rnd (68%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 35%; total = 2048.00M  us |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1473 chars), 0 leaks |
| prefill | pass: 4141 tokens 866.9 tok/s (4.777 s), 8237 tokens 1145.5 tok/s (7.191 s), 16427 tokens 1025.1 tok/s (16.024 s), 32812 tokens 910.4 tok/s (36.04 s) |
| agentic-hermes | pass: right; 7 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 34763 tokens; turn1 13121 tok @ 978.4 tok/s (13.41s), warm cache 83.1% (avg ttft 5.45s), 57.9 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 32.0 tok/s |
| speculative | pass: drafted 56.7 vs plain 31.5 tok/s (1.80x); greedy parity 4/4 exact; engine 1.08 tok/rnd, 68% accept, 19.1 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 5590 prompt tokens (cached 0) against 5589; cached 5576 of 5589; ttft resumed 0.439s, cold 4.857s |

## 2026-12-11 01:30: run `20261211-013015-quick`

Plan quick, done; served as `Ling-3.2-flash-EXL3-4bpw-metal`.

Serving: engine_commit `cff1252e`; binary_sha256 `bcdaf108bac90dd541a0830aa09234d678782ab056373fe584eecdb2144c7bd7`; served_model `{"object": "list", "data": [{"id": "Ling-3.2-flash-EXL3-4bpw-metal", "object": "model", "c`; chip `Apple M5 Ultra; 549755813888`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 36.3 (36.3) | 36.8 (36.8) | 36.9 (36.9) | 35.5 (35.5) | 0.65-0.72 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.535 | 2.842 | 54% | 69.66 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 39.7 (39.7) | 36.1 (36.1) | 37.9 (37.9) | 36.7 (36.7) | 0.48-0.70 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.438 | 2.381 | 60% | 64.85 | 1 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 26.6 | 4096 | 404.8 | 0.0 | 15.21 | - |
| thinking on | 10/10 (100.0%) | 24.2 | 50176 | 724.6 | 1397.8 | 29.89 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 22.4 | 52.0 | 2.32 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 35.1 | 16.1 | 2.18x | 3/4 | 1.08 tok/rnd (67%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 35%; total = 2048.00M  us |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1397 chars), 0 leaks |
| prefill | pass: 4141 tokens 935.0 tok/s (4.429 s), 8236 tokens 893.5 tok/s (9.218 s), 16429 tokens 792.7 tok/s (20.726 s), 32813 tokens 812.7 tok/s (40.373 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 24110 tokens; turn1 13182 tok @ 889.6 tok/s (14.818s), warm cache 88.3% (avg ttft 3.89s), 40.7 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 22.4 tok/s |
| speculative | FAIL: drafted 35.1 vs plain 16.1 tok/s (2.18x); greedy parity 3/4 (diff: structured); engine 1.08 tok/rnd, 67% accept, 30.9 ms/rnd |
| sampling | FAIL: 8/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 5579 prompt tokens (cached 0) against 5578; cached 5565 of 5578; ttft resumed 0.517s, cold 6.052s |

## 2026-12-10 12:23: run `20261210-122326-quick`

Plan quick, done; served as `Ling-3.2-flash-EXL3-4bpw-metal`.

Serving: engine_commit `0f60ea6c`; binary_sha256 `551a2e062f5c810c412afa7ec330d6303509e7c97a12e19aa408889397710308`; served_model `{"object": "list", "data": [{"id": "Ling-3.2-flash-EXL3-4bpw-metal", "object": "model", "c`; chip `Apple M5 Ultra; 549755813888`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 37.1 (37.1) | 39.0 (39.0) | 38.6 (38.6) | 36.1 (36.1) | 0.44-0.52 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.327 | 2.155 | 62% | 61.78 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 33.7 (33.7) | 37.1 (37.1) | 39.2 (39.2) | 35.5 (35.5) | 0.43-0.68 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.286 | 2.17 | 59% | 62.84 | 1 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 28.1 | 4096 | 454.6 | 0.0 | 16.2 | - |
| thinking on | 10/10 (100.0%) | 27.2 | 50176 | 879.3 | 2101.8 | 32.28 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 24.2 | 49.2 | 2.04 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 36.3 | 14.7 | 2.47x | 4/4 | 1.08 tok/rnd (60%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 35%; total = 1024.00M  us |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2101 chars), 0 leaks |
| prefill | pass: 4142 tokens 1144.5 tok/s (3.619 s), 8238 tokens 1196.0 tok/s (6.888 s), 16431 tokens 1129.6 tok/s (14.546 s), 32814 tokens 993.6 tok/s (33.026 s) |
| agentic-hermes | FAIL: FAILED: read jobs/session_offset.py 54 times; 2 replies, 2/4 trail modules read, 53 repeat reads, longest identical run 1, peak prompt 13372 tokens; turn1 13224 tok @ 1102.4 tok/s (11.996s), warm cache 98.9% (avg ttft 1.44s), 23.0 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 24.2 tok/s |
| speculative | pass: drafted 36.3 vs plain 14.7 tok/s (2.47x); greedy parity 4/4 exact; engine 1.08 tok/rnd, 60% accept, 29.8 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 5590 prompt tokens (cached 0) against 5589; cached 5576 of 5589; ttft resumed 0.471s, cold 4.77s |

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

