# Mistral 5 Flash (NemoChonk-422B-A24B EXL3 3.5bpw + d6 Pruned) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `nemochonk-flash-422b-exl3-3p5bpw-dense6bpw-pruned-m5`: Mistral 5 Flash (NemoChonk-422B-A24B EXL3 3.5bpw + d6 Pruned, 3.5 bpw mul1 routed + 6.0 bpw mcg dense, 163.01 GiB, bit-exact Tree-MTP speculative decoding, Pixtral vision, xgrammar structured output, prompt caching, thinking_budget, --no-thinking default, 1M native context, 1 stream) on TensorFold native Metal 4 NAX (Apple M5 Ultra). Engine: TensorFold native, Metal 4 NAX (nemochonk EXL3 3.5bpw + d6 + dead-neuron-pruned MoE + lossless LBF11 BF16, Tree-MTP, Pixtral vision, Tekken v15). Weights: EXL3 3.5bpw + 6bpw dense, 422B-A24B params, 163.0 GiB weights, 163.0 GiB disk. Recipe: [github.com/cantkow/nemochonk-flash-422b-exl3-m5-ultra](https://github.com/cantkow/nemochonk-flash-422b-exl3-m5-ultra). Rendered from `stats/nemochonk-flash-422b-exl3-3p5bpw-dense6bpw-pruned-m5.json` (1 runs); aggregate tok/s, total (a stream).

## 2027-01-01 00:58: run `20270101-005826-logic`

Plan logic, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense6bpw-Pruned`.

Serving: engine_commit `b7793a5926`; binary_sha256 `30890ff68cac26e0e73fa42a10c66138188f73877f2301f1e19415c8482fc549`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense6bpw-Pr`; chip `Apple M5 Ultra; 549755813888`

### suite

| check | passed |
|---|---:|
| mmlu | 48/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 69.2 | 16384 | 715.5 | 0.0 | 10.34 | - |
| thinking on | 10/10 (100.0%) | 66.2 | 50176 | 487.5 | 1311.0 | 7.36 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 27.6 | 29.3 | 1.06 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 78.9 | 42.5 | 1.86x | 4/4 |  |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1311 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 48/57 (84.2%, 57 subj x 1); 0 errors, 2 cut, 55.8 tok/s (143s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 73.0 tok/s (178s) |
| prefill | pass: 4391 tokens 1705.2 tok/s (2.575 s), 17541 tokens 1832.5 tok/s (9.572 s), 35052 tokens 1874.0 tok/s (18.704 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21135 tokens; turn1 11693 tok @ 1465.3 tok/s (7.98s), warm cache 88.6% (avg ttft 1.84s), 18.1 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 27.6 tok/s |
| speculative | pass: drafted 78.9 vs plain 42.5 tok/s (1.86x); greedy parity 4/4 exact |

