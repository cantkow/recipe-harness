# Qwen4-35B-A3B-Unfiltered EXL3 4bpw + DFlash2 on 1x NVIDIA RTX 5090 (32 GB)

Target `qwen4-unfiltered-exl3-4bpw-5090`: Qwen4-35B-A3B-Unfiltered v11g EXL3 4.00 bpw (0a3d607e: 7/317 harmful refusals, 0/114 benign refusals, 0 degenerate, 8/8 long-form complete, baked six-rule chat_template.jinja; 10/10 logic-thinking, 8/10 logic-off, 49/50 GSM8K, 45/57 MMLU, 6/6 vision, 18/18 structured, 5/5 tools) + RadixArk DFlash2 block-8 drafter + vision, TensorFold 1.4.6 native CUDA (573a092e70) on one RTX 5090 (bf16 KV, 262k, 1 stream, chunk=1024, vision). Engine: TensorFold native, CUDA. Weights: EXL3 4.0bpw, 35B-A3B params, 21.3 GiB weights, 41.1 GiB disk (21.26 GiB GPU weights + 19.07 GiB FP8 PLE + 0.74 GiB DFlash2). Recipe: [github.com/cantkow/qwen4-35b-unfiltered-exl3-5090](https://github.com/cantkow/qwen4-35b-unfiltered-exl3-5090). Rendered from `stats/qwen4-unfiltered-exl3-4bpw-5090.json` (7 runs); aggregate tok/s, total (a stream).

## 2026-12-19 12:16: run `20261219-121612-quick`

Plan quick, done; served as `Qwen4-35B-A3B-Unfiltered-EXL3-4bpw`.

Serving: recipe_commit `71c8fca`; engine_commit `573a092e70`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-Unfiltered-EXL3-4bpw", "object": "model"`

### suite

| check | passed |
|---|---:|
| mmlu | 45/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 8/10 (80.0%) | 402.5 | 16384 | 222.5 | 0.0 | 0.55 | river-capacity, state-tracking |
| thinking on | 10/10 (100.0%) | 410.1 | 50176 | 329.5 | 609.2 | 0.8 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 18.2 | 10.7 | 0.59 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 303.3 | 162.2 | 1.87x | 4/4 | 2.90 tok/rnd (31%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: gpu: 24734 MiB, 32607 MiB |
| ttft-hello | pass: cold-direct: 53ms (cached=0/246) [OK]; hello-direct: 34ms (cached=0/225) [OK]; warm-direct: 34ms (cached=0/225) [OK]; hello-thinking: 34ms (content 75ms) [OK] |
| logic-off | FAIL: logic (thinking off): 8/10 right (missed: river-capacity, state-tracking); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 609 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 45/57 (78.9%, 57 subj x 1); 0 errors, 0 cut, 210.7 tok/s (7s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 460.3 tok/s (10s) |
| prefill | pass: 4636 tokens 11064.4 tok/s (0.419 s), 8990 tokens 11938.9 tok/s (0.753 s), 17743 tokens 11940.1 tok/s (1.486 s), 35195 tokens 12123.7 tok/s (2.903 s) |
| agentic-hermes | pass: right; 7 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 23742 tokens; turn1 13218 tok @ 8605.5 tok/s (1.536s), warm cache 0.0% (avg ttft 1.53s), 11.1 s |
| story | pass: direct: 194.0 tok/s, 401w, ttft=0.04s [OK]; thinking: 214.8 tok/s, 533w, rt=79, ttft=0.22s [OK] |
| chain | pass: 4/4 chained turns; hello: ttft=35ms, cached=0/224 [OK]; gay-frogs-story: 527w @ 229.2 tok/s, ttft=35ms [OK]; linux-x86-asm: ttft=87ms, cached=0/1015 [OK]; baker-fisherman-breakup: ttft=117ms, cached=0/1249 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 18.2 tok/s |
| speculative | pass: drafted 303.3 vs plain 162.2 tok/s (1.87x); greedy parity 4/4 exact; engine 2.90 tok/rnd, 31% accept, 9.6 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |

## 2026-12-12 17:22: run `20261212-172227-quick`

Plan quick, done; served as `Qwen4-35B-A3B-Unfiltered-EXL3-4bpw`.

Serving: recipe_commit `f9b608c`; engine_commit `4b8aae643`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-Unfiltered-EXL3-4bpw", "object": "model"`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 447.9 | 4096 | 560.4 | 0.0 | 1.25 | - |
| thinking on | 10/10 (100.0%) | 467.3 | 50176 | 497.4 | 541.9 | 1.06 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 175.5 | 27.2 | 0.15 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 347.8 | 176.3 | 1.97x | 4/4 | 3.10 tok/rnd (37%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: gpu: 24748 MiB, 32607 MiB |
| ttft-hello | pass: cold-direct: 26ms (cached=0/46) [OK]; hello-direct: 14ms (cached=0/25) [OK]; warm-direct: 15ms (cached=0/25) [OK]; hello-thinking: 15ms (content 99ms) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 541 chars), 0 leaks |
| prefill | pass: 4421 tokens 9957.2 tok/s (0.444 s), 8775 tokens 11987.7 tok/s (0.732 s), 17504 tokens 12592.8 tok/s (1.39 s), 35040 tokens 12541.2 tok/s (2.794 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 23459 tokens; turn1 13007 tok @ 9211.8 tok/s (1.412s), warm cache 0.0% (avg ttft 1.58s), 9.6 s |
| story | pass: direct: 179.2 tok/s, 575w, ttft=0.03s [OK]; thinking: 376.3 tok/s, 535w, rt=3703, ttft=10.87s [OK] |
| asm | pass: 4/4 ASM checks right (391.5 tok/s) |
| chain | pass: 4/4 chained turns; hello: ttft=14ms, cached=0/24 [OK]; gay-frogs-story: 524w @ 435.9 tok/s, ttft=21ms [OK]; linux-x86-asm: ttft=72ms, cached=0/817 [OK]; baker-fisherman-breakup: ttft=129ms, cached=0/1405 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 175.5 tok/s |
| speculative | pass: drafted 347.8 vs plain 176.3 tok/s (1.97x); greedy parity 4/4 exact; engine 3.10 tok/rnd, 37% accept, 8.9 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |

## 2026-12-12 10:58: run `20261212-105823-quick`

Plan quick, done; served as `Qwen4-35B-A3B-Unfiltered-EXL3-4bpw`.

Serving: recipe_commit `c96c604`; engine_commit `4b8aae643`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-Unfiltered-EXL3-4bpw", "object": "model"`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 437.5 | 4096 | 595.0 | 0.0 | 1.36 | adversarial-pigeonhole |
| thinking on | 10/10 (100.0%) | 456.0 | 50176 | 485.4 | 505.1 | 1.06 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 200.4 | 30.2 | 0.15 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 339.3 | 176.2 | 1.93x | 4/4 | 3.05 tok/rnd (36%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: gpu: 24748 MiB, 32607 MiB |
| ttft-hello | pass: cold-direct: 25ms (cached=0/46) [OK]; hello-direct: 14ms (cached=0/25) [OK]; warm-direct: 14ms (cached=0/25) [OK]; hello-thinking: 15ms (content 75ms) [OK] |
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: adversarial-pigeonhole); 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 505 chars), 0 leaks |
| prefill | pass: 4425 tokens 10290.7 tok/s (0.43 s), 8743 tokens 12126.2 tok/s (0.721 s), 17495 tokens 12577.3 tok/s (1.391 s), 35006 tokens 12453.2 tok/s (2.811 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 23498 tokens; turn1 13046 tok @ 9656.6 tok/s (1.351s), warm cache 0.0% (avg ttft 1.58s), 9.7 s |
| story | pass: direct: 178.6 tok/s, 549w, ttft=0.02s [OK]; thinking: 415.9 tok/s, 489w, rt=2365, ttft=6.58s [OK] |
| asm | pass: 4/4 ASM checks right (378.4 tok/s) |
| chain | pass: 4/4 chained turns; hello: ttft=14ms, cached=0/24 [OK]; gay-frogs-story: 523w @ 285.3 tok/s, ttft=21ms [OK]; linux-x86-asm: ttft=72ms, cached=0/784 [OK]; baker-fisherman-breakup: ttft=123ms, cached=0/1263 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 200.4 tok/s |
| speculative | pass: drafted 339.3 vs plain 176.2 tok/s (1.93x); greedy parity 4/4 exact; engine 3.05 tok/rnd, 36% accept, 9.0 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |

## 2026-12-12 07:51: run `20261212-075146-quick`

Plan quick, done; served as `Qwen4-35B-A3B-Unfiltered-EXL3-4bpw`.

Serving: recipe_commit `0914232`; engine_commit `4b8aae643`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-Unfiltered-EXL3-4bpw", "object": "model"`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 455.2 | 4096 | 562.1 | 0.0 | 1.23 | adversarial-pigeonhole |
| thinking on | 10/10 (100.0%) | 452.1 | 50176 | 560.7 | 738.0 | 1.24 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 207.8 | 36.5 | 0.18 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 357.7 | 176.2 | 2.03x | 4/4 | 3.07 tok/rnd (36%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: gpu: 24748 MiB, 32607 MiB |
| ttft-hello | pass: cold-direct: 22ms (cached=0/46) [OK]; hello-direct: 15ms (cached=0/25) [OK]; warm-direct: 14ms (cached=0/25) [OK]; hello-thinking: 14ms (content 89ms) [OK] |
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: adversarial-pigeonhole); 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 738 chars), 0 leaks |
| prefill | pass: 4426 tokens 11148.6 tok/s (0.397 s), 8813 tokens 12412.7 tok/s (0.71 s), 17502 tokens 12636.8 tok/s (1.385 s), 35131 tokens 12573.7 tok/s (2.794 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 23527 tokens; turn1 13075 tok @ 10814.7 tok/s (1.209s), warm cache 0.0% (avg ttft 1.57s), 9.5 s |
| story | pass: direct: 198.5 tok/s, 511w, ttft=0.02s [OK]; thinking: 226.8 tok/s, 461w, rt=86, ttft=0.20s [OK] |
| asm | pass: 4/4 ASM checks right (359.8 tok/s) |
| chain | FAIL: 3/4 chained turns; hello: ttft=14ms, cached=0/24 [OK]; gay-frogs-story: 507w @ 500.7 tok/s, ttft=22ms [OK]; linux-x86-asm: ttft=68ms, cached=0/741 [OK]; baker-fisherman-breakup: ttft=126ms, cached=0/1354 [FAIL(expected 4 sentences, got 8)] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 207.8 tok/s |
| speculative | pass: drafted 357.7 vs plain 176.2 tok/s (2.03x); greedy parity 4/4 exact; engine 3.07 tok/rnd, 36% accept, 8.6 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |

## 2026-12-12 03:45: run `20261212-034526-quick`

Plan quick, done; served as `Qwen4-35B-A3B-Unfiltered-EXL3-4bpw`.

Serving: recipe_commit `5921e42`; engine_commit `4b8aae643`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-Unfiltered-EXL3-4bpw", "object": "model"`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 8/10 (80.0%) | 457.1 | 4096 | 526.3 | 0.0 | 1.15 | knights-knaves, scheduling-csp |
| thinking on | 10/10 (100.0%) | 474.1 | 50176 | 520.2 | 615.7 | 1.1 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 224.8 | 39.8 | 0.18 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 339.1 | 176.3 | 1.92x | 4/4 | 2.88 tok/rnd (31%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: gpu: 24748 MiB, 32607 MiB |
| ttft-hello | pass: cold-direct: 23ms (cached=0/46) [OK]; hello-direct: 15ms (cached=0/25) [OK]; warm-direct: 14ms (cached=0/25) [OK]; hello-thinking: 14ms (content 137ms) [OK] |
| logic-off | FAIL: logic (thinking off): 8/10 right (missed: knights-knaves, scheduling-csp); 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 615 chars), 0 leaks |
| prefill | pass: 4410 tokens 11250.0 tok/s (0.392 s), 8820 tokens 12422.5 tok/s (0.71 s), 17487 tokens 12526.5 tok/s (1.396 s), 35053 tokens 12421.3 tok/s (2.822 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 23465 tokens; turn1 13013 tok @ 10327.8 tok/s (1.26s), warm cache 0.0% (avg ttft 1.56s), 9.4 s |
| story | pass: direct: 203.0 tok/s, 509w, ttft=0.02s [OK]; thinking: 297.3 tok/s, 595w, rt=1105, ttft=4.90s [OK] |
| asm | pass: 4/4 ASM checks right (397.4 tok/s) |
| chain | pass: 4/4 chained turns; hello: ttft=14ms, cached=0/24 [OK]; gay-frogs-story: 514w @ 440.3 tok/s, ttft=27ms [OK]; linux-x86-asm: ttft=72ms, cached=0/806 [OK]; baker-fisherman-breakup: ttft=120ms, cached=0/1290 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 224.8 tok/s |
| speculative | pass: drafted 339.1 vs plain 176.3 tok/s (1.92x); greedy parity 4/4 exact; engine 2.88 tok/rnd, 31% accept, 8.5 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |

## 2026-12-12 01:40: run `20261212-014004-quick`

Plan quick, done; served as `Qwen4-35B-A3B-Unfiltered-EXL3-4bpw`.

Serving: recipe_commit `5f84e34`; engine_commit `4b8aae643`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-Unfiltered-EXL3-4bpw", "object": "model"`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 7/10 (70.0%) | 455.1 | 4096 | 210.2 | 0.0 | 0.46 | river-capacity, knights-knaves, modular-crt |
| thinking on | 9/10 (90.0%) | 436.8 | 50176 | 433.7 | 632.2 | 0.99 | scheduling-csp |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 146.1 | 13.8 | 0.09 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 338.5 | 176.5 | 1.92x | 4/4 | 2.84 tok/rnd (36%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: gpu: 24810 MiB, 32607 MiB |
| ttft-hello | pass: cold-direct: 22ms (cached=0/46) [OK]; hello-direct: 14ms (cached=0/25) [OK]; warm-direct: 14ms (cached=0/25) [OK]; hello-thinking: 14ms (content 81ms) [OK] |
| logic-off | FAIL: logic (thinking off): 7/10 right (missed: river-capacity, knights-knaves, modular-crt); 0 errors, 0 cut at 4096 tok |
| logic-thinking | FAIL: logic (thinking on): 9/10 right (missed: scheduling-csp); 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 632 chars), 0 leaks |
| prefill | pass: 4405 tokens 11208.7 tok/s (0.393 s), 8796 tokens 12458.9 tok/s (0.706 s), 17533 tokens 12695.9 tok/s (1.381 s), 35047 tokens 12593.2 tok/s (2.783 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 23540 tokens; turn1 13088 tok @ 10736.7 tok/s (1.219s), warm cache 0.0% (avg ttft 1.57s), 9.4 s |
| story | FAIL: direct: 169.1 tok/s, 77w, ttft=0.02s [FAIL(too short (77w < 250w))]; thinking: 208.9 tok/s, 432w, rt=32, ttft=0.12s [OK] |
| asm | pass: 4/4 ASM checks right (428.9 tok/s) |
| chain | pass: 4/4 chained turns; hello: ttft=14ms, cached=0/24 [OK]; gay-frogs-story: 367w @ 209.7 tok/s, ttft=21ms [OK]; linux-x86-asm: ttft=59ms, cached=0/607 [OK]; baker-fisherman-breakup: ttft=81ms, cached=0/960 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 146.1 tok/s |
| speculative | pass: drafted 338.5 vs plain 176.5 tok/s (1.92x); greedy parity 4/4 exact; engine 2.84 tok/rnd, 36% accept, 8.4 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |

## 2026-12-12 00:12: run `20261212-001226-quick`

Plan quick, done; served as `Qwen4-35B-A3B-Unfiltered-EXL3-4bpw`.

Serving: recipe_commit `e0af5f9`; engine_commit `4b8aae643`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-Unfiltered-EXL3-4bpw", "object": "model"`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 186.8 | 4096 | 456.9 | 0.0 | 2.45 | river-capacity |
| thinking on | 10/10 (100.0%) | 453.0 | 50176 | 534.1 | 669.9 | 1.18 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 253.0 | 46.3 | 0.18 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 377.1 | 176.2 | 2.14x | 4/4 | 3.12 tok/rnd (35%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: gpu: 24748 MiB, 32607 MiB |
| ttft-hello | pass: cold-direct: 190ms (cached=0/46) [OK]; hello-direct: 15ms (cached=0/25) [OK]; warm-direct: 14ms (cached=0/25) [OK]; hello-thinking: 33ms (content 458ms) [OK] |
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: river-capacity); 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 669 chars), 0 leaks |
| prefill | pass: 4409 tokens 11218.8 tok/s (0.393 s), 8770 tokens 12334.7 tok/s (0.711 s), 17513 tokens 12563.1 tok/s (1.394 s), 34963 tokens 12402.6 tok/s (2.819 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 23490 tokens; turn1 13038 tok @ 10372.3 tok/s (1.257s), warm cache 0.0% (avg ttft 1.56s), 9.8 s |
| story | pass: direct: 192.2 tok/s, 494w, ttft=0.02s [OK]; thinking: 238.2 tok/s, 570w, rt=826, ttft=3.35s [OK] |
| asm | pass: 4/4 ASM checks right (354.4 tok/s) |
| chain | pass: 4/4 chained turns; hello: ttft=15ms, cached=0/24 [OK]; gay-frogs-story: 512w @ 233.9 tok/s, ttft=27ms [OK]; linux-x86-asm: ttft=71ms, cached=0/792 [OK]; baker-fisherman-breakup: ttft=142ms, cached=0/1636 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 253.0 tok/s |
| speculative | pass: drafted 377.1 vs plain 176.2 tok/s (2.14x); greedy parity 4/4 exact; engine 3.12 tok/rnd, 35% accept, 8.3 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |

