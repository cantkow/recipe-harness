# Ornith-1.5-122B EXL3 4bpw (KL-safe 8-bit bb) + DFlash2, YaRN 1M on 1x Apple M5 Ultra (256 GB unified), macOS

Target `ornith-15-122b-exl3-m5`: Ornith-1.5-122B EXL3 4bpw routed MoE + KL-safe LoRA 8-bit g64 backbone (AvgKL 0.02829 vs BF16, dPPL -2.66%) + verbatim BF16 vision + DFlash2 4-bit, static YaRN x4 (1M context, 1 stream, 12 GiB cache), TensorFold native Metal 4 NAX (4ff5217de9 on upstream b333fa36c7, 4096-row NAX prefill + zero-spill RM=4 8-bit + streaming FA2 + chunkwise WY GDN) on one 256 GB Apple M5 Ultra. Engine: TensorFold native, Metal 4 NAX. Weights: EXL3 4.0bpw + 8-bit bb, 122.6B params, 61.9 GiB weights, 63.7 GiB disk (61.96 GiB EXL3 4bpw + 1.73 GiB DFlash2 drafter). Recipe: [github.com/cantkow/ornith-15-122b-exl3-m5-ultra](https://github.com/cantkow/ornith-15-122b-exl3-m5-ultra). Rendered from `stats/ornith-15-122b-exl3-m5.json` (4 runs); aggregate tok/s, total (a stream).

## 2026-12-12 23:29: run `20261212-232938-prefill`

Plan prefill, done; served as `Ornith-1.5-122B`.

Serving: engine_commit `4ff5217de9`; binary_sha256 `9626a963b8adb45dde68abc2e722de66e736e7f88b42024c0d7e949d853cd016`; served_model `{"object": "list", "data": [{"id": "Ornith-1.5-122B", "object": "model", "created": 179711`; chip `Apple M5 Ultra; 274877906944`; suite_commit `b3b0ef38b8bc`

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 46%; total = 4096.00M  us |
| prefill-off | pass: 2220 tokens 3323.4 tok/s (0.668 s), 8752 tokens 3406.8 tok/s (2.569 s), 35048 tokens 2904.7 tok/s (12.066 s), 139719 tokens 1645.7 tok/s (84.899 s) |
| prefill-thinking | pass: 2226 tokens 2853.8 tok/s (0.78 s), 8761 tokens 3415.6 tok/s (2.565 s), 35043 tokens 2876.6 tok/s (12.182 s), 139919 tokens 1637.8 tok/s (85.431 s) |
| memory-busy | measured: mac: System-wide memory free percentage: 48%; total = 4096.00M  us |

## 2026-12-12 23:25: run `20261212-232507-quick`

Plan quick, done; served as `Ornith-1.5-122B`.

Serving: engine_commit `4ff5217de9`; binary_sha256 `9626a963b8adb45dde68abc2e722de66e736e7f88b42024c0d7e949d853cd016`; served_model `{"object": "list", "data": [{"id": "Ornith-1.5-122B", "object": "model", "created": 179711`; chip `Apple M5 Ultra; 274877906944`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 107.7 (107.7) | 232.3 (232.3) | 145.8 (145.8) | 137.6 (137.6) | 0.05-0.08 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 4.531 | 15.0 | 24% | 29.07 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 107.7 (107.7) | 232.2 (232.2) | 145.9 (145.9) | 136.9 (136.9) | 0.05-0.08 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 4.531 | 15.0 | 24% | 29.1 | 1 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 8/10 (80.0%) | 189.7 | 4096 | 266.7 | 0.0 | 1.41 | river-capacity, adversarial-pigeonhole |
| thinking on | 10/10 (100.0%) | 204.0 | 50176 | 732.9 | 1255.6 | 3.59 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 5/6 (83.3%) | 85.1 | 30.2 | 0.35 | ocr-code |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 157.8 | 62.1 | 2.54x | 4/4 | 5.07 tok/rnd (27%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 50%; total = 4096.00M  us |
| ttft-hello | pass: cold-direct: 74ms (cached=0/35) [OK]; hello-direct: 43ms (cached=0/14) [OK]; warm-direct: 43ms (cached=0/14) [OK]; hello-thinking: 38ms (content 305ms) [OK] |
| logic-off | FAIL: logic (thinking off): 8/10 right (missed: river-capacity, adversarial-pigeonhole); 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1255 chars), 0 leaks |
| prefill | pass: 4419 tokens 3094.5 tok/s (1.428 s), 8801 tokens 3443.3 tok/s (2.556 s), 17488 tokens 3294.6 tok/s (5.308 s), 35010 tokens 2940.5 tok/s (11.906 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 23717 tokens; turn1 13163 tok @ 3289.9 tok/s (4.001s), warm cache 88.8% (avg ttft 0.84s), 10.1 s |
| story | pass: direct: 73.9 tok/s, 488w, ttft=0.10s [OK]; thinking: 78.7 tok/s, 593w, rt=72, ttft=0.48s [OK] |
| asm | FAIL: 3/4 ASM checks right (157.4 tok/s); failed: apple-silicon-asm(direct): missing macOS Apple Silicon syscall (x16 + svc #0x80) or Mach-O libc call (bl _printf/_puts/_write) |
| chain | pass: 4/4 chained turns; hello: ttft=42ms, cached=3/12 [OK]; gay-frogs-story: 528w @ 87.3 tok/s, ttft=108ms [OK]; linux-x86-asm: ttft=804ms, cached=3/838 [OK]; baker-fisherman-breakup: ttft=559ms, cached=833/1348 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | FAIL: 4/5 tool cases right; failed named/thinking (calls ['book_flight', 'book_flight']) |
| vision | FAIL: vision: 5/6 right (missed: ocr-code); 0 errors, 0 cut, 85.1 tok/s |
| speculative | pass: drafted 157.8 vs plain 62.1 tok/s (2.54x); greedy parity 4/4 exact; engine 5.07 tok/rnd, 27% accept, 32.1 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | pass: resumed == again: True; cold (padded): True; cached 5589 of 5607; ttft resumed 0.068s, cold 0.068s |
| urls | pass: public 200; loopback 400; http 400 |

## 2026-12-09 11:04: run `20261209-050452-prefill`

Plan prefill, done; served as `Ornith-1.5-122B`.

Serving: engine_commit `d9e384fb6e`; binary_sha256 `ded876b93d9a918c766e94b81015df6f6fae598f45f1458c4af890fe907c1264`; served_model `{"object": "list", "data": [{"id": "Ornith-1.5-122B", "object": "model", "created": 179681`; chip `Apple M5 Ultra; 274877906944`; suite_commit `b3b0ef38b8bc`

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 47%; total = 38912.00M  u |
| prefill-off | measured: 2221 tokens 3422.2 tok/s (0.649 s), 8757 tokens 3611.1 tok/s (2.425 s), 35007 tokens 3083.8 tok/s (11.352 s), 139892 tokens 1733.3 tok/s (80.709 s) |
| prefill-thinking | measured: 2235 tokens 3032.6 tok/s (0.737 s), 8762 tokens 3550.2 tok/s (2.468 s), 35061 tokens 3040.3 tok/s (11.532 s), 139871 tokens 1753.4 tok/s (79.771 s) |
| memory-busy | measured: mac: System-wide memory free percentage: 48%; total = 38912.00M  u |

## 2026-12-09 11:01: run `20261209-050150-quick`

Plan quick, done; served as `Ornith-1.5-122B`.

Serving: engine_commit `d9e384fb6e`; binary_sha256 `ded876b93d9a918c766e94b81015df6f6fae598f45f1458c4af890fe907c1264`; served_model `{"object": "list", "data": [{"id": "Ornith-1.5-122B", "object": "model", "created": 179681`; chip `Apple M5 Ultra; 274877906944`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 115.9 (115.9) | 224.6 (224.6) | 145.2 (145.2) | 127.1 (127.1) | 0.05-0.08 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 4.036 | 15.0 | 20% | 26.34 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 115.7 (115.7) | 224.5 (224.5) | 144.9 (144.9) | 126.9 (126.9) | 0.05-0.08 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 4.036 | 15.0 | 20% | 26.38 | 1 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 8/10 (80.0%) | 207.0 | 4096 | 291.4 | 0.0 | 1.41 | river-capacity, adversarial-pigeonhole |
| thinking on | 10/10 (100.0%) | 202.0 | 50176 | 671.9 | 1194.0 | 3.33 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 5/6 (83.3%) | 96.1 | 38.5 | 0.4 | ocr-code |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 160.4 | 63.7 | 2.52x | 4/4 | 1.02 tok/rnd (27%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 47%; total = 38912.00M  u |
| logic-off | FAIL: logic (thinking off): 8/10 right (missed: river-capacity, adversarial-pigeonhole); 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1194 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | FAIL: 4/5 tool cases right; failed named/thinking (finish length) |
| vision | FAIL: vision: 5/6 right (missed: ocr-code); 0 errors, 0 cut, 96.1 tok/s |
| speculative | pass: drafted 160.4 vs plain 63.7 tok/s (2.52x); greedy parity 4/4 exact; engine 1.02 tok/rnd, 27% accept, 6.4 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | pass: resumed == again: True; cold (padded): True; cached 5566 of 5584; ttft resumed 0.066s, cold 0.066s |
| urls | pass: public 200; loopback 400; http 400 |

