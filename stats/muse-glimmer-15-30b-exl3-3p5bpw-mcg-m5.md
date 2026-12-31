# Muse-Glimmer-1.5-30B EXL3 3.5bpw-mcg + DFlash-2 on 1x Apple M5 Ultra (512 GB unified), macOS

Target `muse-glimmer-15-30b-exl3-3p5bpw-mcg-m5`: Muse-Glimmer-1.5-30B (meta-models/Muse-Glimmer-1.5-30B, 52L 3:1 sliding-2048 RoPE / full NoPE gated attention + 50L BF16 ViT-G/14 perception encoder + official DFlash-2 drafter meta-models/Muse-Glimmer-1.5-30B-assistant, native 1M context) EXL3 3.5 bpw mcg (3.504 bpw weighted: 4bpw QKVG+O+Down+edge, 3bpw interior L03..L49 Gate/Up, v3 exact 16-bit TG-SRAM Viterbi + 131K-token agentic QEP alpha=0.25, shared-suh fused QKVG & GU, verbatim BF16 vision/embed/norms + load-time Q6 NAX lm_head), TensorFold native Metal 4 NAX on one Apple M5 Ultra (512 GB unified, macOS). Engine: TensorFold native, Metal 4 NAX. Weights: EXL3 3.5bpw (mcg), 30B params, 18.9 GiB weights, 24.1 GiB disk (18.89 GiB EXL3 3.5bpw + 5.16 GiB drafter). Recipe: [github.com/cantkow/muse-glimmer-15-30b-exl3-m5-ultra](https://github.com/cantkow/muse-glimmer-15-30b-exl3-m5-ultra). Rendered from `stats/muse-glimmer-15-30b-exl3-3p5bpw-mcg-m5.json` (1 runs); aggregate tok/s, total (a stream).

## 2026-12-19 08:29: run `20261219-082937-quick`

Plan quick, done; served as `Muse-Glimmer-1.5-30B`.

Serving: engine_commit `58491d3f6`; binary_sha256 `3fc875502d00b74e14d30f4e68a462f17e08ddd26e1d945a2726bd87c1f98e98`; served_model `{"object": "list", "data": [{"id": "Muse-Glimmer-1.5-30B", "object": "model", "created": 1`; chip `Apple M5 Ultra; 549755813888`; suite_commit `b3b0ef38b8bc-dirty`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | - | 205.1 (205.1) | 114.3 (114.3) | 4993.8 (4993.8) | 0.50-4.00 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.51 | 12.618 | 12% | 1.42 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | - | 205.0 (205.0) | 114.1 (114.1) | 10934.4 (10934.4) | 0.63-4.07 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.56 | 12.04 | 13% | 0.68 | 1 |

### suite

| check | passed |
|---|---:|
| mmlu | 47/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 78.7 | 16384 | 361.7 | 0.0 | 4.59 | - |
| thinking on | 10/10 (100.0%) | 71.1 | 50176 | 1319.9 | 4431.5 | 18.57 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 74.0 | 70.8 | 0.96 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 133.4 | 59.6 | 2.24x | 4/4 | 2.60 tok/rnd (13%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 96%; total = 0.00M  used |
| ttft-hello | pass: cold-direct: 775ms (cached=0/162) [OK]; hello-direct: 546ms (cached=0/154) [OK]; warm-direct: 270ms (cached=152/154) [OK]; hello-thinking: 318ms (content 4946ms) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 4431 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 47/57 (82.5%, 57 subj x 1); 0 errors, 0 cut, 61.4 tok/s (79s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 91.0 tok/s (61s) |
| prefill | FAIL: ; failed/slow: ['4096', '8192', '16384', '32768'] |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21612 tokens; turn1 11954 tok @ 1349.5 tok/s (8.858s), warm cache 88.4% (avg ttft 2.1s), 19.9 s |
| story | pass: direct: 62.5 tok/s, 606w, ttft=3.34s [OK]; thinking: 111.4 tok/s, 500w, ttft=53.73s [OK] |
| chain | FAIL: 3/4 chained turns; hello: ttft=282ms, cached=152/154 [FAIL(finish=length,empty content)]; gay-frogs-story: 500w @ 99.9 tok/s, ttft=298ms [OK]; linux-x86-asm: ttft=826ms, cached=152/885 [OK]; baker-fisherman-breakup: ttft=511ms, cached=883/1044 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | FAIL: 2/5 tool cases right; failed required (finish length); named (book_flight: not the prompt's booking {'from': 'Oslo', 'to': 'Rome', 'cabin': 'business', 'passengers': [{'name': 'Ana', 'age': 31}, {'name': 'Ana', 'age': 31}, {'name': 'Leo', 'age': 6}]}); named/stream (book_flight: not the prompt's booking {'from': 'Oslo', 'to': 'Rome', 'cabin': 'business', 'passengers': [{'name': 'Ana', 'age': 31}, {'name': 'Ana', 'age': 31}, {'name': 'Leo', 'age': 6}]}) |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 74.0 tok/s |
| speculative | pass: drafted 133.4 vs plain 59.6 tok/s (2.24x); greedy parity 4/4 exact; engine 2.60 tok/rnd, 13% accept, 19.5 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 5009 prompt tokens (cached 4443) against 5008; cached 4962 of 5008; ttft resumed Nones, cold Nones |

