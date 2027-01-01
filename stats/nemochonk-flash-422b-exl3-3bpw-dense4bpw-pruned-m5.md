# Mistral 5 Flash (NemoChonk-422B-A24B EXL3 3bpw + d4 Pruned) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `nemochonk-flash-422b-exl3-3bpw-dense4bpw-pruned-m5`: Mistral 5 Flash (NemoChonk-422B-A24B EXL3 3bpw + d4 Pruned, 3.0 bpw mcg routed + 4.0 bpw mcg dense, 139.67 GiB, bit-exact Tree-MTP speculative decoding, Pixtral vision, xgrammar structured output, prompt caching, thinking_budget, --no-thinking default, 1M native context, 1 stream) on TensorFold native Metal 4 NAX (Apple M5 Ultra). Engine: TensorFold native, Metal 4 NAX (nemochonk EXL3 3bpw + d4 + dead-neuron-pruned MoE + lossless LBF11 BF16, Tree-MTP, Pixtral vision, Tekken v15). Weights: EXL3 3bpw + 4bpw dense, 422B-A24B params, 139.7 GiB weights, 139.7 GiB disk. Recipe: [github.com/cantkow/nemochonk-flash-422b-exl3-m5-ultra](https://github.com/cantkow/nemochonk-flash-422b-exl3-m5-ultra). Rendered from `stats/nemochonk-flash-422b-exl3-3bpw-dense4bpw-pruned-m5.json` (1 runs); aggregate tok/s, total (a stream).

## 2027-01-01 01:11: run `20270101-011155-logic`

Plan logic, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-3bpw-dense4bpw-Pruned`.

Serving: engine_commit `b7793a5926`; binary_sha256 `30890ff68cac26e0e73fa42a10c66138188f73877f2301f1e19415c8482fc549`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-3bpw-dense4bpw-Prun`; chip `Apple M5 Ultra; 549755813888`

### suite

| check | passed |
|---|---:|
| mmlu | 50/57 |
| gsm8k | 48/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 102.2 | 16384 | 2470.2 | 0.0 | 24.17 | modular-crt |
| thinking on | 10/10 (100.0%) | 77.3 | 50176 | 471.5 | 1201.8 | 6.1 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 25.2 | 23.8 | 0.95 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 94.7 | 51.6 | 1.84x | 4/4 |  |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: modular-crt); 0 errors, 1 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1201 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 50/57 (87.7%, 57 subj x 1); 0 errors, 0 cut, 64.0 tok/s (132s) |
| gsm8k | measured: gsm8k (thinking off): 48/50 (96.0%); 0 errors, 0 cut, 81.3 tok/s (141s) |
| prefill | pass: 4405 tokens 1735.6 tok/s (2.538 s), 17478 tokens 1886.9 tok/s (9.263 s), 35011 tokens 1916.9 tok/s (18.264 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21108 tokens; turn1 11672 tok @ 1512.9 tok/s (7.715s), warm cache 88.6% (avg ttft 1.74s), 17.1 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 25.2 tok/s |
| speculative | pass: drafted 94.7 vs plain 51.6 tok/s (1.84x); greedy parity 4/4 exact |

