# Muse-Glimmer-1.5-30B EXL3 2.5bpw-mcg + DFlash-2 on 1x Apple M5 Ultra (512 GB unified), macOS

Target `muse-glimmer-15-30b-exl3-2p5bpw-mcg-m5`: Muse-Glimmer-1.5-30B (meta-models/Muse-Glimmer-1.5-30B, 52L 3:1 sliding-2048 RoPE / full NoPE gated attention + 50L BF16 ViT-G/14 perception encoder + official DFlash-2 drafter meta-models/Muse-Glimmer-1.5-30B-assistant, native 1M context) EXL3 2.5 bpw mcg (2.504 bpw weighted: 3bpw QKVG+O+Down+edge, 2bpw interior L03..L49 Gate/Up, v3 exact 16-bit TG-SRAM Viterbi + 131K-token agentic QEP alpha=0.25, shared-suh fused QKVG & GU, verbatim BF16 vision/embed/norms + load-time Q6 NAX lm_head), TensorFold native Metal 4 NAX on one Apple M5 Ultra (512 GB unified, macOS). Engine: TensorFold native, Metal 4 NAX. Weights: EXL3 2.5bpw (mcg), 30B params, 15.9 GiB weights, 21.1 GiB disk (15.97 GiB EXL3 2.5bpw + 5.16 GiB drafter). Recipe: [github.com/cantkow/muse-glimmer-15-30b-exl3-m5-ultra](https://github.com/cantkow/muse-glimmer-15-30b-exl3-m5-ultra). Rendered from `stats/muse-glimmer-15-30b-exl3-2p5bpw-mcg-m5.json` (2 runs); aggregate tok/s, total (a stream).

## 2026-12-19 07:00: run `20261219-070027-quick`

Plan quick, done; served as `Muse-Glimmer-1.5-30B`.

Serving: engine_commit `58491d3f6`; binary_sha256 `3fc875502d00b74e14d30f4e68a462f17e08ddd26e1d945a2726bd87c1f98e98`; served_model `{"object": "list", "data": [{"id": "Muse-Glimmer-1.5-30B", "object": "model", "created": 1`; chip `Apple M5 Ultra; 549755813888`; suite_commit `b3b0ef38b8bc-dirty`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | - | 228.2 (228.2) | 135.2 (135.2) | - | 0.91-3.27 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.327 | 10.727 | 12% | 12.81 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | - | 232.3 (232.3) | 135.0 (135.0) | - | 0.95-3.27 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.327 | 13.264 | 10% | 12.67 | 1 |

### suite

| check | passed |
|---|---:|
| mmlu | 47/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 83.5 | 16384 | 362.2 | 0.0 | 4.34 | - |
| thinking on | 10/10 (100.0%) | 77.0 | 50176 | 1407.1 | 4737.8 | 18.26 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 88.3 | 78.8 | 0.89 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 138.9 | 59.1 | 2.35x | 4/4 | 2.68 tok/rnd (13%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 96%; total = 0.00M  used |
| ttft-hello | pass: cold-direct: 736ms (cached=0/162) [OK]; hello-direct: 490ms (cached=0/154) [OK]; warm-direct: 173ms (cached=152/154) [OK]; hello-thinking: 304ms (cached=0/154) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 4737 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 47/57 (82.5%, 57 subj x 1); 0 errors, 0 cut, 64.5 tok/s (69s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 97.3 tok/s (54s) |
| prefill | FAIL: ; failed/slow: ['4096', '8192', '16384', '32768'] |
| agentic-hermes | pass: right; 7 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21738 tokens; turn1 11983 tok @ 1393.0 tok/s (8.602s), warm cache 89.6% (avg ttft 1.83s), 20.0 s |
| story | pass: direct: 65.1 tok/s, 576w, ttft=4.20s [OK]; thinking: 113.4 tok/s, 500w, ttft=68.97s [OK] |
| chain | FAIL: 3/4 chained turns; hello: ttft=406ms, cached=152/154 [FAIL(finish=length,empty content)]; gay-frogs-story: 500w @ 131.0 tok/s, ttft=287ms [OK]; linux-x86-asm: ttft=798ms, cached=152/851 [OK]; baker-fisherman-breakup: ttft=495ms, cached=849/1029 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | FAIL: 4/5 tool cases right; failed required (finish length) |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 88.3 tok/s |
| speculative | pass: drafted 138.9 vs plain 59.1 tok/s (2.35x); greedy parity 4/4 exact; engine 2.68 tok/rnd, 13% accept, 19.3 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 5010 prompt tokens (cached 4443) against 5009; cached 4962 of 5009; ttft resumed Nones, cold Nones |

## 2026-12-19 06:46: run `20261219-064604-quick`

Plan quick, done; served as `Muse-Glimmer-1.5-30B`.

Serving: engine_commit `58491d3f6`; binary_sha256 `3fc875502d00b74e14d30f4e68a462f17e08ddd26e1d945a2726bd87c1f98e98`; served_model `{"object": "list", "data": [{"id": "Muse-Glimmer-1.5-30B", "object": "model", "created": 1`; chip `Apple M5 Ultra; 549755813888`; suite_commit `b3b0ef38b8bc-dirty`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | - | 225.8 (225.8) | 135.4 (135.4) | - | 0.94-3.27 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.327 | 8.855 | 15% | 12.89 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | - | 232.1 (232.1) | 135.2 (135.2) | - | 0.95-3.23 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.327 | 12.445 | 11% | 12.67 | 1 |

### suite

| check | passed |
|---|---:|
| mmlu | 47/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 58.9 | 16384 | 373.0 | 0.0 | 6.33 | - |
| thinking on | 10/10 (100.0%) | 59.7 | 50176 | 1265.9 | 4366.9 | 21.19 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 85.9 | 78.8 | 0.92 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 137.0 | 59.4 | 2.31x | 4/4 | 2.67 tok/rnd (17%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 82%; total = 0.00M  used |
| ttft-hello | pass: cold-direct: 1009ms (cached=0/162) [OK]; hello-direct: 700ms (cached=0/154) [OK]; warm-direct: 257ms (cached=152/154) [OK]; hello-thinking: 434ms (content 7081ms) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 4366 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 47/57 (82.5%, 57 subj x 1); 0 errors, 0 cut, 47.9 tok/s (93s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 84.4 tok/s (62s) |
| prefill | FAIL: ; failed/slow: ['4096', '8192', '16384', '32768'] |
| agentic-hermes | pass: right; 7 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21761 tokens; turn1 12006 tok @ 1402.4 tok/s (8.561s), warm cache 89.6% (avg ttft 1.82s), 19.9 s |
| story | pass: direct: 65.2 tok/s, 576w, ttft=4.13s [OK]; thinking: 111.2 tok/s, 500w, ttft=70.37s [OK] |
| chain | FAIL: 3/4 chained turns; hello: ttft=395ms, cached=152/154 [FAIL(finish=length,empty content)]; gay-frogs-story: 500w @ 131.2 tok/s, ttft=414ms [OK]; linux-x86-asm: ttft=798ms, cached=152/851 [OK]; baker-fisherman-breakup: ttft=485ms, cached=849/1052 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | FAIL: 4/5 tool cases right; failed required (finish length) |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 85.9 tok/s |
| speculative | pass: drafted 137.0 vs plain 59.4 tok/s (2.31x); greedy parity 4/4 exact; engine 2.67 tok/rnd, 17% accept, 19.5 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 5010 prompt tokens (cached 4443) against 5009; cached 4962 of 5009; ttft resumed Nones, cold Nones |

