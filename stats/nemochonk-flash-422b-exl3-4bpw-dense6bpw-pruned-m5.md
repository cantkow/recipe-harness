# Mistral 5 Flash (NemoChonk-422B-A24B EXL3 4bpw + d6 Pruned) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `nemochonk-flash-422b-exl3-4bpw-dense6bpw-pruned-m5`: Mistral 5 Flash (NemoChonk-422B-A24B EXL3 4bpw + d6 Pruned, 4.0 bpw mcg routed + 6.0 bpw mcg dense, 183.43 GiB, bit-exact Tree-MTP speculative decoding, Pixtral vision, xgrammar structured output, prompt caching, thinking_budget, --no-thinking default, 1M native context, 1 stream) on TensorFold native Metal 4 NAX (Apple M5 Ultra). Engine: TensorFold native, Metal 4 NAX (nemochonk EXL3 4bpw + d6 + dead-neuron-pruned MoE + lossless LBF11 BF16, Tree-MTP, Pixtral vision, Tekken v15). Weights: EXL3 4bpw + 6bpw dense, 422B-A24B params, 183.4 GiB weights, 183.4 GiB disk. Recipe: [github.com/cantkow/nemochonk-flash-422b-exl3-m5-ultra](https://github.com/cantkow/nemochonk-flash-422b-exl3-m5-ultra). Rendered from `stats/nemochonk-flash-422b-exl3-4bpw-dense6bpw-pruned-m5.json` (1 runs); aggregate tok/s, total (a stream).

## 2027-01-01 01:46: run `20270101-014644-logic`

Plan logic, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-dense6bpw-Pruned`.

Serving: engine_commit `b7793a5926`; binary_sha256 `30890ff68cac26e0e73fa42a10c66138188f73877f2301f1e19415c8482fc549`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-dense6bpw-Prun`; chip `Apple M5 Ultra; 549755813888`

### suite

| check | passed |
|---|---:|
| mmlu | 47/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 74.5 | 16384 | 388.6 | 0.0 | 5.22 | river-capacity |
| thinking on | 10/10 (100.0%) | 72.6 | 50176 | 614.0 | 1649.0 | 8.46 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 10.7 | 8.7 | 0.81 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 75.2 | 43.0 | 1.75x | 4/4 |  |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: river-capacity); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1649 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 47/57 (82.5%, 57 subj x 1); 0 errors, 3 cut, 61.7 tok/s (156s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 72.0 tok/s (139s) |
| prefill | pass: 4399 tokens 1711.7 tok/s (2.57 s), 17463 tokens 1871.9 tok/s (9.329 s), 34956 tokens 1900.9 tok/s (18.389 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21181 tokens; turn1 11719 tok @ 1490.0 tok/s (7.865s), warm cache 88.7% (avg ttft 1.68s), 18.7 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 10.7 tok/s |
| speculative | pass: drafted 75.2 vs plain 43.0 tok/s (1.75x); greedy parity 4/4 exact |

