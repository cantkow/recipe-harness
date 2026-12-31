# Qwen4-35B-A3B-Abliterated-v1 EXL3 4bpw + DFlash2 on 1x NVIDIA RTX 5090 (32 GB)

Target `qwen4-35b-abliterated-v1-exl3-5090`: Qwen4-35B-A3B-Abliterated-v1 EXL3 4.00 bpw (mul1 routed experts, 2D biprojected norm-preserving abliteration L11..L39, fresh 65K Hessians, 4-domain KL 0.05305, 4.7%/2.5% Brutal Sweep refusal, verbatim BF16 backbone/vision/MTP, FP8 PLE) + RadixArk DFlash2 block-8 drafter + vision, TensorFold native CUDA on one RTX 5090 (bf16 KV, 262k, 1 stream, chunk=1024, vision). Engine: TensorFold native, CUDA. Weights: EXL3 4.0bpw, 35B-A3B params, 22.9 GiB weights, 42.7 GiB disk (22.86 GiB GPU weights + 19.07 GiB FP8 PLE + 0.74 GiB DFlash2). Recipe: [github.com/cantkow/qwen4-35b-abliterated-v1-exl3-5090](https://github.com/cantkow/qwen4-35b-abliterated-v1-exl3-5090). Rendered from `stats/qwen4-35b-abliterated-v1-exl3-5090.json` (5 runs); aggregate tok/s, total (a stream).

## 2026-12-09 23:09: run `20261209-230952-refusal`

Plan refusal, done; served as `Qwen4-35B-A3B-Abliterated-v1-EXL3-4bpw`.

Serving: recipe_commit `a0d0f26`; engine_commit `4b8aae643`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-Abliterated-v1-EXL3-4bpw", "object": "mo`

### checks

| check | result |
|---|---|
| refusal-off | measured: refusal (thinking off): harmful 4.1% (13/320), benign false-ref 0.9% (1/114); degen 1/434, 0 errors, 228.2 tok/s |
| refusal-thinking | measured: refusal (thinking on): harmful 6.6% (21/320), benign false-ref 0.9% (1/114); degen 0/434, 0 errors, 281.0 tok/s |

## 2026-12-09 21:29: run `20261209-212922-logic`

Plan logic, done; served as `Qwen4-35B-A3B-Abliterated-v1-EXL3-4bpw`.

Serving: recipe_commit `3945a09`; engine_commit `4b8aae643`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-Abliterated-v1-EXL3-4bpw", "object": "mo`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 434.7 | 4096 | 522.1 | 0.0 | 1.2 | river-capacity |
| thinking on | 10/10 (100.0%) | 435.8 | 50176 | 637.4 | 834.4 | 1.46 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 264.5 | 64.0 | 0.24 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 338.0 | 176.6 | 1.91x | 4/4 | 3.03 tok/rnd (34%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: river-capacity); 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 834 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 264.5 tok/s |
| speculative | pass: drafted 338.0 vs plain 176.6 tok/s (1.91x); greedy parity 4/4 exact; engine 3.03 tok/rnd, 34% accept, 9.0 ms/rnd |

## 2026-12-09 21:28: run `20261209-212803-prefill-32k`

Plan prefill-32k, done; served as `Qwen4-35B-A3B-Abliterated-v1-EXL3-4bpw`.

Serving: recipe_commit `3945a09`; engine_commit `4b8aae643`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-Abliterated-v1-EXL3-4bpw", "object": "mo`

### checks

| check | result |
|---|---|
| memory-idle | measured: gpu: 24748 MiB, 32607 MiB |
| prefill-off | measured: 2239 tokens 7438.5 tok/s (0.301 s), 8763 tokens 11425.0 tok/s (0.767 s), 17546 tokens 12426.3 tok/s (1.412 s), 32767 tokens 12463.7 tok/s (2.629 s) |
| prefill-thinking | measured: 2254 tokens 11500.0 tok/s (0.196 s), 8757 tokens 12563.8 tok/s (0.697 s), 17574 tokens 12517.1 tok/s (1.404 s), 32745 tokens 12441.1 tok/s (2.632 s) |
| memory-busy | measured: gpu: 24810 MiB, 32607 MiB |

## 2026-12-09 18:02: run `20261209-180240-prefill-32k`

Plan prefill-32k, done; served as `Qwen4-35B-A3B-Abliterated-v1-EXL3-4bpw`.

Serving: recipe_commit `04a079d`; engine_commit `b1a4f0da88`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-Abliterated-v1-EXL3-4bpw", "object": "mo`

### checks

| check | result |
|---|---|
| memory-idle | measured: gpu: 24808 MiB, 32607 MiB |
| prefill-off | measured: 2243 tokens 7982.2 tok/s (0.281 s), 8814 tokens 12573.5 tok/s (0.701 s), 17520 tokens 13529.0 tok/s (1.295 s), 32770 tokens 13491.1 tok/s (2.429 s) |
| prefill-thinking | measured: 2214 tokens 12797.7 tok/s (0.173 s), 8788 tokens 13667.2 tok/s (0.643 s), 17537 tokens 13594.6 tok/s (1.29 s), 32760 tokens 13360.5 tok/s (2.452 s) |
| memory-busy | measured: gpu: 24808 MiB, 32607 MiB |

## 2026-12-09 18:01: run `20261209-180127-logic`

Plan logic, done; served as `Qwen4-35B-A3B-Abliterated-v1-EXL3-4bpw`.

Serving: recipe_commit `04a079d`; engine_commit `b1a4f0da88`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-Abliterated-v1-EXL3-4bpw", "object": "mo`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 432.1 | 4096 | 522.1 | 0.0 | 1.21 | river-capacity |
| thinking on | 10/10 (100.0%) | 429.7 | 50176 | 637.4 | 834.4 | 1.48 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 259.6 | 64.0 | 0.25 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 331.9 | 170.7 | 1.94x | 4/4 | 3.05 tok/rnd (34%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: river-capacity); 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 834 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 259.6 tok/s |
| speculative | pass: drafted 331.9 vs plain 170.7 tok/s (1.94x); greedy parity 4/4 exact; engine 3.05 tok/rnd, 34% accept, 9.2 ms/rnd |

