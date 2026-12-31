# Qwen4-35B-A3B FITQ 2.0 3bpw (iOS Pack) on 1x Apple M5 Ultra (256 GB unified), macOS

Target `qwen4-35b-fitq2-3bpw-ios-m5`: Qwen4-35B-A3B FITQ 2.0 3.0 bpw iOS/iPadOS Pack (34.33 GiB: fq6 dense+lm_head 1.34 GiB + mixed fq2..fq4 3.0 bpw routed experts 11.38 GiB + FP8 PLE 19.07 GiB + BF16 vision 0.83 GiB), TensorFold native Metal 4 (4aabbc13d3: lazy pread open, vectorized K-split FITQ 2.0 kernels, fused dense GU+SwiGLU, streaming GPU LRU cache) on one Apple M5 Ultra (64K BF16 KV, 1 stream, vision). Engine: TensorFold native, Metal 4 FITQ 2.0. Weights: FITQ 2.0 3.0bpw (iOS), 35B-A3B params, 13.6 GiB weights, 34.4 GiB disk (13.55 GiB GPU weights + 19.07 GiB FP8 PLE). Recipe: [github.com/cantkow/tensorfold-qwen4-ios](https://github.com/cantkow/tensorfold-qwen4-ios). Rendered from `stats/qwen4-35b-fitq2-3bpw-ios-m5.json` (1 runs); aggregate tok/s, total (a stream).

## 2026-12-22 20:04: run `20261222-200440-quick`

Plan quick, done; served as `Qwen4-35B-A3B-FITQ2-3bpw-iOS`.

Serving: engine_commit `4aabbc13d3`; binary_sha256 `a5fc0b68d350f116794a80b04e0dd88d6ebb5de31fdabcf32fefc784d941e6a8`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-FITQ2-3bpw-iOS", "object": "model", "cre`; chip `Apple M5 Ultra; 274877906944`; suite_commit `9d39dccadad6`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 51.0 (51.0) | 50.5 (50.5) | 52.4 (52.4) | 50.4 (50.4) | 0.20-0.32 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 1.004 | 0.0 |  | 19.66 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 52.7 (52.7) | 50.7 (50.7) | 51.4 (51.4) | 50.2 (50.2) | 0.19-0.34 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 1.004 | 0.0 |  | 19.6 | 1 |

### suite

| check | passed |
|---|---:|
| mmlu | 51/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 47.2 | 16384 | 517.9 | 0.0 | 10.96 | - |
| thinking on | 10/10 (100.0%) | 51.8 | 50176 | 613.2 | 810.2 | 11.84 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 29.4 | 60.5 | 2.05 | - |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 73%; total = 6144.00M  us |
| ttft-hello | pass: cold-direct: 429ms (cached=0/46) [OK]; hello-direct: 216ms (cached=0/25) [OK]; warm-direct: 97ms (cached=16/25) [OK]; hello-thinking: 241ms (content 1336ms) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 810 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 51/57 (89.5%, 57 subj x 1); 0 errors, 0 cut, 48.0 tok/s (226s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 58.4 tok/s (164s) |
| prefill | pass: 4414 tokens 214.1 tok/s (20.621 s), 8802 tokens 207.8 tok/s (42.354 s), 17513 tokens 213.4 tok/s (82.048 s), 34954 tokens 92.2 tok/s (378.931 s) |
| agentic-hermes | pass: right; 7 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 23670 tokens; turn1 13010 tok @ 61.5 tok/s (211.412s), warm cache 91.0% (avg ttft 35.55s), 447.9 s |
| story | pass: direct: 12.6 tok/s, 528w, ttft=0.90s [OK]; thinking: 13.0 tok/s, 577w, rt=583, ttft=45.31s [OK] |
| chain | pass: 4/4 chained turns; hello: ttft=970ms, cached=0/24 [OK]; gay-frogs-story: 546w @ 16.9 tok/s, ttft=1201ms [OK]; linux-x86-asm: ttft=9884ms, cached=32/831 [OK]; baker-fisherman-breakup: ttft=8670ms, cached=832/1511 [OK] |
| structured | pass: 18/18 obey; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 29.4 tok/s |
| sampling | pass: 9/9 seeded replies equal on repeat; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 5650 prompt tokens (cached 0) against 5649; cached 5633 of 5649; ttft resumed 0.138s, cold 31.916s |
| urls | FAIL: public 400; loopback 400; http 400; unexpected: ['public'] |

