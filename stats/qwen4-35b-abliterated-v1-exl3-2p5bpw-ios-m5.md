# Qwen4-35B-A3B-Abliterated-v1 EXL3 2.5bpw + Q4 (iOS Pack) on 1x Apple M5 Ultra (256 GB unified), macOS

Target `qwen4-35b-abliterated-v1-exl3-2p5bpw-ios-m5`: Qwen4-35B-A3B-Abliterated-v1 EXL3 2.5 bpw iOS/iPadOS Pack (31.66 GiB: MLX Q4 g64 backbone 1.25 GiB + EXL3 2.5 bpw mul1 routed experts 9.53 GiB + FP8 PLE 19.07 GiB + BF16 vision 0.83 GiB), TensorFold native Metal 4 NAX (8957066113: fused Q4 HC/shared, mixed-format projectPacked, NAX16 + wide dispatch, vectorized 2.5 bpw decode GEMV, 8192-row prefill) on one Apple M5 Ultra (64K BF16 KV, 1 stream, vision). Engine: TensorFold native, Metal 4 NAX. Weights: EXL3 2.5bpw + Q4 (iOS), 35B-A3B params, 11.6 GiB weights, 31.7 GiB disk (11.61 GiB GPU weights (Q4 bb + EXL3 2.5bpw + ViT) + 19.07 GiB FP8 PLE). Recipe: [github.com/cantkow/tensorfold-qwen4-ios](https://github.com/cantkow/tensorfold-qwen4-ios). Rendered from `stats/qwen4-35b-abliterated-v1-exl3-2p5bpw-ios-m5.json` (2 runs); aggregate tok/s, total (a stream).

## 2026-12-09 20:51: run `20261209-145126-prefill-32k`

Plan prefill-32k, done; served as `Qwen4-35B-A3B-Abliterated-v1-EXL3-2p5bpw-iOS`.

Serving: engine_commit `8957066113`; binary_sha256 `de2301dca54c9f5a834d9b76f6b3b89e0f01596897f883d803cfc4626db34a0b`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-Abliterated-v1-EXL3-2p5bpw-iOS", "object`; chip `Apple M5 Ultra; 274877906944`; suite_commit `b3b0ef38b8bc`

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 93%; total = 5120.00M  us |
| prefill-off | measured: 2214 tokens 2430.3 tok/s (0.911 s), 8796 tokens 4151.0 tok/s (2.119 s), 17509 tokens 4338.2 tok/s (4.036 s), 32758 tokens 4409.5 tok/s (7.429 s) |
| prefill-thinking | measured: 2208 tokens 3901.1 tok/s (0.566 s), 8754 tokens 4226.9 tok/s (2.071 s), 17526 tokens 4344.6 tok/s (4.034 s), 32872 tokens 4402.3 tok/s (7.467 s) |
| memory-busy | measured: mac: System-wide memory free percentage: 75%; total = 5120.00M  us |

## 2026-12-09 20:48: run `20261209-144801-quick`

Plan quick, done; served as `Qwen4-35B-A3B-Abliterated-v1-EXL3-2p5bpw-iOS`.

Serving: engine_commit `8957066113`; binary_sha256 `de2301dca54c9f5a834d9b76f6b3b89e0f01596897f883d803cfc4626db34a0b`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-Abliterated-v1-EXL3-2p5bpw-iOS", "object`; chip `Apple M5 Ultra; 274877906944`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 142.9 (142.9) | 143.4 (143.4) | 142.5 (142.5) | 143.0 (143.0) | 0.12-0.14 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 1.004 | 0.0 |  | 7.03 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 143.3 (143.3) | 143.3 (143.3) | 143.3 (143.3) | 143.1 (143.1) | 0.12-0.14 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 1.004 | 0.0 |  | 7.01 | 1 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 119.7 | 4096 | 551.4 | 0.0 | 4.61 | adversarial-pigeonhole |
| thinking on | 9/10 (90.0%) | 125.2 | 50176 | 648.7 | 897.5 | 5.18 | state-tracking |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 91.0 | 72.7 | 0.8 | - |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 93%; total = 5120.00M  us |
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: adversarial-pigeonhole); 0 errors, 0 cut at 4096 tok |
| logic-thinking | FAIL: logic (thinking on): 9/10 right (missed: state-tracking); 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 897 chars), 0 leaks |
| structured | pass: 18/18 obey; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 91.0 tok/s |
| sampling | pass: 9/9 seeded replies equal on repeat; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 5651 prompt tokens (cached 4995) against 5650; cached 5573 of 5650; ttft resumed 0.132s, cold 0.331s |
| urls | pass: public 200; loopback 400; http 400 |

