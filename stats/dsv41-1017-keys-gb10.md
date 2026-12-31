# DeepSeek-V4.1-Flash-1017 Keys EXL3 2.9bpw on 2x NVIDIA DGX Spark (GB10, 128 GB unified each), TP=2 over dual-rail RoCE (MTU 4096)

Target `dsv41-1017-keys-gb10`: DeepSeek-V4.1-Flash-1017 EXL3 2.9 bpw + zero-copy Keys L10-35 wo_b EXL3 overlay on native TensorFold (main e31eeb976 + 7 sm_121 patches, CUDA vision, video_url, libtfgrammar), TP=2 over dual-rail MTU-4096 RoCE, 8 slots, 1M context and pool. Engine: TensorFold native (Zig, CUDA): main e31eeb976 + 7 sm_121 patches, KEYS_OVERLAY=1, CUDA vision, video_url, libtfgrammar, DSpark drafts, 8 slots. Weights: EXL3 2.9bpw + Keys overlay, 763B params, 199.3 GiB weights, 388.2 GiB disk (196.34 GiB EXL3 2.9bpw + 3.05 GiB Keys overlay + 188.83 GiB Engram). Recipe: [github.com/cantkow/deepseek-v41-flash-1017-2x-dgx-sparks](https://github.com/cantkow/deepseek-v41-flash-1017-2x-dgx-sparks). Rendered from `stats/dsv41-1017-keys-gb10.json` (2 runs); aggregate tok/s, total (a stream).

## 2026-12-07 16:45: run `20261207-104529-dsv41-speed8`

Plan dsv41-speed8, done; served as `DeepSeek-V4.1-Flash-1017`.

Serving: image `080df92c41fa7e75`; engine_commit `e31eeb976`; pack `1f88888a1d70dd2e`; suite_commit `b3b0ef38b8bc`

### ruler-streams

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 58.0 (58.0) | 94.3 (94.3) | 70.3 (70.3) | 67.1 (67.1) | 0.19-0.25 s |
| 2 | 84.9 (42.4) | 130.8 (65.4) | 101.1 (50.5) | 153.2 (76.6) | 0.34-0.48 s |
| 4 | 113.9 (28.2) | 163.2 (40.8) | 136.2 (33.6) | 193.7 (46.1) | 0.67-0.90 s |
| 8 | 141.5 (17.5) | 209.0 (26.1) | 167.8 (21.0) | 214.6 (24.9) | 1.33-1.74 s |

Engine rounds (ruler-streams):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.589 | 2.695 | 60% | 35.75 | 12 |
| 2 | 2.816 | 2.84 | 64% | 47.95 | 25 |
| 4 | 2.798 | 2.836 | 64% | 75.3 | 49 |
| 8 | 2.68 | 2.708 | 62% | 119.79 | 98 |

### checks

| check | result |
|---|---|
| memory-idle | measured: head 6.4 GiB available; worker 7.8 GiB available |

## 2026-12-07 16:41: run `20261207-104134-logic`

Plan logic, done; served as `DeepSeek-V4.1-Flash-1017`.

Serving: image `080df92c41fa7e75`; engine_commit `e31eeb976`; pack `1f88888a1d70dd2e`; suite_commit `b3b0ef38b8bc`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 76.0 | 4096 | 631.0 | 0.0 | 8.3 | - |
| thinking on | 10/10 (100.0%) | 65.3 | 50176 | 441.5 | 1281.0 | 6.76 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 39.3 | 48.0 | 1.22 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 72.8 | 46.7 | 1.56x | 4/4 | 1.55 tok/rnd (60%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1281 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 39.3 tok/s |
| speculative | pass: drafted 72.8 vs plain 46.7 tok/s (1.56x); greedy parity 4/4 exact; engine 1.55 tok/rnd, 60% accept, 21.4 ms/rnd |

