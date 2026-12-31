# DeepSeek-V4.1-Flash-1214 (EXL3 3.5bpw mcg + 6bpw dense + DSpark) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `dsv41-1214-exl3-3p5bpw-mcg-m5-ultra`: DeepSeek-V4.1-Flash-1214 EXL3 3.5bpw mcg + 6bpw dense + 8bpw head + hybrid DSpark + vision (1M context, Metal 4 NAX) on one 512 GB Apple M5 Ultra. Engine: TensorFold native, Metal 4 NAX (dsv41_metal EXL3 NAX + hybrid DSpark). Weights: EXL3 3.5bpw mcg + 6bpw dense, 763B params, 238.6 GiB weights, 427.5 GiB disk (238.63 GiB EXL3 3.5bpw + 188.83 GiB packed Engram). Recipe: [github.com/cantkow/deepseek-v41-flash-1214-exl3-m5-ultra](https://github.com/cantkow/deepseek-v41-flash-1214-exl3-m5-ultra). Rendered from `stats/dsv41-1214-exl3-3p5bpw-mcg-m5-ultra.json` (1 runs); aggregate tok/s, total (a stream).

## 2026-12-15 06:09: run `20261215-060945-quick`

Plan quick, done; served as `DeepSeek-V4.1-Flash-1214-EXL3-3.5bpw-mcg`.

Serving: engine_commit `53602de30`; binary_sha256 `4068743db618ef206c0d4aecf2f9aaa64c72fa5870b600fe2181f41c007401d8`; served_model `{"object": "list", "data": [{"id": "DeepSeek-V4.1-Flash-1214-EXL3-3.5bpw-mcg", "object": "`; chip `Apple M5 Ultra; 549755813888; 491520`

### suite

| check | passed |
|---|---:|
| mmlu | 48/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 53.0 | 16384 | 533.1 | 0.0 | 10.07 | - |
| thinking on | 10/10 (100.0%) | 41.5 | 50176 | 301.2 | 785.2 | 7.27 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 31.1 | 27.8 | 0.89 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 99.0 | 49.4 | 2.00x | 0/4 | 2.92 tok/rnd (61%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 42%; total = 1024.00M  us |
| ttft-hello | pass: cold-direct: 80ms (cached=0/15) [OK]; hello-direct: 53ms (cached=0/6) [OK]; warm-direct: 4ms (cached=6/6) [OK]; hello-thinking: 145ms (content 585ms) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 785 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 48/57 (84.2%, 57 subj x 1); 0 errors, 0 cut, 33.3 tok/s (42s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 49.0 tok/s (50s) |
| prefill | pass: 4119 tokens 2163.3 tok/s (1.904 s), 8217 tokens 2567.0 tok/s (3.201 s), 16406 tokens 2762.4 tok/s (5.939 s), 32792 tokens 2859.4 tok/s (11.468 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 22047 tokens; turn1 12180 tok @ 2052.9 tok/s (5.933s), warm cache 88.8% (avg ttft 1.42s), 14.3 s |
| story | pass: direct: 65.3 tok/s, 532w, ttft=0.12s [OK]; thinking: 70.0 tok/s, 440w, rt=320, ttft=4.78s [OK] |
| asm | pass: 4/4 ASM checks right (110.5 tok/s) |
| chain | pass: 4/4 chained turns; hello: ttft=45ms, cached=31/32 [OK]; gay-frogs-story: 492w @ 104.8 tok/s, ttft=156ms [OK]; linux-x86-asm: ttft=633ms, cached=64/795 [OK]; baker-fisherman-breakup: ttft=502ms, cached=794/1262 [OK] |
| tools | pass: 1/1 tool cases right; not tested (features.structured = false): required, named, named/thinking, named/stream |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 31.1 tok/s |
| speculative | FAIL: drafted 99.0 vs plain 49.4 tok/s (2.00x); greedy parity 0/4 (diff: prose, code, structured, list); engine 2.92 tok/rnd, 61% accept, 29.5 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 4588 prompt tokens (cached 4508) against 4587; cached 4580 of 4587; ttft resumed 0.066s, cold 0.192s |
| urls | pass: public 200; loopback 400; http 400 |

