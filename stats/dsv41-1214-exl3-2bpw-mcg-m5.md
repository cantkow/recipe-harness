# DeepSeek-V4.1-Flash-1214 (EXL3 2.0bpw mcg + 6bpw dense + DSpark) on 1x Apple M5 Ultra (256 GB unified), macOS

Target `dsv41-1214-exl3-2bpw-mcg-m5`: DeepSeek-V4.1-Flash-1214 EXL3 2.0bpw mcg (exact 65536-state Viterbi) + 6bpw dense + 8bpw head + hybrid DSpark + vision (1M shared KV pool, Metal 4 NAX) on one 256 GB Apple M5 Ultra. Engine: TensorFold native, Metal 4 NAX (dsv41_metal EXL3 NAX + hybrid DSpark). Weights: EXL3 2.0bpw mcg + 6bpw dense, 763B params, 143.7 GiB weights, 332.5 GiB disk (143.71 GiB EXL3 2.0bpw + 188.83 GiB packed Engram). Recipe: [github.com/cantkow/deepseek-v41-flash-1214-exl3-m5-ultra](https://github.com/cantkow/deepseek-v41-flash-1214-exl3-m5-ultra). Rendered from `stats/dsv41-1214-exl3-2bpw-mcg-m5.json` (2 runs); aggregate tok/s, total (a stream).

## 2026-12-15 18:37: run `20261215-183701-quick`

Plan quick, done; served as `DeepSeek-V4.1-Flash-1214-EXL3-2.0bpw-mcg`.

Serving: engine_commit `a72350817e`; binary_sha256 `c68f55b2d32406ad394b5177591c35637069a691eff6caa6bc6a9a865977b9dc`; served_model `{"object": "list", "data": [{"id": "DeepSeek-V4.1-Flash-1214-EXL3-2.0bpw-mcg", "object": "`; chip `Apple M5 Ultra; 274877906944; 235520`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 95.8 (95.8) | 156.2 (156.2) | 136.2 (136.2) | 142.0 (142.0) | 0.00-0.00 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 3.717 | 3.679 | 74% | 28.04 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 66.8 (66.8) | 117.5 (117.5) | 97.6 (97.6) | 111.5 (111.5) | 0.03-0.03 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 4.02 | 3.98 | 76% | 40.88 | 1 |

### suite

| check | passed |
|---|---:|
| mmlu | 46/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 75.8 | 16384 | 523.0 | 0.0 | 6.9 | - |
| thinking on | 10/10 (100.0%) | 61.7 | 50176 | 322.6 | 834.0 | 5.23 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 142.7 | 26.3 | 0.18 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 128.8 | 58.3 | 2.21x | 4/4 | 3.08 tok/rnd (65%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 38%; total = 5120.00M  us |
| ttft-hello | pass: cold-direct: 204ms (cached=0/15) [OK]; hello-direct: 4ms (cached=6/6) [OK]; warm-direct: 6ms (cached=6/6) [OK]; hello-thinking: 7ms (content 181ms) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 834 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 46/57 (80.7%, 57 subj x 1); 0 errors, 0 cut, 59.2 tok/s (24s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 77.6 tok/s (28s) |
| prefill | pass: 4120 tokens 3107.1 tok/s (1.326 s), 8213 tokens 3669.8 tok/s (2.238 s), 16408 tokens 4023.5 tok/s (4.078 s), 32792 tokens 4201.4 tok/s (7.805 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 22059 tokens; turn1 12192 tok @ 3483.4 tok/s (3.5s), warm cache 88.8% (avg ttft 0.96s), 9.4 s |
| story | pass: direct: 78.2 tok/s, 759w, ttft=0.01s [OK]; thinking: 78.5 tok/s, 432w, rt=631, ttft=7.95s [OK] |
| chain | pass: 4/4 chained turns; hello: ttft=5ms, cached=32/32 [OK]; gay-frogs-story: 505w @ 135.8 tok/s, ttft=41ms [OK]; linux-x86-asm: ttft=44ms, cached=747/748 [OK]; baker-fisherman-breakup: ttft=46ms, cached=1090/1091 [OK] |
| tools | pass: 1/1 tool cases right; not tested (features.structured = false): required, named, named/thinking, named/stream |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 142.7 tok/s |
| speculative | pass: drafted 128.8 vs plain 58.3 tok/s (2.21x); greedy parity 4/4 exact; engine 3.08 tok/rnd, 65% accept, 23.9 ms/rnd |
| sampling | FAIL: 8/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 4600 prompt tokens (cached 4600) against 4599; cached 4599 of 4599; ttft resumed 0.028s, cold 0.034s |
| urls | pass: public 200; loopback 400; http 400 |

## 2026-12-15 18:27: run `20261215-182748-prefill`

Plan prefill, done; served as `DeepSeek-V4.1-Flash-1214-EXL3-2.0bpw-mcg`.

Serving: engine_commit `a72350817e`; binary_sha256 `c68f55b2d32406ad394b5177591c35637069a691eff6caa6bc6a9a865977b9dc`; served_model `{"object": "list", "data": [{"id": "DeepSeek-V4.1-Flash-1214-EXL3-2.0bpw-mcg", "object": "`; chip `Apple M5 Ultra; 274877906944; 235520`; suite_commit `b3b0ef38b8bc`

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 39%; total = 5120.00M  us |
| prefill-off | pass: 2071 tokens 2050.5 tok/s (1.01 s), 8215 tokens 3638.2 tok/s (2.258 s), 32790 tokens 4253.5 tok/s (7.709 s), 131096 tokens 4264.7 tok/s (30.74 s) |
| prefill-thinking | pass: 2100 tokens 2330.7 tok/s (0.901 s), 8241 tokens 3640.0 tok/s (2.264 s), 32817 tokens 4232.8 tok/s (7.753 s), 131120 tokens 4239.1 tok/s (30.931 s) |
| memory-busy | measured: mac: System-wide memory free percentage: 33%; total = 5120.00M  us |

