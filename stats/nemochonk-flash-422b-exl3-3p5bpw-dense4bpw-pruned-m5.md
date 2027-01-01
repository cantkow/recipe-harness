# Mistral 5 Flash (NemoChonk-422B-A24B EXL3 3.5bpw + d4 Pruned) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5`: Mistral 5 Flash (NemoChonk-422B-A24B EXL3 3.5bpw + d4 Pruned, 3.5 bpw mul1 routed + 4.0 bpw mcg dense, 160.09 GiB, bit-exact Tree-MTP speculative decoding, Pixtral vision, xgrammar structured output, prompt caching, thinking_budget, --no-thinking default, 1M native context, 1 stream) on TensorFold native Metal 4 NAX (Apple M5 Ultra). Engine: TensorFold native, Metal 4 NAX (nemochonk EXL3 3.5bpw + d4 + dead-neuron-pruned MoE + lossless LBF11 BF16, Tree-MTP, Pixtral vision, Tekken v15). Weights: EXL3 3.5bpw + 4bpw dense, 422B-A24B params, 160.1 GiB weights, 160.1 GiB disk. Recipe: [github.com/cantkow/nemochonk-flash-422b-exl3-m5-ultra](https://github.com/cantkow/nemochonk-flash-422b-exl3-m5-ultra). Rendered from `stats/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5.json` (2 runs); aggregate tok/s, total (a stream).

## 2027-01-01 12:16: run `20270101-121611-logic`

Plan logic, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense4bpw-Pruned`.

Serving: engine_commit `bf8385c215`; binary_sha256 `5d20eef6eb10774091e56f85d86aecc1a49a5f12c2227523dd7388e217786d60`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense4bpw-Pr`; chip `Apple M5 Ultra; 549755813888`

### suite

| check | passed |
|---|---:|
| mmlu | 50/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 81.5 | 16384 | 485.4 | 0.0 | 5.95 | river-capacity |
| thinking on | 10/10 (100.0%) | 80.1 | 50176 | 512.1 | 1345.4 | 6.39 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 25.1 | 23.5 | 0.94 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 89.8 | 50.5 | 1.78x | 4/4 | 3.30 tok/rnd (37%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: river-capacity); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1345 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 50/57 (87.7%, 57 subj x 1); 0 errors, 1 cut, 65.3 tok/s (122s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 84.2 tok/s (152s) |
| prefill | pass: 4383 tokens 1612.6 tok/s (2.718 s), 17561 tokens 1847.7 tok/s (9.504 s), 34955 tokens 1913.4 tok/s (18.269 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21166 tokens; turn1 11722 tok @ 1596.8 tok/s (7.341s), warm cache 88.6% (avg ttft 1.65s), 16.4 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 25.1 tok/s |
| speculative | pass: drafted 89.8 vs plain 50.5 tok/s (1.78x); greedy parity 4/4 exact; engine 3.30 tok/rnd, 37% accept, 36.8 ms/rnd |

## 2027-01-01 00:46: run `20270101-004653-logic`

Plan logic, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense4bpw-Pruned`.

Serving: engine_commit `b7793a5926`; binary_sha256 `30890ff68cac26e0e73fa42a10c66138188f73877f2301f1e19415c8482fc549`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense4bpw-Pr`; chip `Apple M5 Ultra; 549755813888`

### suite

| check | passed |
|---|---:|
| mmlu | 51/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 76.0 | 16384 | 603.3 | 0.0 | 7.93 | - |
| thinking on | 10/10 (100.0%) | 74.5 | 50176 | 508.8 | 1311.9 | 6.83 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 28.0 | 29.0 | 1.04 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 81.0 | 50.2 | 1.61x | 4/4 |  |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1311 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 51/57 (89.5%, 57 subj x 1); 0 errors, 0 cut, 58.3 tok/s (136s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 76.7 tok/s (171s) |
| prefill | pass: 4400 tokens 1657.3 tok/s (2.655 s), 17552 tokens 1776.5 tok/s (9.88 s), 34965 tokens 1803.5 tok/s (19.387 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21155 tokens; turn1 11713 tok @ 1421.7 tok/s (8.239s), warm cache 88.6% (avg ttft 1.84s), 18.3 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 28.0 tok/s |
| speculative | pass: drafted 81.0 vs plain 50.2 tok/s (1.61x); greedy parity 4/4 exact |

