# Hy4-flash (EXL3 2.5bpw mul1 + DFly2) on 1x Apple M5 Ultra (256 GB unified), macOS

Target `hy4-flash-exl3-2p5bpw-m5`: Hy4-flash EXL3 2.5bpw mul1 (turboderp/Hy4-flash-exl3@sc_2.50bpw, 6bpw dense + 4bpw head/MLP + Q8 kv_b + GPU Engram + 5-layer DFly2 drafter, 128K context, 4 GiB prompt cache) served by TensorFold native Metal 4 NAX on one 256 GB Apple M5 Ultra. Engine: TensorFold native, Metal 4 NAX (hy4_flash EXL3 NAX + Q8 kv_b + GPU Engram + DFly2). Weights: EXL3 2.5bpw (mul1), 220B params, 110.4 GiB weights, 110.4 GiB disk. Rendered from `stats/hy4-flash-exl3-2p5bpw-m5.json` (1 runs); aggregate tok/s, total (a stream).

## 2026-12-16 04:41: run `20261216-044157-logic`

Plan logic, done; served as `Hy4-flash-EXL3-2.5bpw`.

Serving: engine_commit `64bfacfef4`; binary_sha256 `d0017f79bbcea2cc18e4966afb74f847334c83ac6ac02a455c061d0028243618`; served_model `{"object": "list", "data": [{"id": "Hy4-flash-EXL3-2.5bpw", "object": "model", "created": `; chip `Apple M5 Ultra; 274877906944`; suite_commit `b3b0ef38b8bc`

### suite

| check | passed |
|---|---:|
| mmlu | 47/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 107.2 | 16384 | 790.7 | 0.0 | 7.38 | adversarial-pigeonhole |
| thinking on | 10/10 (100.0%) | 93.5 | 50176 | 526.8 | 1436.6 | 5.63 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 95.0 | 51.7 | 1.84x | 4/4 | 2.56 tok/rnd (36%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: adversarial-pigeonhole); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1436 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 47/57 (82.5%, 57 subj x 1); 0 errors, 0 cut, 66.9 tok/s (48s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 108.6 tok/s (98s) |
| prefill | pass: 4678 tokens 1462.8 tok/s (3.198 s), 18590 tokens 1364.1 tok/s (13.628 s), 37244 tokens 886.1 tok/s (42.033 s) |
| agentic-hermes | pass: right; 8 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21543 tokens; turn1 11713 tok @ 314.6 tok/s (37.235s), warm cache 90.9% (avg ttft 1.43s), 47.3 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | measured: vision skipped: model advertises capabilities.vision = false (text-only) |
| speculative | pass: drafted 95.0 vs plain 51.7 tok/s (1.84x); greedy parity 4/4 exact; engine 2.56 tok/rnd, 36% accept, 26.9 ms/rnd |

