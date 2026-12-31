# Qwen4-35B-A3B FITQ 2.0 (4.0 bpw fq4) on 1x Apple M5 Ultra (256 GB unified), macOS

Target `qwen4-35b-a3b-fitq2-4bpw-m5`: Qwen/Qwen4-35B-A3B FITQ 2.0 fq4 4.00 bpw (20,480 fq4 routed experts with Empirical Bayes shrunk causal Hessians, verbatim BF16 dense/attention/shared/lm_head/MTP/vision, verbatim host-mmap'd BF16 PLE; 61.03 GiB on disk, 19.68 GiB active GPU weights), TensorFold native Metal 4 NAX (TF_QWEN4_NAX_KERNELS=1, TF_QWEN4_Q8_BACKBONE=1) on one Apple M5 Ultra (64K BF16 KV, 1 stream, vision, thinking). Engine: TensorFold native, Metal 4 NAX (FITQ 2.0). Weights: FITQ 2.0 4.0bpw (fq4), 35B-A3B params, 19.7 GiB weights, 61.0 GiB disk (19.68 GiB active GPU weights + 41.3 GiB mmap'd BF16 PLE). Rendered from `stats/qwen4-35b-a3b-fitq2-4bpw-m5.json` (2 runs); aggregate tok/s, total (a stream).

## 2026-12-23 00:33: run `20261223-003351-logic`

Plan logic, done; served as `Qwen4-35B-A3B-FITQ2-4bpw`.

Serving: engine_commit `30e0724896`; binary_sha256 `d1cff898e771ac93c71ed8f3b2acb3b561e7e3456a32c008f5fa3a9768429017`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-FITQ2-4bpw", "object": "model", "created`; chip `Apple M5 Ultra; 274877906944`

### suite

| check | passed |
|---|---:|
| mmlu | 51/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 111.5 | 16384 | 586.7 | 0.0 | 5.26 | - |
| thinking on | 10/10 (100.0%) | 114.3 | 50176 | 571.8 | 599.3 | 5.0 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 56.3 | 51.5 | 0.91 | - |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 599 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 51/57 (89.5%, 57 subj x 1); 0 errors, 0 cut, 98.9 tok/s (118s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 95.5 tok/s (102s) |
| prefill | pass: 4411 tokens 4609.2 tok/s (0.957 s), 17477 tokens 6982.4 tok/s (2.503 s), 35029 tokens 7668.3 tok/s (4.568 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 23560 tokens; turn1 13043 tok @ 5877.9 tok/s (2.219s), warm cache 88.7% (avg ttft 0.76s), 7.1 s |
| structured | pass: 18/18 obey; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 56.3 tok/s |

## 2026-12-22 19:37: run `20261222-193710-logic`

Plan logic, done; served as `Qwen4-35B-A3B-FITQ2-4bpw`.

Serving: engine_commit `d43006806a`; binary_sha256 `803b6aa19085a8762b36f23878f97b241b2ba3dd2f0ba8639ebe9064c406cf90`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-FITQ2-4bpw", "object": "model", "created`; chip `Apple M5 Ultra; 274877906944`

### suite

| check | passed |
|---|---:|
| mmlu | 48/57 |
| gsm8k | 48/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 27.7 | 16384 | 525.0 | 0.0 | 18.98 | - |
| thinking on | 10/10 (100.0%) | 27.1 | 50176 | 579.7 | 625.5 | 21.41 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 14.5 | 51.8 | 3.58 | - |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 625 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 48/57 (84.2%, 57 subj x 1); 0 errors, 0 cut, 24.8 tok/s (458s) |
| gsm8k | measured: gsm8k (thinking off): 48/50 (96.0%); 0 errors, 0 cut, 25.3 tok/s (360s) |
| prefill | pass: 4405 tokens 153.3 tok/s (28.742 s), 17495 tokens 153.9 tok/s (113.7 s), 35061 tokens 153.4 tok/s (228.529 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 23488 tokens; turn1 13036 tok @ 139.9 tok/s (93.204s), warm cache 88.7% (avg ttft 17.07s), 191.9 s |
| structured | pass: 18/18 obey; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 14.5 tok/s |

