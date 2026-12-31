# Qwen4-35B-A3B FITQ 2.0 (3.0 bpw mixed) on 1x NVIDIA RTX 5090 (32 GB)

Target `qwen4-35b-a3b-fitq2-3bpw-mixed-5090`: Qwen/Qwen4-35B-A3B FITQ 2.0 3.00 bpw mixed (20,480 Hessian-allocated fq2..fq4 routed experts + fq6 dense/attention/shared/lm_head, verbatim BF16 vision/MTP and host-mmap'd BF16 PLE; 55.06 GiB on disk), TensorFold native CUDA FITQ 2.0 on one RTX 5090 (64K BF16 KV, 1 stream, vision, thinking). Engine: TensorFold native, CUDA (FITQ 2.0). Weights: FITQ 2.0 3.0bpw mixed, 35B-A3B params, 13.7 GiB weights, 55.1 GiB disk (13.72 GiB active GPU weights + 41.3 GiB mmap'd BF16 PLE). Rendered from `stats/qwen4-35b-a3b-fitq2-3bpw-mixed-5090.json` (1 runs); aggregate tok/s, total (a stream).

## 2026-12-23 00:49: run `20261223-004902-logic`

Plan logic, done; served as `Qwen4-35B-A3B-FITQ2-3bpw-mixed`.

Serving: engine_commit `30e0724896`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-FITQ2-3bpw-mixed", "object": "model", "c`

### suite

| check | passed |
|---|---:|
| mmlu | 50/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 218.8 | 16384 | 451.3 | 0.0 | 2.06 | - |
| thinking on | 10/10 (100.0%) | 215.5 | 50176 | 594.2 | 690.3 | 2.76 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 157.2 | 53.7 | 0.34 | - |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 690 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 50/57 (87.7%, 57 subj x 1); 0 errors, 0 cut, 213.1 tok/s (48s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 215.8 tok/s (44s) |
| prefill | pass: 4426 tokens 13291.3 tok/s (0.333 s), 17544 tokens 14345.1 tok/s (1.223 s), 35098 tokens 13391.1 tok/s (2.621 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 23483 tokens; turn1 13031 tok @ 9805.1 tok/s (1.329s), warm cache 88.7% (avg ttft 0.27s), 3.4 s |
| structured | pass: 18/18 obey; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 157.2 tok/s |

