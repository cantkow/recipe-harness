# Qwen4-35B-A3B-OBLITERATED EXL3 3.5bpw + DFlash2 on 1x NVIDIA RTX 5090 (32 GB)

Target `qwen4-35b-obliterated-exl3-3p5bpw-5090`: Qwen4-35B-A3B-OBLITERATED EXL3 3.50 bpw (mixed 3/4 bpw mcg routed experts via TensorFold CUDA quantizer, BF16 backbone/MTP/vision, FP8 PLE) + RadixArk DFlash2 block-8 drafter + 262k BF16 KV + 1.2 GiB VRAM prompt cache on one RTX 5090. Engine: TensorFold native, CUDA. Weights: EXL3 3.5bpw, 35B-A3B params, 20.1 GiB weights, 39.9 GiB disk (EXL3 3.5bpw GPU weights + 19.07 GiB FP8 PLE + 0.74 GiB DFlash2). Recipe: [github.com/cantkow/qwen4-35b-obliterated-exl3-5090](https://github.com/cantkow/qwen4-35b-obliterated-exl3-5090). Rendered from `stats/qwen4-35b-obliterated-exl3-3p5bpw-5090.json` (1 runs); aggregate tok/s, total (a stream).

## 2026-12-15 21:05: run `20261215-210547-logic`

Plan logic, done; served as `Qwen4-35B-A3B-OBLITERATED-EXL3-3.5bpw`.

Serving: recipe_commit `9e4d241`; engine_commit `ba3d9f987`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-OBLITERATED-EXL3-3.5bpw", "object": "mod`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 349.3 | 4096 | 442.0 | 0.0 | 1.27 | - |
| thinking on | 10/10 (100.0%) | 151.7 | 50176 | 533.2 | 642.3 | 3.52 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 259.3 | 53.3 | 0.21 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 326.6 | 171.1 | 1.91x | 4/4 | 2.92 tok/rnd (36%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 642 chars), 0 leaks |
| prefill | pass: 4457 tokens 3071.7 tok/s (1.451 s), 17505 tokens 6556.2 tok/s (2.67 s), 34955 tokens 10719.1 tok/s (3.261 s) |
| agentic-hermes | pass: right; 7 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 23545 tokens; turn1 13046 tok @ 3546.1 tok/s (3.679s), warm cache 88.5% (avg ttft 1.13s), 11.5 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 259.3 tok/s |
| speculative | pass: drafted 326.6 vs plain 171.1 tok/s (1.91x); greedy parity 4/4 exact; engine 2.92 tok/rnd, 36% accept, 8.9 ms/rnd |

