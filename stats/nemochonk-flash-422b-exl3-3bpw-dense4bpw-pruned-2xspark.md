# Mistral 5 Flash (NemoChonk-422B-A24B EXL3 3bpw + d4 Pruned) on 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), 200 GbE RoCE RDMA, Ubuntu Linux

Target `nemochonk-flash-422b-exl3-3bpw-dense4bpw-pruned-2xspark`: Mistral 5 Flash (NemoChonk-422B-A24B EXL3 3bpw + d4 Pruned, 3.0 bpw mcg routed + 4.0 bpw mcg dense, 139.67 GiB, TP=2+EP=2 over 200 GbE RoCE RDMA, upstream-native MXFP8 KV cache, bit-exact MTP speculative decoding, Pixtral vision, xgrammar structured output, prompt caching, thinking_budget, --no-thinking default, 1M native context, 1 stream) on TensorFold native CUDA SM12.1 (2x NVIDIA DGX Spark). Engine: TensorFold native, CUDA SM12.1 (nemochonk EXL3 3bpw + d4 + dead-neuron-pruned EP=2 MoE + TP=2 RoCE RDMA + MXFP8 KV + lossless LBF11 BF16, MTP, Tekken v15). Weights: MXFP8 (Official), 422B-A24B params, 139.7 GiB weights, 139.7 GiB disk. Recipe: [github.com/cantkow/nemochonk-flash-422b-exl3-2x-dgx-sparks](https://github.com/cantkow/nemochonk-flash-422b-exl3-2x-dgx-sparks). Rendered from `stats/nemochonk-flash-422b-exl3-3bpw-dense4bpw-pruned-2xspark.json` (1 runs); aggregate tok/s, total (a stream).

## 2026-12-31 22:31: run `20261231-223143-logic`

Plan logic, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-3bpw-dense4bpw-Pruned`.

Serving: engine_commit `b7793a5926`; binary_sha256 `a00e2b1ba29bdfb21e06b828e7d97d9511412aa08dbbf7d4a857388a11de5337`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-3bpw-dense4bpw-Prun`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 49/57 |
| gsm8k | 48/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 44.9 | 16384 | 2147.9 | 0.0 | 47.82 | modular-crt |
| thinking on | 10/10 (100.0%) | 32.9 | 50176 | 487.0 | 1315.8 | 14.78 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 14.4 | 13.7 | 0.95 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 39.9 | 23.9 | 1.67x | 4/4 |  |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: modular-crt); 0 errors, 1 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1315 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 49/57 (86.0%, 57 subj x 1); 0 errors, 1 cut, 32.4 tok/s (250s) |
| gsm8k | measured: gsm8k (thinking off): 48/50 (96.0%); 0 errors, 0 cut, 38.0 tok/s (307s) |
| prefill | pass: 4395 tokens 990.5 tok/s (4.437 s), 17538 tokens 1014.8 tok/s (17.283 s), 34933 tokens 1027.7 tok/s (33.993 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21129 tokens; turn1 11692 tok @ 758.1 tok/s (15.423s), warm cache 88.3% (avg ttft 2.98s), 32.5 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 14.4 tok/s |
| speculative | pass: drafted 39.9 vs plain 23.9 tok/s (1.67x); greedy parity 4/4 exact |

