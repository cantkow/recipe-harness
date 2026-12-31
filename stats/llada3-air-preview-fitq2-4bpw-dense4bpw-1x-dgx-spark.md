# LLaDA3.0-Air-Preview (FITQ 2.0 4bpw + dense 4bpw) on 1x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified), Ubuntu Linux

Target `llada3-air-preview-fitq2-4bpw-dense4bpw-1x-dgx-spark`: inclusionAI/LLaDA3.0-Air-Preview FITQ 2.0 fq4 (4.0 bpw) routed MoE + fq4 (4.0 bpw) dense (60.41 GiB across 84 shards, signed fitq_manifest.json, calibrated from official BF16 rev 153b62502953, lossless BF16/F32 vision/TVCE/embeddings/lm_head), TensorFold native CUDA SM 12.1 + native Self-Spec Block Diffusion (--context 262144 --parallel 1 --vision) on one NVIDIA DGX Spark (GB10, 128 GB unified, Ubuntu Linux). Engine: TensorFold native, CUDA SM12.1 (llada3_moe_vl FITQ 2.0 fq4 + dense fq4 + Self-Spec BiKDA/TVCE + vision). Weights: FITQ 2.0 4bpw + 4bpw dense, 60.4 GiB weights, 60.4 GiB disk. Rendered from `stats/llada3-air-preview-fitq2-4bpw-dense4bpw-1x-dgx-spark.json` (1 runs); aggregate tok/s, total (a stream).

## 2026-12-31 19:23: run `20261231-192352-logic`

Plan logic, done; served as `LLaDA3.0-Air-Preview-FITQ2-4bpw-dense4bpw`.

Serving: engine_commit `f8838b215a`; binary_sha256 `93d47be31f45c22cb82f256229783ff07d83a33ea35f4291d5e32756aad796d7`; served_model `{"object": "list", "data": [{"id": "LLaDA3.0-Air-Preview-FITQ2-4bpw-dense4bpw", "object": `; checkpoint `LLaDA3.0-Air-Preview-FITQ2-4bpw-dense4bpw (FITQ 2.0 fq4 routed MoE + fq4 dense, 60.41 GiB,`; gpu `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 49/57 |
| gsm8k | 48/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 44.0 | 16384 | 366.3 | 0.0 | 8.33 | - |
| thinking on | 10/10 (100.0%) | 40.9 | 50176 | 943.5 | 2398.8 | 23.09 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 27.6 | 27.8 | 1.01 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 39.0 | 44.7 | 0.87x | 4/4 | 4.10 tok/rnd (69%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2398 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 49/57 (86.0%, 57 subj x 1); 0 errors, 0 cut, 36.7 tok/s (386s) |
| gsm8k | measured: gsm8k (thinking off): 48/50 (96.0%); 0 errors, 0 cut, 45.2 tok/s (249s) |
| prefill | pass: 4140 tokens 1345.0 tok/s (3.078 s), 16429 tokens 1351.3 tok/s (12.158 s), 32815 tokens 1250.8 tok/s (26.236 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 24044 tokens; turn1 13181 tok @ 999.8 tok/s (13.184s), warm cache 88.3% (avg ttft 3.43s), 36.0 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 27.6 tok/s |
| speculative | pass: drafted 39.0 vs plain 44.7 tok/s (0.87x); greedy parity 4/4 exact; engine 4.10 tok/rnd, 69% accept, 105.0 ms/rnd |

