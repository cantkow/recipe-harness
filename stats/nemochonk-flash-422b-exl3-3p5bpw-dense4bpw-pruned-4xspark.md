# Mistral 5 Flash (NemoChonk-422B-A24B EXL3 3.5bpw + d4 Pruned) on 4x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), 200 GbE RoCE RDMA, Ubuntu Linux

Target `nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-4xspark`: Mistral 5 Flash (NemoChonk-422B-A24B EXL3 3.5bpw + d4 Pruned, 3.5 bpw mul1 routed + 4.0 bpw mcg dense, 160.09 GiB, TP=4+EP=4 over 200 GbE RoCE RDMA, upstream-native MXFP8 KV cache, bit-exact MTP speculative decoding, Pixtral vision, xgrammar structured output, prompt caching, thinking_budget, --no-thinking default, 1M native context, 1 stream) on TensorFold native CUDA SM12.1 (4x NVIDIA DGX Spark). Engine: TensorFold native, CUDA SM12.1 (nemochonk EXL3 3.5bpw + d4 + dead-neuron-pruned EP=4 MoE + TP=4 RoCE RDMA + MXFP8 KV + lossless LBF11 BF16, MTP, Tekken v15). Weights: MXFP8 (Official), 422B-A24B params, 160.1 GiB weights, 160.1 GiB disk. Rendered from `stats/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-4xspark.json` (1 runs); aggregate tok/s, total (a stream).

## 2027-01-01 12:16: run `20270101-121621-logic`

Plan logic, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense4bpw-Pruned`.

Serving: engine_commit `bf8385c215`; binary_sha256 `42caae72359531882d0543840993d350295e2f31b2d6a66c3904d68e7ed9f926`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense4bpw-Pr`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`; gpu_rank2 `NVIDIA GB10, 580.196.07`; gpu_rank3 `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 51/57 |
| gsm8k | 48/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 53.3 | 16384 | 569.9 | 0.0 | 10.69 | - |
| thinking on | 10/10 (100.0%) | 49.1 | 50176 | 436.5 | 1150.2 | 8.89 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 26.6 | 22.2 | 0.83 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 61.1 | 34.1 | 1.79x | 4/4 | 2.60 tok/rnd (61%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1150 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 51/57 (89.5%, 57 subj x 1); 0 errors, 0 cut, 46.1 tok/s (112s) |
| gsm8k | measured: gsm8k (thinking off): 48/50 (96.0%); 0 errors, 1 cut, 53.7 tok/s (236s) |
| prefill | pass: 4373 tokens 911.2 tok/s (4.799 s), 17481 tokens 1148.2 tok/s (15.225 s), 34999 tokens 1183.8 tok/s (29.564 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21111 tokens; turn1 11668 tok @ 935.6 tok/s (12.471s), warm cache 88.2% (avg ttft 2.27s), 25.6 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 26.6 tok/s |
| speculative | pass: drafted 61.1 vs plain 34.1 tok/s (1.79x); greedy parity 4/4 exact; engine 2.60 tok/rnd, 61% accept, 42.5 ms/rnd |

