# Cyber-Frost-35B-NVFP4 (Qwen4-35B-A3B) + MTP on 1x NVIDIA RTX 5090 (32 GB)

Target `cyber-frost-35b-nvfp4-5090`: Cyber-Frost-35B-NVFP4 (Blackfrost-AI/Cyber-Frost-35B-NVFP4, Qwen4-35B-A3B DERISKED) + embedded NVFP4-packed MTP + vision, TensorFold native CUDA on one RTX 5090 (bf16 KV, 196k, 1 stream, vision). Engine: TensorFold native, CUDA. Weights: NVFP4 (ModelOpt), 35B-A3B params, 25.3 GiB weights, 44.5 GiB disk (25.33 GiB active GPU weights + 19.07 GiB FP8 PLE in host RAM). Recipe: [github.com/cantkow/cyber-frost-35b-nvfp4-5090](https://github.com/cantkow/cyber-frost-35b-nvfp4-5090). Rendered from `stats/cyber-frost-35b-nvfp4-5090.json` (2 runs); aggregate tok/s, total (a stream).

## 2026-12-05 22:51: run `20261205-165134-logic`

Plan logic, done; served as `Cyber-Frost-35B-NVFP4`.

Serving: served_model `{"object": "list", "data": [{"id": "Cyber-Frost-35B-NVFP4", "object": "model", "created": `

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 286.0 | 4096 | 472.1 | 0.0 | 1.65 | river-capacity |
| thinking on | 10/10 (100.0%) | 280.9 | 50176 | 611.0 | 797.0 | 2.18 | - |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: river-capacity); 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 797 chars), 0 leaks |

## 2026-12-04 16:09: run `20261204-160949-full`

Plan full, done; served as `Cyber-Frost-35B-NVFP4`.

Serving: recipe_commit `bdb3ae0`; engine_commit `8b7bcdd51`; served_model `{"object": "list", "data": [{"id": "Cyber-Frost-35B-NVFP4", "object": "model", "created": `; suite_commit `49a346d8899c`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 273.2 (273.2) | 331.1 (331.1) | 308.3 (308.3) | 303.9 (303.9) | 0.02-0.02 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.378 | 2.159 | 64% | 7.82 | 12 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 274.5 (274.5) | 332.6 (332.6) | 309.0 (309.0) | 300.3 (300.3) | 0.02-0.02 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.228 | 1.911 | 64% | 7.33 | 17 |

### suite

| check | passed |
|---|---:|
| drafts | 12/12 |
| concurrent | 12/12 |
| streaming | 4/4 |
| multiturn | 8/8 |
| stop | 3/3 |
| thinking | 10/10 |
| copy | 2/2 |
| max-tokens | 3/3 |
| tools | 53/60 |
| json | 28/30 |
| ifeval | 117/150 |
| gsm8k | 246/250 |
| mgsm | 215/240 |
| mmlu | 299/342 |
| humaneval | 153/164 |
| repetition | 8/8 |
| long-context | 42/42 |
| vision | 12/12 |
| snapshot | 12/12 |

### checks

| check | result |
|---|---|
| memory-idle | measured: gpu: 25982 MiB, 32607 MiB |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |

