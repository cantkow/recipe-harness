# DeepSeek-V4.1-Flash-1214-DERISKED (EXL3 2.5bpw mcg + 6bpw dense + DSpark) on 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), TP=2 over dual-rail 200 GbE RoCE RDMA, Ubuntu Linux

Target `dsv41-1214-derisked-exl3-2p5bpw-mcg-2xspark`: DeepSeek-V4.1-Flash-1214-DERISKED EXL3 2.5bpw mcg routed experts + 6bpw dense + 8bpw head + hybrid sm_121a FP8/MXFP4 DSpark + 1214 packed Engram + libtfgrammar (TP=2 dual-rail 200 GbE RoCE RDMA, 1M context, 4 slots, replicated 1M FP8 MLA KV pool) on 2x NVIDIA DGX Spark (GB10). Engine: TensorFold native, CUDA SM12.1 (dsv41 EXL3 mcg 2.5bpw + 6bpw dense + 8bpw head + hybrid sm_121a FP8/MXFP4 DSpark, dual-rail RoCE RDMA, 1214 Engram, libtfgrammar, 4 slots). Weights: EXL3 2.5bpw mcg + 6bpw dense, 763B params, 175.3 GiB weights, 364.2 GiB disk (175.35 GiB EXL3 2.5bpw + 188.83 GiB packed Engram). Recipe: [github.com/cantkow/deepseek-v41-flash-1017-2x-dgx-sparks](https://github.com/cantkow/deepseek-v41-flash-1017-2x-dgx-sparks). Rendered from `stats/dsv41-1214-derisked-exl3-2p5bpw-mcg-2xspark.json` (1 runs); aggregate tok/s, total (a stream).

## 2026-12-22 14:21: run `20261222-142122-quick`

Plan quick, done; served as `DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-2.5bpw-mcg`.

Serving: engine_commit `e29f0d7a56`; binary_sha256 `239f0145442e0fefe3cdd3aa7303817942f5adf16926d4c530b2655c9456d6e7`; served_model `{"object": "list", "data": [{"id": "DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-2.5bpw-mcg", "o`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 49/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 27.3 | 16384 | 671.2 | 0.0 | 24.55 | - |
| thinking on | 10/10 (100.0%) | 21.4 | 50176 | 345.9 | 960.1 | 16.14 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 48.1 | 30.6 | 1.57x | 4/4 | 2.33 tok/rnd (62%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: rank0: Mem:           121Gi       102Gi        14Gi       2.0Gi    ; rank1: Mem:           121Gi       101Gi        18Gi       1.9Gi |
| ttft-hello | pass: cold-direct: 190ms (cached=0/15) [OK]; hello-direct: 150ms (cached=0/6) [OK]; warm-direct: 145ms (cached=0/6) [OK]; hello-thinking: 247ms (content 978ms) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 960 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 49/57 (86.0%, 57 subj x 1); 0 errors, 0 cut, 14.9 tok/s (84s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 22.2 tok/s (110s) |
| prefill | pass: 4118 tokens 790.9 tok/s (5.207 s), 8216 tokens 1123.9 tok/s (7.31 s), 16408 tokens 1086.8 tok/s (15.098 s), 32791 tokens 1204.5 tok/s (27.223 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 22064 tokens; turn1 12197 tok @ 718.0 tok/s (16.988s), warm cache 88.5% (avg ttft 5.17s), 45.5 s |
| story | pass: direct: 27.1 tok/s, 508w, ttft=0.28s [OK]; thinking: 28.0 tok/s, 412w, rt=410, ttft=15.11s [OK] |
| chain | pass: 4/4 chained turns; hello: ttft=241ms, cached=0/32 [OK]; gay-frogs-story: 455w @ 29.2 tok/s, ttft=297ms [OK]; linux-x86-asm: ttft=660ms, cached=0/696 [OK]; baker-fisherman-breakup: ttft=627ms, cached=688/1135 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| speculative | pass: drafted 48.1 vs plain 30.6 tok/s (1.57x); greedy parity 4/4 exact; engine 2.33 tok/rnd, 62% accept, 48.5 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 4557 prompt tokens (cached 0) against 4556; cached 4528 of 4556; ttft resumed 0.51s, cold 3.619s |

