# Mistral 5 Flash (NemoChonk-422B-A24B EXL3 2.5bpw + d3 Pruned) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `nemochonk-flash-422b-exl3-2p5bpw-dense3bpw-pruned-m5`: Mistral 5 Flash (NemoChonk-422B-A24B EXL3 2.5bpw + d3 Pruned, 2.5 bpw mul1 routed + 3.0 bpw mcg dense, 117.78 GiB, bit-exact Tree-MTP speculative decoding, Pixtral vision, xgrammar structured output, prompt caching, thinking_budget, --no-thinking default, 1M native context, 1 stream) on TensorFold native Metal 4 NAX (Apple M5 Ultra). Engine: TensorFold native, Metal 4 NAX (nemochonk EXL3 2.5bpw + d3 + dead-neuron-pruned MoE + lossless LBF11 BF16, Tree-MTP, Pixtral vision, Tekken v15). Weights: EXL3 2.5bpw + 3bpw dense, 422B-A24B params, 117.8 GiB weights, 117.8 GiB disk. Recipe: [github.com/cantkow/nemochonk-flash-422b-exl3-m5-ultra](https://github.com/cantkow/nemochonk-flash-422b-exl3-m5-ultra). Rendered from `stats/nemochonk-flash-422b-exl3-2p5bpw-dense3bpw-pruned-m5.json` (1 runs); aggregate tok/s, total (a stream).

## 2027-01-01 05:44: run `20270101-054430-logic`

Plan logic, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-2.5bpw-dense3bpw-Pruned`.

Serving: engine_commit `c2db1aabc4`; binary_sha256 `7f81d7ced17ffb85e824967d2e91fe46dc2c5135ada5c6cc2cccc93ebc58bfc3`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-2.5bpw-dense3bpw-Pr`; chip `Apple M5 Ultra; 549755813888`

### suite

| check | passed |
|---|---:|
| mmlu | 46/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 8/10 (80.0%) | 116.3 | 16384 | 1967.6 | 0.0 | 16.92 | river-capacity, modular-crt |
| thinking on | 10/10 (100.0%) | 74.0 | 50176 | 506.4 | 1407.2 | 6.84 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 15.8 | 14.3 | 0.91 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 89.7 | 51.6 | 1.74x | 4/4 | 3.31 tok/rnd (33%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 8/10 right (missed: river-capacity, modular-crt); 0 errors, 1 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1407 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 46/57 (80.7%, 57 subj x 1); 0 errors, 0 cut, 27.0 tok/s (53s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 80.2 tok/s (162s) |
| prefill | pass: 4411 tokens 1727.8 tok/s (2.553 s), 17500 tokens 1849.3 tok/s (9.463 s), 35055 tokens 1883.2 tok/s (18.615 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21193 tokens; turn1 11704 tok @ 1482.3 tok/s (7.896s), warm cache 88.6% (avg ttft 1.79s), 17.9 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 15.8 tok/s |
| speculative | pass: drafted 89.7 vs plain 51.6 tok/s (1.74x); greedy parity 4/4 exact; engine 3.31 tok/rnd, 33% accept, 36.9 ms/rnd |

