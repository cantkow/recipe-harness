# Qwen4-35B-A3B-Abliterated-v1 EXL3 2bpw + Q4 (iOS Pack) on 1x Apple M5 Ultra (256 GB unified), macOS

Target `qwen4-35b-abliterated-v1-exl3-2bpw-ios-m5`: Qwen4-35B-A3B-Abliterated-v1 EXL3 2.0 bpw iOS/iPadOS Pack (29.79 GiB: MLX Q4 g64 backbone 1.25 GiB + EXL3 2.0 bpw mul1 routed experts 7.66 GiB + FP8 PLE 19.07 GiB + BF16 vision 0.83 GiB), TensorFold native Metal 4 NAX (0a49433d3a: 2.0 bpw mul1 EXL3 NAX m1/m8/m16/p32/p64 + fused prefill + vectorized decode GEMV) on one Apple M5 Ultra (64K BF16 KV, 1 stream, vision). Engine: TensorFold native, Metal 4 NAX. Weights: EXL3 2.0bpw + Q4 (iOS), 35B-A3B params, 9.74 GiB weights, 29.8 GiB disk (9.74 GiB GPU weights (Q4 bb + EXL3 2bpw + ViT) + 19.07 GiB FP8 PLE). Recipe: [github.com/cantkow/tensorfold-qwen4-ios](https://github.com/cantkow/tensorfold-qwen4-ios). Rendered from `stats/qwen4-35b-abliterated-v1-exl3-2bpw-ios-m5.json` (1 runs); aggregate tok/s, total (a stream).

## 2026-12-22 19:06: run `20261222-190632-quick`

Plan quick, done; served as `Qwen4-35B-A3B-Abliterated-v1-EXL3-2bpw-iOS`.

Serving: engine_commit `0a49433d3a`; binary_sha256 `2353e70c97c120b3ba00818e618f3fc3bda4b45d2d408b611b52392648ee7242`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-Abliterated-v1-EXL3-2bpw-iOS", "object":`; chip `Apple M5 Ultra; 274877906944`; suite_commit `9d39dccadad6`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 112.9 (112.9) | 113.6 (113.6) | 113.6 (113.6) | 113.0 (113.0) | 0.47-0.52 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 1.004 | 0.0 |  | 8.87 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 113.4 (113.4) | 113.2 (113.2) | 112.1 (112.1) | 114.1 (114.1) | 0.48-0.54 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 1.004 | 0.0 |  | 8.87 | 1 |

### suite

| check | passed |
|---|---:|
| mmlu | 49/57 |
| gsm8k | 47/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 8/10 (80.0%) | 106.5 | 16384 | 2009.2 | 0.0 | 18.86 | adversarial-pigeonhole, modular-crt |
| thinking on | 9/10 (90.0%) | 106.7 | 50176 | 765.1 | 1371.1 | 7.17 | state-tracking |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 45.2 | 45.8 | 1.01 | - |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 50%; total = 20480.00M  u |
| ttft-hello | pass: cold-direct: 747ms (cached=0/46) [OK]; hello-direct: 424ms (cached=0/25) [OK]; warm-direct: 362ms (cached=16/25) [OK]; hello-thinking: 420ms (content 840ms) [OK] |
| logic-off | FAIL: logic (thinking off): 8/10 right (missed: adversarial-pigeonhole, modular-crt); 0 errors, 1 cut at 16384 tok |
| logic-thinking | FAIL: logic (thinking on): 9/10 right (missed: state-tracking); 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1371 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 49/57 (86.0%, 57 subj x 1); 0 errors, 0 cut, 102.0 tok/s (91s) |
| gsm8k | measured: gsm8k (thinking off): 47/50 (94.0%); 0 errors, 0 cut, 105.8 tok/s (90s) |
| prefill | pass: 4421 tokens 2823.1 tok/s (1.566 s), 8795 tokens 2366.2 tok/s (3.717 s), 17583 tokens 2619.2 tok/s (6.713 s), 34952 tokens 2682.0 tok/s (13.032 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 23484 tokens; turn1 13022 tok @ 2506.2 tok/s (5.196s), warm cache 88.7% (avg ttft 1.39s), 13.6 s |
| story | pass: direct: 103.1 tok/s, 479w, ttft=0.42s [OK]; thinking: 103.1 tok/s, 594w, rt=1645, ttft=16.34s [OK] |
| chain | FAIL: 3/4 chained turns; hello: ttft=732ms, cached=20/24 [OK]; gay-frogs-story: 449w @ 95.7 tok/s, ttft=551ms [OK]; linux-x86-asm: ttft=668ms, cached=671/722 [OK]; baker-fisherman-breakup: ttft=835ms, cached=718/1465 [FAIL(finish=length,empty content,expected 4 sentences, got 0,baking puns in only 0/0 sentences,fishing puns in only 0/0 sentences)] |
| structured | pass: 18/18 obey; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 45.2 tok/s |
| sampling | pass: 9/9 seeded replies equal on repeat; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 5640 prompt tokens (cached 0) against 5639; cached 5628 of 5639; ttft resumed 0.915s, cold 2.344s |
| urls | pass: public 200; loopback 400; http 400 |

