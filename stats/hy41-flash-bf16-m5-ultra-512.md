# Hy4.1-flash Official Weights (BF16 + DFly2.1) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `hy41-flash-bf16-m5-ultra-512`: tencent/Hy4.1-flash Official Weights (verbatim lossless BF16, revision e08355106a42, 220.26B total, 42L hybrid sliding/sparse MLA + LatentMoE 512E top-16 + 4x BF16 Engram NVMe + 5L DFly2.1 built-in drafter + 27L SigLIP2 ViT), TensorFold native Metal 4 NAX (--context 131072 --parallel 1 --vision) on one Apple M5 Ultra (512 GB unified, macOS). Engine: TensorFold native, Metal 4 NAX (hy4_flash lossless BF16 + NAX prefill/MoE + DFly2.1 + vision). Rendered from `stats/hy41-flash-bf16-m5-ultra-512.json` (1 runs); aggregate tok/s, total (a stream).

## 2026-12-27 17:58: run `20261227-175810-logic`

Plan logic, done; served as `Hy4.1-flash`.

Serving: engine_commit `25f2142880`; binary_sha256 `1052e4dc7920ffaaa21c10fe98997cd51f0e3c53cdae04f5f44fa4937e1c91b5`; served_model `{"object": "list", "data": [{"id": "Hy4.1-flash", "object": "model", "created": 1798394291`; checkpoint `tencent/Hy4.1-flash@e08355106a4203e212bc512c809912a28d2509ff (official lossless BF16)`; chip `Apple M5 Ultra; 549755813888; 491520`

### suite

| check | passed |
|---|---:|
| mmlu | 50/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 46.3 | 16384 | 745.5 | 0.0 | 16.1 | - |
| thinking on | 10/10 (100.0%) | 42.1 | 50176 | 809.2 | 2323.3 | 19.23 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 33.1 | 57.3 | 1.73 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 37.5 | 14.0 | 2.68x | 4/4 | 2.26 tok/rnd (42%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2323 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 50/57 (87.7%, 57 subj x 1); 0 errors, 0 cut, 33.5 tok/s (217s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 49.2 tok/s (242s) |
| prefill | pass: 4700 tokens 968.3 tok/s (4.854 s), 18567 tokens 1028.1 tok/s (18.059 s), 37159 tokens 1041.2 tok/s (35.689 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21538 tokens; turn1 11759 tok @ 884.3 tok/s (13.298s), warm cache 88.5% (avg ttft 2.54s), 29.3 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 33.1 tok/s |
| speculative | pass: drafted 37.5 vs plain 14.0 tok/s (2.68x); greedy parity 4/4 exact; engine 2.26 tok/rnd, 42% accept, 60.3 ms/rnd |

