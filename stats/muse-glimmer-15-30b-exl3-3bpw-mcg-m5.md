# Muse-Glimmer-1.5-30B EXL3 3bpw-mcg + DFlash-2 on 1x Apple M5 Ultra (512 GB unified), macOS

Target `muse-glimmer-15-30b-exl3-3bpw-mcg-m5`: Muse-Glimmer-1.5-30B (meta-models/Muse-Glimmer-1.5-30B, 52L 3:1 sliding-2048 RoPE / full NoPE gated attention + 50L BF16 ViT-G/14 perception encoder + official DFlash-2 drafter meta-models/Muse-Glimmer-1.5-30B-assistant, native 1M context) EXL3 3.0 bpw mcg (v3 exact 16-bit TG-SRAM Viterbi + per_group_g + block_actorder + intra_tile_weights + 131K-token agentic QEP alpha=0.25, shared-suh fused QKVG & GU, verbatim BF16 vision/embed/norms + load-time Q6 NAX lm_head), TensorFold native Metal 4 NAX on one Apple M5 Ultra (512 GB unified, macOS). Engine: TensorFold native, Metal 4 NAX. Weights: EXL3 3.0bpw (mcg), 30B params, 17.4 GiB weights, 22.6 GiB disk (17.42 GiB EXL3 3.0bpw + 5.16 GiB drafter). Recipe: [github.com/cantkow/muse-glimmer-15-30b-exl3-m5-ultra](https://github.com/cantkow/muse-glimmer-15-30b-exl3-m5-ultra). Rendered from `stats/muse-glimmer-15-30b-exl3-3bpw-mcg-m5.json` (1 runs); aggregate tok/s, total (a stream).

## 2026-12-19 04:45: run `20261219-044541-quick`

Plan quick, done; served as `Muse-Glimmer-1.5-30B`.

Serving: engine_commit `84db06e7a`; binary_sha256 `955693773fbff5c0cfc823e119e64823264619e5bbe1c026d42303d002261360`; served_model `{"object": "list", "data": [{"id": "Muse-Glimmer-1.5-30B", "object": "model", "created": 1`; chip `Apple M5 Ultra; 549755813888`; suite_commit `b3b0ef38b8bc-dirty`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | - | 485.1 (485.1) | 159.7 (159.7) | - | 1.16-3.88 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.327 | 10.9 | 12% | 7.22 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | - | 460.7 (460.7) | 160.1 (160.1) | - | 1.15-3.90 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.246 | 10.096 | 12% | 7.23 | 1 |

### suite

| check | passed |
|---|---:|
| mmlu | 47/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 74.9 | 16384 | 331.0 | 0.0 | 4.42 | - |
| thinking on | 10/10 (100.0%) | 73.1 | 50176 | 1108.3 | 3775.3 | 15.16 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 72.2 | 65.7 | 0.91 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 173.5 | 67.8 | 2.56x | 4/4 | 2.65 tok/rnd (13%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 96%; total = 0.00M  used |
| ttft-hello | pass: cold-direct: 725ms (cached=0/162) [OK]; hello-direct: 401ms (cached=0/154) [OK]; warm-direct: 164ms (cached=152/154) [OK]; hello-thinking: 320ms (content 3632ms) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 3775 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 47/57 (82.5%, 57 subj x 1); 0 errors, 0 cut, 60.5 tok/s (65s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 94.1 tok/s (54s) |
| prefill | FAIL: ; failed/slow: ['4096', '8192', '16384', '32768'] |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21638 tokens; turn1 11980 tok @ 1359.7 tok/s (8.811s), warm cache 88.4% (avg ttft 2.0s), 19.3 s |
| story | FAIL: direct: 714.0 tok/s, 403w, ttft=18.86s [FAIL(finish=length)]; thinking: 109.0 tok/s, 500w, ttft=56.16s [OK] |
| chain | pass: 4/4 chained turns; hello: ttft=409ms, cached=152/154 [OK]; gay-frogs-story: 500w @ 101.3 tok/s, ttft=420ms [OK]; linux-x86-asm: ttft=786ms, cached=152/866 [OK]; baker-fisherman-breakup: ttft=504ms, cached=864/1046 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | FAIL: 4/5 tool cases right; failed required (finish length) |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 72.2 tok/s |
| speculative | pass: drafted 173.5 vs plain 67.8 tok/s (2.56x); greedy parity 4/4 exact; engine 2.65 tok/rnd, 13% accept, 15.3 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 5003 prompt tokens (cached 4443) against 5002; cached 4962 of 5002; ttft resumed Nones, cold Nones |

