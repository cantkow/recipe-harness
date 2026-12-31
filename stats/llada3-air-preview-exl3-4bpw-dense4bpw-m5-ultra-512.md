# LLaDA3.0-Air-Preview (EXL3 4bpw + dense 4bpw) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `llada3-air-preview-exl3-4bpw-dense4bpw-m5-ultra-512`: inclusionAI/LLaDA3.0-Air-Preview EXL3 4.0 bpw routed MoE + 4.0 bpw dense (mul1, 60.48 GiB across 84 shards, calibrated from official BF16 rev 153b62502953, lossless BF16/F32 vision/TVCE/embeddings/lm_head), TensorFold native Metal 4 NAX + native Self-Spec Block Diffusion (--context 262144 --parallel 1 --vision) on one Apple M5 Ultra (512 GB unified, macOS). Engine: TensorFold native, Metal 4 NAX (llada3_moe_vl EXL3 4bpw mul1 + dense 4bpw + Self-Spec BiKDA/TVCE + vision). Weights: EXL3 4bpw + 4bpw dense, 60.5 GiB weights, 60.5 GiB disk. Rendered from `stats/llada3-air-preview-exl3-4bpw-dense4bpw-m5-ultra-512.json` (1 runs); aggregate tok/s, total (a stream).

## 2026-12-31 16:07: run `20261231-160753-logic`

Plan logic, done; served as `LLaDA3.0-Air-Preview-EXL3-4bpw-dense4bpw`.

Serving: engine_commit `f8838b215a`; binary_sha256 `100dbc054ce0c20b1aa1d2ace304f3d6343a2b3a538ec49748d3b9a326cc0b07`; served_model `{"object": "list", "data": [{"id": "LLaDA3.0-Air-Preview-EXL3-4bpw-dense4bpw", "object": "`; checkpoint `LLaDA3.0-Air-Preview-EXL3-4bpw-dense4bpw (mul1 4bpw routed MoE + 4bpw dense, 60.48 GiB, fr`; chip `Apple M5 Ultra; 549755813888; 491520`

### suite

| check | passed |
|---|---:|
| mmlu | 49/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 98.2 | 16384 | 387.5 | 0.0 | 3.94 | - |
| thinking on | 10/10 (100.0%) | 105.9 | 50176 | 751.2 | 1241.1 | 7.09 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 46.3 | 31.0 | 0.67 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 99.6 | 61.2 | 1.63x | 4/4 | 4.70 tok/rnd (56%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1241 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 49/57 (86.0%, 57 subj x 1); 0 errors, 0 cut, 78.3 tok/s (172s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 106.8 tok/s (100s) |
| prefill | pass: 4140 tokens 2955.0 tok/s (1.401 s), 16431 tokens 1830.8 tok/s (8.975 s), 32814 tokens 1118.4 tok/s (29.34 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 24049 tokens; turn1 13186 tok @ 1954.9 tok/s (6.745s), warm cache 88.4% (avg ttft 2.75s), 24.0 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 46.3 tok/s |
| speculative | pass: drafted 99.6 vs plain 61.2 tok/s (1.63x); greedy parity 4/4 exact; engine 4.70 tok/rnd, 56% accept, 47.2 ms/rnd |

