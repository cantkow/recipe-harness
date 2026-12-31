# Qwen4-35B-A3B FITQ 2.0 (3.0 bpw mixed) on 1x Apple M5 Ultra (256 GB unified), macOS

Target `qwen4-35b-a3b-fitq2-3bpw-mixed-m5`: Qwen/Qwen4-35B-A3B FITQ 2.0 3.00 bpw mixed (20,480 Hessian-allocated fq2..fq4 routed experts + fq6 dense/attention/shared/lm_head, verbatim BF16 vision/MTP and host-mmap'd BF16 PLE; 55.06 GiB on disk, 13.72 GiB active GPU weights), TensorFold native Metal 4 NAX (TF_QWEN4_NAX_KERNELS=1, TF_QWEN4_Q8_BACKBONE=1) on one Apple M5 Ultra (64K BF16 KV, 1 stream, vision, thinking). Engine: TensorFold native, Metal 4 NAX (FITQ 2.0). Weights: FITQ 2.0 3.0bpw mixed, 35B-A3B params, 13.7 GiB weights, 55.1 GiB disk (13.72 GiB active GPU weights + 41.3 GiB mmap'd BF16 PLE). Rendered from `stats/qwen4-35b-a3b-fitq2-3bpw-mixed-m5.json` (2 runs); aggregate tok/s, total (a stream).

## 2026-12-23 00:41: run `20261223-004130-logic`

Plan logic, done; served as `Qwen4-35B-A3B-FITQ2-3bpw-mixed`.

Serving: engine_commit `30e0724896`; binary_sha256 `d1cff898e771ac93c71ed8f3b2acb3b561e7e3456a32c008f5fa3a9768429017`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-FITQ2-3bpw-mixed", "object": "model", "c`; chip `Apple M5 Ultra; 274877906944`

### suite

| check | passed |
|---|---:|
| mmlu | 49/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 94.4 | 16384 | 489.9 | 0.0 | 5.19 | - |
| thinking on | 10/10 (100.0%) | 86.9 | 50176 | 641.7 | 931.6 | 7.38 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 54.0 | 64.2 | 1.19 | - |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 931 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 49/57 (86.0%, 57 subj x 1); 0 errors, 0 cut, 79.2 tok/s (140s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 85.0 tok/s (124s) |
| prefill | pass: 4406 tokens 6737.0 tok/s (0.654 s), 17498 tokens 7033.0 tok/s (2.488 s), 35012 tokens 7113.4 tok/s (4.922 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 23492 tokens; turn1 13040 tok @ 4612.7 tok/s (2.827s), warm cache 88.7% (avg ttft 0.82s), 9.9 s |
| structured | pass: 18/18 obey; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 54.0 tok/s |

## 2026-12-22 20:36: run `20261222-203626-logic`

Plan logic, running; served as `Qwen4-35B-A3B-FITQ2-3bpw-mixed`.

Serving: engine_commit `9c7a328c09`; binary_sha256 `665bbd28f741b19deb7910f4b8af1467fb1b19ab3d67fcf6eadf870d42bce41f`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-FITQ2-3bpw-mixed", "object": "model", "c`; chip `Apple M5 Ultra; 274877906944`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 9.1 | 16384 | 515.2 | 0.0 | 56.46 | - |
| thinking on | 9/10 (90.0%) | 10.4 | 50176 | 577.3 | 802.7 | 55.74 | adversarial-pigeonhole |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | FAIL: logic (thinking on): 9/10 right (missed: adversarial-pigeonhole); 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 802 chars), 0 leaks |

