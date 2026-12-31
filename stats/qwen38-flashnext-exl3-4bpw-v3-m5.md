# Qwen3.8-Flash-Next Official (EXL3 4.0 bpw v3) on 1x Apple M5 Ultra (256 GB unified), macOS

Target `qwen38-flashnext-exl3-4bpw-v3-m5`: Qwen3.8-Flash-Next Official EXL3 4.00 bpw v3 (mul1, exact SRAM, per-group-g, intra-tile-weights, block-actorder, Metal 4 NAX, Q8 backbone, DFlash2 drafts, vision, disk-mapped FP8 PLE, 1M context, 1 stream) on one 256 GB Apple M5 Ultra. Engine: TensorFold native, Metal 4 NAX. Weights: EXL3 4.0bpw (v3), 180B params, 71.6 GiB weights, 120.5 GiB disk (71.64 GiB GPU weights + 47.68 GiB mmap'd PLE + 1.12 GiB DFlash2). Recipe: [github.com/cantkow/qwen38-flashnext-exl3-4bpw-m5-ultra](https://github.com/cantkow/qwen38-flashnext-exl3-4bpw-m5-ultra). Rendered from `stats/qwen38-flashnext-exl3-4bpw-v3-m5.json` (10 runs); aggregate tok/s, total (a stream).

## 2026-12-17 08:39: run `20261217-083919-logic`

Plan logic, done; served as `Qwen3.8-Flash-Next-EXL3-4bpw-v3`.

Serving: engine_commit `dc7a409a`; binary_sha256 `9a8fe74f1ba225fcd55e53c9e817c6c66562df4e3377ea80e53d6554ff3779ae`; served_model `{"object": "list", "data": [{"id": "Qwen3.8-Flash-Next-EXL3-4bpw-v3", "object": "model", "`; chip `Apple M5 Ultra; 274877906944`; suite_commit `b3b0ef38b8bc`

### suite

| check | passed |
|---|---:|
| mmlu | 49/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 122.1 | 16384 | 820.1 | 0.0 | 6.72 | - |
| thinking on | 10/10 (100.0%) | 123.9 | 50176 | 539.8 | 1431.9 | 4.36 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 74.6 | 48.5 | 0.65 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 138.5 | 77.0 | 1.80x | 4/4 | 3.38 tok/rnd (59%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1431 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 49/57 (86.0%, 57 subj x 1); 0 errors, 5 cut, 121.5 tok/s (209s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 156.7 tok/s (112s) |
| prefill | pass: 4440 tokens 3259.9 tok/s (1.362 s), 17480 tokens 3078.5 tok/s (5.678 s), 34989 tokens 2969.2 tok/s (11.784 s) |
| agentic-hermes | pass: right; 7 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 23719 tokens; turn1 13156 tok @ 2684.9 tok/s (4.9s), warm cache 90.2% (avg ttft 0.85s), 11.3 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 74.6 tok/s |
| speculative | pass: drafted 138.5 vs plain 77.0 tok/s (1.80x); greedy parity 4/4 exact; engine 3.38 tok/rnd, 59% accept, 24.4 ms/rnd |

## 2026-12-14 23:58: run `20261214-235852-voxel-coral`

Plan voxel-coral, done; served as `Qwen3.8-Flash-Next-EXL3-4bpw-v3`.

Serving: engine_commit `1e41bfb3`; binary_sha256 `657c6504de5c710c172134b52120e4117490bc67c80e64b949458e3b842f1cc7`; served_model `{"object": "list", "data": [{"id": "Qwen3.8-Flash-Next-EXL3-4bpw-v3", "object": "model", "`; chip `Apple M5 Ultra; 274877906944`; suite_commit `b3b0ef38b8bc`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Sunken Coral Metro Station | both | FAIL | 6/6 | 0 | 110 | 122 | 42.5 | 113.9 |

![The Sunken Coral Metro Station](voxel/qwen38-flashnext-exl3-4bpw-v3-m5/sunken-coral-metro.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/qwen38-flashnext-exl3-4bpw-v3-m5/sunken-coral-metro.scene.html) · [local scene html](voxel/qwen38-flashnext-exl3-4bpw-v3-m5/sunken-coral-metro.scene.html) · [turntable / storyboard](voxel/qwen38-flashnext-exl3-4bpw-v3-m5/sunken-coral-metro.turntable.png) · [z-fighting heatmap](voxel/qwen38-flashnext-exl3-4bpw-v3-m5/sunken-coral-metro.zfight-heatmap.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene sunken-coral-metro --open`

### checks

| check | result |
|---|---|
| voxel-sunken-coral-metro | FAIL: 0/2 voxel 'sunken-coral-metro' clean (113.9 tok/s); z-fighting worst=122px, coplanar=110, dup_voxels=0; failed: direct: scene did not expose window.__VOXEL_HARNESS within 18s (exceptions: TypeError: Cannot set properties of undefined (setting 'opacity'); at tick (voxel-sunken-coral-metro.direct.scene.html:369:136); ); thinking: console error: THREE.BufferGeometry.computeBoundingSphere(): Computed radius is NaN. The "position" attribute is likely to have NaN values. BoxGeometry, coplanar z-fighting face pairs (110 = 110 same-normal + 0 doubleside-opposing > 0), visual z-fighting detected during 3D rotation (worst angle 122 px across 4 patches, threshold 32 px) |

## 2026-12-14 23:49: run `20261214-234934-voxel`

Plan voxel, done; served as `Qwen3.8-Flash-Next-EXL3-4bpw-v3`.

Serving: engine_commit `1e41bfb3`; binary_sha256 `657c6504de5c710c172134b52120e4117490bc67c80e64b949458e3b842f1cc7`; served_model `{"object": "list", "data": [{"id": "Qwen3.8-Flash-Next-EXL3-4bpw-v3", "object": "model", "`; chip `Apple M5 Ultra; 274877906944`; suite_commit `b3b0ef38b8bc`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Terraced Aqueduct & Botanical Glasshouse | both | FAIL | 6/6 | 0 | 0 | 0 | - | 110.8 |

![The Terraced Aqueduct & Botanical Glasshouse](voxel/qwen38-flashnext-exl3-4bpw-v3-m5/terraced-aqueduct-glasshouse.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/qwen38-flashnext-exl3-4bpw-v3-m5/terraced-aqueduct-glasshouse.scene.html) · [local scene html](voxel/qwen38-flashnext-exl3-4bpw-v3-m5/terraced-aqueduct-glasshouse.scene.html).

Run yourself: `python3 -m harness voxel <target-or-url> --scene terraced-aqueduct-glasshouse --open`

### checks

| check | result |
|---|---|
| voxel-terraced-aqueduct | FAIL: 0/2 voxel 'terraced-aqueduct-glasshouse' clean (110.8 tok/s); failed: direct: scene did not expose window.__VOXEL_HARNESS within 18s (exceptions: SyntaxError: missing ) after argument list); thinking: scene did not expose window.__VOXEL_HARNESS within 18s |

## 2026-12-14 13:20: run `20261214-132018-quick`

Plan quick, done; served as `Qwen3.8-Flash-Next-EXL3-4bpw-v3`.

Serving: engine_commit `1e41bfb3`; binary_sha256 `657c6504de5c710c172134b52120e4117490bc67c80e64b949458e3b842f1cc7`; served_model `{"object": "list", "data": [{"id": "Qwen3.8-Flash-Next-EXL3-4bpw-v3", "object": "model", "`; chip `Apple M5 Ultra; 274877906944`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 120.2 (120.2) | 183.0 (183.0) | 145.6 (145.6) | 169.1 (169.1) | 0.11-0.17 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 4.164 | 5.109 | 62% | 26.96 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 111.0 (111.0) | 184.7 (184.7) | 142.9 (142.9) | 173.2 (173.2) | 0.06-0.08 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 4.164 | 5.109 | 62% | 27.22 | 1 |

### suite

| check | passed |
|---|---:|
| mmlu | 49/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 154.4 | 4096 | 820.1 | 0.0 | 5.31 | - |
| thinking on | 10/10 (100.0%) | 127.3 | 50176 | 539.8 | 1431.9 | 4.24 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 98.2 | 48.5 | 0.49 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 144.1 | 81.0 | 1.78x | 4/4 | 3.25 tok/rnd (63%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 91%; total = 6144.00M  us |
| ttft-hello | pass: cold-direct: 1337ms (cached=0/35) [OK]; hello-direct: 68ms (cached=0/14) [OK]; warm-direct: 69ms (cached=0/14) [OK]; hello-thinking: 164ms (content 286ms) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1431 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 49/57 (86.0%, 57 subj x 1); 0 errors, 5 cut, 121.3 tok/s (210s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 166.1 tok/s (106s) |
| prefill | pass: 4405 tokens 3383.3 tok/s (1.302 s), 8771 tokens 3246.1 tok/s (2.702 s), 17525 tokens 3150.8 tok/s (5.562 s), 34970 tokens 3064.9 tok/s (11.41 s) |
| agentic-hermes | pass: right; 7 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 23682 tokens; turn1 13128 tok @ 2803.9 tok/s (4.682s), warm cache 90.2% (avg ttft 0.82s), 10.9 s |
| story | pass: direct: 96.1 tok/s, 554w, ttft=0.21s [OK]; thinking: 154.3 tok/s, 500w, rt=14014, ttft=92.89s [OK] |
| asm | FAIL: 3/4 ASM checks right (126.9 tok/s); failed: apple-silicon-asm(thinking): finish=length, missing fenced code block |
| chain | FAIL: 3/4 chained turns; hello: ttft=186ms, cached=0/54 [OK]; gay-frogs-story: 494w @ 179.8 tok/s, ttft=124ms [FAIL(finish=length)]; linux-x86-asm: ttft=362ms, cached=756/808 [OK]; baker-fisherman-breakup: ttft=623ms, cached=0/993 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 98.2 tok/s |
| speculative | pass: drafted 144.1 vs plain 81.0 tok/s (1.78x); greedy parity 4/4 exact; engine 3.25 tok/rnd, 63% accept, 22.6 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | pass: resumed == again: True; cold (padded): True; cached 5630 of 5643; ttft resumed 0.08s, cold 0.071s |
| urls | pass: public 200; loopback 400; http 400 |

## 2026-12-14 00:35: run `20261214-003555-prefill`

Plan prefill, done; served as `Qwen3.8-Flash-Next-EXL3-4bpw-v3`.

Serving: engine_commit `a08088e9`; binary_sha256 `07a5bffcf626af96c8c50932af3b32dd16d60d64607dd454f5b782ed66bf5b6e`; served_model `{"object": "list", "data": [{"id": "Qwen3.8-Flash-Next-EXL3-4bpw-v3", "object": "model", "`; chip `Apple M5 Ultra; 274877906944`; suite_commit `b3b0ef38b8bc`

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 90%; total = 4096.00M  us |
| prefill-off | pass: 2227 tokens 1542.2 tok/s (1.444 s), 8767 tokens 2887.7 tok/s (3.036 s), 35031 tokens 2910.5 tok/s (12.036 s), 139884 tokens 2755.7 tok/s (50.761 s) |
| prefill-thinking | pass: 2247 tokens 2547.6 tok/s (0.882 s), 8816 tokens 2795.2 tok/s (3.154 s), 35050 tokens 2920.1 tok/s (12.003 s), 139769 tokens 2743.0 tok/s (50.954 s) |
| memory-busy | measured: mac: System-wide memory free percentage: 47%; total = 4096.00M  us |

## 2026-12-14 00:22: run `20261214-002222-quick`

Plan quick, done; served as `Qwen3.8-Flash-Next-EXL3-4bpw-v3`.

Serving: engine_commit `6a86100f`; binary_sha256 `07a5bffcf626af96c8c50932af3b32dd16d60d64607dd454f5b782ed66bf5b6e`; served_model `{"object": "list", "data": [{"id": "Qwen3.8-Flash-Next-EXL3-4bpw-v3", "object": "model", "`; chip `Apple M5 Ultra; 274877906944`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 111.8 (111.8) | 168.0 (168.0) | 132.1 (132.1) | 154.0 (154.0) | 0.13-0.21 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 4.052 | 5.121 | 60% | 28.64 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 122.4 (122.4) | 165.6 (165.6) | 135.0 (135.0) | 152.0 (152.0) | 0.07-0.20 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 3.73 | 4.349 | 63% | 25.95 | 1 |

### suite

| check | passed |
|---|---:|
| mmlu | 49/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 151.2 | 4096 | 884.8 | 0.0 | 5.85 | - |
| thinking on | 10/10 (100.0%) | 124.4 | 50176 | 509.6 | 1244.0 | 4.1 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 103.2 | 48.5 | 0.47 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 136.9 | 75.5 | 1.81x | 4/4 | 3.24 tok/rnd (58%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 90%; total = 4096.00M  us |
| ttft-hello | pass: cold-direct: 1065ms (cached=0/35) [OK]; hello-direct: 76ms (cached=0/14) [OK]; warm-direct: 76ms (cached=0/14) [OK]; hello-thinking: 166ms (content 290ms) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1244 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 49/57 (86.0%, 57 subj x 1); 0 errors, 4 cut, 120.8 tok/s (200s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 157.0 tok/s (111s) |
| prefill | pass: 4407 tokens 2987.8 tok/s (1.475 s), 8759 tokens 2983.3 tok/s (2.936 s), 17528 tokens 2963.3 tok/s (5.915 s), 35008 tokens 2926.8 tok/s (11.961 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 23713 tokens; turn1 13171 tok @ 2813.7 tok/s (4.681s), warm cache 88.8% (avg ttft 1.35s), 12.9 s |
| story | pass: direct: 92.0 tok/s, 576w, ttft=1.15s [OK]; thinking: 165.7 tok/s, 500w, rt=9350, ttft=57.23s [OK] |
| asm | pass: 4/4 ASM checks right (128.3 tok/s) |
| chain | FAIL: 3/4 chained turns; hello: ttft=279ms, cached=0/54 [OK]; gay-frogs-story: 0w @ 153.8 tok/s, ttft=312ms [FAIL(finish=length,empty content,too short (0w < 250w))]; linux-x86-asm: ttft=221ms, cached=70/139 [OK]; baker-fisherman-breakup: ttft=242ms, cached=70/329 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 103.2 tok/s |
| speculative | pass: drafted 136.9 vs plain 75.5 tok/s (1.81x); greedy parity 4/4 exact; engine 3.24 tok/rnd, 58% accept, 23.7 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | pass: resumed == again: True; cold (after a restart): True; cached 5629 of 5642; ttft resumed 0.089s, cold 2.852s |
| urls | pass: public 200; loopback 400; http 400 |

## 2026-12-13 23:29: run `20261213-232956-prefill`

Plan prefill, done; served as `Qwen3.8-Flash-Next-EXL3-4bpw-v3`.

Serving: engine_commit `6a86100f`; binary_sha256 `1086bef2add4719e4f6ed82f15f25fe9894b3c42c5832893fe08f17886b45c9d`; served_model `{"object": "list", "data": [{"id": "Qwen3.8-Flash-Next-EXL3-4bpw-v3", "object": "model", "`; chip `Apple M5 Ultra; 274877906944`; suite_commit `b3b0ef38b8bc`

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 49%; total = 4096.00M  us |
| prefill-off | pass: 2216 tokens 2896.7 tok/s (0.765 s), 8721 tokens 2809.6 tok/s (3.104 s), 34923 tokens 2832.8 tok/s (12.328 s), 139787 tokens 2712.3 tok/s (51.539 s) |
| prefill-thinking | pass: 2264 tokens 2322.1 tok/s (0.975 s), 8844 tokens 2707.1 tok/s (3.267 s), 35023 tokens 2837.0 tok/s (12.345 s), 139802 tokens 2705.6 tok/s (51.671 s) |
| memory-busy | measured: mac: System-wide memory free percentage: 46%; total = 4096.00M  us |

## 2026-12-13 23:15: run `20261213-231522-quick`

Plan quick, done; served as `Qwen3.8-Flash-Next-EXL3-4bpw-v3`.

Serving: engine_commit `6a86100f`; binary_sha256 `1086bef2add4719e4f6ed82f15f25fe9894b3c42c5832893fe08f17886b45c9d`; served_model `{"object": "list", "data": [{"id": "Qwen3.8-Flash-Next-EXL3-4bpw-v3", "object": "model", "`; chip `Apple M5 Ultra; 274877906944`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 118.3 (118.3) | 150.8 (150.8) | 138.8 (138.8) | 160.8 (160.8) | 0.13-0.20 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 4.519 | 4.327 | 83% | 31.79 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 117.8 (117.8) | 148.8 (148.8) | 134.4 (134.4) | 161.5 (161.5) | 0.06-0.18 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 4.519 | 4.269 | 84% | 32.13 | 1 |

### suite

| check | passed |
|---|---:|
| mmlu | 49/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 140.8 | 4096 | 884.8 | 0.0 | 6.28 | - |
| thinking on | 10/10 (100.0%) | 120.4 | 50176 | 509.6 | 1244.0 | 4.23 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 96.4 | 48.5 | 0.5 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 129.7 | 77.1 | 1.68x | 4/4 | 3.29 tok/rnd (65%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 92%; total = 4096.00M  us |
| ttft-hello | pass: cold-direct: 1124ms (cached=0/35) [OK]; hello-direct: 79ms (cached=0/14) [OK]; warm-direct: 78ms (cached=0/14) [OK]; hello-thinking: 185ms (content 355ms) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1244 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 49/57 (86.0%, 57 subj x 1); 0 errors, 4 cut, 117.3 tok/s (206s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 136.8 tok/s (127s) |
| prefill | pass: 4417 tokens 2745.2 tok/s (1.609 s), 8777 tokens 2851.5 tok/s (3.078 s), 17521 tokens 2904.7 tok/s (6.032 s), 35035 tokens 2899.5 tok/s (12.083 s) |
| agentic-hermes | pass: right; 7 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 23717 tokens; turn1 13163 tok @ 2653.3 tok/s (4.961s), warm cache 90.2% (avg ttft 0.83s), 11.5 s |
| story | pass: direct: 97.4 tok/s, 576w, ttft=0.21s [OK]; thinking: 148.2 tok/s, 500w, rt=9350, ttft=64.67s [OK] |
| asm | pass: 4/4 ASM checks right (132.1 tok/s) |
| chain | pass: 4/4 chained turns; hello: ttft=270ms, cached=0/54 [OK]; gay-frogs-story: 500w @ 158.6 tok/s, ttft=117ms [OK]; linux-x86-asm: ttft=369ms, cached=741/793 [OK]; baker-fisherman-breakup: ttft=695ms, cached=0/977 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 96.4 tok/s |
| speculative | pass: drafted 129.7 vs plain 77.1 tok/s (1.68x); greedy parity 4/4 exact; engine 3.29 tok/rnd, 65% accept, 25.4 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | pass: resumed == again: True; cold (after a restart): True; cached 5629 of 5642; ttft resumed 0.095s, cold 2.957s |
| urls | pass: public 200; loopback 400; http 400 |

## 2026-12-13 22:14: run `20261213-221408-prefill`

Plan prefill, done; served as `Qwen3.8-Flash-Next-EXL3-4bpw-v3`.

Serving: engine_commit `6a86100f`; binary_sha256 `5e35a28c81fa51bde057850f900acc0458cf75ff015cb9751e4913575870b0d3`; served_model `{"object": "list", "data": [{"id": "Qwen3.8-Flash-Next-EXL3-4bpw-v3", "object": "model", "`; chip `Apple M5 Ultra; 274877906944`; suite_commit `b3b0ef38b8bc`

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 49%; total = 4096.00M  us |
| prefill-off | pass: 2233 tokens 2922.8 tok/s (0.764 s), 8780 tokens 2802.4 tok/s (3.133 s), 34965 tokens 2808.2 tok/s (12.451 s), 139863 tokens 2685.9 tok/s (52.073 s) |
| prefill-thinking | pass: 2274 tokens 2301.6 tok/s (0.988 s), 8828 tokens 2671.9 tok/s (3.304 s), 34993 tokens 2796.8 tok/s (12.512 s), 139884 tokens 2695.6 tok/s (51.893 s) |
| memory-busy | measured: mac: System-wide memory free percentage: 46%; total = 4096.00M  us |

## 2026-12-13 21:57: run `20261213-215758-quick`

Plan quick, done; served as `Qwen3.8-Flash-Next-EXL3-4bpw-v3`.

Serving: engine_commit `6a86100f`; binary_sha256 `5e35a28c81fa51bde057850f900acc0458cf75ff015cb9751e4913575870b0d3`; served_model `{"object": "list", "data": [{"id": "Qwen3.8-Flash-Next-EXL3-4bpw-v3", "object": "model", "`; chip `Apple M5 Ultra; 274877906944`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 106.9 (106.9) | 128.1 (128.1) | 123.4 (123.4) | 130.8 (130.8) | 0.14-0.20 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 3.357 | 2.757 | 86% | 27.45 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 108.1 (108.1) | 129.5 (129.5) | 126.5 (126.5) | 131.4 (131.4) | 0.06-0.09 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 3.357 | 2.757 | 86% | 27.11 | 1 |

### suite

| check | passed |
|---|---:|
| mmlu | 49/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 117.4 | 4096 | 884.8 | 0.0 | 7.54 | - |
| thinking on | 10/10 (100.0%) | 104.7 | 50176 | 509.6 | 1244.0 | 4.87 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 88.0 | 48.5 | 0.55 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 112.4 | 64.8 | 1.73x | 4/4 | 2.75 tok/rnd (71%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 92%; total = 4096.00M  us |
| ttft-hello | pass: cold-direct: 1180ms (cached=0/35) [OK]; hello-direct: 84ms (cached=0/14) [OK]; warm-direct: 84ms (cached=0/14) [OK]; hello-thinking: 199ms (content 393ms) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1244 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 49/57 (86.0%, 57 subj x 1); 0 errors, 4 cut, 101.3 tok/s (238s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 115.7 tok/s (150s) |
| prefill | pass: 4365 tokens 2681.2 tok/s (1.628 s), 8823 tokens 2809.0 tok/s (3.141 s), 17525 tokens 2859.4 tok/s (6.129 s), 35017 tokens 2866.3 tok/s (12.217 s) |
| agentic-hermes | pass: right; 7 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 23576 tokens; turn1 13022 tok @ 2609.6 tok/s (4.99s), warm cache 90.1% (avg ttft 0.85s), 12.1 s |
| story | pass: direct: 86.1 tok/s, 576w, ttft=0.22s [OK]; thinking: 130.5 tok/s, 500w, rt=9350, ttft=73.48s [OK] |
| asm | pass: 4/4 ASM checks right (116.9 tok/s) |
| chain | pass: 4/4 chained turns; hello: ttft=277ms, cached=0/54 [OK]; gay-frogs-story: 500w @ 138.8 tok/s, ttft=123ms [OK]; linux-x86-asm: ttft=381ms, cached=741/793 [OK]; baker-fisherman-breakup: ttft=712ms, cached=0/973 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 88.0 tok/s |
| speculative | pass: drafted 112.4 vs plain 64.8 tok/s (1.73x); greedy parity 4/4 exact; engine 2.75 tok/rnd, 71% accept, 24.4 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | pass: resumed == again: True; cold (after a restart): True; cached 5629 of 5642; ttft resumed 0.092s, cold 2.978s |
| urls | pass: public 200; loopback 400; http 400 |

