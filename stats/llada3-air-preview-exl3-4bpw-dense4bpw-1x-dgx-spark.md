# LLaDA3.0-Air-Preview (EXL3 4bpw + dense 4bpw) on 1x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified), Ubuntu Linux

Target `llada3-air-preview-exl3-4bpw-dense4bpw-1x-dgx-spark`: inclusionAI/LLaDA3.0-Air-Preview EXL3 4.0 bpw routed MoE + 4.0 bpw dense (mul1, 60.48 GiB across 84 shards, calibrated from official BF16 rev 153b62502953, lossless BF16/F32 vision/TVCE/embeddings/lm_head), TensorFold native CUDA SM 12.1 + native Self-Spec Block Diffusion (--context 262144 --parallel 1 --vision) on one NVIDIA DGX Spark (GB10, 128 GB unified, Ubuntu Linux). Engine: TensorFold native, CUDA SM12.1 (llada3_moe_vl EXL3 4bpw mul1 + dense 4bpw + Self-Spec BiKDA/TVCE + vision). Weights: EXL3 4bpw + 4bpw dense, 60.5 GiB weights, 60.5 GiB disk. Rendered from `stats/llada3-air-preview-exl3-4bpw-dense4bpw-1x-dgx-spark.json` (1 runs); aggregate tok/s, total (a stream).

## 2026-12-31 16:07: run `20261231-160720-logic`

Plan logic, done; served as `LLaDA3.0-Air-Preview-EXL3-4bpw-dense4bpw`.

Serving: engine_commit `f8838b215a`; binary_sha256 `93d47be31f45c22cb82f256229783ff07d83a33ea35f4291d5e32756aad796d7`; served_model `{"object": "list", "data": [{"id": "LLaDA3.0-Air-Preview-EXL3-4bpw-dense4bpw", "object": "`; checkpoint `LLaDA3.0-Air-Preview-EXL3-4bpw-dense4bpw (mul1 4bpw routed MoE + 4bpw dense, 60.48 GiB, fr`; gpu `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 48/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 60.4 | 16384 | 378.2 | 0.0 | 6.26 | adversarial-pigeonhole |
| thinking on | 9/10 (90.0%) | 61.6 | 50176 | 892.1 | 1743.8 | 14.49 | river-capacity |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 39.3 | 32.0 | 0.81 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 56.3 | 44.1 | 1.28x | 4/4 | 4.61 tok/rnd (58%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: adversarial-pigeonhole); 0 errors, 0 cut at 16384 tok |
| logic-thinking | FAIL: logic (thinking on): 9/10 right (missed: river-capacity); 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1743 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 48/57 (84.2%, 57 subj x 1); 0 errors, 0 cut, 48.5 tok/s (276s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 64.2 tok/s (184s) |
| prefill | pass: 4143 tokens 1547.6 tok/s (2.677 s), 16431 tokens 1550.1 tok/s (10.6 s), 32814 tokens 1456.9 tok/s (22.523 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 24034 tokens; turn1 13171 tok @ 1257.7 tok/s (10.472s), warm cache 88.3% (avg ttft 2.31s), 26.6 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 39.3 tok/s |
| speculative | pass: drafted 56.3 vs plain 44.1 tok/s (1.28x); greedy parity 4/4 exact; engine 4.61 tok/rnd, 58% accept, 81.9 ms/rnd |

