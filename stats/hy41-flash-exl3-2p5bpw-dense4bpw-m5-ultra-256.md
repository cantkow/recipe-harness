# Hy4.1-flash EXL3 2.5bpw dense4 (mul1 + DFly2.1, 256 GB M5 Ultra) on 1x Apple M5 Ultra (256 GB unified), macOS

Target `hy41-flash-exl3-2p5bpw-dense4bpw-m5-ultra-256`: tencent/Hy4.1-flash EXL3 mul1 (2.5 bpw routed experts, 4-bit MLX affine backbone g64 + 4-bit Engram g32 + 5L DFly2.1 drafter TF_HY4_DRAFT_BITS=4 + 27L BF16 SigLIP2 ViT, from official BF16 rev e08355106a42), TensorFold native Metal 4 NAX (--context 131072 --parallel 1 --vision) on one Apple M5 Ultra (256 GB unified, macOS). Engine: TensorFold native, Metal 4 NAX (hy4_flash EXL3 mul1 2.5bpw routed experts + 4-bit MLX affine backbone + DFly2.1 4-bit + vision). Weights: EXL3 2.5bpw + 4-bit dense, 220.3B params, 86.8 GiB weights, 86.8 GiB disk (49.87 GiB backbone/MoE/ViT/DFly2.1 + 36.88 GiB resident 4-bit Engram). Recipe: [github.com/cantkow/hy41-flash-exl3-2p5bpw-m5-ultra](https://github.com/cantkow/hy41-flash-exl3-2p5bpw-m5-ultra). Rendered from `stats/hy41-flash-exl3-2p5bpw-dense4bpw-m5-ultra-256.json` (1 runs); aggregate tok/s, total (a stream).

## 2026-12-30 02:05: run `20261230-020515-logic`

Plan logic, done; served as `Hy4.1-flash-EXL3-2.5bpw-dense4bpw`.

Serving: engine_commit `6da6599eee`; binary_sha256 `5cfae5d9d44c55f5ebbdc015787e12a3959b72d3ab15696a17cdd93c46ff1191`; served_model `{"object": "list", "data": [{"id": "Hy4.1-flash-EXL3-2.5bpw-dense4bpw", "object": "model",`; checkpoint `Hy4.1-flash-EXL3-2.5bpw-dense4bpw (2.5bpw mul1 experts + 4-bit MLX affine backbone/Engram `; chip `Apple M5 Ultra; 274877906944; 235520`

### suite

| check | passed |
|---|---:|
| mmlu | 50/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 96.4 | 16384 | 803.5 | 0.0 | 8.34 | - |
| thinking on | 10/10 (100.0%) | 84.9 | 50176 | 948.0 | 2880.9 | 11.16 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 63.0 | 62.3 | 0.99 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 77.3 | 49.4 | 1.56x | 4/4 | 2.25 tok/rnd (37%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2880 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 50/57 (87.7%, 57 subj x 1); 0 errors, 0 cut, 67.9 tok/s (117s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 101.1 tok/s (121s) |
| prefill | pass: 4690 tokens 1605.1 tok/s (2.922 s), 18608 tokens 1744.4 tok/s (10.667 s), 37231 tokens 1750.7 tok/s (21.266 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21505 tokens; turn1 11726 tok @ 1614.0 tok/s (7.265s), warm cache 88.4% (avg ttft 1.43s), 16.4 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 63.0 tok/s |
| speculative | pass: drafted 77.3 vs plain 49.4 tok/s (1.56x); greedy parity 4/4 exact; engine 2.25 tok/rnd, 37% accept, 29.1 ms/rnd |

