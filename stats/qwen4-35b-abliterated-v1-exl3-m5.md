# Qwen4-35B-A3B-Abliterated-v1 EXL3 4bpw + DFlash2, 1M on 1x Apple M5 Ultra (256 GB unified), macOS

Target `qwen4-35b-abliterated-v1-exl3-m5`: Qwen4-35B-A3B-Abliterated-v1 EXL3 4.00 bpw (mul1 routed experts, 2D biprojected norm-preserving abliteration L11..L39, fresh 65K Hessians, 4-domain KL 0.05305, 4.7%/2.5% Brutal Sweep refusal, verbatim BF16 backbone/vision/MTP, FP8 PLE) + RadixArk DFlash2 block-8 drafter (OTF Q8) + vision, TensorFold native Metal 4 NAX (d9e384fb6e, gu_fused + TF_QWEN4_Q8_BACKBONE=1) on one Apple M5 Ultra (1M native BF16 KV, 2 streams, 16 GiB cache, vision). Engine: TensorFold native, Metal 4 NAX. Weights: EXL3 4.0bpw, 35B-A3B params, 22.9 GiB weights, 42.7 GiB disk (22.86 GiB GPU weights + 19.07 GiB FP8 PLE + 0.74 GiB DFlash2). Recipe: [github.com/cantkow/qwen4-35b-abliterated-v1-exl3-metal](https://github.com/cantkow/qwen4-35b-abliterated-v1-exl3-metal). Rendered from `stats/qwen4-35b-abliterated-v1-exl3-m5.json` (4 runs); aggregate tok/s, total (a stream).

## 2026-12-09 14:15: run `20261209-081554-prefill`

Plan prefill, done; served as `Qwen4-35B-A3B-Abliterated-v1-EXL3-4bpw`.

Serving: engine_commit `d9e384fb6e`; binary_sha256 `ded876b93d9a918c766e94b81015df6f6fae598f45f1458c4af890fe907c1264`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-Abliterated-v1-EXL3-4bpw", "object": "mo`; chip `Apple M5 Ultra; 274877906944`; suite_commit `b3b0ef38b8bc`

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 49%; total = 38912.00M  u |
| prefill-off | measured: 2230 tokens 8109.1 tok/s (0.275 s), 8810 tokens 8792.4 tok/s (1.002 s), 35051 tokens 10083.7 tok/s (3.476 s), 139859 tokens 9879.1 tok/s (14.157 s) |
| prefill-thinking | measured: 2226 tokens 5047.6 tok/s (0.441 s), 8805 tokens 8957.3 tok/s (0.983 s), 34979 tokens 9945.7 tok/s (3.517 s), 139959 tokens 9963.6 tok/s (14.047 s) |
| memory-busy | measured: mac: System-wide memory free percentage: 48%; total = 38912.00M  u |

## 2026-12-09 14:13: run `20261209-081358-quick`

Plan quick, done; served as `Qwen4-35B-A3B-Abliterated-v1-EXL3-4bpw`.

Serving: engine_commit `d9e384fb6e`; binary_sha256 `ded876b93d9a918c766e94b81015df6f6fae598f45f1458c4af890fe907c1264`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-Abliterated-v1-EXL3-4bpw", "object": "mo`; chip `Apple M5 Ultra; 274877906944`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 234.8 (234.8) | 383.2 (383.2) | 307.9 (307.9) | 330.7 (330.7) | 0.16-0.18 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 3.587 | 4.921 | 52% | 11.42 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 234.8 (234.8) | 384.5 (384.5) | 307.3 (307.3) | 331.6 (331.6) | 0.15-0.19 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 3.587 | 4.921 | 52% | 11.41 | 1 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 176.7 | 4096 | 542.5 | 0.0 | 3.07 | - |
| thinking on | 10/10 (100.0%) | 190.4 | 50176 | 596.4 | 700.1 | 3.13 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 139.9 | 52.7 | 0.38 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 288.8 | 154.8 | 1.87x | 4/4 | 1.09 tok/rnd (53%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 93%; total = 38912.00M  u |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 700 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 139.9 tok/s |
| speculative | pass: drafted 288.8 vs plain 154.8 tok/s (1.87x); greedy parity 4/4 exact; engine 1.09 tok/rnd, 53% accept, 3.8 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 5651 prompt tokens (cached 4995) against 5650; cached 5639 of 5650; ttft resumed 0.158s, cold 0.292s |
| urls | pass: public 200; loopback 400; http 400 |

## 2026-12-09 13:50: run `20261209-075005-prefill`

Plan prefill, done; served as `Qwen4-35B-A3B-Abliterated-v1-EXL3-4bpw`.

Serving: engine_commit `d9e384fb6e`; binary_sha256 `ded876b93d9a918c766e94b81015df6f6fae598f45f1458c4af890fe907c1264`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-Abliterated-v1-EXL3-4bpw", "object": "mo`; chip `Apple M5 Ultra; 274877906944`; suite_commit `b3b0ef38b8bc`

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 68%; total = 38912.00M  u |
| prefill-off | measured: 2246 tokens 7198.7 tok/s (0.312 s), 8779 tokens 8779.0 tok/s (1.0 s), 34983 tokens 10026.7 tok/s (3.489 s), 140035 tokens 9991.8 tok/s (14.015 s) |
| prefill-thinking | measured: 2231 tokens 6029.7 tok/s (0.37 s), 8820 tokens 9545.5 tok/s (0.924 s), 35005 tokens 10175.9 tok/s (3.44 s), 139958 tokens 9933.8 tok/s (14.089 s) |
| memory-busy | measured: mac: System-wide memory free percentage: 65%; total = 38912.00M  u |

## 2026-12-09 13:47: run `20261209-074754-quick`

Plan quick, done; served as `Qwen4-35B-A3B-Abliterated-v1-EXL3-4bpw`.

Serving: engine_commit `d9e384fb6e`; binary_sha256 `ded876b93d9a918c766e94b81015df6f6fae598f45f1458c4af890fe907c1264`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-Abliterated-v1-EXL3-4bpw", "object": "mo`; chip `Apple M5 Ultra; 274877906944`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 217.4 (217.4) | 342.2 (342.2) | 281.2 (281.2) | 336.9 (336.9) | 0.10-0.11 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 4.018 | 4.945 | 61% | 13.65 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 241.1 (241.1) | 372.6 (372.6) | 304.3 (304.3) | 373.4 (373.4) | 0.09-0.11 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 4.018 | 4.782 | 63% | 12.45 | 1 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 132.6 | 4096 | 622.5 | 0.0 | 4.69 | river-capacity |
| thinking on | 10/10 (100.0%) | 159.8 | 50176 | 596.4 | 700.1 | 3.73 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 129.3 | 52.7 | 0.41 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 225.3 | 155.1 | 1.45x | 4/4 | 1.09 tok/rnd (49%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 93%; total = 38912.00M  u |
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: river-capacity); 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 700 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 129.3 tok/s |
| speculative | pass: drafted 225.3 vs plain 155.1 tok/s (1.45x); greedy parity 4/4 exact; engine 1.09 tok/rnd, 49% accept, 4.8 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 5651 prompt tokens (cached 4995) against 5650; cached 5639 of 5650; ttft resumed 0.1s, cold 0.251s |
| urls | pass: public 200; loopback 400; http 400 |

