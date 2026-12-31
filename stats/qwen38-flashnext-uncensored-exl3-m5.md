# Qwen3.8-Flash-Next Uncensored (EXL3 4.0 bpw v3) on 1x Apple M5 Ultra (256 GB unified), macOS

Target `qwen38-flashnext-uncensored-exl3-m5`: Qwen3.8-Flash-Next Uncensored EXL3 4.00 bpw v3 (cab1fa66, mul1, exact SRAM, per-group-g, intra-tile-weights, block-actorder, Metal 4 NAX, concurrent encoders, unfused m8 EXL3, Q4_g32 NAX backbone (sk16/sk8, Q8 head/routers), DFlash2 Q4_g32 NAX drafts (98k vocab cap), vision, disk-mapped FP8 PLE, 1M context, 1 stream) on one 256 GB Apple M5 Ultra. Engine: TensorFold native, Metal 4 NAX. Weights: EXL3 4.0bpw (v3), 180B params, 71.6 GiB weights, 120.5 GiB disk (71.64 GiB GPU weights + 47.68 GiB mmap'd PLE + 1.12 GiB DFlash2). Recipe: [github.com/cantkow/qwen38-flashnext-uncensored-exl3-m5-ultra](https://github.com/cantkow/qwen38-flashnext-uncensored-exl3-m5-ultra). Rendered from `stats/qwen38-flashnext-uncensored-exl3-m5.json` (12 runs); aggregate tok/s, total (a stream).

## 2026-12-17 15:38: run `20261217-153802-voxel-coral`

Plan voxel-coral, done; served as `Qwen3.8-Flash-Next-Uncensored-EXL3-4bpw-v3`.

Serving: engine_commit `0c19d7c5`; binary_sha256 `6602ea7214484b7d104530e857699b9adb717efd5d16c7271fb498758fb9b08b`; served_model `{"object": "list", "data": [{"id": "Qwen3.8-Flash-Next-Uncensored-EXL3-4bpw-v3", "object":`; chip `Apple M5 Ultra; 274877906944`; suite_commit `b3b0ef38b8bc`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Sunken Coral Metro Station | both | FAIL | 2/6 | 0 | 0 | 0 | - | 191.4 |

Artifacts: [run live demo](https://recipes.c21r.com/voxel/qwen38-flashnext-uncensored-exl3-m5/sunken-coral-metro.scene.html) · [local scene html](voxel/qwen38-flashnext-uncensored-exl3-m5/sunken-coral-metro.scene.html).

Run yourself: `python3 -m harness voxel <target-or-url> --scene sunken-coral-metro --open`

### checks

| check | result |
|---|---|
| voxel-sunken-coral-metro | FAIL: 0/2 voxel 'sunken-coral-metro' clean (191.4 tok/s); live WebGL render skipped; failed: direct: repetition loop in content, missing 3D voxel/mesh geometry, missing procedural pixel/canvas textures; thinking: scene did not expose window.__VOXEL_HARNESS within 18s (exceptions: ReferenceError: x0 is not defined; at voxel-sunken-coral-metro.thinking.scene.html:508:16) |

## 2026-12-17 15:30: run `20261217-153032-voxel`

Plan voxel, done; served as `Qwen3.8-Flash-Next-Uncensored-EXL3-4bpw-v3`.

Serving: engine_commit `0c19d7c5`; binary_sha256 `6602ea7214484b7d104530e857699b9adb717efd5d16c7271fb498758fb9b08b`; served_model `{"object": "list", "data": [{"id": "Qwen3.8-Flash-Next-Uncensored-EXL3-4bpw-v3", "object":`; chip `Apple M5 Ultra; 274877906944`; suite_commit `b3b0ef38b8bc`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Terraced Aqueduct & Botanical Glasshouse | both | FAIL | 6/6 | 0 | 0 | 0 | - | 145.5 |

![The Terraced Aqueduct & Botanical Glasshouse](voxel/qwen38-flashnext-uncensored-exl3-m5/terraced-aqueduct-glasshouse.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/qwen38-flashnext-uncensored-exl3-m5/terraced-aqueduct-glasshouse.scene.html) · [local scene html](voxel/qwen38-flashnext-uncensored-exl3-m5/terraced-aqueduct-glasshouse.scene.html).

Run yourself: `python3 -m harness voxel <target-or-url> --scene terraced-aqueduct-glasshouse --open`

### checks

| check | result |
|---|---|
| voxel-terraced-aqueduct | FAIL: 0/2 voxel 'terraced-aqueduct-glasshouse' clean (145.5 tok/s); failed: direct: scene did not expose window.__VOXEL_HARNESS within 18s (exceptions: TypeError: Cannot read properties of undefined (reading 'push'); at buildTerrain (voxel-terraced-aqueduct.direct.scene.html:192:63); at voxel-terraced-aqueduct.direct.scene.html:348:1); thinking: scene did not expose window.__VOXEL_HARNESS within 18s (exceptions: SyntaxError: Identifier 'rad' has already been declared) |

## 2026-12-17 14:18: run `20261217-141828-logic`

Plan logic, done; served as `Qwen3.8-Flash-Next-Uncensored-EXL3-4bpw-v3`.

Serving: engine_commit `0c19d7c5`; binary_sha256 `6602ea7214484b7d104530e857699b9adb717efd5d16c7271fb498758fb9b08b`; served_model `{"object": "list", "data": [{"id": "Qwen3.8-Flash-Next-Uncensored-EXL3-4bpw-v3", "object":`; chip `Apple M5 Ultra; 274877906944`; suite_commit `b3b0ef38b8bc`

### suite

| check | passed |
|---|---:|
| mmlu | 48/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 184.0 | 16384 | 1255.8 | 0.0 | 6.83 | - |
| thinking on | 10/10 (100.0%) | 120.2 | 50176 | 755.1 | 2184.7 | 6.28 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 73.2 | 36.7 | 0.5 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 192.8 | 93.5 | 2.06x | 4/4 | 3.34 tok/rnd (62%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2184 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 48/57 (84.2%, 57 subj x 1); 0 errors, 5 cut, 120.4 tok/s (221s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 1 cut, 194.7 tok/s (93s) |
| prefill | pass: 4402 tokens 3412.4 tok/s (1.29 s), 17517 tokens 3095.4 tok/s (5.659 s), 34980 tokens 2978.8 tok/s (11.743 s) |
| agentic-hermes | pass: right; 10 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 33931 tokens; turn1 13142 tok @ 2867.6 tok/s (4.583s), warm cache 89.6% (avg ttft 1.35s), 19.0 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 73.2 tok/s |
| speculative | pass: drafted 192.8 vs plain 93.5 tok/s (2.06x); greedy parity 4/4 exact; engine 3.34 tok/rnd, 62% accept, 17.3 ms/rnd |

## 2026-12-17 10:57: run `20261217-105715-logic`

Plan logic, done; served as `Qwen3.8-Flash-Next-Uncensored-EXL3-4bpw-v3`.

Serving: engine_commit `dc7a409a`; binary_sha256 `9a8fe74f1ba225fcd55e53c9e817c6c66562df4e3377ea80e53d6554ff3779ae`; served_model `{"object": "list", "data": [{"id": "Qwen3.8-Flash-Next-Uncensored-EXL3-4bpw-v3", "object":`; chip `Apple M5 Ultra; 274877906944`; suite_commit `b3b0ef38b8bc`

### suite

| check | passed |
|---|---:|
| mmlu | 50/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 125.9 | 16384 | 1007.2 | 0.0 | 8.0 | - |
| thinking on | 10/10 (100.0%) | 113.6 | 50176 | 573.1 | 1351.3 | 5.04 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 67.5 | 43.0 | 0.64 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 120.8 | 78.0 | 1.55x | 4/4 | 3.07 tok/rnd (61%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1351 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 50/57 (87.7%, 57 subj x 1); 0 errors, 3 cut, 105.6 tok/s (232s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 1 cut, 142.8 tok/s (126s) |
| prefill | pass: 4370 tokens 2989.1 tok/s (1.462 s), 17531 tokens 3022.1 tok/s (5.801 s), 34941 tokens 2987.7 tok/s (11.695 s) |
| agentic-hermes | pass: right; 7 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 23718 tokens; turn1 13164 tok @ 2562.6 tok/s (5.137s), warm cache 90.2% (avg ttft 0.88s), 11.9 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 67.5 tok/s |
| speculative | pass: drafted 120.8 vs plain 78.0 tok/s (1.55x); greedy parity 4/4 exact; engine 3.07 tok/rnd, 61% accept, 25.4 ms/rnd |

## 2026-12-17 08:56: run `20261217-085648-logic`

Plan logic, done; served as `Qwen3.8-Flash-Next-Uncensored-EXL3-4bpw`.

Serving: engine_commit `dc7a409a`; binary_sha256 `9a8fe74f1ba225fcd55e53c9e817c6c66562df4e3377ea80e53d6554ff3779ae`; served_model `{"object": "list", "data": [{"id": "Qwen3.8-Flash-Next-Uncensored-EXL3-4bpw", "object": "m`; chip `Apple M5 Ultra; 274877906944`; suite_commit `b3b0ef38b8bc`

### suite

| check | passed |
|---|---:|
| mmlu | 51/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 155.1 | 16384 | 911.7 | 0.0 | 5.88 | - |
| thinking on | 10/10 (100.0%) | 123.9 | 50176 | 478.1 | 1300.5 | 3.86 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 79.4 | 46.8 | 0.59 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 139.9 | 76.8 | 1.82x | 4/4 | 3.41 tok/rnd (59%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1300 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 51/57 (89.5%, 57 subj x 1); 0 errors, 2 cut, 122.9 tok/s (203s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 157.0 tok/s (112s) |
| prefill | pass: 4408 tokens 3119.6 tok/s (1.413 s), 17474 tokens 3131.5 tok/s (5.58 s), 34967 tokens 3104.9 tok/s (11.262 s) |
| agentic-hermes | pass: right; 7 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 23700 tokens; turn1 13146 tok @ 2789.9 tok/s (4.712s), warm cache 90.2% (avg ttft 0.8s), 11.0 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 79.4 tok/s |
| speculative | pass: drafted 139.9 vs plain 76.8 tok/s (1.82x); greedy parity 4/4 exact; engine 3.41 tok/rnd, 59% accept, 24.4 ms/rnd |

## 2026-12-13 19:06: run `20261213-190615-voxel`

Plan voxel, failed; served as `Qwen3.8-Flash-Next-Uncensored-EXL3-4bpw`.

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Terraced Aqueduct & Botanical Glasshouse | direct | FAIL | 6/6 | 4009 | 10620 | 14686 | 17.1 | 103.8 |

![The Terraced Aqueduct & Botanical Glasshouse](voxel/qwen38-flashnext-uncensored-exl3-m5/terraced-aqueduct-glasshouse.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/qwen38-flashnext-uncensored-exl3-m5/terraced-aqueduct-glasshouse.scene.html) · [local scene html](voxel/qwen38-flashnext-uncensored-exl3-m5/terraced-aqueduct-glasshouse.scene.html) · [turntable / storyboard](voxel/qwen38-flashnext-uncensored-exl3-m5/terraced-aqueduct-glasshouse.turntable.png) · [z-fighting heatmap](voxel/qwen38-flashnext-uncensored-exl3-m5/terraced-aqueduct-glasshouse.zfight-heatmap.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene terraced-aqueduct-glasshouse --open`

### checks

| check | result |
|---|---|
| voxel-terraced-aqueduct-glasshouse | FAIL: 0/1 voxel 'terraced-aqueduct-glasshouse' clean (103.8 tok/s); z-fighting worst=14686px, coplanar=10620, dup_voxels=4009; failed: direct: duplicate/overlapping voxels (4009 > 0), coplanar z-fighting face pairs (10620 = 10610 same-normal + 10 doubleside-opposing > 0), visual z-fighting detected during 3D rotation (worst angle 14686 px across 369 patches, threshold 32 px) |

## 2026-12-13 18:19: run `20261213-181909-after-long`

Plan after-long, done; served as `Qwen3.8-Flash-Next-Uncensored-EXL3-4bpw`.

Serving: engine_commit `6a86100f`; binary_sha256 `5e35a28c81fa51bde057850f900acc0458cf75ff015cb9751e4913575870b0d3`; served_model `{"object": "list", "data": [{"id": "Qwen3.8-Flash-Next-Uncensored-EXL3-4bpw", "object": "m`; chip `Apple M5 Ultra; 274877906944`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 101.3 (101.3) | 121.5 (121.5) | 125.1 (125.1) | 131.8 (131.8) | 0.09-0.10 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 3.492 | 2.836 | 89% | 29.11 | 1 |

### ruler-after-long

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 102.4 (102.4) | 120.6 (120.6) | 126.3 (126.3) | 126.9 (126.9) | 2.83-106.36 s |

Engine rounds (ruler-after-long):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 3.257 | 2.643 | 85% | 27.37 | 1 |

### checks

| check | result |
|---|---|
| prefill-245k | pass: 245399 tokens 2451.2 tok/s (100.114 s) |

## 2026-12-13 17:00: run `20261213-110000-voxel-sunken-coral-metro`

Plan voxel-coral, done; served as `Qwen3.8-Flash-Next-Uncensored-EXL3-4bpw`.

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Sunken Coral Metro Station | direct | FAIL | 6/6 | 252 | 1191 | 2146 | 31.1 | 100.8 |

![The Sunken Coral Metro Station](voxel/qwen38-flashnext-uncensored-exl3-m5/sunken-coral-metro.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/qwen38-flashnext-uncensored-exl3-m5/sunken-coral-metro.scene.html) · [local scene html](voxel/qwen38-flashnext-uncensored-exl3-m5/sunken-coral-metro.scene.html) · [turntable / storyboard](voxel/qwen38-flashnext-uncensored-exl3-m5/sunken-coral-metro.turntable.png) · [z-fighting heatmap](voxel/qwen38-flashnext-uncensored-exl3-m5/sunken-coral-metro.zfight-heatmap.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene sunken-coral-metro --open`

### checks

| check | result |
|---|---|
| voxel-sunken-coral-metro | FAIL: 0/1 voxel 'sunken-coral-metro' clean (100.8 tok/s); z-fighting worst=2146px, coplanar=1191, dup_voxels=252; failed: direct: duplicate/overlapping voxels (252 > 0), coplanar z-fighting face pairs (1191 = 1190 same-normal + 1 doubleside-opposing > 0), visual z-fighting detected during 3D rotation (worst angle 2146 px across 63 patches, threshold 32 px) |

## 2026-12-13 15:43: run `20261213-154345-full`

Plan full, aborted: the server died during suite; its result is discarded; served as `Qwen3.8-Flash-Next-Uncensored-EXL3-4bpw`.

Serving: engine_commit `6a86100f`; binary_sha256 `5e35a28c81fa51bde057850f900acc0458cf75ff015cb9751e4913575870b0d3`; served_model `{"object": "list", "data": [{"id": "Qwen3.8-Flash-Next-Uncensored-EXL3-4bpw", "object": "m`; chip `Apple M5 Ultra; 274877906944`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 99.6 (99.6) | 119.5 (119.5) | 122.5 (122.5) | 130.0 (130.0) | 0.08-0.09 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 3.492 | 2.836 | 89% | 29.61 | 1 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 109.2 | 4096 | 1062.8 | 0.0 | 9.73 | - |
| thinking on | 10/10 (100.0%) | 97.6 | 50176 | 499.0 | 1288.2 | 5.11 | - |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 92%; total = 4096.00M  us |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1288 chars), 0 leaks |

## 2026-12-13 03:28: run `20261213-032814-prefill`

Plan prefill, done; served as `Qwen3.8-Flash-Next-Uncensored-EXL3-4bpw`.

Serving: engine_commit `6a86100f`; binary_sha256 `5e35a28c81fa51bde057850f900acc0458cf75ff015cb9751e4913575870b0d3`; served_model `{"object": "list", "data": [{"id": "Qwen3.8-Flash-Next-Uncensored-EXL3-4bpw", "object": "m`; chip `Apple M5 Ultra; 274877906944`; suite_commit `291734b3cf5a`

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 93%; total = 4096.00M  us |
| prefill-off | pass: 2213 tokens 1263.8 tok/s (1.751 s), 8747 tokens 2792.8 tok/s (3.132 s), 34913 tokens 2813.3 tok/s (12.41 s), 139838 tokens 2644.7 tok/s (52.875 s) |
| prefill-thinking | pass: 2252 tokens 2437.2 tok/s (0.924 s), 8807 tokens 2633.7 tok/s (3.344 s), 34969 tokens 2757.4 tok/s (12.682 s), 139930 tokens 2633.6 tok/s (53.133 s) |
| memory-busy | measured: mac: System-wide memory free percentage: 46%; total = 4096.00M  us |

## 2026-12-13 03:18: run `20261213-031823-quick`

Plan quick, done; served as `Qwen3.8-Flash-Next-Uncensored-EXL3-4bpw`.

Serving: engine_commit `6a86100f`; binary_sha256 `5e35a28c81fa51bde057850f900acc0458cf75ff015cb9751e4913575870b0d3`; served_model `{"object": "list", "data": [{"id": "Qwen3.8-Flash-Next-Uncensored-EXL3-4bpw", "object": "m`; chip `Apple M5 Ultra; 274877906944`; suite_commit `291734b3cf5a`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 103.3 (103.3) | 122.7 (122.7) | 126.9 (126.9) | 133.4 (133.4) | 0.14-0.19 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 3.492 | 2.836 | 89% | 28.72 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 104.9 (104.9) | 124.7 (124.7) | 128.4 (128.4) | 134.2 (134.2) | 0.08-0.09 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 3.492 | 2.836 | 89% | 28.38 | 1 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 115.0 | 4096 | 1062.8 | 0.0 | 9.24 | - |
| thinking on | 10/10 (100.0%) | 101.0 | 50176 | 499.0 | 1288.2 | 4.94 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 85.0 | 46.8 | 0.55 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 111.0 | 64.3 | 1.73x | 4/4 | 2.80 tok/rnd (70%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 93%; total = 4096.00M  us |
| ttft-hello | pass: cold-direct: 1258ms (cached=0/35) [OK]; hello-direct: 85ms (cached=0/14) [OK]; warm-direct: 84ms (cached=0/14) [OK]; hello-thinking: 181ms (content 384ms) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1288 chars), 0 leaks |
| prefill | pass: 4418 tokens 2645.5 tok/s (1.67 s), 8756 tokens 2791.2 tok/s (3.137 s), 17521 tokens 2779.3 tok/s (6.304 s), 35026 tokens 2794.9 tok/s (12.532 s) |
| agentic-hermes | pass: right; 7 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 23689 tokens; turn1 13135 tok @ 2684.4 tok/s (4.893s), warm cache 90.2% (avg ttft 0.83s), 11.8 s |
| story | pass: direct: 91.1 tok/s, 573w, ttft=0.21s [OK]; thinking: 133.1 tok/s, 500w, rt=12378, ttft=95.43s [OK] |
| asm | FAIL: 2/4 ASM checks right (107.1 tok/s); failed: apple-silicon-asm(direct): used Linux ARM64 ABI (x8 + svc #0) instead of macOS Apple Silicon (x16 + svc #0x80); apple-silicon-asm(thinking): finish=length, missing fenced code block |
| chain | FAIL: 3/4 chained turns; hello: ttft=202ms, cached=0/54 [OK]; gay-frogs-story: 30w @ 124.7 tok/s, ttft=123ms [FAIL(finish=length,too short (30w < 250w))]; linux-x86-asm: ttft=245ms, cached=137/189 [OK]; baker-fisherman-breakup: ttft=310ms, cached=292/337 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 85.0 tok/s |
| speculative | pass: drafted 111.0 vs plain 64.3 tok/s (1.73x); greedy parity 4/4 exact; engine 2.80 tok/rnd, 70% accept, 25.2 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | pass: resumed == again: True; cold (padded): True; cached 5589 of 5602; ttft resumed 0.094s, cold 0.084s |
| urls | FAIL: public 200; loopback 400; http 400; unexpected: ['public'] |

## 2026-12-13 02:50: run `20261213-025015-quick`

Plan quick, running; served as `Qwen3.8-Flash-Next-Uncensored-EXL3-4bpw`.

Serving: engine_commit `6a86100f`; binary_sha256 `5e35a28c81fa51bde057850f900acc0458cf75ff015cb9751e4913575870b0d3`; served_model `{"object": "list", "data": [{"id": "Qwen3.8-Flash-Next-Uncensored-EXL3-4bpw", "object": "m`; chip `Apple M5 Ultra; 274877906944`; suite_commit `291734b3cf5a`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 51.4 | 4096 | 897.6 | 0.0 | 17.47 | - |
| thinking on | 10/10 (100.0%) | 44.9 | 50176 | 555.7 | 1404.1 | 12.38 | - |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 93%; total = 4096.00M  us |
| ttft-hello | pass: cold-direct: 1277ms (cached=0/35) [OK]; hello-direct: 85ms (cached=0/14) [OK]; warm-direct: 85ms (cached=0/14) [OK]; hello-thinking: 185ms (content 394ms) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1404 chars), 0 leaks |
| prefill | pass: 4375 tokens 2244.7 tok/s (1.949 s), 8788 tokens 2384.2 tok/s (3.686 s), 17474 tokens 2516.1 tok/s (6.945 s), 35072 tokens 2653.8 tok/s (13.216 s) |
| agentic-hermes | pass: right; 7 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 23711 tokens; turn1 13157 tok @ 1982.1 tok/s (6.638s), warm cache 90.2% (avg ttft 1.88s), 42.3 s |

