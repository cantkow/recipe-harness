# Hy4.1-flash EXL3 2.5bpw dense4 (mul1 + DFly2.1) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `hy41-flash-exl3-2p5bpw-dense4bpw-m5-ultra-512`: tencent/Hy4.1-flash EXL3 mul1 (2.5 bpw routed experts, 4-bit MLX affine backbone g64 + 4-bit Engram g32 + 5L DFly2.1 drafter TF_HY4_DRAFT_BITS=4 + 27L BF16 SigLIP2 ViT, 86.75 GiB total, from official BF16 rev e08355106a42), TensorFold native Metal 4 NAX (--context 131072 --parallel 1 --vision) on one Apple M5 Ultra (512 GB unified, macOS). Engine: TensorFold native, Metal 4 NAX (hy4_flash EXL3 mul1 2.5bpw h5 tensor-unit tiles + 4-bit MLX affine backbone + DFly2.1 4-bit + vision). Weights: EXL3 2.5bpw + 4-bit dense, 220.3B params, 86.8 GiB weights, 86.8 GiB disk (49.87 GiB backbone/MoE/ViT/DFly2.1 + 36.88 GiB resident 4-bit Engram). Recipe: [github.com/cantkow/hy41-flash-exl3-2p5bpw-m5-ultra](https://github.com/cantkow/hy41-flash-exl3-2p5bpw-m5-ultra). Rendered from `stats/hy41-flash-exl3-2p5bpw-dense4bpw-m5-ultra-512.json` (1 runs); aggregate tok/s, total (a stream).

## 2026-12-29 22:32: run `20261229-223202-logic`

Plan logic, done; served as `Hy4.1-flash-EXL3-2.5bpw-dense4bpw`.

Serving: engine_commit `6da6599eee`; binary_sha256 `7ec750d4933a8b03d57351560520b0104f048b9000bc0883946ef822e9c63822`; served_model `{"object": "list", "data": [{"id": "Hy4.1-flash-EXL3-2.5bpw-dense4bpw", "object": "model",`; checkpoint `Hy4.1-flash-EXL3-2.5bpw-dense4bpw (2.5bpw mul1 experts + 4-bit MLX affine backbone/Engram `; chip `Apple M5 Ultra; 549755813888; 471040`

### suite

| check | passed |
|---|---:|
| mmlu | 50/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 94.7 | 16384 | 803.5 | 0.0 | 8.48 | - |
| thinking on | 10/10 (100.0%) | 83.3 | 50176 | 948.0 | 2880.9 | 11.39 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 59.1 | 62.3 | 1.06 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 78.1 | 48.4 | 1.61x | 4/4 |  |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2880 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 50/57 (87.7%, 57 subj x 1); 0 errors, 0 cut, 66.0 tok/s (120s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 99.3 tok/s (123s) |
| prefill | pass: 4679 tokens 1580.2 tok/s (2.961 s), 18520 tokens 1715.9 tok/s (10.793 s), 37133 tokens 1732.0 tok/s (21.439 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21525 tokens; turn1 11749 tok @ 1559.7 tok/s (7.533s), warm cache 88.5% (avg ttft 1.54s), 16.9 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 59.1 tok/s |
| speculative | pass: drafted 78.1 vs plain 48.4 tok/s (1.61x); greedy parity 4/4 exact |

