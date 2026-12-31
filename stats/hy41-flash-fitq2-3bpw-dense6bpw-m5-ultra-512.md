# Hy4.1-flash FITQ 2.0 3.0bpw dense6 (fq3 + DFly2.1) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `hy41-flash-fitq2-3bpw-dense6bpw-m5-ultra-512`: tencent/Hy4.1-flash FITQ 2.0 fq3 (3.0 bpw routed experts, 6-bit MLX affine backbone g64 + 6-bit Engram g32 + 5L DFly2.1 drafter TF_HY4_DRAFT_BITS=6 + 27L BF16 SigLIP2 ViT, from official BF16 rev e08355106a42), TensorFold native Metal 4 NAX (--context 131072 --parallel 1 --vision) on one Apple M5 Ultra (512 GB unified, macOS). Engine: TensorFold native, Metal 4 NAX (hy4_flash FITQ 2.0 fq3 routed experts + 6-bit MLX affine backbone + DFly2.1 6-bit + vision). Weights: FITQ 2.0 3.0bpw + 6-bit dense, 220.3B params. Recipe: [github.com/cantkow/hy41-flash-fitq2-3bpw-m5-ultra](https://github.com/cantkow/hy41-flash-fitq2-3bpw-m5-ultra). Rendered from `stats/hy41-flash-fitq2-3bpw-dense6bpw-m5-ultra-512.json` (1 runs); aggregate tok/s, total (a stream).

## 2026-12-29 14:19: run `20261229-141919-logic`

Plan logic, done; served as `Hy4.1-flash-FITQ2-3.0bpw-dense6bpw`.

Serving: engine_commit `25f2142880`; binary_sha256 `6c5cea4edb3c2bbdb7a3e68f09b2c139f11e6d7e3f0633d25b714490ab9257eb`; served_model `{"object": "list", "data": [{"id": "Hy4.1-flash-FITQ2-3.0bpw-dense6bpw", "object": "model"`; checkpoint `Hy4.1-flash-FITQ2-3.0bpw-dense6bpw (3.0bpw fq3 experts + 6-bit MLX affine backbone from te`; chip `Apple M5 Ultra; 549755813888; 471040`

### suite

| check | passed |
|---|---:|
| mmlu | 50/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 98.6 | 16384 | 700.2 | 0.0 | 7.1 | - |
| thinking on | 10/10 (100.0%) | 89.2 | 50176 | 765.7 | 2286.2 | 8.59 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 71.2 | 78.3 | 1.1 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 81.4 | 51.1 | 1.59x | 4/4 | 2.32 tok/rnd (38%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2286 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 50/57 (87.7%, 57 subj x 1); 0 errors, 0 cut, 67.9 tok/s (98s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 101.7 tok/s (114s) |
| prefill | pass: 4672 tokens 1276.5 tok/s (3.66 s), 18726 tokens 1357.9 tok/s (13.79 s), 37152 tokens 1368.4 tok/s (27.149 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21554 tokens; turn1 11778 tok @ 1351.5 tok/s (8.715s), warm cache 88.5% (avg ttft 1.71s), 19.2 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 71.2 tok/s |
| speculative | pass: drafted 81.4 vs plain 51.1 tok/s (1.59x); greedy parity 4/4 exact; engine 2.32 tok/rnd, 38% accept, 28.5 ms/rnd |

