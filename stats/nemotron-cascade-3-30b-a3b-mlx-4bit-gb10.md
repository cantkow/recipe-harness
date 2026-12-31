# NVIDIA Nemotron-Labs-Cascade-3-30B-A3B (MLX 4-bit g64) on 1x NVIDIA DGX Spark (GB10, sm_121, 128 GB unified), Linux aarch64

Target `nemotron-cascade-3-30b-a3b-mlx-4bit-gb10`: NVIDIA Nemotron-Labs-Cascade-3-30B-A3B (MLX affine 4-bit g64 from canonical BF16, 1M context, 2 streams, thinking default, tools, xgrammar structured output) on TensorFold native CUDA (1x NVIDIA DGX Spark GB10). Engine: TensorFold native, CUDA (nemotron_h MLX 4-bit g64, origin/main 0659703654). Weights: MLX 4-bit (g64), 31.6B-A3B params, 16.6 GiB weights, 16.6 GiB disk. Recipe: [github.com/cantkow/nemotron-cascade-3-30b-a3b-mlx](https://github.com/cantkow/nemotron-cascade-3-30b-a3b-mlx). Rendered from `stats/nemotron-cascade-3-30b-a3b-mlx-4bit-gb10.json` (1 runs); aggregate tok/s, total (a stream).

## 2026-12-21 05:53: run `20261221-055301-logic`

Plan logic, done; served as `Nemotron-Labs-Cascade-3-30B-A3B`.

Serving: engine_commit `0659703654`; binary_sha256 `9e3528ea57d705b7ed138ae7c3bbb8cfee192b9b51e2875bff0b3b4c23bfd5b0`; served_model `{"object": "list", "data": [{"id": "Nemotron-Labs-Cascade-3-30B-A3B", "object": "model", "`; gpu `NVIDIA GB10, 12.1, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 34/57 |
| gsm8k | 46/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 7/10 (70.0%) | 91.1 | 16384 | 2014.7 | 0.0 | 22.1 | river-capacity, adversarial-pigeonhole, modular-crt |
| thinking on | 10/10 (100.0%) | 69.7 | 50176 | 2929.5 | 8721.0 | 42.01 | - |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 7/10 right (missed: river-capacity, adversarial-pigeonhole, modular-crt); 0 errors, 1 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 8721 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 34/57 (59.6%, 57 subj x 1); 0 errors, 1 cut, 64.9 tok/s (69s) |
| gsm8k | measured: gsm8k (thinking off): 46/50 (92.0%); 0 errors, 0 cut, 67.2 tok/s (73s) |
| prefill | pass: 4137 tokens 6587.6 tok/s (0.628 s), 16425 tokens 6572.6 tok/s (2.499 s), 32807 tokens 5999.8 tok/s (5.468 s) |
| agentic-hermes | pass: right; 7 replies, 4/4 trail modules read, 1 repeat reads, longest identical run 1, peak prompt 26007 tokens; turn1 13293 tok @ 6390.9 tok/s (2.08s), warm cache 89.2% (avg ttft 0.49s), 10.0 s |
| structured | pass: 18/18 obey; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |

