# GLM-5.3-Flash-DERISKED-Cyber (EXL3 4bpw + DFlash2) on 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), dual-rail 200 GbE RoCEv2 RDMA, Ubuntu Linux

Target `glm53-flash-derisked-cyber-exl3-4bpw-2xspark`: GLM-5.3-Flash-DERISKED-Cyber EXL3 4bpw (mcg routed experts, BF16 dense/attention/head/vision, 163.6 GiB) + DFlash2 4-bit drafter, TP=2 dual-rail 200 GbE RoCEv2 RDMA, FP8 paged KV, 4 lanes, 1M context, vision, libtfgrammar structured output on TensorFold native CUDA SM12.1 (2x NVIDIA DGX Spark). Engine: TensorFold native 1.5.2, CUDA SM12.1 (glm5_next EXL3 4bpw mcg + TP=2 RoCEv2 + FP8 paged KV + DFlash2 4-bit + vision + libtfgrammar). Weights: EXL3 4bpw, 163.6 GiB weights. Recipe: [github.com/cantkow/glm53-flash-exl3-2x-dgx-sparks](https://github.com/cantkow/glm53-flash-exl3-2x-dgx-sparks). Rendered from `stats/glm53-flash-derisked-cyber-exl3-4bpw-2xspark.json` (1 runs); aggregate tok/s, total (a stream).

## 2027-01-01 23:15: run `20270101-231523-logic`

Plan logic, done; served as `GLM-5.3-Flash-DERISKED-Cyber-EXL3-4bpw`.

Serving: engine_commit `381a707a`; binary_sha256 `5a101f3755e159a6e5e7d327bb9233fcdc45d17b1761aacac06e6ab8f8b2a21e`; served_model `{"object": "list", "data": [{"id": "GLM-5.3-Flash-DERISKED-Cyber-EXL3-4bpw", "object": "mo`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 46/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 17.9 | 16384 | 436.3 | 0.0 | 24.36 | - |
| thinking on | 10/10 (100.0%) | 18.7 | 50176 | 581.2 | 1455.8 | 31.15 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 28.2 | 99.2 | 3.52 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 40.6 | 17.0 | 2.39x | 4/4 | 3.47 tok/rnd (73%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1455 chars), 0 leaks |
| mmlu | FAIL: mmlu (thinking off): 46/57 (80.7%, 57 subj x 1); 0 errors, 8 cut, 13.4 tok/s (468s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 18.6 tok/s (104s) |
| prefill | pass: 4394 tokens 757.6 tok/s (5.8 s), 17480 tokens 621.0 tok/s (28.15 s), 34992 tokens 643.0 tok/s (54.42 s) |
| agentic-hermes | pass: right; 7 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21483 tokens; turn1 12033 tok @ 723.1 tok/s (16.641s), warm cache 83.0% (avg ttft 4.62s), 44.4 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 28.2 tok/s |
| speculative | pass: drafted 40.6 vs plain 17.0 tok/s (2.39x); greedy parity 4/4 exact; engine 3.47 tok/rnd, 73% accept, 85.5 ms/rnd |

