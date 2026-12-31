# DeepSeek-V4.1-Flash-1214 (EXL3 4.0bpw mcg + 6bpw dense + DSpark) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `dsv41-1214-exl3-4bpw-mcg-m5-ultra`: DeepSeek-V4.1-Flash-1214 EXL3 4.0bpw mcg + 6bpw dense + 8bpw head + hybrid DSpark + vision (1M context, Metal 4 NAX Wave 5) on one 512 GB Apple M5 Ultra. Engine: TensorFold native, Metal 4 NAX (dsv41_metal EXL3 NAX Wave 5 + hybrid DSpark). Weights: EXL3 4.0bpw mcg + 6bpw dense, 763B params, 270.0 GiB weights, 458.8 GiB disk (270.0 GiB EXL3 4.0bpw + 188.83 GiB packed Engram). Recipe: [github.com/cantkow/deepseek-v41-flash-1214-exl3-m5-ultra](https://github.com/cantkow/deepseek-v41-flash-1214-exl3-m5-ultra). Rendered from `stats/dsv41-1214-exl3-4bpw-mcg-m5-ultra.json` (2 runs); aggregate tok/s, total (a stream).

## 2026-12-15 10:21: run `20261215-102129-quick`

Plan quick, done; served as `DeepSeek-V4.1-Flash-1214-EXL3-4.0bpw-mcg`.

Serving: engine_commit `156561bb4`; binary_sha256 `b1a8947b3bdffb7e9dff73528902a751409d38a93f135df0371af6f4b991cbb4`; served_model `{"object": "list", "data": [{"id": "DeepSeek-V4.1-Flash-1214-EXL3-4.0bpw-mcg", "object": "`; chip `Apple M5 Ultra; 549755813888; 491520`

### suite

| check | passed |
|---|---:|
| mmlu | 47/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 58.3 | 16384 | 540.4 | 0.0 | 9.27 | - |
| thinking on | 10/10 (100.0%) | 47.3 | 50176 | 292.0 | 735.5 | 6.17 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 123.4 | 26.5 | 0.21 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 99.7 | 51.3 | 1.94x | 3/4 | 2.90 tok/rnd (65%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 39%; total = 1024.00M  us |
| ttft-hello | pass: cold-direct: 159ms (cached=0/15) [OK]; hello-direct: 4ms (cached=6/6) [OK]; warm-direct: 4ms (cached=6/6) [OK]; hello-thinking: 5ms (content 94ms) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 735 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 47/57 (82.5%, 57 subj x 1); 0 errors, 0 cut, 45.0 tok/s (29s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 61.2 tok/s (38s) |
| prefill | pass: 4122 tokens 3096.9 tok/s (1.331 s), 8215 tokens 3643.0 tok/s (2.255 s), 16406 tokens 4014.2 tok/s (4.087 s), 32790 tokens 4196.9 tok/s (7.813 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 22092 tokens; turn1 12225 tok @ 3429.2 tok/s (3.565s), warm cache 88.8% (avg ttft 0.99s), 9.8 s |
| story | pass: direct: 72.5 tok/s, 554w, ttft=0.01s [OK]; thinking: 67.6 tok/s, 446w, rt=431, ttft=6.09s [OK] |
| chain | pass: 4/4 chained turns; hello: ttft=5ms, cached=32/32 [OK]; gay-frogs-story: 464w @ 73.1 tok/s, ttft=43ms [OK]; linux-x86-asm: ttft=46ms, cached=726/727 [OK]; baker-fisherman-breakup: ttft=47ms, cached=961/962 [OK] |
| tools | pass: 1/1 tool cases right; not tested (features.structured = false): required, named, named/thinking, named/stream |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 123.4 tok/s |
| speculative | FAIL: drafted 99.7 vs plain 51.3 tok/s (1.94x); greedy parity 3/4 (diff: structured); engine 2.90 tok/rnd, 65% accept, 29.1 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 4595 prompt tokens (cached 4595) against 4594; cached 4594 of 4594; ttft resumed 0.011s, cold 0.011s |
| urls | pass: public 200; loopback 400; http 400 |

## 2026-12-15 10:16: run `20261215-101604-quick`

Plan quick, done; served as `DeepSeek-V4.1-Flash-1214-EXL3-4.0bpw-mcg`.

Serving: engine_commit `156561bb4`; binary_sha256 `b1a8947b3bdffb7e9dff73528902a751409d38a93f135df0371af6f4b991cbb4`; served_model `{"object": "list", "data": [{"id": "DeepSeek-V4.1-Flash-1214-EXL3-4.0bpw-mcg", "object": "`; chip `Apple M5 Ultra; 549755813888; 491520`

### suite

| check | passed |
|---|---:|
| mmlu | 48/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 52.1 | 16384 | 498.0 | 0.0 | 9.56 | - |
| thinking on | 10/10 (100.0%) | 41.7 | 50176 | 281.3 | 716.7 | 6.74 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 29.2 | 26.5 | 0.91 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 99.1 | 51.3 | 1.93x | 3/4 | 2.90 tok/rnd (65%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 36%; total = 1024.00M  us |
| ttft-hello | pass: cold-direct: 73ms (cached=0/15) [OK]; hello-direct: 53ms (cached=0/6) [OK]; warm-direct: 4ms (cached=6/6) [OK]; hello-thinking: 163ms (content 253ms) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 716 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 48/57 (84.2%, 57 subj x 1); 0 errors, 0 cut, 31.3 tok/s (43s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 48.9 tok/s (49s) |
| prefill | pass: 4120 tokens 2770.7 tok/s (1.487 s), 8216 tokens 3383.9 tok/s (2.428 s), 16404 tokens 3849.8 tok/s (4.261 s), 32791 tokens 4002.3 tok/s (8.193 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 22087 tokens; turn1 12212 tok @ 3278.4 tok/s (3.725s), warm cache 88.8% (avg ttft 1.0s), 10.6 s |
| story | pass: direct: 72.1 tok/s, 554w, ttft=0.13s [OK]; thinking: 67.3 tok/s, 446w, rt=431, ttft=6.28s [OK] |
| chain | pass: 4/4 chained turns; hello: ttft=42ms, cached=31/32 [OK]; gay-frogs-story: 464w @ 72.7 tok/s, ttft=145ms [OK]; linux-x86-asm: ttft=548ms, cached=54/727 [OK]; baker-fisherman-breakup: ttft=328ms, cached=726/962 [OK] |
| tools | pass: 1/1 tool cases right; not tested (features.structured = false): required, named, named/thinking, named/stream |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 29.2 tok/s |
| speculative | FAIL: drafted 99.1 vs plain 51.3 tok/s (1.93x); greedy parity 3/4 (diff: structured); engine 2.90 tok/rnd, 65% accept, 29.3 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 4595 prompt tokens (cached 4508) against 4594; cached 4585 of 4594; ttft resumed 0.074s, cold 0.225s |
| urls | pass: public 200; loopback 400; http 400 |

