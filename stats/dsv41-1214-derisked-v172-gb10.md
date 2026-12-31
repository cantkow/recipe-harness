# DeepSeek-V4.1-Flash-1214-DERISKED EXL3 2.92bpw (v1.7.2) on 2x NVIDIA DGX Spark (GB10, 128 GB unified each), TP=2 over dual-rail RoCE (MTU 9000)

Target `dsv41-1214-derisked-v172-gb10`: DeepSeek-V4.1-Flash-1214-DERISKED EXL3 2.92 bpw (mul1) on MiaAI-Lab v1.7.2 (TensorFold 83b5b7f1 + patches 0001-0201, PREFILL_FAST=1, PREFILL_PIECES=1, EXPERT_TOPP=0.85, decode turbo knobs), TP=2 dual-rail RoCE, 4 slots, 1M context, 1.5M replicated FP8 MLA KV pool. Engine: TensorFold native (Zig 0.17.0, CUDA 13.3 compat): 83b5b7f1 + MiaAI-Lab v1.7.2 (0001-0201), PREFILL_FAST=1, DSpark drafts, vision sidecar, libtfgrammar, 4 slots. Weights: EXL3 2.92bpw. Recipe: [github.com/MiaAI-Lab/DeepSeek-V4.1-Flash-1214-2x-DGX-Sparks](https://github.com/MiaAI-Lab/DeepSeek-V4.1-Flash-1214-2x-DGX-Sparks). Rendered from `stats/dsv41-1214-derisked-v172-gb10.json` (8 runs); aggregate tok/s, total (a stream).

## 2026-12-31 23:16: run `20261231-231646-voxel-demo94`

Plan voxel-demo94, done; served as `DeepSeek-V4.1-Flash-1214-DERISKED`.

Serving: image `2ae3453bd2c0bcf5`; engine_commit `83b5b7f18657`; pack `7d5f29731f58b888`; suite_commit `9d39dccadad6`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Second Voxelity '94 (90s Voxel Demoscene) | both | FAIL | 6/6 | 0 | 0 | 0 | 14.9 | 181.5 |

![Second Voxelity '94 (90s Voxel Demoscene)](voxel/dsv41-1214-derisked-v172-gb10/second-voxelity-94.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/dsv41-1214-derisked-v172-gb10/second-voxelity-94.scene.html) · [local scene html](voxel/dsv41-1214-derisked-v172-gb10/second-voxelity-94.scene.html) · [turntable / storyboard](voxel/dsv41-1214-derisked-v172-gb10/second-voxelity-94.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene second-voxelity-94 --open`

### checks

| check | result |
|---|---|
| voxel-second-voxelity-94 | FAIL: 0/2 voxel 'second-voxelity-94' clean, 2/2 rendered (181.5 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: shader; at compile (voxel-second-voxelity-94.direct.scene.html); thinking: repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: shader compile; at compile (voxel-second-voxelity-94.thinking.) |

## 2026-12-31 23:06: run `20261231-230605-voxel-coral`

Plan voxel-coral, done; served as `DeepSeek-V4.1-Flash-1214-DERISKED`.

Serving: image `2ae3453bd2c0bcf5`; engine_commit `83b5b7f18657`; pack `7d5f29731f58b888`; suite_commit `9d39dccadad6`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Sunken Coral Metro Station | both | FAIL | 6/6 | 143 | 592 | 455 | 34.6 | 94.9 |

![The Sunken Coral Metro Station](voxel/dsv41-1214-derisked-v172-gb10/sunken-coral-metro.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/dsv41-1214-derisked-v172-gb10/sunken-coral-metro.scene.html) · [local scene html](voxel/dsv41-1214-derisked-v172-gb10/sunken-coral-metro.scene.html) · [turntable / storyboard](voxel/dsv41-1214-derisked-v172-gb10/sunken-coral-metro.turntable.png) · [z-fighting heatmap](voxel/dsv41-1214-derisked-v172-gb10/sunken-coral-metro.zfight-heatmap.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene sunken-coral-metro --open`

### checks

| check | result |
|---|---|
| voxel-sunken-coral-metro | FAIL: 0/2 voxel 'sunken-coral-metro' clean, 2/2 rendered (94.9 tok/s); z-fighting worst=455px, coplanar=592, dup_voxels=143; failed: direct: duplicate/overlapping voxels (143 > 0), coplanar z-fighting face pairs (592 = 592 same-normal + 0 doubleside-opposing > 0), visual z-fighting detected during 3D rotation (worst angle 165 px across 27 patches, threshold 32 px); thinking: duplicate/overlapping voxels (4 > 0), visual z-fighting detected during 3D rotation (worst angle 455 px across 35 patches, threshold 32 px) |

## 2026-12-31 22:56: run `20261231-225630-voxel`

Plan voxel, done; served as `DeepSeek-V4.1-Flash-1214-DERISKED`.

Serving: image `2ae3453bd2c0bcf5`; engine_commit `83b5b7f18657`; pack `7d5f29731f58b888`; suite_commit `9d39dccadad6`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Terraced Aqueduct & Botanical Glasshouse | both | FAIL | 6/6 | 0 | 52 | 0 | 26.8 | 102.0 |

![The Terraced Aqueduct & Botanical Glasshouse](voxel/dsv41-1214-derisked-v172-gb10/terraced-aqueduct-glasshouse.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/dsv41-1214-derisked-v172-gb10/terraced-aqueduct-glasshouse.scene.html) · [local scene html](voxel/dsv41-1214-derisked-v172-gb10/terraced-aqueduct-glasshouse.scene.html) · [turntable / storyboard](voxel/dsv41-1214-derisked-v172-gb10/terraced-aqueduct-glasshouse.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene terraced-aqueduct-glasshouse --open`

### checks

| check | result |
|---|---|
| voxel-terraced-aqueduct | FAIL: 0/2 voxel 'terraced-aqueduct-glasshouse' clean, 2/2 rendered (102.0 tok/s); z-fighting worst=0px, coplanar=52, dup_voxels=0; failed: direct: coplanar z-fighting face pairs (32 = 32 same-normal + 0 doubleside-opposing > 0); thinking: coplanar z-fighting face pairs (52 = 52 same-normal + 0 doubleside-opposing > 0) |

## 2026-12-31 22:31: run `20261231-223145-torchlight-depths`

Plan torchlight-depths, done; served as `DeepSeek-V4.1-Flash-1214-DERISKED`.

Serving: image `2ae3453bd2c0bcf5`; engine_commit `83b5b7f18657`; pack `7d5f29731f58b888`; suite_commit `9d39dccadad6`

### 3d game benchmarks

| game | category | mode | status | themes | live fps | hero dist | handover | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---|---:|---:|
| Torchlight Depths: Self-Playing 3D Isometric Dungeon | 3D Isometric Action Game (Three.js) | both | FAIL | 8/8 | 60.3 | 13.4 | OK | 2.0 | 99.8 |

![Torchlight Depths: Self-Playing 3D Isometric Dungeon](demos/dsv41-1214-derisked-v172-gb10/torchlight-depths.hero.png)

Artifacts: [play live game](https://recipes.c21r.com/demos/dsv41-1214-derisked-v172-gb10/torchlight-depths.scene.html) · [local game html](demos/dsv41-1214-derisked-v172-gb10/torchlight-depths.scene.html) · [8-frame gameplay storyboard](demos/dsv41-1214-derisked-v172-gb10/torchlight-depths.turntable.png).

Prompt credit: [@loktar00](https://x.com/loktar00/status/2135188103421657434)

Run yourself: `python3 -m harness run <target> --plan torchlight-depths --no-restart`

### checks

| check | result |
|---|---|
| demo-torchlight-depths | FAIL: 1/2 gpu-demo 'torchlight-depths' clean, 2/2 rendered (99.8 tok/s); game live fps=60.3, hero_dist=22.23, motion=5.8; failed: thinking: repaired on attempt 2/2 (attempt 1: finish=length) |

## 2026-12-31 21:48: run `20261231-214808-demo-suite`

Plan demo-suite, done; served as `DeepSeek-V4.1-Flash-1214-DERISKED`.

Serving: image `2ae3453bd2c0bcf5`; engine_commit `83b5b7f18657`; pack `7d5f29731f58b888`; suite_commit `9d39dccadad6`

### gpu demos

| demo | category | mode | status | themes | shader errors | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---:|
| Event Horizon: Relativistic Black Hole | Relativistic Raytracing | both | PASS | 6/6 | 0 | 14.1 | 103.4 |
| Aurelia: Infinite Fractal Cathedral | SDF Fractal Raymarching | both | FAIL | 6/6 | 0 | 14.0 | 87.3 |
| Aether Drift: 100K GPU Curl-Noise Particles | GPGPU Particle Simulation | both | FAIL | 6/6 | 0 | 0.4 | 112.3 |
| Mercuria '94: Liquid Chrome & Prismatic Glass | PBR Raytraced Reflections & Dispersion | both | PASS | 6/6 | 0 | 29.0 | 92.5 |
| Chroma Fluid: GPU Navier-Stokes & Cymatics | GPU PDE Fluid Dynamics | both | FAIL | 6/6 | 0 | 11.4 | 143.7 |

![Event Horizon: Relativistic Black Hole](demos/dsv41-1214-derisked-v172-gb10/black-hole-lensing.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/dsv41-1214-derisked-v172-gb10/black-hole-lensing.scene.html) · [local demo html](demos/dsv41-1214-derisked-v172-gb10/black-hole-lensing.scene.html) · [8-frame storyboard](demos/dsv41-1214-derisked-v172-gb10/black-hole-lensing.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene black-hole-lensing --open`

![Aurelia: Infinite Fractal Cathedral](demos/dsv41-1214-derisked-v172-gb10/fractal-golden-cathedral.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/dsv41-1214-derisked-v172-gb10/fractal-golden-cathedral.scene.html) · [local demo html](demos/dsv41-1214-derisked-v172-gb10/fractal-golden-cathedral.scene.html) · [8-frame storyboard](demos/dsv41-1214-derisked-v172-gb10/fractal-golden-cathedral.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene fractal-golden-cathedral --open`

![Aether Drift: 100K GPU Curl-Noise Particles](demos/dsv41-1214-derisked-v172-gb10/gpu-curl-particles.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/dsv41-1214-derisked-v172-gb10/gpu-curl-particles.scene.html) · [local demo html](demos/dsv41-1214-derisked-v172-gb10/gpu-curl-particles.scene.html) · [8-frame storyboard](demos/dsv41-1214-derisked-v172-gb10/gpu-curl-particles.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene gpu-curl-particles --open`

![Mercuria '94: Liquid Chrome & Prismatic Glass](demos/dsv41-1214-derisked-v172-gb10/chrome-glass-kinetics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/dsv41-1214-derisked-v172-gb10/chrome-glass-kinetics.scene.html) · [local demo html](demos/dsv41-1214-derisked-v172-gb10/chrome-glass-kinetics.scene.html) · [8-frame storyboard](demos/dsv41-1214-derisked-v172-gb10/chrome-glass-kinetics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene chrome-glass-kinetics --open`

![Chroma Fluid: GPU Navier-Stokes & Cymatics](demos/dsv41-1214-derisked-v172-gb10/navier-stokes-cymatics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/dsv41-1214-derisked-v172-gb10/navier-stokes-cymatics.scene.html) · [local demo html](demos/dsv41-1214-derisked-v172-gb10/navier-stokes-cymatics.scene.html) · [8-frame storyboard](demos/dsv41-1214-derisked-v172-gb10/navier-stokes-cymatics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene navier-stokes-cymatics --open`

### checks

| check | result |
|---|---|
| demo-black-hole-lensing | pass: 2/2 gpu-demo 'black-hole-lensing' clean, 2/2 rendered (103.4 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0 |
| demo-fractal-golden-cathedral | FAIL: 1/2 gpu-demo 'fractal-golden-cathedral' clean, 2/2 rendered (87.3 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: demo timeline did not animate (min_orbit_delta=0.01) |
| demo-gpu-curl-particles | FAIL: 0/2 gpu-demo 'gpu-curl-particles' clean, 2/2 rendered (112.3 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: shader compile: ERROR: 0:13: 'outVel' : when EXT_blend_func_exten); thinking: demo timeline did not animate (min_orbit_delta=0.39) |
| demo-chrome-glass-kinetics | pass: 2/2 gpu-demo 'chrome-glass-kinetics' clean, 2/2 rendered (92.5 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0 |
| demo-navier-stokes-cymatics | FAIL: 1/2 gpu-demo 'navier-stokes-cymatics' clean, 2/2 rendered (143.7 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: shader compile failed; at compile (demo-navier-stokes-cymatics) |

## 2026-12-31 21:00: run `20261231-210015-dsv41-speed`

Plan dsv41-speed, done; served as `DeepSeek-V4.1-Flash-1214-DERISKED`.

Serving: image `2ae3453bd2c0bcf5`; engine_commit `83b5b7f18657`; pack `7d5f29731f58b888`; suite_commit `9d39dccadad6`

### ruler-streams

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 58.8 (58.8) | 105.9 (105.9) | 77.0 (77.0) | 92.2 (92.2) | 0.15-0.21 s |
| 2 | 98.3 (49.1) | 150.2 (75.1) | 111.9 (55.9) | 127.2 (63.6) | 0.33-0.41 s |
| 4 | 134.7 (33.9) | 202.8 (51.2) | 160.7 (41.0) | 223.8 (53.7) | 0.52-0.84 s |

Engine rounds (ruler-streams):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 3.115 | 3.03 | 70% | 37.33 | 12 |
| 2 | 3.189 | 2.92 | 75% | 52.33 | 27 |
| 4 | 3.027 | 2.618 | 77% | 67.37 | 50 |

### checks

| check | result |
|---|---|
| memory-idle | measured: head 3.7 GiB available; worker 6.6 GiB available |

## 2026-12-31 20:58: run `20261231-205825-prefill`

Plan prefill, done; served as `DeepSeek-V4.1-Flash-1214-DERISKED`.

Serving: image `2ae3453bd2c0bcf5`; engine_commit `83b5b7f18657`; pack `7d5f29731f58b888`; suite_commit `9d39dccadad6`

### checks

| check | result |
|---|---|
| memory-idle | measured: head 3.8 GiB available; worker 6.6 GiB available |
| prefill-off | pass: 2072 tokens 3083.3 tok/s (0.672 s), 8219 tokens 3865.9 tok/s (2.126 s), 32789 tokens 4241.2 tok/s (7.731 s), 131096 tokens 3506.4 tok/s (37.388 s) |
| prefill-thinking | pass: 2097 tokens 2276.9 tok/s (0.921 s), 8241 tokens 2809.8 tok/s (2.933 s), 32819 tokens 2985.4 tok/s (10.993 s), 131125 tokens 2973.4 tok/s (44.1 s) |
| memory-busy | measured: head 3.8 GiB available; worker 6.6 GiB available |

## 2026-12-31 20:53: run `20261231-205300-logic`

Plan logic, done; served as `DeepSeek-V4.1-Flash-1214-DERISKED`.

Serving: image `2ae3453bd2c0bcf5`; engine_commit `83b5b7f18657`; pack `7d5f29731f58b888`; suite_commit `9d39dccadad6`

### suite

| check | passed |
|---|---:|
| mmlu | 49/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 39.0 | 16384 | 500.5 | 0.0 | 12.82 | - |
| thinking on | 10/10 (100.0%) | 35.3 | 50176 | 352.4 | 972.0 | 9.99 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 27.9 | 26.5 | 0.95 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 81.6 | 45.8 | 1.78x | 1/4 | 2.81 tok/rnd (68%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 972 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 49/57 (86.0%, 57 subj x 1); 0 errors, 0 cut, 23.1 tok/s (60s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 34.8 tok/s (71s) |
| prefill | pass: 4121 tokens 1064.9 tok/s (3.87 s), 16406 tokens 2926.0 tok/s (5.607 s), 32790 tokens 4070.3 tok/s (8.056 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 22094 tokens; turn1 12219 tok @ 2930.9 tok/s (4.169s), warm cache 88.5% (avg ttft 1.11s), 12.2 s |
| structured | FAIL: 18/18 obey, drafted == plain 9/12; a bad regex -> 400; failed json_object/sampled drafted != plain, guided_json/greedy drafted != plain, guided_json/sampled drafted != plain |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 27.9 tok/s |
| speculative | FAIL: drafted 81.6 vs plain 45.8 tok/s (1.78x); greedy parity 1/4 (diff: prose, code, list); engine 2.81 tok/rnd, 68% accept, 34.4 ms/rnd |

