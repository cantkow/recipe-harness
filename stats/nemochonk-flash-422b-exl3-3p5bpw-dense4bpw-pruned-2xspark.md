# Mistral 5 Flash (NemoChonk-422B-A24B EXL3 3.5bpw + d4 Pruned) on 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), 200 GbE RoCE RDMA, Ubuntu Linux

Target `nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-2xspark`: Mistral 5 Flash (NemoChonk-422B-A24B EXL3 3.5bpw + d4 Pruned, 3.5 bpw mul1 routed + 4.0 bpw mcg dense, 160.09 GiB, TP=2+EP=2 over 200 GbE RoCE RDMA, upstream-native MXFP8 KV cache, bit-exact MTP speculative decoding, Pixtral vision, xgrammar structured output, prompt caching, thinking_budget, --no-thinking default, 1M native context, 1 stream) on TensorFold native CUDA SM12.1 (2x NVIDIA DGX Spark). Engine: TensorFold native, CUDA SM12.1 (nemochonk EXL3 3.5bpw + d4 + dead-neuron-pruned EP=2 MoE + TP=2 RoCE RDMA + MXFP8 KV + lossless LBF11 BF16, MTP, Tekken v15). Weights: MXFP8 (Official), 422B-A24B params, 160.1 GiB weights, 160.1 GiB disk. Recipe: [github.com/cantkow/nemochonk-flash-422b-exl3-2x-dgx-sparks](https://github.com/cantkow/nemochonk-flash-422b-exl3-2x-dgx-sparks). Rendered from `stats/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-2xspark.json` (1 runs); aggregate tok/s, total (a stream).

## 2027-01-01 00:47: run `20270101-004727-logic`

Plan logic, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense4bpw-Pruned`.

Serving: engine_commit `b7793a5926`; binary_sha256 `a00e2b1ba29bdfb21e06b828e7d97d9511412aa08dbbf7d4a857388a11de5337`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense4bpw-Pr`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 51/57 |
| gsm8k | 48/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 35.2 | 16384 | 573.6 | 0.0 | 16.3 | - |
| thinking on | 10/10 (100.0%) | 32.5 | 50176 | 478.4 | 1368.0 | 14.7 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 10.4 | 9.0 | 0.86 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 36.1 | 21.8 | 1.66x | 4/4 |  |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1368 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 51/57 (89.5%, 57 subj x 1); 0 errors, 0 cut, 30.2 tok/s (198s) |
| gsm8k | measured: gsm8k (thinking off): 48/50 (96.0%); 0 errors, 0 cut, 35.3 tok/s (325s) |
| prefill | pass: 4367 tokens 871.7 tok/s (5.01 s), 17463 tokens 993.4 tok/s (17.579 s), 34924 tokens 995.5 tok/s (35.081 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21173 tokens; turn1 11730 tok @ 738.2 tok/s (15.889s), warm cache 88.3% (avg ttft 2.96s), 33.3 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 10.4 tok/s |
| speculative | pass: drafted 36.1 vs plain 21.8 tok/s (1.66x); greedy parity 4/4 exact |

