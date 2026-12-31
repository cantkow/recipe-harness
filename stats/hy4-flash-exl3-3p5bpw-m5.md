# Hy4-flash (EXL3 3.5bpw mul1 + DFly2) on 1x Apple M5 Ultra (256 GB unified), macOS

Target `hy4-flash-exl3-3p5bpw-m5`: Hy4-flash EXL3 3.5bpw mul1 (turboderp/Hy4-flash-exl3@sc_3.50bpw, 7bpw dense + 6bpw head/embed + 8-bit Engram + 5-layer DFly2 drafter, 128K context, 4 GiB prompt cache) served by TensorFold native Metal 4 NAX on one 256 GB Apple M5 Ultra. Engine: TensorFold native, Metal 4 NAX (hy4_flash EXL3 NAX + Q8 kv_b + GPU Engram + DFly2). Weights: EXL3 3.5bpw (mul1), 220B params, 128.5 GiB weights, 128.6 GiB disk. Rendered from `stats/hy4-flash-exl3-3p5bpw-m5.json` (3 runs); aggregate tok/s, total (a stream).

## 2026-12-16 08:40: run `20261216-084016-logic`

Plan logic, done; served as `Hy4-flash-EXL3-3.5bpw`.

Serving: engine_commit `15ae8e5dd6`; binary_sha256 `1b76deab7e851a70621a7f4ff1dd195844a26b5e5fed4c16a20978353665cafe`; served_model `{"object": "list", "data": [{"id": "Hy4-flash-EXL3-3.5bpw", "object": "model", "created": `; chip `Apple M5 Ultra; 274877906944`; suite_commit `b3b0ef38b8bc`

### suite

| check | passed |
|---|---:|
| mmlu | 48/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 108.9 | 16384 | 721.0 | 0.0 | 6.62 | adversarial-pigeonhole |
| thinking on | 10/10 (100.0%) | 87.4 | 50176 | 447.3 | 1280.7 | 5.12 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 89.3 | 50.2 | 1.78x | 4/4 | 2.55 tok/rnd (36%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: adversarial-pigeonhole); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1280 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 48/57 (84.2%, 57 subj x 1); 0 errors, 0 cut, 61.4 tok/s (44s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 105.6 tok/s (97s) |
| prefill | pass: 4657 tokens 1729.3 tok/s (2.693 s), 18652 tokens 1738.1 tok/s (10.731 s), 37188 tokens 1517.5 tok/s (24.506 s) |
| agentic-hermes | pass: right; 8 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21600 tokens; turn1 11770 tok @ 664.1 tok/s (17.722s), warm cache 90.7% (avg ttft 4.32s), 48.0 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | measured: vision skipped: model advertises capabilities.vision = false (text-only) |
| speculative | pass: drafted 89.3 vs plain 50.2 tok/s (1.78x); greedy parity 4/4 exact; engine 2.55 tok/rnd, 36% accept, 28.5 ms/rnd |

## 2026-12-16 04:31: run `20261216-043157-logic`

Plan logic, done; served as `Hy4-flash-EXL3-3.5bpw`.

Serving: engine_commit `64bfacfef4`; binary_sha256 `d0017f79bbcea2cc18e4966afb74f847334c83ac6ac02a455c061d0028243618`; served_model `{"object": "list", "data": [{"id": "Hy4-flash-EXL3-3.5bpw", "object": "model", "created": `; chip `Apple M5 Ultra; 274877906944`; suite_commit `b3b0ef38b8bc`

### suite

| check | passed |
|---|---:|
| mmlu | 48/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 107.8 | 16384 | 721.0 | 0.0 | 6.69 | adversarial-pigeonhole |
| thinking on | 10/10 (100.0%) | 88.6 | 50176 | 447.3 | 1280.7 | 5.05 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 90.2 | 49.8 | 1.81x | 4/4 | 2.56 tok/rnd (36%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: adversarial-pigeonhole); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1280 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 48/57 (84.2%, 57 subj x 1); 0 errors, 0 cut, 61.5 tok/s (43s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 105.6 tok/s (97s) |
| prefill | pass: 4681 tokens 1473.9 tok/s (3.176 s), 18598 tokens 1371.6 tok/s (13.559 s), 37218 tokens 891.8 tok/s (41.735 s) |
| agentic-hermes | pass: right; 8 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21557 tokens; turn1 11727 tok @ 316.8 tok/s (37.021s), warm cache 90.9% (avg ttft 1.43s), 47.1 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | measured: vision skipped: model advertises capabilities.vision = false (text-only) |
| speculative | pass: drafted 90.2 vs plain 49.8 tok/s (1.81x); greedy parity 4/4 exact; engine 2.56 tok/rnd, 36% accept, 28.4 ms/rnd |

## 2026-12-16 00:14: run `20261216-001452-logic`

Plan logic, done; served as `Hy4-flash-EXL3-3.5bpw`.

Serving: engine_commit `3a5ce8fdd5`; binary_sha256 `6d41fd7cb37723ff73d8f26840b899b41d7c3b045c66bd2d15fa8fd8c328ca5f`; served_model `{"object": "list", "data": [{"id": "Hy4-flash-EXL3-3.5bpw", "object": "model", "created": `; chip `Apple M5 Ultra; 274877906944`; suite_commit `b3b0ef38b8bc`

### suite

| check | passed |
|---|---:|
| mmlu | 48/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 81.2 | 16384 | 792.5 | 0.0 | 9.76 | adversarial-pigeonhole |
| thinking on | 10/10 (100.0%) | 69.7 | 50176 | 466.6 | 1332.6 | 6.7 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 70.5 | 37.8 | 1.87x | 4/4 | 2.57 tok/rnd (34%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: adversarial-pigeonhole); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1332 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 48/57 (84.2%, 57 subj x 1); 0 errors, 0 cut, 48.8 tok/s (58s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 84.6 tok/s (128s) |
| prefill | pass: 4701 tokens 1095.3 tok/s (4.292 s), 18603 tokens 1097.8 tok/s (16.946 s), 37203 tokens 724.3 tok/s (51.365 s) |
| agentic-hermes | pass: right; 8 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21587 tokens; turn1 11757 tok @ 254.3 tok/s (46.236s), warm cache 91.0% (avg ttft 1.78s), 58.9 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | measured: vision skipped: model advertises capabilities.vision = false (text-only) |
| speculative | pass: drafted 70.5 vs plain 37.8 tok/s (1.87x); greedy parity 4/4 exact; engine 2.57 tok/rnd, 34% accept, 36.4 ms/rnd |

