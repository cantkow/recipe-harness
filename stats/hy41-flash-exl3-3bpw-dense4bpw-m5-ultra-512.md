# Hy4.1-flash EXL3 3.0bpw dense4 (mul1 + DFly2.1) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `hy41-flash-exl3-3bpw-dense4bpw-m5-ultra-512`: tencent/Hy4.1-flash EXL3 mul1 (3.0 bpw routed experts, 4-bit MLX affine backbone g64 + 4-bit Engram g32 + 5L DFly2.1 drafter TF_HY4_DRAFT_BITS=4 + 27L BF16 SigLIP2 ViT, from official BF16 rev e08355106a42), TensorFold native Metal 4 NAX (--context 131072 --parallel 1 --vision) on one Apple M5 Ultra (512 GB unified, macOS). Engine: TensorFold native, Metal 4 NAX (hy4_flash EXL3 mul1 routed experts + 4-bit MLX affine backbone + DFly2.1 4-bit + vision). Weights: EXL3 3.0bpw + 4-bit dense, 220.3B params. Rendered from `stats/hy41-flash-exl3-3bpw-dense4bpw-m5-ultra-512.json` (1 runs); aggregate tok/s, total (a stream).

## 2026-12-29 11:29: run `20261229-112908-logic`

Plan logic, done; served as `Hy4.1-flash-EXL3-3.0bpw-dense4bpw`.

Serving: engine_commit `25f2142880`; binary_sha256 `ea1a199ce72375388bf194d11c462854a13028f0ba460898143bc913ae6be644`; served_model `{"object": "list", "data": [{"id": "Hy4.1-flash-EXL3-3.0bpw-dense4bpw", "object": "model",`; checkpoint `Hy4.1-flash-EXL3-3.0bpw-dense4bpw (3.0bpw mul1 experts + 4-bit MLX affine backbone from te`; chip `Apple M5 Ultra; 549755813888; 471040`

### suite

| check | passed |
|---|---:|
| mmlu | 50/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 95.3 | 16384 | 771.5 | 0.0 | 8.1 | - |
| thinking on | 10/10 (100.0%) | 83.0 | 50176 | 875.1 | 2654.1 | 10.54 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 62.8 | 59.2 | 0.94 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 79.8 | 48.7 | 1.64x | 4/4 | 2.40 tok/rnd (35%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2654 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 50/57 (87.7%, 57 subj x 1); 0 errors, 0 cut, 66.9 tok/s (151s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 101.5 tok/s (123s) |
| prefill | pass: 4722 tokens 1588.8 tok/s (2.972 s), 18614 tokens 1727.5 tok/s (10.775 s), 37124 tokens 1748.3 tok/s (21.234 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21544 tokens; turn1 11768 tok @ 1566.4 tok/s (7.513s), warm cache 88.5% (avg ttft 1.53s), 17.2 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | FAIL: 3/5 tool cases right; failed named (finish length); named/stream (finish length) |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 62.8 tok/s |
| speculative | pass: drafted 79.8 vs plain 48.7 tok/s (1.64x); greedy parity 4/4 exact; engine 2.40 tok/rnd, 35% accept, 30.1 ms/rnd |

