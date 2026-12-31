# DeepSeek-V4.1-Flash-1017 EXL3 2.9bpw on 2x NVIDIA DGX Spark (GB10, 128 GB unified each), TP=2 over RoCE

Target `dsv41-1017-gb10-native-vision8`: DeepSeek-V4.1-Flash-1017 EXL3 2.9 bpw (EAQ v1) on latest native TensorFold (main e31eeb976 + CUDA vision, video_url, libtfgrammar, sm_121 x3gm v3), TP=2 on two DGX Sparks, 8 slots, 1M context and pool. Engine: TensorFold native (Zig, CUDA): main e31eeb976 + CUDA vision tower, video_url (libtfvideo), libtfgrammar, DSpark drafts, 8 slots. Weights: EXL3 2.9bpw, 763B params, 196.3 GiB weights, 385.2 GiB disk (196.34 GiB EXL3 2.9bpw + 188.83 GiB Engram). Recipe: [github.com/cantkow/deepseek-v41-flash-1017-2x-dgx-sparks](https://github.com/cantkow/deepseek-v41-flash-1017-2x-dgx-sparks). Rendered from `stats/dsv41-1017-gb10-native-vision8.json` (8 runs); aggregate tok/s, total (a stream).

## 2026-12-07 08:00: run `20261207-020034-logic`

Plan logic, done; served as `DeepSeek-V4.1-Flash-TF`.

Serving: image `080df92c41fa7e75`; engine_commit `e31eeb976`; pack `6c4679e6407806ab`; suite_commit `b3b0ef38b8bc`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 73.5 | 4096 | 574.3 | 0.0 | 7.81 | - |
| thinking on | 10/10 (100.0%) | 66.2 | 50176 | 703.1 | 2142.3 | 10.63 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 41.5 | 45.0 | 1.09 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 74.3 | 46.5 | 1.60x | 4/4 | 1.58 tok/rnd (67%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2142 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 41.5 tok/s |
| speculative | pass: drafted 74.3 vs plain 46.5 tok/s (1.60x); greedy parity 4/4 exact; engine 1.58 tok/rnd, 67% accept, 21.3 ms/rnd |

## 2026-12-07 07:55: run `20261207-015516-dsv41-speed8`

Plan dsv41-speed8, done; served as `DeepSeek-V4.1-Flash-TF`.

Serving: image `080df92c41fa7e75`; engine_commit `e31eeb976`; pack `6c4679e6407806ab`; suite_commit `b3b0ef38b8bc`

### ruler-streams

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 58.5 (58.5) | 89.9 (89.9) | 66.3 (66.3) | 71.4 (71.4) | 0.19-0.26 s |
| 2 | 87.6 (43.8) | 128.0 (64.0) | 91.3 (45.7) | 153.9 (77.0) | 0.35-0.48 s |
| 4 | 120.3 (30.2) | 163.2 (40.8) | 121.1 (29.4) | 193.7 (46.5) | 0.68-0.92 s |
| 8 | 149.4 (18.8) | 208.6 (25.9) | 146.6 (17.8) | 206.8 (24.3) | 1.38-1.86 s |

Engine rounds (ruler-streams):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.487 | 2.347 | 64% | 34.77 | 12 |
| 2 | 2.72 | 2.578 | 67% | 47.22 | 25 |
| 4 | 2.784 | 2.665 | 67% | 75.82 | 49 |
| 8 | 2.644 | 2.532 | 65% | 121.72 | 98 |

### checks

| check | result |
|---|---|
| memory-idle | measured: head 6.5 GiB available; worker 7.0 GiB available |

## 2026-12-07 07:48: run `20261207-014826-dsv41-speed8`

Plan dsv41-speed8, done; served as `DeepSeek-V4.1-Flash-TF`.

Serving: image `080df92c41fa7e75`; engine_commit `e31eeb976`; pack `6c4679e6407806ab`; suite_commit `b3b0ef38b8bc`

### ruler-streams

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 48.4 (48.4) | 89.0 (89.0) | 66.1 (66.1) | 69.2 (69.2) | 0.20-0.27 s |
| 2 | 87.4 (43.7) | 125.3 (62.6) | 91.3 (45.6) | 153.6 (76.8) | 0.37-0.50 s |
| 4 | 117.2 (29.4) | 160.8 (40.5) | 115.6 (27.5) | 191.0 (45.8) | 0.59-0.74 s |
| 8 | 146.3 (18.6) | 208.3 (25.9) | 138.3 (16.8) | 206.4 (25.6) | 1.33-1.44 s |

Engine rounds (ruler-streams):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.5 | 2.399 | 63% | 36.66 | 12 |
| 2 | 2.72 | 2.579 | 67% | 47.55 | 25 |
| 4 | 2.782 | 2.664 | 67% | 77.66 | 49 |
| 8 | 2.644 | 2.533 | 65% | 121.89 | 98 |

### checks

| check | result |
|---|---|
| memory-idle | measured: head 6.5 GiB available; worker 7.0 GiB available |

## 2026-12-07 07:43: run `20261207-014338-logic`

Plan logic, done; served as `DeepSeek-V4.1-Flash-TF`.

Serving: image `080df92c41fa7e75`; engine_commit `e31eeb976`; pack `6c4679e6407806ab`; suite_commit `b3b0ef38b8bc`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 74.1 | 4096 | 574.3 | 0.0 | 7.75 | - |
| thinking on | 10/10 (100.0%) | 64.5 | 50176 | 703.1 | 2142.3 | 10.91 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 34.8 | 45.0 | 1.29 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 72.5 | 46.1 | 1.57x | 4/4 | 1.56 tok/rnd (67%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2142 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 34.8 tok/s |
| speculative | pass: drafted 72.5 vs plain 46.1 tok/s (1.57x); greedy parity 4/4 exact; engine 1.56 tok/rnd, 67% accept, 21.5 ms/rnd |

## 2026-12-07 06:44: run `20261207-004438-dsv41-speed8`

Plan dsv41-speed8, done; served as `DeepSeek-V4.1-Flash-TF`.

Serving: image `23bd681427726040`; engine_commit `e31eeb976`; pack `6c4679e6407806ab`; suite_commit `b3b0ef38b8bc`

### ruler-streams

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 48.9 (48.9) | 73.7 (73.7) | 62.0 (62.0) | 59.7 (59.7) | 0.19-0.31 s |
| 2 | 74.5 (37.3) | 108.3 (54.2) | 78.9 (39.4) | 118.6 (59.3) | 0.35-0.50 s |
| 4 | 93.1 (23.3) | 122.4 (30.7) | 106.2 (26.2) | 151.4 (37.8) | 0.65-0.94 s |
| 8 | 117.0 (15.0) | 143.1 (17.7) | 128.0 (16.2) | 153.0 (18.6) | 1.38-1.84 s |

Engine rounds (ruler-streams):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.46 | 2.241 | 66% | 40.29 | 12 |
| 2 | 2.669 | 2.457 | 68% | 56.13 | 25 |
| 4 | 2.772 | 2.545 | 70% | 94.0 | 51 |
| 8 | 2.599 | 2.397 | 67% | 154.13 | 100 |

### checks

| check | result |
|---|---|
| memory-idle | measured: head 6.5 GiB available; worker 6.5 GiB available |

## 2026-12-07 06:38: run `20261207-003805-dsv41-speed8`

Plan dsv41-speed8, done; served as `DeepSeek-V4.1-Flash-TF`.

Serving: image `23bd681427726040`; engine_commit `e31eeb976`; pack `6c4679e6407806ab`; suite_commit `b3b0ef38b8bc`

### ruler-streams

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 55.0 (55.0) | 81.8 (81.8) | 62.5 (62.5) | 67.0 (67.0) | 0.20-0.26 s |
| 2 | 83.0 (41.5) | 119.4 (59.7) | 86.6 (43.3) | 131.8 (65.9) | 0.37-0.49 s |
| 4 | 111.9 (28.1) | 151.1 (37.9) | 55.9 (13.5) | 174.4 (43.3) | 0.68-0.98 s |
| 8 | 123.9 (13.3) | 179.2 (22.4) | 109.3 (13.8) | 157.2 (19.4) | 1.06-1.82 s |

Engine rounds (ruler-streams):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.479 | 2.332 | 64% | 37.24 | 12 |
| 2 | 2.669 | 2.456 | 68% | 50.73 | 25 |
| 4 | 2.722 | 2.495 | 70% | 88.65 | 53 |
| 8 | 2.609 | 2.414 | 67% | 151.33 | 100 |

### checks

| check | result |
|---|---|
| memory-idle | measured: head 6.2 GiB available; worker 6.9 GiB available |

## 2026-12-07 06:32: run `20261207-003255-logic`

Plan logic, done; served as `DeepSeek-V4.1-Flash-TF`.

Serving: image `23bd681427726040`; engine_commit `e31eeb976`; pack `6c4679e6407806ab`; suite_commit `b3b0ef38b8bc`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 71.2 | 4096 | 574.3 | 0.0 | 8.06 | - |
| thinking on | 10/10 (100.0%) | 58.6 | 50176 | 703.1 | 2142.3 | 12.0 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 35.1 | 45.0 | 1.28 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 72.3 | 39.8 | 1.82x | 4/4 | 1.58 tok/rnd (71%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2142 chars), 0 leaks |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 35.1 tok/s |
| speculative | pass: drafted 72.3 vs plain 39.8 tok/s (1.82x); greedy parity 4/4 exact; engine 1.58 tok/rnd, 71% accept, 21.9 ms/rnd |

## 2026-10-18 09:22: run `20261018-092218-dsv41-speed8`

Plan dsv41-speed8, done; served as `DeepSeek-V4.1-Flash-TF`.

Serving: image `7b3d42e0e5865d34`; pack `778baeaf9fbcd351`

### ruler-streams

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 55.4 (55.4) | 103.5 (103.5) | 62.7 (62.7) | 70.9 (70.9) | 0.19-0.26 s |
| 2 | 81.5 (40.7) | 126.2 (63.1) | 89.4 (44.7) | 142.7 (71.4) | 0.30-0.48 s |
| 4 | 108.8 (26.8) | 163.8 (40.3) | 113.7 (28.4) | 180.4 (44.4) | 0.71-0.85 s |
| 8 | 134.8 (16.7) | 202.7 (25.4) | 143.6 (17.4) | 203.3 (24.8) | 1.35-1.84 s |

### checks

| check | result |
|---|---|
| memory-idle | measured: head 6.3 GiB available |

