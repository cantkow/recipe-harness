# Mistral 5 Flash (NemoChonk-422B-A24B EXL3 3bpw + d6 Pruned) on 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), 200 GbE RoCE RDMA, Ubuntu Linux

Target `nemochonk-flash-422b-exl3-3bpw-dense6bpw-pruned-2xspark`: Mistral 5 Flash (NemoChonk-422B-A24B EXL3 3bpw + d6 Pruned, 3.0 bpw mcg routed + 6.0 bpw mcg dense, 142.59 GiB, TP=2+EP=2 over 200 GbE RoCE RDMA, upstream-native MXFP8 KV cache, bit-exact MTP speculative decoding, Pixtral vision, xgrammar structured output, prompt caching, thinking_budget, --no-thinking default, 1M native context, 1 stream) on TensorFold native CUDA SM12.1 (2x NVIDIA DGX Spark). Engine: TensorFold native, CUDA SM12.1 (nemochonk EXL3 3bpw + d6 + dead-neuron-pruned EP=2 MoE + TP=2 RoCE RDMA + MXFP8 KV + lossless LBF11 BF16, MTP, Tekken v15). Weights: MXFP8 (Official), 422B-A24B params, 142.6 GiB weights, 142.6 GiB disk. Recipe: [github.com/cantkow/nemochonk-flash-422b-exl3-2x-dgx-sparks](https://github.com/cantkow/nemochonk-flash-422b-exl3-2x-dgx-sparks). Rendered from `stats/nemochonk-flash-422b-exl3-3bpw-dense6bpw-pruned-2xspark.json` (1 runs); aggregate tok/s, total (a stream).

## 2026-12-31 22:57: run `20261231-225739-logic`

Plan logic, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-3bpw-dense6bpw-Pruned`.

Serving: engine_commit `b7793a5926`; binary_sha256 `a00e2b1ba29bdfb21e06b828e7d97d9511412aa08dbbf7d4a857388a11de5337`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-3bpw-dense6bpw-Prun`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 50/57 |
| gsm8k | 48/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 31.7 | 16384 | 507.9 | 0.0 | 16.01 | - |
| thinking on | 9/10 (90.0%) | 40.5 | 50176 | 5447.7 | 11007.5 | 134.44 | modular-crt |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 9.3 | 8.7 | 0.93 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 35.2 | 19.4 | 1.81x | 4/4 |  |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | FAIL: logic (thinking on): 9/10 right (missed: modular-crt); 0 errors, 1 cut at 50176 tok, 10/10 reasoned (avg 11007 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 50/57 (87.7%, 57 subj x 1); 0 errors, 0 cut, 29.1 tok/s (234s) |
| gsm8k | measured: gsm8k (thinking off): 48/50 (96.0%); 0 errors, 1 cut, 33.2 tok/s (398s) |
| prefill | pass: 4387 tokens 877.8 tok/s (4.998 s), 17477 tokens 1108.4 tok/s (15.768 s), 34971 tokens 1090.0 tok/s (32.084 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21084 tokens; turn1 11647 tok @ 758.6 tok/s (15.353s), warm cache 88.5% (avg ttft 2.92s), 32.2 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 9.3 tok/s |
| speculative | pass: drafted 35.2 vs plain 19.4 tok/s (1.81x); greedy parity 4/4 exact |

