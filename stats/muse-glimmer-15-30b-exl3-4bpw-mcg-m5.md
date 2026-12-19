# Muse-Glimmer-1.5-30B EXL3 4bpw-mcg + DFlash-2 on 1x Apple M5 Ultra (512 GB unified), macOS

Target `muse-glimmer-15-30b-exl3-4bpw-mcg-m5`: Muse-Glimmer-1.5-30B (meta-models/Muse-Glimmer-1.5-30B, 52L 3:1 sliding-2048 RoPE / full NoPE gated attention + 50L BF16 ViT-G/14 perception encoder + official DFlash-2 drafter meta-models/Muse-Glimmer-1.5-30B-assistant, native 1M context) EXL3 4.0 bpw mcg (v3 exact 16-bit TG-SRAM Viterbi + per_group_g + block_actorder + intra_tile_weights + 131K-token agentic QEP alpha=0.25, shared-suh fused QKVG & GU, verbatim BF16 vision/embed/lm_head), TensorFold native Metal 4 NAX on one Apple M5 Ultra (512 GB unified, macOS). Engine: TensorFold native, Metal 4 NAX. Recipe: [github.com/BobClawblaw/muse-glimmer-15-30b-exl3-m5-ultra](https://github.com/BobClawblaw/muse-glimmer-15-30b-exl3-m5-ultra). Rendered from `stats/muse-glimmer-15-30b-exl3-4bpw-mcg-m5.json` (1 runs); aggregate tok/s, total (a stream).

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

