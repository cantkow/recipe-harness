# Hy4-flash (EXL3 3.5bpw MoE + 4bpw dense + DFly2) on 1x Apple M5 Ultra (256 GB unified), macOS

Target `hy4-flash-exl3-3p5bpw-dense4bpw-m5`: Hy4-flash custom balanced EXL3 (3.5bpw mul1 routed MoE + 4bpw dense/DFly2 + 5bpw q_a/kv_a/head + 6bpw embed + 8-bit GPU Engram + SigLIP2 vision 6bpw EXL3 -> BF16, 128K context, 4 GiB prompt cache) served by TensorFold native Metal 4 NAX on one 256 GB Apple M5 Ultra. Engine: TensorFold native, Metal 4 NAX (hy4_flash EXL3 NAX + DFly2). Weights: EXL3 3.5bpw + 4bpw dense, 220B params, 126.4 GiB weights, 126.5 GiB disk. Recipe: [github.com/cantkow/hy4-flash-exl3-m5-ultra](https://github.com/cantkow/hy4-flash-exl3-m5-ultra). Rendered from `stats/hy4-flash-exl3-3p5bpw-dense4bpw-m5.json` (5 runs); aggregate tok/s, total (a stream).

## 2026-12-17 02:24: run `20261217-022450-voxel-coral`

Plan voxel-coral, done; served as `Hy4-flash-EXL3-3.5bpw-dense4bpw`.

Serving: engine_commit `5fd0d0213e`; binary_sha256 `c360b66db8b527829a943c98dfb1482de1c6550afaf5f159c8f5b6b3d217c0a4`; served_model `{"object": "list", "data": [{"id": "Hy4-flash-EXL3-3.5bpw-dense4bpw", "object": "model", "`; chip `Apple M5 Ultra; 274877906944`; suite_commit `b3b0ef38b8bc`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Sunken Coral Metro Station | both | FAIL | 6/6 | 1 | 8 | 19 | 34.5 | 56.8 |

![The Sunken Coral Metro Station](voxel/hy4-flash-exl3-3p5bpw-dense4bpw-m5/sunken-coral-metro.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/hy4-flash-exl3-3p5bpw-dense4bpw-m5/sunken-coral-metro.scene.html) · [local scene html](voxel/hy4-flash-exl3-3p5bpw-dense4bpw-m5/sunken-coral-metro.scene.html) · [turntable / storyboard](voxel/hy4-flash-exl3-3p5bpw-dense4bpw-m5/sunken-coral-metro.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene sunken-coral-metro --open`

### checks

| check | result |
|---|---|
| voxel-sunken-coral-metro | FAIL: 1/2 voxel 'sunken-coral-metro' clean (56.8 tok/s); z-fighting worst=19px, coplanar=8, dup_voxels=1; failed: direct: duplicate/overlapping voxels (1 > 0), coplanar z-fighting face pairs (8 = 8 same-normal + 0 doubleside-opposing > 0) |

## 2026-12-17 02:13: run `20261217-021309-voxel`

Plan voxel, done; served as `Hy4-flash-EXL3-3.5bpw-dense4bpw`.

Serving: engine_commit `5fd0d0213e`; binary_sha256 `c360b66db8b527829a943c98dfb1482de1c6550afaf5f159c8f5b6b3d217c0a4`; served_model `{"object": "list", "data": [{"id": "Hy4-flash-EXL3-3.5bpw-dense4bpw", "object": "model", "`; chip `Apple M5 Ultra; 274877906944`; suite_commit `b3b0ef38b8bc`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Terraced Aqueduct & Botanical Glasshouse | both | FAIL | 6/6 | 0 | 82 | 0 | 13.9 | 53.6 |

![The Terraced Aqueduct & Botanical Glasshouse](voxel/hy4-flash-exl3-3p5bpw-dense4bpw-m5/terraced-aqueduct-glasshouse.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/hy4-flash-exl3-3p5bpw-dense4bpw-m5/terraced-aqueduct-glasshouse.scene.html) · [local scene html](voxel/hy4-flash-exl3-3p5bpw-dense4bpw-m5/terraced-aqueduct-glasshouse.scene.html) · [turntable / storyboard](voxel/hy4-flash-exl3-3p5bpw-dense4bpw-m5/terraced-aqueduct-glasshouse.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene terraced-aqueduct-glasshouse --open`

### checks

| check | result |
|---|---|
| voxel-terraced-aqueduct | FAIL: 0/2 voxel 'terraced-aqueduct-glasshouse' clean (53.6 tok/s); z-fighting worst=0px, coplanar=82, dup_voxels=0; failed: direct: scene did not expose window.__VOXEL_HARNESS within 18s (exceptions: TypeError: Cannot convert undefined or null to object; at Object.keys (<anonymous>); at Mesh.updateMorphTargets (https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.js:11755:23); at new Mesh (https://cdn.jsdelivr.net/npm/); thinking: coplanar z-fighting face pairs (82 = 82 same-normal + 0 doubleside-opposing > 0) |

## 2026-12-17 01:10: run `20261217-011022-logic`

Plan logic, done; served as `Hy4-flash-EXL3-3.5bpw-dense4bpw`.

Serving: engine_commit `5fd0d0213e`; binary_sha256 `c360b66db8b527829a943c98dfb1482de1c6550afaf5f159c8f5b6b3d217c0a4`; served_model `{"object": "list", "data": [{"id": "Hy4-flash-EXL3-3.5bpw-dense4bpw", "object": "model", "`; chip `Apple M5 Ultra; 274877906944`; suite_commit `b3b0ef38b8bc`

### suite

| check | passed |
|---|---:|
| mmlu | 48/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 122.3 | 16384 | 764.1 | 0.0 | 6.25 | adversarial-pigeonhole |
| thinking on | 10/10 (100.0%) | 103.3 | 50176 | 549.2 | 1619.8 | 5.32 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 75.8 | 63.3 | 0.84 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 103.6 | 58.7 | 1.76x | 4/4 | 2.48 tok/rnd (40%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: adversarial-pigeonhole); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1619 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 48/57 (84.2%, 57 subj x 1); 0 errors, 0 cut, 74.9 tok/s (48s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 98.9 tok/s (108s) |
| prefill | pass: 4667 tokens 1912.7 tok/s (2.44 s), 18600 tokens 1976.6 tok/s (9.41 s), 37143 tokens 1916.4 tok/s (19.382 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21501 tokens; turn1 11785 tok @ 1937.4 tok/s (6.083s), warm cache 74.1% (avg ttft 6.43s), 38.3 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 75.8 tok/s |
| speculative | pass: drafted 103.6 vs plain 58.7 tok/s (1.76x); greedy parity 4/4 exact; engine 2.48 tok/rnd, 40% accept, 23.9 ms/rnd |

## 2026-12-16 12:48: run `20261216-124845-logic`

Plan logic, done; served as `Hy4-flash-EXL3-3.5bpw-dense4bpw`.

Serving: engine_commit `fe09d7063f`; binary_sha256 `fe566ce3abbe1a2fe859bd6fd904125e8a197152123a0f9dd60dd5ba3c23f95f`; served_model `{"object": "list", "data": [{"id": "Hy4-flash-EXL3-3.5bpw-dense4bpw", "object": "model", "`; chip `Apple M5 Ultra; 274877906944`; suite_commit `b3b0ef38b8bc`

### suite

| check | passed |
|---|---:|
| mmlu | 48/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 124.7 | 16384 | 710.8 | 0.0 | 5.7 | adversarial-pigeonhole |
| thinking on | 10/10 (100.0%) | 105.3 | 50176 | 549.2 | 1619.8 | 5.21 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 105.9 | 60.2 | 1.76x | 4/4 | 2.48 tok/rnd (41%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: adversarial-pigeonhole); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1619 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 48/57 (84.2%, 57 subj x 1); 0 errors, 0 cut, 76.8 tok/s (47s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 122.6 tok/s (87s) |
| prefill | pass: 4700 tokens 1977.3 tok/s (2.377 s), 18568 tokens 2039.3 tok/s (9.105 s), 37132 tokens 1330.0 tok/s (27.919 s) |
| agentic-hermes | pass: right; 8 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21617 tokens; turn1 11787 tok @ 473.7 tok/s (24.882s), warm cache 91.0% (avg ttft 1.03s), 32.1 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | measured: vision skipped: model advertises capabilities.vision = false (text-only) |
| speculative | pass: drafted 105.9 vs plain 60.2 tok/s (1.76x); greedy parity 4/4 exact; engine 2.48 tok/rnd, 41% accept, 23.4 ms/rnd |

## 2026-12-16 08:50: run `20261216-085050-logic`

Plan logic, done; served as `Hy4-flash-EXL3-3.5bpw-dense4bpw`.

Serving: engine_commit `15ae8e5dd6`; binary_sha256 `1b76deab7e851a70621a7f4ff1dd195844a26b5e5fed4c16a20978353665cafe`; served_model `{"object": "list", "data": [{"id": "Hy4-flash-EXL3-3.5bpw-dense4bpw", "object": "model", "`; chip `Apple M5 Ultra; 274877906944`; suite_commit `b3b0ef38b8bc`

### suite

| check | passed |
|---|---:|
| mmlu | 47/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 108.2 | 16384 | 783.3 | 0.0 | 7.24 | - |
| thinking on | 10/10 (100.0%) | 94.9 | 50176 | 551.8 | 1553.4 | 5.82 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 95.1 | 54.7 | 1.74x | 4/4 | 2.48 tok/rnd (34%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1553 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 47/57 (82.5%, 57 subj x 1); 0 errors, 1 cut, 77.1 tok/s (57s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 113.3 tok/s (92s) |
| prefill | pass: 4736 tokens 1724.1 tok/s (2.747 s), 18677 tokens 1765.3 tok/s (10.58 s), 37189 tokens 1151.8 tok/s (32.287 s) |
| agentic-hermes | pass: right; 8 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21519 tokens; turn1 11689 tok @ 405.4 tok/s (28.831s), warm cache 90.9% (avg ttft 1.17s), 37.1 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | measured: vision skipped: model advertises capabilities.vision = false (text-only) |
| speculative | pass: drafted 95.1 vs plain 54.7 tok/s (1.74x); greedy parity 4/4 exact; engine 2.48 tok/rnd, 34% accept, 26.1 ms/rnd |

