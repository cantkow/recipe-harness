# Mistral 5 Flash (NemoChonk-422B-A24B EXL3 2.5bpw + d3 Pruned) on 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), 200 GbE RoCE RDMA, Ubuntu Linux

Target `nemochonk-flash-422b-exl3-2p5bpw-dense3bpw-pruned-2xspark`: Mistral 5 Flash (NemoChonk-422B-A24B EXL3 2.5bpw + d3 Pruned, 2.5 bpw mul1 routed + 3.0 bpw mcg dense, 117.78 GiB, TP=2+EP=2 over 200 GbE RoCE RDMA, upstream-native MXFP8 KV cache, bit-exact MTP speculative decoding, Pixtral vision, xgrammar structured output, prompt caching, thinking_budget, --no-thinking default, 1M native context, 1 stream) on TensorFold native CUDA SM12.1 (2x NVIDIA DGX Spark). Engine: TensorFold native, CUDA SM12.1 (nemochonk EXL3 2.5bpw + d3 + dead-neuron-pruned EP=2 MoE + TP=2 RoCE RDMA + MXFP8 KV + lossless LBF11 BF16, MTP, Tekken v15). Weights: MXFP8 (Official), 422B-A24B params, 117.8 GiB weights, 117.8 GiB disk. Recipe: [github.com/cantkow/nemochonk-flash-422b-exl3-2x-dgx-sparks](https://github.com/cantkow/nemochonk-flash-422b-exl3-2x-dgx-sparks). Rendered from `stats/nemochonk-flash-422b-exl3-2p5bpw-dense3bpw-pruned-2xspark.json` (1 runs); aggregate tok/s, total (a stream).

## 2027-01-01 05:48: run `20270101-054822-logic`

Plan logic, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-2.5bpw-dense3bpw-Pruned`.

Serving: engine_commit `c2db1aabc4`; binary_sha256 `c7a3dd87c7460c012730226dd5adb80cb42370b2faee4906a88a8fb44c313bf6`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-2.5bpw-dense3bpw-Pr`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 47/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 8/10 (80.0%) | 53.4 | 16384 | 1939.7 | 0.0 | 36.3 | river-capacity, modular-crt |
| thinking on | 10/10 (100.0%) | 33.7 | 50176 | 602.8 | 1801.2 | 17.91 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 13.6 | 14.0 | 1.03 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 36.8 | 22.9 | 1.61x | 4/4 | 2.33 tok/rnd (56%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 8/10 right (missed: river-capacity, modular-crt); 0 errors, 1 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1801 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 47/57 (82.5%, 57 subj x 1); 0 errors, 0 cut, 26.8 tok/s (82s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 38.0 tok/s (335s) |
| prefill | pass: 4382 tokens 877.3 tok/s (4.995 s), 17458 tokens 1099.3 tok/s (15.881 s), 34985 tokens 1018.5 tok/s (34.35 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21177 tokens; turn1 11684 tok @ 757.5 tok/s (15.424s), warm cache 88.5% (avg ttft 2.93s), 34.4 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 13.6 tok/s |
| speculative | pass: drafted 36.8 vs plain 22.9 tok/s (1.61x); greedy parity 4/4 exact; engine 2.33 tok/rnd, 56% accept, 63.4 ms/rnd |

