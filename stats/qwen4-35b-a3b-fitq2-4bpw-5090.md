# Qwen4-35B-A3B FITQ 2.0 (4.0 bpw fq4) on 1x NVIDIA RTX 5090 (32 GB)

Target `qwen4-35b-a3b-fitq2-4bpw-5090`: Qwen/Qwen4-35B-A3B FITQ 2.0 fq4 4.00 bpw (20,480 fq4 routed experts with Empirical Bayes shrunk causal Hessians, verbatim BF16 dense/attention/shared/lm_head/MTP/vision, verbatim host-mmap'd BF16 PLE; 61.03 GiB on disk), TensorFold native CUDA FITQ 2.0 on one RTX 5090 (64K BF16 KV, 1 stream, vision, thinking). Engine: TensorFold native, CUDA (FITQ 2.0). Weights: FITQ 2.0 4.0bpw (fq4), 35B-A3B params, 19.7 GiB weights, 61.0 GiB disk (19.68 GiB active GPU weights + 41.3 GiB mmap'd BF16 PLE). Rendered from `stats/qwen4-35b-a3b-fitq2-4bpw-5090.json` (1 runs); aggregate tok/s, total (a stream).

## 2026-12-23 00:44: run `20261223-004414-logic`

Plan logic, done; served as `Qwen4-35B-A3B-FITQ2-4bpw`.

Serving: engine_commit `30e0724896`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-FITQ2-4bpw", "object": "model", "created`

### suite

| check | passed |
|---|---:|
| mmlu | 50/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 169.8 | 16384 | 539.0 | 0.0 | 3.17 | - |
| thinking on | 10/10 (100.0%) | 165.3 | 50176 | 573.8 | 605.4 | 3.47 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 126.3 | 53.7 | 0.43 | - |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 605 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 50/57 (87.7%, 57 subj x 1); 0 errors, 0 cut, 164.3 tok/s (65s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 165.4 tok/s (58s) |
| prefill | pass: 4423 tokens 10456.3 tok/s (0.423 s), 17539 tokens 12247.9 tok/s (1.432 s), 35027 tokens 12872.8 tok/s (2.721 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 23524 tokens; turn1 13072 tok @ 9090.4 tok/s (1.438s), warm cache 88.8% (avg ttft 0.31s), 4.9 s |
| structured | pass: 18/18 obey; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 126.3 tok/s |

