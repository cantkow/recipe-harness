# Mistral 5 Flash (NemoChonk-422B-A24B EXL3 3.5bpw + d6 Pruned) on 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), 200 GbE RoCE RDMA, Ubuntu Linux

Target `nemochonk-flash-422b-exl3-3p5bpw-dense6bpw-pruned-2xspark`: Mistral 5 Flash (NemoChonk-422B-A24B EXL3 3.5bpw + d6 Pruned, 3.5 bpw mul1 routed + 6.0 bpw mcg dense, 163.01 GiB, TP=2+EP=2 over 200 GbE RoCE RDMA, upstream-native MXFP8 KV cache, bit-exact MTP speculative decoding, Pixtral vision, xgrammar structured output, prompt caching, thinking_budget, --no-thinking default, 1M native context, 1 stream) on TensorFold native CUDA SM12.1 (2x NVIDIA DGX Spark). Engine: TensorFold native, CUDA SM12.1 (nemochonk EXL3 3.5bpw + d6 + dead-neuron-pruned EP=2 MoE + TP=2 RoCE RDMA + MXFP8 KV + lossless LBF11 BF16, MTP, Tekken v15). Weights: MXFP8 (Official), 422B-A24B params, 163.0 GiB weights, 163.0 GiB disk. Recipe: [github.com/cantkow/nemochonk-flash-422b-exl3-2x-dgx-sparks](https://github.com/cantkow/nemochonk-flash-422b-exl3-2x-dgx-sparks). Rendered from `stats/nemochonk-flash-422b-exl3-3p5bpw-dense6bpw-pruned-2xspark.json` (1 runs); aggregate tok/s, total (a stream).

## 2027-01-01 01:07: run `20270101-010758-logic`

Plan logic, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense6bpw-Pruned`.

Serving: engine_commit `b7793a5926`; binary_sha256 `a00e2b1ba29bdfb21e06b828e7d97d9511412aa08dbbf7d4a857388a11de5337`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense6bpw-Pr`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 50/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 33.1 | 16384 | 725.3 | 0.0 | 21.91 | - |
| thinking on | 10/10 (100.0%) | 29.2 | 50176 | 985.3 | 2991.2 | 33.71 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 17.5 | 25.8 | 1.47 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 33.7 | 19.3 | 1.75x | 4/4 |  |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2991 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 50/57 (87.7%, 57 subj x 1); 0 errors, 0 cut, 27.4 tok/s (201s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 31.8 tok/s (376s) |
| prefill | pass: 4414 tokens 866.8 tok/s (5.092 s), 17551 tokens 1083.8 tok/s (16.194 s), 35013 tokens 1086.2 tok/s (32.234 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21093 tokens; turn1 11650 tok @ 790.6 tok/s (14.736s), warm cache 88.2% (avg ttft 3.09s), 32.8 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 17.5 tok/s |
| speculative | pass: drafted 33.7 vs plain 19.3 tok/s (1.75x); greedy parity 4/4 exact |

