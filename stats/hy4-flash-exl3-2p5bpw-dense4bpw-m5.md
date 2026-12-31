# Hy4-flash (EXL3 2.5bpw MoE + 4bpw dense + DFly2) on 1x Apple M5 Ultra (256 GB unified), macOS

Target `hy4-flash-exl3-2p5bpw-dense4bpw-m5`: Hy4-flash speed-first EXL3 (2.5bpw mul1 routed MoE + 4bpw dense/DFly2 + 5bpw q_a/kv_a/head + 6bpw embed + 8-bit GPU Engram, 128K context, 4 GiB prompt cache) served by TensorFold native Metal 4 NAX on one 256 GB Apple M5 Ultra. Engine: TensorFold native, Metal 4 NAX (hy4_flash EXL3 NAX + DFly2). Weights: EXL3 2.5bpw + 4bpw dense, 220B params, 109.1 GiB weights, 109.2 GiB disk. Rendered from `stats/hy4-flash-exl3-2p5bpw-dense4bpw-m5.json` (1 runs); aggregate tok/s, total (a stream).

## 2026-12-16 12:57: run `20261216-125731-logic`

Plan logic, done; served as `Hy4-flash-EXL3-2.5bpw-dense4bpw`.

Serving: engine_commit `fe09d7063f`; binary_sha256 `fe566ce3abbe1a2fe859bd6fd904125e8a197152123a0f9dd60dd5ba3c23f95f`; served_model `{"object": "list", "data": [{"id": "Hy4-flash-EXL3-2.5bpw-dense4bpw", "object": "model", "`; chip `Apple M5 Ultra; 274877906944`; suite_commit `b3b0ef38b8bc`

### suite

| check | passed |
|---|---:|
| mmlu | 47/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 141.0 | 16384 | 1112.8 | 0.0 | 7.89 | river-capacity |
| thinking on | 10/10 (100.0%) | 104.8 | 50176 | 533.5 | 1507.8 | 5.09 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 108.9 | 60.4 | 1.80x | 4/4 | 2.48 tok/rnd (42%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: river-capacity); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1507 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 47/57 (82.5%, 57 subj x 1); 0 errors, 0 cut, 70.6 tok/s (43s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 120.2 tok/s (85s) |
| prefill | pass: 4653 tokens 1962.5 tok/s (2.371 s), 18614 tokens 1993.4 tok/s (9.338 s), 37208 tokens 1739.2 tok/s (21.394 s) |
| agentic-hermes | pass: right; 8 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21594 tokens; turn1 11764 tok @ 774.2 tok/s (15.195s), warm cache 77.6% (avg ttft 5.15s), 51.4 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | measured: vision skipped: model advertises capabilities.vision = false (text-only) |
| speculative | pass: drafted 108.9 vs plain 60.4 tok/s (1.80x); greedy parity 4/4 exact; engine 2.48 tok/rnd, 42% accept, 22.8 ms/rnd |

