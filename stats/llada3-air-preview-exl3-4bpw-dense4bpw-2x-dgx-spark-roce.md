# LLaDA3.0-Air-Preview (EXL3 4bpw + dense 4bpw) on 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), TP=2 over dual-rail 200 GbE RoCE RDMA, Ubuntu Linux

Target `llada3-air-preview-exl3-4bpw-dense4bpw-2x-dgx-spark-roce`: inclusionAI/LLaDA3.0-Air-Preview EXL3 4.0 bpw routed MoE + 4.0 bpw dense (mul1, 60.48 GiB across 84 shards, calibrated from official BF16 rev 153b62502953, lossless BF16/F32 vision/TVCE/embeddings/lm_head), TensorFold native CUDA SM 12.1 (TP=2 dual-rail 200 GbE RoCE RDMA + native Self-Spec Block Diffusion, --context 262144 --parallel 1 --vision) on 2x NVIDIA DGX Spark (GB10, 128 GB unified each, Ubuntu Linux). Engine: TensorFold native, CUDA SM12.1 (llada3_moe_vl EXL3 4bpw mul1 + dense 4bpw + TP=2 dual-rail RoCE RDMA + Self-Spec BiKDA/TVCE + vision). Weights: EXL3 4bpw + 4bpw dense, 60.5 GiB weights, 60.5 GiB disk. Rendered from `stats/llada3-air-preview-exl3-4bpw-dense4bpw-2x-dgx-spark-roce.json` (1 runs); aggregate tok/s, total (a stream).

## 2026-12-31 16:25: run `20261231-162535-logic`

Plan logic, done; served as `LLaDA3.0-Air-Preview-EXL3-4bpw-dense4bpw`.

Serving: engine_commit `f8838b215a`; binary_sha256 `93d47be31f45c22cb82f256229783ff07d83a33ea35f4291d5e32756aad796d7`; served_model `{"object": "list", "data": [{"id": "LLaDA3.0-Air-Preview-EXL3-4bpw-dense4bpw", "object": "`; checkpoint `LLaDA3.0-Air-Preview-EXL3-4bpw-dense4bpw (mul1 4bpw routed MoE + 4bpw dense, 60.48 GiB, fr`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 51/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 84.3 | 16384 | 372.5 | 0.0 | 4.42 | - |
| thinking on | 10/10 (100.0%) | 84.4 | 50176 | 760.5 | 1368.0 | 9.01 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 54.2 | 32.0 | 0.59 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 73.0 | 56.9 | 1.28x | 4/4 | 4.76 tok/rnd (57%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1368 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 51/57 (89.5%, 57 subj x 1); 0 errors, 1 cut, 66.8 tok/s (211s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 80.8 tok/s (145s) |
| prefill | pass: 4142 tokens 1840.9 tok/s (2.25 s), 16432 tokens 1947.6 tok/s (8.437 s), 32816 tokens 1861.2 tok/s (17.632 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 24222 tokens; turn1 13200 tok @ 1693.0 tok/s (7.797s), warm cache 88.2% (avg ttft 1.53s), 23.2 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 54.2 tok/s |
| speculative | pass: drafted 73.0 vs plain 56.9 tok/s (1.28x); greedy parity 4/4 exact; engine 4.76 tok/rnd, 57% accept, 65.2 ms/rnd |

