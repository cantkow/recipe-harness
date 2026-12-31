# Hy4.1-flash FITQ 2.0 2.5bpw dense4 (fq2p5 + DFly2.1, 256 GB M5 Ultra) on 1x Apple M5 Ultra (256 GB unified), macOS

Target `hy41-flash-fitq2-2p5bpw-dense4bpw-m5-ultra-256`: tencent/Hy4.1-flash FITQ 2.0 fq2p5 (2.5 bpw routed experts, 4-bit MLX affine backbone g64 + 4-bit Engram g32 + 5L DFly2.1 drafter TF_HY4_DRAFT_BITS=4 + 27L BF16 SigLIP2 ViT, from official BF16 rev e08355106a42), TensorFold native Metal 4 NAX (--context 131072 --parallel 1 --vision) on one Apple M5 Ultra (256 GB unified, macOS). Engine: TensorFold native, Metal 4 NAX (hy4_flash FITQ 2.0 fq2p5 2.5bpw routed experts + 4-bit MLX affine backbone + DFly2.1 4-bit + vision). Weights: FITQ 2.0 2.5bpw + 4-bit dense, 220.3B params, 86.8 GiB weights, 86.8 GiB disk (49.88 GiB backbone/MoE/ViT/DFly2.1 + 36.88 GiB resident 4-bit Engram). Recipe: [github.com/cantkow/hy41-flash-fitq2-2p5bpw-m5-ultra](https://github.com/cantkow/hy41-flash-fitq2-2p5bpw-m5-ultra). Rendered from `stats/hy41-flash-fitq2-2p5bpw-dense4bpw-m5-ultra-256.json` (1 runs); aggregate tok/s, total (a stream).

## 2026-12-30 01:53: run `20261230-015315-logic`

Plan logic, done; served as `Hy4.1-flash-FITQ2-2.5bpw-dense4bpw`.

Serving: engine_commit `6da6599eee`; binary_sha256 `5cfae5d9d44c55f5ebbdc015787e12a3959b72d3ab15696a17cdd93c46ff1191`; served_model `{"object": "list", "data": [{"id": "Hy4.1-flash-FITQ2-2.5bpw-dense4bpw", "object": "model"`; checkpoint `Hy4.1-flash-FITQ2-2.5bpw-dense4bpw (2.5bpw fq2p5 experts + 4-bit MLX affine backbone/Engra`; chip `Apple M5 Ultra; 274877906944; 235520`

### suite

| check | passed |
|---|---:|
| mmlu | 51/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 94.1 | 16384 | 867.7 | 0.0 | 9.22 | - |
| thinking on | 10/10 (100.0%) | 83.5 | 50176 | 1012.4 | 3216.3 | 12.12 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 63.6 | 54.8 | 0.86 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 85.9 | 54.3 | 1.58x | 4/4 | 2.35 tok/rnd (44%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 3216 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 51/57 (89.5%, 57 subj x 1); 0 errors, 0 cut, 68.1 tok/s (122s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 99.9 tok/s (126s) |
| prefill | pass: 4650 tokens 1287.0 tok/s (3.613 s), 18665 tokens 1394.7 tok/s (13.383 s), 37206 tokens 1397.5 tok/s (26.624 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21583 tokens; turn1 11789 tok @ 1388.6 tok/s (8.49s), warm cache 88.5% (avg ttft 1.59s), 18.3 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 63.6 tok/s |
| speculative | pass: drafted 85.9 vs plain 54.3 tok/s (1.58x); greedy parity 4/4 exact; engine 2.35 tok/rnd, 44% accept, 27.4 ms/rnd |

