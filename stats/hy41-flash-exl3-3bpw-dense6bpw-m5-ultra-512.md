# Hy4.1-flash EXL3 3.0bpw dense6 (mul1 + DFly2.1) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `hy41-flash-exl3-3bpw-dense6bpw-m5-ultra-512`: tencent/Hy4.1-flash EXL3 mul1 (3.0 bpw routed experts, 6-bit MLX affine backbone g64 + 6-bit Engram g32 + 5L DFly2.1 drafter TF_HY4_DRAFT_BITS=6 + 27L BF16 SigLIP2 ViT, from official BF16 rev e08355106a42), TensorFold native Metal 4 NAX (--context 131072 --parallel 1 --vision) on one Apple M5 Ultra (512 GB unified, macOS). Engine: TensorFold native, Metal 4 NAX (hy4_flash EXL3 mul1 routed experts + 6-bit MLX affine backbone + DFly2.1 6-bit + vision). Weights: EXL3 3.0bpw + 6-bit dense, 220.3B params. Recipe: [github.com/cantkow/hy41-flash-exl3-3bpw-m5-ultra](https://github.com/cantkow/hy41-flash-exl3-3bpw-m5-ultra). Rendered from `stats/hy41-flash-exl3-3bpw-dense6bpw-m5-ultra-512.json` (1 runs); aggregate tok/s, total (a stream).

## 2026-12-29 14:29: run `20261229-142933-logic`

Plan logic, done; served as `Hy4.1-flash-EXL3-3.0bpw-dense6bpw`.

Serving: engine_commit `25f2142880`; binary_sha256 `6c5cea4edb3c2bbdb7a3e68f09b2c139f11e6d7e3f0633d25b714490ab9257eb`; served_model `{"object": "list", "data": [{"id": "Hy4.1-flash-EXL3-3.0bpw-dense6bpw", "object": "model",`; checkpoint `Hy4.1-flash-EXL3-3.0bpw-dense6bpw (3.0bpw mul1 experts + 6-bit MLX affine backbone from te`; chip `Apple M5 Ultra; 549755813888; 471040`

### suite

| check | passed |
|---|---:|
| mmlu | 51/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 90.0 | 16384 | 742.8 | 0.0 | 8.26 | - |
| thinking on | 10/10 (100.0%) | 82.5 | 50176 | 772.6 | 2239.5 | 9.37 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 66.7 | 72.2 | 1.08 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 70.1 | 44.9 | 1.56x | 4/4 | 2.23 tok/rnd (39%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2239 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 51/57 (89.5%, 57 subj x 1); 0 errors, 0 cut, 61.7 tok/s (134s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 93.8 tok/s (130s) |
| prefill | pass: 4665 tokens 1461.0 tok/s (3.193 s), 18585 tokens 1569.5 tok/s (11.841 s), 37106 tokens 1588.8 tok/s (23.354 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21564 tokens; turn1 11778 tok @ 1443.9 tok/s (8.157s), warm cache 88.5% (avg ttft 1.63s), 18.6 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 66.7 tok/s |
| speculative | pass: drafted 70.1 vs plain 44.9 tok/s (1.56x); greedy parity 4/4 exact; engine 2.23 tok/rnd, 39% accept, 31.8 ms/rnd |

