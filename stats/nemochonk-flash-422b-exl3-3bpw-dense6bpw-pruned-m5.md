# Mistral 5 Flash (NemoChonk-422B-A24B EXL3 3bpw + d6 Pruned) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `nemochonk-flash-422b-exl3-3bpw-dense6bpw-pruned-m5`: Mistral 5 Flash (NemoChonk-422B-A24B EXL3 3bpw + d6 Pruned, 3.0 bpw mcg routed + 6.0 bpw mcg dense, 142.59 GiB, bit-exact Tree-MTP speculative decoding, Pixtral vision, xgrammar structured output, prompt caching, thinking_budget, --no-thinking default, 1M native context, 1 stream) on TensorFold native Metal 4 NAX (Apple M5 Ultra). Engine: TensorFold native, Metal 4 NAX (nemochonk EXL3 3bpw + d6 + dead-neuron-pruned MoE + lossless LBF11 BF16, Tree-MTP, Pixtral vision, Tekken v15). Weights: EXL3 3bpw + 6bpw dense, 422B-A24B params, 142.6 GiB weights, 142.6 GiB disk. Recipe: [github.com/cantkow/nemochonk-flash-422b-exl3-m5-ultra](https://github.com/cantkow/nemochonk-flash-422b-exl3-m5-ultra). Rendered from `stats/nemochonk-flash-422b-exl3-3bpw-dense6bpw-pruned-m5.json` (1 runs); aggregate tok/s, total (a stream).

## 2027-01-01 01:24: run `20270101-012445-logic`

Plan logic, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-3bpw-dense6bpw-Pruned`.

Serving: engine_commit `b7793a5926`; binary_sha256 `30890ff68cac26e0e73fa42a10c66138188f73877f2301f1e19415c8482fc549`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-3bpw-dense6bpw-Prun`; chip `Apple M5 Ultra; 549755813888`

### suite

| check | passed |
|---|---:|
| mmlu | 48/57 |
| gsm8k | 48/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 70.0 | 16384 | 429.4 | 0.0 | 6.14 | - |
| thinking on | 9/10 (90.0%) | 87.7 | 50176 | 5412.4 | 10896.5 | 61.7 | modular-crt |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 26.8 | 26.2 | 0.98 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 87.5 | 43.5 | 2.01x | 4/4 |  |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | FAIL: logic (thinking on): 9/10 right (missed: modular-crt); 0 errors, 1 cut at 50176 tok, 10/10 reasoned (avg 10896 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 48/57 (84.2%, 57 subj x 1); 0 errors, 0 cut, 56.1 tok/s (115s) |
| gsm8k | measured: gsm8k (thinking off): 48/50 (96.0%); 0 errors, 0 cut, 77.5 tok/s (161s) |
| prefill | pass: 4404 tokens 1717.6 tok/s (2.564 s), 17466 tokens 1880.9 tok/s (9.286 s), 34972 tokens 1915.7 tok/s (18.255 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21124 tokens; turn1 11687 tok @ 1503.9 tok/s (7.771s), warm cache 88.6% (avg ttft 1.76s), 17.3 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 26.8 tok/s |
| speculative | pass: drafted 87.5 vs plain 43.5 tok/s (2.01x); greedy parity 4/4 exact |

