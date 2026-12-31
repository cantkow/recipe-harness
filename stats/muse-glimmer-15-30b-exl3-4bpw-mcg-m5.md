# Muse-Glimmer-1.5-30B EXL3 4bpw-mcg + DFlash-2 on 1x Apple M5 Ultra (512 GB unified), macOS

Target `muse-glimmer-15-30b-exl3-4bpw-mcg-m5`: Muse-Glimmer-1.5-30B (meta-models/Muse-Glimmer-1.5-30B, 52L 3:1 sliding-2048 RoPE / full NoPE gated attention + 50L BF16 ViT-G/14 perception encoder + official DFlash-2 drafter meta-models/Muse-Glimmer-1.5-30B-assistant, native 1M context) EXL3 4.0 bpw mcg (v3 exact 16-bit TG-SRAM Viterbi + per_group_g + block_actorder + intra_tile_weights + 131K-token agentic QEP alpha=0.25, shared-suh fused QKVG & GU, verbatim BF16 vision/embed/lm_head), TensorFold native Metal 4 NAX on one Apple M5 Ultra (512 GB unified, macOS). Engine: TensorFold native, Metal 4 NAX. Weights: EXL3 4.0bpw (mcg), 30B params, 20.3 GiB weights, 25.5 GiB disk (20.35 GiB EXL3 4.0bpw + 5.16 GiB drafter). Recipe: [github.com/cantkow/muse-glimmer-15-30b-exl3-m5-ultra](https://github.com/cantkow/muse-glimmer-15-30b-exl3-m5-ultra). Rendered from `stats/muse-glimmer-15-30b-exl3-4bpw-mcg-m5.json` (4 runs); aggregate tok/s, total (a stream).

## 2026-12-19 04:33: run `20261219-043337-quick`

Plan quick, done; served as `Muse-Glimmer-1.5-30B`.

Serving: engine_commit `84db06e7a`; binary_sha256 `955693773fbff5c0cfc823e119e64823264619e5bbe1c026d42303d002261360`; served_model `{"object": "list", "data": [{"id": "Muse-Glimmer-1.5-30B", "object": "model", "created": 1`; chip `Apple M5 Ultra; 549755813888`; suite_commit `b3b0ef38b8bc-dirty`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | - | 240.7 (240.7) | 160.6 (160.6) | 10951.5 (10951.5) | 1.49-2.98 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.56 | 10.02 | 16% | 0.68 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | - | 239.1 (239.1) | 161.4 (161.4) | 10988.7 (10988.7) | 1.49-2.99 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.639 | 14.856 | 11% | 0.7 | 1 |

### suite

| check | passed |
|---|---:|
| mmlu | 50/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 81.4 | 16384 | 350.1 | 0.0 | 4.3 | - |
| thinking on | 10/10 (100.0%) | 74.0 | 50176 | 1292.7 | 4455.2 | 17.47 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 76.5 | 80.5 | 1.05 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 177.6 | 70.1 | 2.53x | 4/4 | 2.54 tok/rnd (14%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 96%; total = 0.00M  used |
| ttft-hello | pass: cold-direct: 798ms (cached=0/162) [OK]; hello-direct: 518ms (cached=0/154) [OK]; warm-direct: 271ms (cached=152/154) [OK]; hello-thinking: 318ms (content 3007ms) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 4455 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 50/57 (87.7%, 57 subj x 1); 0 errors, 0 cut, 59.8 tok/s (74s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 93.1 tok/s (58s) |
| prefill | FAIL: ; failed/slow: ['4096', '8192', '16384', '32768'] |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21644 tokens; turn1 11986 tok @ 1343.0 tok/s (8.925s), warm cache 88.4% (avg ttft 2.03s), 19.6 s |
| story | FAIL: direct: 2707.2 tok/s, 124w, ttft=16.72s [FAIL(finish=length, too short (124w < 250w))]; thinking: 116.9 tok/s, 500w, ttft=46.06s [OK] |
| chain | pass: 4/4 chained turns; hello: ttft=289ms, cached=152/154 [OK]; gay-frogs-story: 504w @ 82.8 tok/s, ttft=287ms [OK]; linux-x86-asm: ttft=835ms, cached=173/897 [OK]; baker-fisherman-breakup: ttft=496ms, cached=895/1055 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | FAIL: 4/5 tool cases right; failed required (finish length) |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 76.5 tok/s |
| speculative | pass: drafted 177.6 vs plain 70.1 tok/s (2.53x); greedy parity 4/4 exact; engine 2.54 tok/rnd, 14% accept, 14.3 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 5005 prompt tokens (cached 4443) against 5004; cached 4962 of 5004; ttft resumed Nones, cold Nones |

## 2026-12-19 04:14: run `20261219-041414-quick`

Plan quick, done; served as `Muse-Glimmer-1.5-30B`.

Serving: engine_commit `544c5beb3`; binary_sha256 `e99a5666bd57e4f9d2cddefcb9399a7f95e7dde65255b12b6c20be68e669f362`; served_model `{"object": "list", "data": [{"id": "Muse-Glimmer-1.5-30B", "object": "model", "created": 1`; chip `Apple M5 Ultra; 549755813888`; suite_commit `b3b0ef38b8bc-dirty`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | - | 241.7 (241.7) | 161.8 (161.8) | 10932.4 (10932.4) | 1.58-2.97 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.639 | 14.856 | 11% | 0.7 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | - | 240.8 (240.8) | 158.8 (158.8) | 10925.0 (10925.0) | 1.50-3.02 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.639 | 13.99 | 12% | 0.7 | 1 |

### suite

| check | passed |
|---|---:|
| mmlu | 50/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 81.3 | 16384 | 350.1 | 0.0 | 4.31 | - |
| thinking on | 10/10 (100.0%) | 69.2 | 50176 | 1376.9 | 4650.9 | 19.91 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 73.7 | 80.5 | 1.09 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 178.2 | 70.2 | 2.54x | 4/4 | 2.54 tok/rnd (13%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 96%; total = 0.00M  used |
| ttft-hello | pass: cold-direct: 864ms (cached=0/162) [OK]; hello-direct: 552ms (cached=0/154) [OK]; warm-direct: 270ms (cached=152/154) [OK]; hello-thinking: 353ms (content 3041ms) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 4650 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 50/57 (87.7%, 57 subj x 1); 0 errors, 0 cut, 59.1 tok/s (74s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 90.8 tok/s (60s) |
| prefill | FAIL: ; failed/slow: ['4096', '8192', '16384', '32768'] |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21592 tokens; turn1 11934 tok @ 1030.8 tok/s (11.577s), warm cache 88.4% (avg ttft 2.52s), 24.8 s |
| story | FAIL: direct: 2716.8 tok/s, 124w, ttft=16.42s [FAIL(finish=length, too short (124w < 250w))]; thinking: 118.7 tok/s, 500w, ttft=45.40s [OK] |
| chain | pass: 4/4 chained turns; hello: ttft=315ms, cached=152/154 [OK]; gay-frogs-story: 504w @ 83.4 tok/s, ttft=324ms [OK]; linux-x86-asm: ttft=1007ms, cached=173/897 [OK]; baker-fisherman-breakup: ttft=569ms, cached=895/1057 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 73.7 tok/s |
| speculative | pass: drafted 178.2 vs plain 70.2 tok/s (2.54x); greedy parity 4/4 exact; engine 2.54 tok/rnd, 13% accept, 14.2 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 5005 prompt tokens (cached 4443) against 5004; cached 4962 of 5004; ttft resumed Nones, cold Nones |

## 2026-12-19 02:24: run `20261219-022446-quick`

Plan quick, done; served as `Muse-Glimmer-1.5-30B`.

Serving: engine_commit `f2dd68f20`; binary_sha256 `3b6bb306e3baa9a7a8bc1d3a745b6d31c7980c0b7a46e612e97bbbd09cd1c2b8`; served_model `{"object": "list", "data": [{"id": "Muse-Glimmer-1.5-30B", "object": "model", "created": 1`; chip `Apple M5 Ultra; 549755813888`; suite_commit `b3b0ef38b8bc-dirty`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | - | 279.9 (279.9) | 146.4 (146.4) | - | 1.44-4.12 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.438 | 14.133 | 10% | 11.44 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | - | 286.0 (286.0) | 147.3 (147.3) | - | 1.35-4.19 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.438 | 13.429 | 11% | 11.25 | 1 |

### suite

| check | passed |
|---|---:|
| mmlu | 48/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 75.9 | 16384 | 347.9 | 0.0 | 4.58 | - |
| thinking on | 10/10 (100.0%) | 65.2 | 50176 | 1273.2 | 4414.3 | 19.53 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 69.5 | 79.5 | 1.14 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 149.2 | 63.5 | 2.35x | 4/4 | 2.48 tok/rnd (11%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 96%; total = 0.00M  used |
| ttft-hello | pass: cold-direct: 848ms (cached=0/162) [OK]; hello-direct: 485ms (cached=0/154) [OK]; warm-direct: 238ms (cached=152/154) [OK]; hello-thinking: 327ms (content 4152ms) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 4414 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 48/57 (84.2%, 57 subj x 1); 0 errors, 0 cut, 56.3 tok/s (79s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 85.0 tok/s (64s) |
| prefill | FAIL: ; failed/slow: ['4096', '8192', '16384', '32768'] |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21644 tokens; turn1 11986 tok @ 1312.5 tok/s (9.132s), warm cache 88.4% (avg ttft 2.06s), 20.0 s |
| story | pass: direct: 50.6 tok/s, 700w, ttft=3.36s [OK]; thinking: 92.0 tok/s, 500w, ttft=60.72s [OK] |
| chain | pass: 4/4 chained turns; hello: ttft=427ms, cached=152/154 [OK]; gay-frogs-story: 500w @ 83.1 tok/s, ttft=323ms [OK]; linux-x86-asm: ttft=825ms, cached=152/871 [OK]; baker-fisherman-breakup: ttft=522ms, cached=869/1040 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 69.5 tok/s |
| speculative | pass: drafted 149.2 vs plain 63.5 tok/s (2.35x); greedy parity 4/4 exact; engine 2.48 tok/rnd, 11% accept, 16.7 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 5005 prompt tokens (cached 4443) against 5004; cached 4962 of 5004; ttft resumed Nones, cold Nones |

## 2026-12-19 01:33: run `20261219-013333-quick`

Plan quick, done; served as `Muse-Glimmer-1.5-30B`.

Serving: engine_commit `2ccf7c4e4`; binary_sha256 `9890d67fe138cd4cc35407a976100098ab657702dfd250030deb662cac41b864`; served_model `{"object": "list", "data": [{"id": "Muse-Glimmer-1.5-30B", "object": "model", "created": 1`; chip `Apple M5 Ultra; 549755813888`; suite_commit `b3b0ef38b8bc-dirty`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | - | 186.6 (186.6) | 119.7 (119.7) | - | 2.26-6.04 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.438 | 8.333 | 17% | 15.92 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | - | 168.1 (168.1) | 119.6 (119.6) | - | 2.19-6.03 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.349 | 6.028 | 22% | 16.33 | 1 |

### suite

| check | passed |
|---|---:|
| mmlu | 49/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 39.5 | 16384 | 377.9 | 0.0 | 9.56 | - |
| thinking on | 10/10 (100.0%) | 31.6 | 50176 | 1569.0 | 5141.5 | 49.66 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 53.5 | 76.8 | 1.44 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 102.7 | 61.0 | 1.68x | 4/4 | 2.48 tok/rnd (16%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 94%; total = 0.00M  used |
| ttft-hello | pass: cold-direct: 986ms (cached=0/162) [OK]; hello-direct: 710ms (cached=0/154) [OK]; warm-direct: 332ms (cached=152/154) [OK]; hello-thinking: 359ms (content 7210ms) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 5141 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 49/57 (86.0%, 57 subj x 1); 0 errors, 0 cut, 28.4 tok/s (162s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 45.4 tok/s (119s) |
| prefill | FAIL: ; failed/slow: ['4096', '8192', '16384', '32768'] |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21660 tokens; turn1 12002 tok @ 761.6 tok/s (15.759s), warm cache 88.4% (avg ttft 4.35s), 38.3 s |
| story | pass: direct: 39.2 tok/s, 549w, ttft=4.66s [OK]; thinking: 79.2 tok/s, 500w, ttft=80.66s [OK] |
| chain | pass: 4/4 chained turns; hello: ttft=333ms, cached=152/154 [OK]; gay-frogs-story: 501w @ 64.4 tok/s, ttft=489ms [OK]; linux-x86-asm: ttft=923ms, cached=152/860 [OK]; baker-fisherman-breakup: ttft=596ms, cached=858/1032 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 53.5 tok/s |
| speculative | pass: drafted 102.7 vs plain 61.0 tok/s (1.68x); greedy parity 4/4 exact; engine 2.48 tok/rnd, 16% accept, 24.2 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 5005 prompt tokens (cached 4443) against 5004; cached 4962 of 5004; ttft resumed Nones, cold Nones |

