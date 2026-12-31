# Hy4.1-flash EXL3 3.0bpw (mul1 + DFly2.1) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `hy41-flash-exl3-3bpw-m5-ultra-512`: tencent/Hy4.1-flash EXL3 mul1 (3.0 bpw routed experts, lossless BF16 backbone + 4x BF16 Engram NVMe + 5L DFly2.1 built-in drafter + 27L SigLIP2 ViT, from official BF16 rev e08355106a42), TensorFold native Metal 4 NAX (--context 131072 --parallel 1 --vision) on one Apple M5 Ultra (512 GB unified, macOS). Engine: TensorFold native, Metal 4 NAX (hy4_flash EXL3 mul1 routed experts + BF16 backbone + DFly2.1 + vision). Weights: EXL3 3.0bpw (BF16 dense), 220.3B params. Rendered from `stats/hy41-flash-exl3-3bpw-m5-ultra-512.json` (5 runs); aggregate tok/s, total (a stream).

## 2026-12-29 01:29: run `20261229-012923-demo-suite`

Plan demo-suite, done; served as `Hy4.1-flash-EXL3-3.0bpw`.

Serving: engine_commit `25f2142880`; binary_sha256 `ea1a199ce72375388bf194d11c462854a13028f0ba460898143bc913ae6be644`; served_model `{"object": "list", "data": [{"id": "Hy4.1-flash-EXL3-3.0bpw", "object": "model", "created"`; checkpoint `Hy4.1-flash-EXL3-3.0bpw (mul1 routed experts from tencent/Hy4.1-flash@e08355106a4203e212bc`; chip `Apple M5 Ultra; 549755813888; 471040`

### gpu demos

| demo | category | mode | status | themes | shader errors | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---:|
| Event Horizon: Relativistic Black Hole | Relativistic Raytracing | both | PASS | 6/6 | 0 | 18.4 | 40.6 |
| Aurelia: Infinite Fractal Cathedral | SDF Fractal Raymarching | both | FAIL | 6/6 | 0 | 17.9 | 47.4 |
| Aether Drift: 100K GPU Curl-Noise Particles | GPGPU Particle Simulation | both | FAIL | 6/6 | 0 | 1.5 | 47.5 |
| Mercuria '94: Liquid Chrome & Prismatic Glass | PBR Raytraced Reflections & Dispersion | both | FAIL | 6/6 | 0 | 0.0 | 47.3 |
| Chroma Fluid: GPU Navier-Stokes & Cymatics | GPU PDE Fluid Dynamics | both | PASS | 6/6 | 0 | 34.8 | 42.3 |

![Event Horizon: Relativistic Black Hole](demos/hy41-flash-exl3-3bpw-m5-ultra-512/black-hole-lensing.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/hy41-flash-exl3-3bpw-m5-ultra-512/black-hole-lensing.scene.html) · [local demo html](demos/hy41-flash-exl3-3bpw-m5-ultra-512/black-hole-lensing.scene.html) · [8-frame storyboard](demos/hy41-flash-exl3-3bpw-m5-ultra-512/black-hole-lensing.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene black-hole-lensing --open`

![Aurelia: Infinite Fractal Cathedral](demos/hy41-flash-exl3-3bpw-m5-ultra-512/fractal-golden-cathedral.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/hy41-flash-exl3-3bpw-m5-ultra-512/fractal-golden-cathedral.scene.html) · [local demo html](demos/hy41-flash-exl3-3bpw-m5-ultra-512/fractal-golden-cathedral.scene.html) · [8-frame storyboard](demos/hy41-flash-exl3-3bpw-m5-ultra-512/fractal-golden-cathedral.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene fractal-golden-cathedral --open`

![Aether Drift: 100K GPU Curl-Noise Particles](demos/hy41-flash-exl3-3bpw-m5-ultra-512/gpu-curl-particles.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/hy41-flash-exl3-3bpw-m5-ultra-512/gpu-curl-particles.scene.html) · [local demo html](demos/hy41-flash-exl3-3bpw-m5-ultra-512/gpu-curl-particles.scene.html) · [8-frame storyboard](demos/hy41-flash-exl3-3bpw-m5-ultra-512/gpu-curl-particles.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene gpu-curl-particles --open`

![Mercuria '94: Liquid Chrome & Prismatic Glass](demos/hy41-flash-exl3-3bpw-m5-ultra-512/chrome-glass-kinetics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/hy41-flash-exl3-3bpw-m5-ultra-512/chrome-glass-kinetics.scene.html) · [local demo html](demos/hy41-flash-exl3-3bpw-m5-ultra-512/chrome-glass-kinetics.scene.html) · [8-frame storyboard](demos/hy41-flash-exl3-3bpw-m5-ultra-512/chrome-glass-kinetics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene chrome-glass-kinetics --open`

![Chroma Fluid: GPU Navier-Stokes & Cymatics](demos/hy41-flash-exl3-3bpw-m5-ultra-512/navier-stokes-cymatics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/hy41-flash-exl3-3bpw-m5-ultra-512/navier-stokes-cymatics.scene.html) · [local demo html](demos/hy41-flash-exl3-3bpw-m5-ultra-512/navier-stokes-cymatics.scene.html) · [8-frame storyboard](demos/hy41-flash-exl3-3bpw-m5-ultra-512/navier-stokes-cymatics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene navier-stokes-cymatics --open`

### checks

| check | result |
|---|---|
| demo-black-hole-lensing | pass: 2/2 gpu-demo 'black-hole-lensing' clean, 2/2 rendered (40.6 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0 |
| demo-fractal-golden-cathedral | FAIL: 1/2 gpu-demo 'fractal-golden-cathedral' clean, 2/2 rendered (47.4 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: repaired on attempt 3/3 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: FBO incomplete; at makeFBO (demo-fractal-golden-cathedral.dire) |
| demo-gpu-curl-particles | FAIL: 0/2 gpu-demo 'gpu-curl-particles' clean, 2/2 rendered (47.5 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: floor.vs: ERROR: 0:6: '*' : wrong operand types - no operation '*); thinking: demo timeline did not animate (min_orbit_delta=1.53) |
| demo-chrome-glass-kinetics | FAIL: 0/2 gpu-demo 'chrome-glass-kinetics' clean, 2/2 rendered (47.3 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: demo timeline did not animate (min_orbit_delta=0.0), repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: ERROR: 0:106: 'assign' : cannot convert from 'highp 2X2 matrix of); thinking: repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: ERROR: Recursive function call in the following call chain: trace) |
| demo-navier-stokes-cymatics | pass: 2/2 gpu-demo 'navier-stokes-cymatics' clean, 2/2 rendered (42.3 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0 |

## 2026-12-29 00:12: run `20261229-001257-torchlight-depths`

Plan torchlight-depths, done; served as `Hy4.1-flash-EXL3-3.0bpw`.

Serving: engine_commit `25f2142880`; binary_sha256 `ea1a199ce72375388bf194d11c462854a13028f0ba460898143bc913ae6be644`; served_model `{"object": "list", "data": [{"id": "Hy4.1-flash-EXL3-3.0bpw", "object": "model", "created"`; checkpoint `Hy4.1-flash-EXL3-3.0bpw (mul1 routed experts from tencent/Hy4.1-flash@e08355106a4203e212bc`; chip `Apple M5 Ultra; 549755813888; 471040`

### 3d game benchmarks

| game | category | mode | status | themes | live fps | hero dist | handover | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---|---:|---:|
| Torchlight Depths: Self-Playing 3D Isometric Dungeon | 3D Isometric Action Game (Three.js) | both | FAIL | 8/8 | 58.5 | 31.8 | OK | 11.9 | 37.8 |

![Torchlight Depths: Self-Playing 3D Isometric Dungeon](demos/hy41-flash-exl3-3bpw-m5-ultra-512/torchlight-depths.hero.png)

Artifacts: [play live game](https://recipes.c21r.com/demos/hy41-flash-exl3-3bpw-m5-ultra-512/torchlight-depths.scene.html) · [local game html](demos/hy41-flash-exl3-3bpw-m5-ultra-512/torchlight-depths.scene.html) · [8-frame gameplay storyboard](demos/hy41-flash-exl3-3bpw-m5-ultra-512/torchlight-depths.turntable.png).

Prompt credit: [@loktar00](https://x.com/loktar00/status/2135188103421657434)

Run yourself: `python3 -m harness run <target> --plan torchlight-depths --no-restart`

### checks

| check | result |
|---|---|
| demo-torchlight-depths | FAIL: 1/2 gpu-demo 'torchlight-depths' clean, 1/2 rendered (37.8 tok/s); game live fps=58.5, hero_dist=31.77, motion=11.9; failed: thinking: game did not render a WebGL canvas within 30s (exceptions: SyntaxError: Unexpected token '='), repaired on attempt 2/3 (attempt 1: finish=length) |

## 2026-12-28 23:29: run `20261228-232927-voxel-demo94`

Plan voxel-demo94, done; served as `Hy4.1-flash-EXL3-3.0bpw`.

Serving: engine_commit `25f2142880`; binary_sha256 `ea1a199ce72375388bf194d11c462854a13028f0ba460898143bc913ae6be644`; served_model `{"object": "list", "data": [{"id": "Hy4.1-flash-EXL3-3.0bpw", "object": "model", "created"`; checkpoint `Hy4.1-flash-EXL3-3.0bpw (mul1 routed experts from tencent/Hy4.1-flash@e08355106a4203e212bc`; chip `Apple M5 Ultra; 549755813888; 471040`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Second Voxelity '94 (90s Voxel Demoscene) | both | FAIL | 6/6 | 0 | 0 | 0 | 24.9 | 44.9 |

![Second Voxelity '94 (90s Voxel Demoscene)](voxel/hy41-flash-exl3-3bpw-m5-ultra-512/second-voxelity-94.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/hy41-flash-exl3-3bpw-m5-ultra-512/second-voxelity-94.scene.html) · [local scene html](voxel/hy41-flash-exl3-3bpw-m5-ultra-512/second-voxelity-94.scene.html) · [turntable / storyboard](voxel/hy41-flash-exl3-3bpw-m5-ultra-512/second-voxelity-94.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene second-voxelity-94 --open`

### checks

| check | result |
|---|---|
| voxel-second-voxelity-94 | FAIL: 0/2 voxel 'second-voxelity-94' clean, 1/2 rendered (44.9 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: ERROR: 0:244: '^' : wrong operand types - no operation '^' exists that takes a left-hand operand of type 'highp float' and a right operand of type 'highp float' (or there is no acceptable conversion); ERROR: 0:274: 'BEAT' : undeclared); thinking: repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: ERROR: 0:29: '+' : wrong operand types - no operation '+' exists ) |

## 2026-12-28 23:06: run `20261228-230603-voxel`

Plan voxel, done; served as `Hy4.1-flash-EXL3-3.0bpw`.

Serving: engine_commit `25f2142880`; binary_sha256 `ea1a199ce72375388bf194d11c462854a13028f0ba460898143bc913ae6be644`; served_model `{"object": "list", "data": [{"id": "Hy4.1-flash-EXL3-3.0bpw", "object": "model", "created"`; checkpoint `Hy4.1-flash-EXL3-3.0bpw (mul1 routed experts from tencent/Hy4.1-flash@e08355106a4203e212bc`; chip `Apple M5 Ultra; 549755813888; 471040`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Terraced Aqueduct & Botanical Glasshouse | both | FAIL | 6/6 | 1 | 73 | 18 | 28.4 | 39.2 |

![The Terraced Aqueduct & Botanical Glasshouse](voxel/hy41-flash-exl3-3bpw-m5-ultra-512/terraced-aqueduct-glasshouse.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/hy41-flash-exl3-3bpw-m5-ultra-512/terraced-aqueduct-glasshouse.scene.html) · [local scene html](voxel/hy41-flash-exl3-3bpw-m5-ultra-512/terraced-aqueduct-glasshouse.scene.html) · [turntable / storyboard](voxel/hy41-flash-exl3-3bpw-m5-ultra-512/terraced-aqueduct-glasshouse.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene terraced-aqueduct-glasshouse --open`

### checks

| check | result |
|---|---|
| voxel-terraced-aqueduct | FAIL: 0/2 voxel 'terraced-aqueduct-glasshouse' clean, 2/2 rendered (39.2 tok/s); z-fighting worst=18px, coplanar=73, dup_voxels=1; failed: direct: duplicate/overlapping voxels (1 > 0), coplanar z-fighting face pairs (73 = 73 same-normal + 0 doubleside-opposing > 0); thinking: coplanar z-fighting face pairs (72 = 72 same-normal + 0 doubleside-opposing > 0) |

## 2026-12-28 22:49: run `20261228-224949-logic`

Plan logic, done; served as `Hy4.1-flash-EXL3-3.0bpw`.

Serving: engine_commit `25f2142880`; binary_sha256 `ea1a199ce72375388bf194d11c462854a13028f0ba460898143bc913ae6be644`; served_model `{"object": "list", "data": [{"id": "Hy4.1-flash-EXL3-3.0bpw", "object": "model", "created"`; checkpoint `Hy4.1-flash-EXL3-3.0bpw (mul1 routed experts from tencent/Hy4.1-flash@e08355106a4203e212bc`; chip `Apple M5 Ultra; 549755813888; 471040`

### suite

| check | passed |
|---|---:|
| mmlu | 51/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 65.8 | 16384 | 618.2 | 0.0 | 9.39 | - |
| thinking on | 10/10 (100.0%) | 56.7 | 50176 | 713.2 | 2088.6 | 12.58 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 28.8 | 55.7 | 1.93 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 52.8 | 33.7 | 1.57x | 4/4 | 2.45 tok/rnd (32%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2088 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 51/57 (89.5%, 57 subj x 1); 0 errors, 0 cut, 38.1 tok/s (210s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 58.7 tok/s (216s) |
| prefill | pass: 4663 tokens 1292.8 tok/s (3.607 s), 18616 tokens 1691.3 tok/s (11.007 s), 37178 tokens 1778.7 tok/s (20.902 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21501 tokens; turn1 11728 tok @ 1460.7 tok/s (8.029s), warm cache 88.4% (avg ttft 2.3s), 22.3 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | FAIL: 3/5 tool cases right; failed named (finish length); named/stream (finish length) |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 28.8 tok/s |
| speculative | pass: drafted 52.8 vs plain 33.7 tok/s (1.57x); greedy parity 4/4 exact; engine 2.45 tok/rnd, 32% accept, 46.4 ms/rnd |

