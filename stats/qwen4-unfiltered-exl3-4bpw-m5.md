# Qwen4-35B-A3B-Unfiltered EXL3 4bpw + DFlash2, 1M on 1x Apple M5 Ultra (512 GB unified), macOS

Target `qwen4-unfiltered-exl3-4bpw-m5`: Qwen4-35B-A3B-Unfiltered EXL3 4.00 bpw (Tier C v5 KL-distilled + Theorem-Verified RFT late_writers, ae2c8d7f: 10/10 logic-off + 10/10 logic-thinking on both M5 Ultra and RTX 5090, zero decode router required, 3/3 off + 3/3 high@512 + 5/5 hardened protected safety veto, 0/13 near-miss false refusals, dPPL -0.2699) + RadixArk DFlash2 block-8 drafter (OTF Q8) + vision, TensorFold native Metal 4 NAX (d9e384fb6e, gu_fused + TF_QWEN4_Q8_BACKBONE=1) on one Apple M5 Ultra (1M native BF16 KV, 2 streams, 16 GiB cache, vision). Engine: TensorFold native, Metal 4 NAX. Weights: EXL3 4.0bpw, 35B-A3B params, 21.3 GiB weights, 41.1 GiB disk (21.26 GiB GPU weights + 19.07 GiB FP8 PLE + 0.74 GiB DFlash2). Recipe: [github.com/cantkow/qwen4-35b-unfiltered-exl3-metal](https://github.com/cantkow/qwen4-35b-unfiltered-exl3-metal). Rendered from `stats/qwen4-unfiltered-exl3-4bpw-m5.json` (8 runs); aggregate tok/s, total (a stream).

## 2026-12-12 17:17: run `20261212-171726-quick`

Plan quick, done; served as `Qwen4-35B-A3B-Unfiltered-EXL3-4bpw`.

Serving: engine_commit `d9e384fb`; binary_sha256 `ded876b93d9a918c766e94b81015df6f6fae598f45f1458c4af890fe907c1264`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-Unfiltered-EXL3-4bpw", "object": "model"`; chip `Apple M5 Ultra; 549755813888`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 221.6 (221.6) | 375.7 (375.7) | 338.4 (338.4) | 348.5 (348.5) | 0.21-0.24 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 3.881 | 4.746 | 60% | 12.09 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 221.6 (221.6) | 375.4 (375.4) | 343.2 (343.2) | 347.7 (347.7) | 0.22-0.24 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 3.881 | 4.746 | 60% | 12.06 | 1 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 170.6 | 4096 | 616.7 | 0.0 | 3.62 | - |
| thinking on | 10/10 (100.0%) | 175.0 | 50176 | 512.6 | 537.8 | 2.93 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 112.3 | 43.0 | 0.38 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 268.4 | 147.3 | 1.82x | 4/4 | 3.10 tok/rnd (46%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 83%; total = 2048.00M  us |
| ttft-hello | pass: cold-direct: 107ms (cached=0/46) [OK]; hello-direct: 190ms (cached=0/25) [OK]; warm-direct: 158ms (cached=16/25) [OK]; hello-thinking: 168ms (content 250ms) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 537 chars), 0 leaks |
| prefill | pass: 4421 tokens 7467.9 tok/s (0.592 s), 8748 tokens 8299.8 tok/s (1.054 s), 17475 tokens 9334.9 tok/s (1.872 s), 35044 tokens 9893.8 tok/s (3.542 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 23477 tokens; turn1 13025 tok @ 8110.2 tok/s (1.606s), warm cache 88.5% (avg ttft 0.48s), 4.4 s |
| story | pass: direct: 159.0 tok/s, 534w, ttft=0.22s [OK]; thinking: 294.0 tok/s, 494w, rt=4449, ttft=16.35s [OK] |
| asm | pass: 4/4 ASM checks right (292.5 tok/s) |
| chain | pass: 4/4 chained turns; hello: ttft=191ms, cached=16/24 [OK]; gay-frogs-story: 492w @ 320.4 tok/s, ttft=156ms [OK]; linux-x86-asm: ttft=246ms, cached=698/749 [OK]; baker-fisherman-breakup: ttft=315ms, cached=1270/1314 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 112.3 tok/s |
| speculative | pass: drafted 268.4 vs plain 147.3 tok/s (1.82x); greedy parity 4/4 exact; engine 3.10 tok/rnd, 46% accept, 11.6 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 5593 prompt tokens (cached 3459) against 5592; cached 5581 of 5592; ttft resumed 0.191s, cold 0.524s |
| urls | pass: public 200; loopback 400; http 400 |

## 2026-12-12 14:44: run `20261212-144428-quick`

Plan quick, done; served as `Qwen4-35B-A3B-Unfiltered-EXL3-4bpw`.

Serving: engine_commit `d9e384fb`; binary_sha256 `ded876b93d9a918c766e94b81015df6f6fae598f45f1458c4af890fe907c1264`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-Unfiltered-EXL3-4bpw", "object": "model"`; chip `Apple M5 Ultra; 549755813888`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 204.9 (204.9) | 375.2 (375.2) | 308.1 (308.1) | 338.1 (338.1) | 0.20-0.24 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 3.864 | 5.203 | 55% | 12.61 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 204.7 (204.7) | 376.1 (376.1) | 314.5 (314.5) | 338.9 (338.9) | 0.21-0.24 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 3.864 | 5.169 | 55% | 12.52 | 1 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 8/10 (80.0%) | 168.2 | 4096 | 507.9 | 0.0 | 3.02 | river-capacity, adversarial-pigeonhole |
| thinking on | 10/10 (100.0%) | 170.3 | 50176 | 489.3 | 556.3 | 2.87 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 104.1 | 42.3 | 0.41 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 248.0 | 147.2 | 1.68x | 4/4 | 2.88 tok/rnd (42%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 83%; total = 2048.00M  us |
| ttft-hello | pass: cold-direct: 113ms (cached=0/46) [OK]; hello-direct: 187ms (cached=0/25) [OK]; warm-direct: 173ms (cached=16/25) [OK]; hello-thinking: 178ms (content 274ms) [OK] |
| logic-off | FAIL: logic (thinking off): 8/10 right (missed: river-capacity, adversarial-pigeonhole); 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 556 chars), 0 leaks |
| prefill | pass: 4405 tokens 7517.1 tok/s (0.586 s), 8786 tokens 8440.0 tok/s (1.041 s), 17587 tokens 9131.4 tok/s (1.926 s), 34991 tokens 9795.9 tok/s (3.572 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 23470 tokens; turn1 13018 tok @ 7447.4 tok/s (1.748s), warm cache 88.5% (avg ttft 0.47s), 4.6 s |
| story | pass: direct: 150.2 tok/s, 441w, ttft=0.22s [OK]; thinking: 358.4 tok/s, 503w, rt=4775, ttft=14.33s [OK] |
| asm | pass: 4/4 ASM checks right (299.4 tok/s) |
| chain | FAIL: 3/4 chained turns; hello: ttft=194ms, cached=16/24 [OK]; gay-frogs-story: 496w @ 298.9 tok/s, ttft=160ms [OK]; linux-x86-asm: ttft=273ms, cached=727/778 [OK]; baker-fisherman-breakup: ttft=289ms, cached=1091/1135 [FAIL(expected 4 sentences, got 3)] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 104.1 tok/s |
| speculative | pass: drafted 248.0 vs plain 147.2 tok/s (1.68x); greedy parity 4/4 exact; engine 2.88 tok/rnd, 42% accept, 11.6 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 5593 prompt tokens (cached 0) against 5592; cached 5581 of 5592; ttft resumed 0.192s, cold 0.849s |
| urls | pass: public 200; loopback 400; http 400 |

## 2026-12-12 10:49: run `20261212-104952-quick`

Plan quick, done; served as `Qwen4-35B-A3B-Unfiltered-EXL3-4bpw`.

Serving: engine_commit `d9e384fb`; binary_sha256 `ded876b93d9a918c766e94b81015df6f6fae598f45f1458c4af890fe907c1264`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-Unfiltered-EXL3-4bpw", "object": "model"`; chip `Apple M5 Ultra; 549755813888`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 209.9 (209.9) | 337.8 (337.8) | 314.1 (314.1) | 344.0 (344.0) | 0.21-0.24 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 3.965 | 5.316 | 55% | 13.15 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 210.3 (210.3) | 340.3 (340.3) | 314.7 (314.7) | 343.7 (343.7) | 0.21-0.25 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 3.965 | 5.316 | 55% | 13.12 | 1 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 169.6 | 4096 | 566.9 | 0.0 | 3.34 | - |
| thinking on | 10/10 (100.0%) | 169.6 | 50176 | 493.4 | 530.1 | 2.91 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 83.1 | 27.2 | 0.33 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 258.0 | 146.8 | 1.76x | 4/4 | 2.99 tok/rnd (44%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 83%; total = 2048.00M  us |
| ttft-hello | pass: cold-direct: 109ms (cached=0/46) [OK]; hello-direct: 141ms (cached=0/25) [OK]; warm-direct: 108ms (cached=16/25) [OK]; hello-thinking: 179ms (content 265ms) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 530 chars), 0 leaks |
| prefill | pass: 4415 tokens 7508.5 tok/s (0.588 s), 8786 tokens 8351.7 tok/s (1.052 s), 17548 tokens 9250.4 tok/s (1.897 s), 35009 tokens 9697.8 tok/s (3.61 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 23514 tokens; turn1 13062 tok @ 7770.4 tok/s (1.681s), warm cache 88.5% (avg ttft 0.48s), 4.5 s |
| story | pass: direct: 149.2 tok/s, 500w, ttft=0.23s [OK]; thinking: 173.6 tok/s, 554w, rt=154, ttft=0.95s [OK] |
| asm | pass: 4/4 ASM checks right (285.4 tok/s) |
| chain | pass: 4/4 chained turns; hello: ttft=184ms, cached=16/24 [OK]; gay-frogs-story: 524w @ 240.3 tok/s, ttft=154ms [OK]; linux-x86-asm: ttft=275ms, cached=729/780 [OK]; baker-fisherman-breakup: ttft=328ms, cached=1387/1431 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 83.1 tok/s |
| speculative | pass: drafted 258.0 vs plain 146.8 tok/s (1.76x); greedy parity 4/4 exact; engine 2.99 tok/rnd, 44% accept, 11.6 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 5617 prompt tokens (cached 3459) against 5616; cached 5605 of 5616; ttft resumed 0.179s, cold 0.509s |
| urls | FAIL: public 400; loopback 400; http 400; unexpected: ['public'] |

## 2026-12-12 05:55: run `20261212-055534-quick`

Plan quick, done; served as `Qwen4-35B-A3B-Unfiltered-EXL3-4bpw`.

Serving: engine_commit `d9e384fb`; binary_sha256 `ded876b93d9a918c766e94b81015df6f6fae598f45f1458c4af890fe907c1264`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-Unfiltered-EXL3-4bpw", "object": "model"`; chip `Apple M5 Ultra; 549755813888`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 216.6 (216.6) | 363.5 (363.5) | 341.5 (341.5) | 321.2 (321.2) | 0.20-0.24 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 3.705 | 5.148 | 52% | 11.93 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 216.3 (216.3) | 371.6 (371.6) | 346.4 (346.4) | 325.1 (325.1) | 0.21-0.25 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 3.705 | 5.148 | 52% | 11.77 | 1 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 8/10 (80.0%) | 136.5 | 4096 | 518.6 | 0.0 | 3.8 | river-capacity, adversarial-pigeonhole |
| thinking on | 10/10 (100.0%) | 145.0 | 50176 | 499.4 | 588.0 | 3.44 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 100.6 | 35.5 | 0.35 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 239.2 | 147.1 | 1.63x | 4/4 | 2.94 tok/rnd (44%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 96%; total = 2048.00M  us |
| ttft-hello | pass: cold-direct: 840ms (cached=0/46) [OK]; hello-direct: 181ms (cached=0/25) [OK]; warm-direct: 168ms (cached=16/25) [OK]; hello-thinking: 177ms (content 355ms) [OK] |
| logic-off | FAIL: logic (thinking off): 8/10 right (missed: river-capacity, adversarial-pigeonhole); 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 588 chars), 0 leaks |
| prefill | pass: 4439 tokens 6715.6 tok/s (0.661 s), 8770 tokens 8564.5 tok/s (1.024 s), 17544 tokens 9336.9 tok/s (1.879 s), 35021 tokens 9921.0 tok/s (3.53 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 23505 tokens; turn1 13053 tok @ 6589.1 tok/s (1.981s), warm cache 88.5% (avg ttft 0.45s), 4.8 s |
| story | pass: direct: 130.6 tok/s, 464w, ttft=0.21s [OK]; thinking: 302.6 tok/s, 499w, rt=5564, ttft=19.55s [OK] |
| asm | pass: 4/4 ASM checks right (239.2 tok/s) |
| chain | FAIL: 3/4 chained turns; hello: ttft=208ms, cached=16/24 [OK]; gay-frogs-story: 619w @ 153.0 tok/s, ttft=158ms [OK]; linux-x86-asm: ttft=266ms, cached=898/949 [OK]; baker-fisherman-breakup: ttft=293ms, cached=1267/1311 [FAIL(expected 4 sentences, got 5)] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 100.6 tok/s |
| speculative | pass: drafted 239.2 vs plain 147.1 tok/s (1.63x); greedy parity 4/4 exact; engine 2.94 tok/rnd, 44% accept, 12.3 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 5585 prompt tokens (cached 0) against 5584; cached 5573 of 5584; ttft resumed 0.196s, cold 0.853s |
| urls | pass: public 200; loopback 400; http 400 |

## 2026-12-12 03:33: run `20261212-033300-quick`

Plan quick, done; served as `Qwen4-35B-A3B-Unfiltered-EXL3-4bpw`.

Serving: engine_commit `d9e384fb`; binary_sha256 `ded876b93d9a918c766e94b81015df6f6fae598f45f1458c4af890fe907c1264`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-Unfiltered-EXL3-4bpw", "object": "model"`; chip `Apple M5 Ultra; 549755813888`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 225.8 (225.8) | 328.4 (328.4) | 314.2 (314.2) | 333.7 (333.7) | 0.15-0.19 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 3.783 | 5.05 | 55% | 12.59 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 227.7 (227.7) | 338.1 (338.1) | 306.9 (306.9) | 331.0 (331.0) | 0.17-0.18 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 3.783 | 5.117 | 54% | 12.57 | 1 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 8/10 (80.0%) | 135.5 | 4096 | 546.7 | 0.0 | 4.04 | river-capacity, adversarial-pigeonhole |
| thinking on | 10/10 (100.0%) | 148.8 | 50176 | 500.6 | 593.8 | 3.36 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 101.5 | 42.7 | 0.42 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 227.4 | 147.1 | 1.55x | 4/4 | 2.99 tok/rnd (41%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 83%; total = 2048.00M  us |
| ttft-hello | pass: cold-direct: 119ms (cached=0/46) [OK]; hello-direct: 176ms (cached=0/25) [OK]; warm-direct: 97ms (cached=16/25) [OK]; hello-thinking: 111ms (content 359ms) [OK] |
| logic-off | FAIL: logic (thinking off): 8/10 right (missed: river-capacity, adversarial-pigeonhole); 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 593 chars), 0 leaks |
| prefill | pass: 4428 tokens 6833.3 tok/s (0.648 s), 8781 tokens 8659.8 tok/s (1.014 s), 17497 tokens 9545.6 tok/s (1.833 s), 35011 tokens 9853.9 tok/s (3.553 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 23376 tokens; turn1 12924 tok @ 6567.1 tok/s (1.968s), warm cache 88.4% (avg ttft 0.43s), 4.7 s |
| story | pass: direct: 140.2 tok/s, 572w, ttft=0.18s [OK]; thinking: 224.6 tok/s, 514w, rt=927, ttft=5.97s [OK] |
| asm | pass: 4/4 ASM checks right (246.1 tok/s) |
| chain | pass: 4/4 chained turns; hello: ttft=165ms, cached=16/24 [OK]; gay-frogs-story: 501w @ 148.4 tok/s, ttft=106ms [OK]; linux-x86-asm: ttft=218ms, cached=690/741 [OK]; baker-fisherman-breakup: ttft=308ms, cached=1216/1260 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 101.5 tok/s |
| speculative | pass: drafted 227.4 vs plain 147.1 tok/s (1.55x); greedy parity 4/4 exact; engine 2.99 tok/rnd, 41% accept, 13.2 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 5613 prompt tokens (cached 0) against 5612; cached 5601 of 5612; ttft resumed 0.169s, cold 0.822s |
| urls | pass: public 200; loopback 400; http 400 |

## 2026-12-12 01:26: run `20261212-012603-quick`

Plan quick, done; served as `Qwen4-35B-A3B-Unfiltered-EXL3-4bpw`.

Serving: engine_commit `d9e384fb`; binary_sha256 `ded876b93d9a918c766e94b81015df6f6fae598f45f1458c4af890fe907c1264`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-Unfiltered-EXL3-4bpw", "object": "model"`; chip `Apple M5 Ultra; 549755813888`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 204.5 (204.5) | 409.3 (409.3) | 285.0 (285.0) | 338.4 (338.4) | 0.15-0.18 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 3.93 | 5.175 | 56% | 12.71 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 207.4 (207.4) | 426.3 (426.3) | 289.9 (289.9) | 342.7 (342.7) | 0.15-0.21 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 3.93 | 5.175 | 56% | 12.41 | 1 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 116.5 | 4096 | 263.7 | 0.0 | 2.26 | river-capacity |
| thinking on | 9/10 (90.0%) | 141.0 | 50176 | 358.8 | 419.6 | 2.54 | adversarial-pigeonhole |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 29.0 | 8.3 | 0.29 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 223.8 | 146.9 | 1.52x | 4/4 | 2.87 tok/rnd (42%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 96%; total = 2048.00M  us |
| ttft-hello | pass: cold-direct: 869ms (cached=0/46) [OK]; hello-direct: 142ms (cached=0/25) [OK]; warm-direct: 120ms (cached=16/25) [OK]; hello-thinking: 112ms (content 330ms) [OK] |
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: river-capacity); 0 errors, 0 cut at 4096 tok |
| logic-thinking | FAIL: logic (thinking on): 9/10 right (missed: adversarial-pigeonhole); 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 419 chars), 0 leaks |
| prefill | pass: 4418 tokens 6545.2 tok/s (0.675 s), 8803 tokens 8681.5 tok/s (1.014 s), 17574 tokens 9463.7 tok/s (1.857 s), 35013 tokens 9813.1 tok/s (3.568 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 23466 tokens; turn1 13014 tok @ 6206.0 tok/s (2.097s), warm cache 88.5% (avg ttft 0.45s), 4.9 s |
| story | pass: direct: 129.2 tok/s, 392w, ttft=0.18s [OK]; thinking: 134.8 tok/s, 424w, rt=47, ttft=0.41s [OK] |
| asm | pass: 4/4 ASM checks right (246.3 tok/s) |
| chain | pass: 4/4 chained turns; hello: ttft=135ms, cached=16/24 [OK]; gay-frogs-story: 415w @ 137.6 tok/s, ttft=105ms [OK]; linux-x86-asm: ttft=229ms, cached=582/633 [OK]; baker-fisherman-breakup: ttft=266ms, cached=1158/1202 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 29.0 tok/s |
| speculative | pass: drafted 223.8 vs plain 146.9 tok/s (1.52x); greedy parity 4/4 exact; engine 2.87 tok/rnd, 42% accept, 12.8 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 5582 prompt tokens (cached 3459) against 5581; cached 5570 of 5581; ttft resumed 0.133s, cold 0.48s |
| urls | pass: public 200; loopback 400; http 400 |

## 2026-12-11 23:36: run `20261211-233623-quick`

Plan quick, done; served as `Qwen4-35B-A3B-Unfiltered-EXL3-4bpw`.

Serving: engine_commit `d9e384fb`; binary_sha256 `ded876b93d9a918c766e94b81015df6f6fae598f45f1458c4af890fe907c1264`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-Unfiltered-EXL3-4bpw", "object": "model"`; chip `Apple M5 Ultra; 549755813888`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 206.6 (206.6) | 321.1 (321.1) | 304.1 (304.1) | 331.4 (331.4) | 0.20-0.23 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 3.847 | 5.085 | 56% | 13.23 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 207.7 (207.7) | 332.3 (332.3) | 306.0 (306.0) | 335.8 (335.8) | 0.18-0.23 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 3.847 | 5.119 | 55% | 13.02 | 1 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 133.1 | 4096 | 468.8 | 0.0 | 3.52 | - |
| thinking on | 10/10 (100.0%) | 151.3 | 50176 | 574.7 | 672.8 | 3.8 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 122.3 | 58.2 | 0.48 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 243.7 | 147.4 | 1.65x | 4/4 | 3.01 tok/rnd (42%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 96%; total = 2048.00M  us |
| ttft-hello | pass: cold-direct: 921ms (cached=0/46) [OK]; hello-direct: 176ms (cached=0/25) [OK]; warm-direct: 142ms (cached=16/25) [OK]; hello-thinking: 155ms (content 364ms) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 672 chars), 0 leaks |
| prefill | pass: 4404 tokens 6754.6 tok/s (0.652 s), 8802 tokens 8706.2 tok/s (1.011 s), 17563 tokens 9312.3 tok/s (1.886 s), 34973 tokens 9885.0 tok/s (3.538 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 23472 tokens; turn1 13020 tok @ 6445.5 tok/s (2.02s), warm cache 88.5% (avg ttft 0.43s), 5.4 s |
| story | pass: direct: 137.0 tok/s, 573w, ttft=0.22s [OK]; thinking: 151.9 tok/s, 494w, rt=80, ttft=0.62s [OK] |
| asm | pass: 4/4 ASM checks right (249.9 tok/s) |
| chain | pass: 4/4 chained turns; hello: ttft=193ms, cached=16/24 [OK]; gay-frogs-story: 514w @ 256.6 tok/s, ttft=192ms [OK]; linux-x86-asm: ttft=279ms, cached=752/803 [OK]; baker-fisherman-breakup: ttft=283ms, cached=1438/1482 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 122.3 tok/s |
| speculative | pass: drafted 243.7 vs plain 147.4 tok/s (1.65x); greedy parity 4/4 exact; engine 3.01 tok/rnd, 42% accept, 12.4 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 5651 prompt tokens (cached 0) against 5650; cached 5639 of 5650; ttft resumed 0.196s, cold 0.862s |
| urls | pass: public 200; loopback 400; http 400 |

## 2026-12-11 21:53: run `20261211-215300-logic`

Plan logic, done; served as `qwen4-unfiltered`.

Serving: qwen4-unfiltered-exl3-4bpw-m5 `Apple M5 Ultra; 549755813888`; suite_commit `fatal: not a git repository (or any of the parent directories): .git`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 77.4 | 4096 | 468.0 | 0.0 | 6.04 | - |
| thinking on | 10/10 (100.0%) | 83.7 | 50176 | 619.1 | 858.3 | 7.4 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 104.0 | 112.3 | 0.93x | 4/4 |  |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 858 chars), 0 leaks |
| prefill | pass: 4426 tokens 6470.8 tok/s (0.684 s), 17535 tokens 9592.5 tok/s (1.828 s), 34955 tokens 10027.3 tok/s (3.486 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 23483 tokens; turn1 13031 tok @ 5983.0 tok/s (2.178s), warm cache 88.5% (avg ttft 0.43s), 5.5 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | measured: vision skipped: model advertises capabilities.vision = false (text-only) |
| speculative | pass: drafted 104.0 vs plain 112.3 tok/s (0.93x); greedy parity 4/4 exact; engine 1.00 tok/rnd, 9.7 ms/rnd |

