# Hy4.1-flash EXL3 3.0bpw dense8 (mul1 + DFly2.1) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `hy41-flash-exl3-3bpw-dense8bpw-m5-ultra-512`: tencent/Hy4.1-flash EXL3 mul1 (3.0 bpw routed experts, 8-bit MLX affine backbone g64 + 8-bit Engram g32 + 5L DFly2.1 drafter TF_HY4_DRAFT_BITS=8 + 27L BF16 SigLIP2 ViT, from official BF16 rev e08355106a42), TensorFold native Metal 4 NAX (--context 131072 --parallel 1 --vision) on one Apple M5 Ultra (512 GB unified, macOS). Engine: TensorFold native, Metal 4 NAX (hy4_flash EXL3 mul1 routed experts + 8-bit MLX affine backbone + DFly2.1 8-bit + vision). Weights: EXL3 3.0bpw + 8-bit dense, 220.3B params. Rendered from `stats/hy41-flash-exl3-3bpw-dense8bpw-m5-ultra-512.json` (1 runs); aggregate tok/s, total (a stream).

## 2026-12-29 11:18: run `20261229-111803-logic`

Plan logic, done; served as `Hy4.1-flash-EXL3-3.0bpw-dense8bpw`.

Serving: engine_commit `25f2142880`; binary_sha256 `ea1a199ce72375388bf194d11c462854a13028f0ba460898143bc913ae6be644`; served_model `{"object": "list", "data": [{"id": "Hy4.1-flash-EXL3-3.0bpw-dense8bpw", "object": "model",`; checkpoint `Hy4.1-flash-EXL3-3.0bpw-dense8bpw (3.0bpw mul1 experts + 8-bit MLX affine backbone from te`; chip `Apple M5 Ultra; 549755813888; 471040`

### suite

| check | passed |
|---|---:|
| mmlu | 51/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 84.5 | 16384 | 678.6 | 0.0 | 8.03 | river-capacity |
| thinking on | 10/10 (100.0%) | 79.0 | 50176 | 748.5 | 2172.3 | 9.48 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 63.8 | 71.8 | 1.13 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 67.9 | 41.8 | 1.62x | 4/4 | 2.28 tok/rnd (38%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: river-capacity); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2172 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 51/57 (89.5%, 57 subj x 1); 0 errors, 0 cut, 58.5 tok/s (128s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 90.1 tok/s (134s) |
| prefill | pass: 4671 tokens 1457.4 tok/s (3.205 s), 18630 tokens 1581.5 tok/s (11.78 s), 37311 tokens 1605.3 tok/s (23.243 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21533 tokens; turn1 11747 tok @ 1435.4 tok/s (8.184s), warm cache 88.5% (avg ttft 1.64s), 18.9 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 63.8 tok/s |
| speculative | pass: drafted 67.9 vs plain 41.8 tok/s (1.62x); greedy parity 4/4 exact; engine 2.28 tok/rnd, 38% accept, 33.6 ms/rnd |

