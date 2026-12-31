# LLaDA3.0-Air-Preview (FITQ 2.0 4bpw + dense 4bpw) on 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), TP=2 over dual-rail 200 GbE RoCE RDMA, Ubuntu Linux

Target `llada3-air-preview-fitq2-4bpw-dense4bpw-2x-dgx-spark-roce`: inclusionAI/LLaDA3.0-Air-Preview FITQ 2.0 fq4 (4.0 bpw) routed MoE + fq4 (4.0 bpw) dense (60.41 GiB across 84 shards, signed fitq_manifest.json, calibrated from official BF16 rev 153b62502953, lossless BF16/F32 vision/TVCE/embeddings/lm_head), TensorFold native CUDA SM 12.1 (TP=2 dual-rail 200 GbE RoCE RDMA + native Self-Spec Block Diffusion, --context 262144 --parallel 1 --vision) on 2x NVIDIA DGX Spark (GB10, 128 GB unified each, Ubuntu Linux). Engine: TensorFold native, CUDA SM12.1 (llada3_moe_vl FITQ 2.0 fq4 + dense fq4 + TP=2 dual-rail RoCE RDMA + Self-Spec BiKDA/TVCE + vision). Weights: FITQ 2.0 4bpw + 4bpw dense, 60.4 GiB weights, 60.4 GiB disk. Rendered from `stats/llada3-air-preview-fitq2-4bpw-dense4bpw-2x-dgx-spark-roce.json` (1 runs); aggregate tok/s, total (a stream).

## 2026-12-31 19:45: run `20261231-194534-logic`

Plan logic, done; served as `LLaDA3.0-Air-Preview-FITQ2-4bpw-dense4bpw`.

Serving: engine_commit `f8838b215a`; binary_sha256 `93d47be31f45c22cb82f256229783ff07d83a33ea35f4291d5e32756aad796d7`; served_model `{"object": "list", "data": [{"id": "LLaDA3.0-Air-Preview-FITQ2-4bpw-dense4bpw", "object": `; checkpoint `LLaDA3.0-Air-Preview-FITQ2-4bpw-dense4bpw (FITQ 2.0 fq4 routed MoE + fq4 dense, 60.41 GiB,`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 49/57 |
| gsm8k | 48/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 52.2 | 16384 | 354.2 | 0.0 | 6.79 | adversarial-pigeonhole |
| thinking on | 9/10 (90.0%) | 78.1 | 50176 | 5594.5 | 19586.6 | 71.66 | adversarial-pigeonhole |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 32.8 | 31.7 | 0.96 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 43.1 | 55.7 | 0.77x | 4/4 | 4.16 tok/rnd (55%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: adversarial-pigeonhole); 0 errors, 0 cut at 16384 tok |
| logic-thinking | FAIL: logic (thinking on): 9/10 right (missed: adversarial-pigeonhole); 0 errors, 1 cut at 50176 tok, 10/10 reasoned (avg 19586 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 49/57 (86.0%, 57 subj x 1); 0 errors, 1 cut, 39.1 tok/s (342s) |
| gsm8k | measured: gsm8k (thinking off): 48/50 (96.0%); 0 errors, 0 cut, 59.1 tok/s (178s) |
| prefill | pass: 4140 tokens 1377.2 tok/s (3.006 s), 16428 tokens 1866.6 tok/s (8.801 s), 32813 tokens 1626.7 tok/s (20.172 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 24120 tokens; turn1 13195 tok @ 1621.4 tok/s (8.138s), warm cache 88.3% (avg ttft 1.88s), 21.1 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 32.8 tok/s |
| speculative | pass: drafted 43.1 vs plain 55.7 tok/s (0.77x); greedy parity 4/4 exact; engine 4.16 tok/rnd, 55% accept, 96.6 ms/rnd |

