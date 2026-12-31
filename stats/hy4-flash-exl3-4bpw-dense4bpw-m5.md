# Hy4-flash (EXL3 4.0bpw MoE + 4bpw dense + DFly2) on 1x Apple M5 Ultra (256 GB unified), macOS

Target `hy4-flash-exl3-4bpw-dense4bpw-m5`: Hy4-flash high-precision balanced EXL3 (4.0bpw mul1 routed MoE + 4bpw dense/DFly2 + 5bpw q_a/kv_a/head + 6bpw embed + 8-bit GPU Engram, 128K context, 4 GiB prompt cache) served by TensorFold native Metal 4 NAX on one 256 GB Apple M5 Ultra. Engine: TensorFold native, Metal 4 NAX (hy4_flash EXL3 NAX + DFly2). Weights: EXL3 4.0bpw + 4bpw dense, 220B params, 135.1 GiB weights, 135.1 GiB disk. Rendered from `stats/hy4-flash-exl3-4bpw-dense4bpw-m5.json` (1 runs); aggregate tok/s, total (a stream).

## 2026-12-16 14:17: run `20261216-141720-logic`

Plan logic, done; served as `Hy4-flash-EXL3-4.0bpw-dense4bpw`.

Serving: engine_commit `fe09d7063f`; binary_sha256 `fe566ce3abbe1a2fe859bd6fd904125e8a197152123a0f9dd60dd5ba3c23f95f`; served_model `{"object": "list", "data": [{"id": "Hy4-flash-EXL3-4.0bpw-dense4bpw", "object": "model", "`; chip `Apple M5 Ultra; 274877906944`; suite_commit `b3b0ef38b8bc`

### suite

| check | passed |
|---|---:|
| mmlu | 48/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 8/10 (80.0%) | 117.5 | 16384 | 741.8 | 0.0 | 6.31 | river-capacity, adversarial-pigeonhole |
| thinking on | 10/10 (100.0%) | 106.3 | 50176 | 505.1 | 1411.0 | 4.75 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 101.3 | 58.7 | 1.73x | 4/4 | 2.33 tok/rnd (42%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 8/10 right (missed: river-capacity, adversarial-pigeonhole); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1411 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 48/57 (84.2%, 57 subj x 1); 0 errors, 0 cut, 71.3 tok/s (42s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 120.5 tok/s (86s) |
| prefill | pass: 4677 tokens 1975.9 tok/s (2.367 s), 18657 tokens 2034.1 tok/s (9.172 s), 37086 tokens 1324.6 tok/s (27.998 s) |
| agentic-hermes | pass: right; 8 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21611 tokens; turn1 11781 tok @ 473.5 tok/s (24.883s), warm cache 91.0% (avg ttft 1.05s), 32.3 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | measured: vision skipped: model advertises capabilities.vision = false (text-only) |
| speculative | pass: drafted 101.3 vs plain 58.7 tok/s (1.73x); greedy parity 4/4 exact; engine 2.33 tok/rnd, 42% accept, 23.0 ms/rnd |

