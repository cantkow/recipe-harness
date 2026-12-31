# DeepSeek-V4.1-Flash-1214 (EXL3 3.0bpw mcg + 6bpw dense + DSpark) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `dsv41-1214-exl3-3bpw-mcg-m5-ultra`: DeepSeek-V4.1-Flash-1214 EXL3 3.0bpw mcg + 6bpw dense + 8bpw head + hybrid DSpark + vision (1M context, Metal 4 NAX) on one 512 GB Apple M5 Ultra. Engine: TensorFold native, Metal 4 NAX (dsv41_metal EXL3 NAX + hybrid DSpark). Weights: EXL3 3.0bpw mcg + 6bpw dense, 763B params, 207.0 GiB weights, 395.8 GiB disk (206.99 GiB EXL3 3.0bpw + 188.83 GiB packed Engram). Recipe: [github.com/cantkow/deepseek-v41-flash-1214-exl3-m5-ultra](https://github.com/cantkow/deepseek-v41-flash-1214-exl3-m5-ultra). Rendered from `stats/dsv41-1214-exl3-3bpw-mcg-m5-ultra.json` (1 runs); aggregate tok/s, total (a stream).

## 2026-12-14 22:54: run `20261214-225417-quick`

Plan quick, done; served as `DeepSeek-V4.1-Flash-1214-EXL3-3.0bpw-mcg`.

Serving: engine_commit `53602de30`; binary_sha256 `4068743db618ef206c0d4aecf2f9aaa64c72fa5870b600fe2181f41c007401d8`; served_model `{"object": "list", "data": [{"id": "DeepSeek-V4.1-Flash-1214-EXL3-3.0bpw-mcg", "object": "`; chip `Apple M5 Ultra; 549755813888; 491520`

### suite

| check | passed |
|---|---:|
| mmlu | 50/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 58.1 | 16384 | 557.7 | 0.0 | 9.59 | - |
| thinking on | 10/10 (100.0%) | 50.9 | 50176 | 417.7 | 1168.1 | 8.2 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 32.9 | 29.5 | 0.9 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 101.5 | 49.9 | 2.03x | 2/4 | 2.88 tok/rnd (61%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 51%; total = 1024.00M  us |
| ttft-hello | pass: cold-direct: 257ms (cached=0/15) [OK]; hello-direct: 52ms (cached=0/6) [OK]; warm-direct: 6ms (cached=6/6) [OK]; hello-thinking: 140ms (content 411ms) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1168 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 50/57 (87.7%, 57 subj x 1); 0 errors, 0 cut, 33.5 tok/s (40s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 49.9 tok/s (47s) |
| prefill | pass: 4121 tokens 2120.9 tok/s (1.943 s), 8216 tokens 2503.4 tok/s (3.282 s), 16407 tokens 2730.9 tok/s (6.008 s), 32790 tokens 2811.7 tok/s (11.662 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 22075 tokens; turn1 12200 tok @ 2076.6 tok/s (5.875s), warm cache 88.8% (avg ttft 1.38s), 14.7 s |
| story | pass: direct: 71.3 tok/s, 487w, ttft=0.12s [OK]; thinking: 68.3 tok/s, 490w, rt=199, ttft=2.89s [OK] |
| asm | pass: 4/4 ASM checks right (109.4 tok/s) |
| chain | pass: 4/4 chained turns; hello: ttft=45ms, cached=31/32 [OK]; gay-frogs-story: 487w @ 120.4 tok/s, ttft=131ms [OK]; linux-x86-asm: ttft=582ms, cached=60/714 [OK]; baker-fisherman-breakup: ttft=333ms, cached=713/991 [OK] |
| tools | pass: 1/1 tool cases right; not tested (features.structured = false): required, named, named/thinking, named/stream |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 32.9 tok/s |
| speculative | FAIL: drafted 101.5 vs plain 49.9 tok/s (2.03x); greedy parity 2/4 (diff: prose, code); engine 2.88 tok/rnd, 61% accept, 28.3 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 4588 prompt tokens (cached 4508) against 4587; cached 4580 of 4587; ttft resumed 0.065s, cold 0.189s |
| urls | pass: public 200; loopback 400; http 400 |

