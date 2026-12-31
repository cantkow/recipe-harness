# Ling-3.3-flash (EXL3 2.5bpw mul1 + DSpark) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `ling-33-flash-exl3-2p5bpw-dspark-m5-ultra-512`: inclusionAI/Ling-3.3-flash EXL3 2.5 bpw (mul1 routed MoE, lossless BF16 backbone/CSA/vision via TF_LING_BACKBONE=bf16, 191.86 GiB) + official inclusionAI/Ling-3.3-flash-dspark BF16 drafter (clean weights rev 5f452e1905d3, config rev 209b980dcb8f), TensorFold native Metal (--context 1048576 --parallel 1 --vision --drafter) on 1x Apple M5 Ultra (512 GB unified, macOS). Engine: TensorFold native, Metal (Ling-3.3 EXL3 2.5bpw mul1 + BF16 backbone + Metal 4 NAX + BailingCSAIndexer + DSpark + vision). Weights: EXL3 2.5bpw (FP8 backbone), 564.5B params, 178.1 GiB weights, 190.1 GiB disk (178.12 GiB EXL3 checkpoint + 11.97 GiB BF16 DSpark drafter). Recipe: [github.com/cantkow/ling-33-flash-exl3-2p5bpw-m5-ultra](https://github.com/cantkow/ling-33-flash-exl3-2p5bpw-m5-ultra). Rendered from `stats/ling-33-flash-exl3-2p5bpw-dspark-m5-ultra-512.json` (8 runs); aggregate tok/s, total (a stream).

## 2026-12-26 21:42: run `20261226-214240-voxel-demo94`

Plan voxel-demo94, done; served as `Ling-3.3-flash-EXL3-2.5bpw`.

Serving: engine_commit `7ce16ac88c`; binary_sha256 `1ab79406035c3a7fef6be8a062e01ab2a63ffc263d4fbb52fbd45d06b8d98733`; served_model `{"object": "list", "data": [{"id": "Ling-3.3-flash-EXL3-2.5bpw", "object": "model", "creat`; checkpoint `Ling-3.3-flash-EXL3-2.5bpw (mul1, 191.86 GiB, from inclusionAI/Ling-3.3-flash@dc830a57e4d0`; chip `Apple M5 Ultra; 549755813888; 471040`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Second Voxelity '94 (90s Voxel Demoscene) | both | FAIL | 6/6 | 0 | 0 | 0 | - | 43.0 |

![Second Voxelity '94 (90s Voxel Demoscene)](voxel/ling-33-flash-exl3-2p5bpw-dspark-m5-ultra-512/second-voxelity-94.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/ling-33-flash-exl3-2p5bpw-dspark-m5-ultra-512/second-voxelity-94.scene.html) · [local scene html](voxel/ling-33-flash-exl3-2p5bpw-dspark-m5-ultra-512/second-voxelity-94.scene.html).

Run yourself: `python3 -m harness voxel <target-or-url> --scene second-voxelity-94 --open`

### checks

| check | result |
|---|---|
| voxel-second-voxelity-94 | FAIL: 0/2 voxel 'second-voxelity-94' clean, 0/2 rendered (43.0 tok/s); failed: direct: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: shader compile; at compile (voxel-second-voxelity-94.direct.scene.html:615:11); at voxel-second-voxelity-94.direct.scene.html:621:23); thinking: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: SyntaxError: Unexpected token '}') |

## 2026-12-26 20:04: run `20261226-200431-voxel-demo94`

Plan voxel-demo94, done; served as `Ling-3.3-flash-EXL3-2.5bpw`.

Serving: engine_commit `7ce16ac88c`; binary_sha256 `1ab79406035c3a7fef6be8a062e01ab2a63ffc263d4fbb52fbd45d06b8d98733`; served_model `{"object": "list", "data": [{"id": "Ling-3.3-flash-EXL3-2.5bpw", "object": "model", "creat`; checkpoint `Ling-3.3-flash-EXL3-2.5bpw (mul1, 191.86 GiB, from inclusionAI/Ling-3.3-flash@dc830a57e4d0`; chip `Apple M5 Ultra; 549755813888; 471040`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Second Voxelity '94 (90s Voxel Demoscene) | both | FAIL | 6/6 | 0 | 0 | 0 | - | 44.4 |

![Second Voxelity '94 (90s Voxel Demoscene)](voxel/ling-33-flash-exl3-2p5bpw-dspark-m5-ultra-512/second-voxelity-94.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/ling-33-flash-exl3-2p5bpw-dspark-m5-ultra-512/second-voxelity-94.scene.html) · [local scene html](voxel/ling-33-flash-exl3-2p5bpw-dspark-m5-ultra-512/second-voxelity-94.scene.html).

Run yourself: `python3 -m harness voxel <target-or-url> --scene second-voxelity-94 --open`

### checks

| check | result |
|---|---|
| voxel-second-voxelity-94 | FAIL: 0/2 voxel 'second-voxelity-94' clean, 0/2 rendered (44.4 tok/s); failed: direct: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: ERROR: -1:-1: '' : Missing main(); #version 300 es; precision highp float;precision highp int;precision highp sampler2D;; layout(location=0) in vec2 p;; at sh (voxel-second-voxelity-94.direct.scene.html:77:56); at pr (voxel-seco); thinking: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: ERROR: 0:263: 'half' : Illegal use of reserved word; ERROR: 0:263: 'half' : syntax error; at compile (voxel-second-voxelity-94.thinking.scene.html:844:11); at program (voxel-second-voxelity-94.thinking.scene.html:851:21); at) |

## 2026-12-26 19:02: run `20261226-190229-voxel-coral`

Plan voxel-coral, done; served as `Ling-3.3-flash-EXL3-2.5bpw`.

Serving: engine_commit `7ce16ac88c`; binary_sha256 `1ab79406035c3a7fef6be8a062e01ab2a63ffc263d4fbb52fbd45d06b8d98733`; served_model `{"object": "list", "data": [{"id": "Ling-3.3-flash-EXL3-2.5bpw", "object": "model", "creat`; checkpoint `Ling-3.3-flash-EXL3-2.5bpw (mul1, 191.86 GiB, from inclusionAI/Ling-3.3-flash@dc830a57e4d0`; chip `Apple M5 Ultra; 549755813888; 471040`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Sunken Coral Metro Station | both | FAIL | 6/6 | 88 | 152 | 53 | 21.2 | 45.0 |

![The Sunken Coral Metro Station](voxel/ling-33-flash-exl3-2p5bpw-dspark-m5-ultra-512/sunken-coral-metro.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/ling-33-flash-exl3-2p5bpw-dspark-m5-ultra-512/sunken-coral-metro.scene.html) · [local scene html](voxel/ling-33-flash-exl3-2p5bpw-dspark-m5-ultra-512/sunken-coral-metro.scene.html) · [turntable / storyboard](voxel/ling-33-flash-exl3-2p5bpw-dspark-m5-ultra-512/sunken-coral-metro.turntable.png) · [z-fighting heatmap](voxel/ling-33-flash-exl3-2p5bpw-dspark-m5-ultra-512/sunken-coral-metro.zfight-heatmap.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene sunken-coral-metro --open`

### checks

| check | result |
|---|---|
| voxel-sunken-coral-metro | FAIL: 0/2 voxel 'sunken-coral-metro' clean, 2/2 rendered (45.0 tok/s); z-fighting worst=53px, coplanar=152, dup_voxels=88; failed: direct: duplicate/overlapping voxels (88 > 0), coplanar z-fighting face pairs (152 = 152 same-normal + 0 doubleside-opposing > 0), visual z-fighting detected during 3D rotation (worst angle 53 px across 4 patches, threshold 32 px); thinking: repetition loop in content |

## 2026-12-26 18:32: run `20261226-183243-voxel`

Plan voxel, done; served as `Ling-3.3-flash-EXL3-2.5bpw`.

Serving: engine_commit `7ce16ac88c`; binary_sha256 `1ab79406035c3a7fef6be8a062e01ab2a63ffc263d4fbb52fbd45d06b8d98733`; served_model `{"object": "list", "data": [{"id": "Ling-3.3-flash-EXL3-2.5bpw", "object": "model", "creat`; checkpoint `Ling-3.3-flash-EXL3-2.5bpw (mul1, 191.86 GiB, from inclusionAI/Ling-3.3-flash@dc830a57e4d0`; chip `Apple M5 Ultra; 549755813888; 471040`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Terraced Aqueduct & Botanical Glasshouse | both | FAIL | 6/6 | 165 | 251 | 619 | 30.1 | 42.1 |

![The Terraced Aqueduct & Botanical Glasshouse](voxel/ling-33-flash-exl3-2p5bpw-dspark-m5-ultra-512/terraced-aqueduct-glasshouse.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/ling-33-flash-exl3-2p5bpw-dspark-m5-ultra-512/terraced-aqueduct-glasshouse.scene.html) · [local scene html](voxel/ling-33-flash-exl3-2p5bpw-dspark-m5-ultra-512/terraced-aqueduct-glasshouse.scene.html) · [turntable / storyboard](voxel/ling-33-flash-exl3-2p5bpw-dspark-m5-ultra-512/terraced-aqueduct-glasshouse.turntable.png) · [z-fighting heatmap](voxel/ling-33-flash-exl3-2p5bpw-dspark-m5-ultra-512/terraced-aqueduct-glasshouse.zfight-heatmap.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene terraced-aqueduct-glasshouse --open`

### checks

| check | result |
|---|---|
| voxel-terraced-aqueduct | FAIL: 0/2 voxel 'terraced-aqueduct-glasshouse' clean, 2/2 rendered (42.1 tok/s); z-fighting worst=619px, coplanar=251, dup_voxels=165; failed: direct: duplicate/overlapping voxels (165 > 0), coplanar z-fighting face pairs (251 = 251 same-normal + 0 doubleside-opposing > 0), visual z-fighting detected during 3D rotation (worst angle 619 px across 35 patches, threshold 32 px); thinking: duplicate/overlapping voxels (29 > 0), coplanar z-fighting face pairs (121 = 121 same-normal + 0 doubleside-opposing > 0), visual z-fighting detected during 3D rotation (worst angle 141 px across 7 patches, threshold 32 px) |

## 2026-12-26 17:02: run `20261226-170254-torchlight-depths`

Plan torchlight-depths, done; served as `Ling-3.3-flash-EXL3-2.5bpw`.

Serving: engine_commit `7ce16ac88c`; binary_sha256 `1ab79406035c3a7fef6be8a062e01ab2a63ffc263d4fbb52fbd45d06b8d98733`; served_model `{"object": "list", "data": [{"id": "Ling-3.3-flash-EXL3-2.5bpw", "object": "model", "creat`; checkpoint `Ling-3.3-flash-EXL3-2.5bpw (mul1, 191.86 GiB, from inclusionAI/Ling-3.3-flash@dc830a57e4d0`; chip `Apple M5 Ultra; 549755813888; 471040`

### 3d game benchmarks

| game | category | mode | status | themes | live fps | hero dist | handover | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---|---:|---:|
| Torchlight Depths: Self-Playing 3D Isometric Dungeon | 3D Isometric Action Game (Three.js) | both | FAIL | 8/8 | 47.5 | 0.0 | OK | 1.0 | 81.2 |

![Torchlight Depths: Self-Playing 3D Isometric Dungeon](demos/ling-33-flash-exl3-2p5bpw-dspark-m5-ultra-512/torchlight-depths.hero.png)

Artifacts: [play live game](https://recipes.c21r.com/demos/ling-33-flash-exl3-2p5bpw-dspark-m5-ultra-512/torchlight-depths.scene.html) · [local game html](demos/ling-33-flash-exl3-2p5bpw-dspark-m5-ultra-512/torchlight-depths.scene.html) · [8-frame gameplay storyboard](demos/ling-33-flash-exl3-2p5bpw-dspark-m5-ultra-512/torchlight-depths.turntable.png).

Prompt credit: [@loktar00](https://x.com/loktar00/status/2135188103421657434)

Run yourself: `python3 -m harness run <target> --plan torchlight-depths --no-restart`

### checks

| check | result |
|---|---|
| demo-torchlight-depths | FAIL: 0/2 gpu-demo 'torchlight-depths' clean, 1/2 rendered (81.2 tok/s); game live fps=47.5, hero_dist=0.00, motion=1.0; failed: direct: console error: THREE.WebGLProgram: Shader Error 0 - VALIDATE_STATUS false; Program Info Log: Fragment shader is not compiled.; FRAGMENT; ERROR: 0:150: '=' : dimension mismatch; ERROR: 0:150: '=' : cannot convert from 'highp float' to 'highp 2-component vec, repaired on attempt 3/3 (attempt 1: JS exception: TypeError: Cannot read properties of undefined (reading 'set'); at genFloor (demo-torchlight-depths.direct.scene.html:639:1); thinking: JS exception: TypeError: hero.maxHP is not a function; at resetHero (demo-torchlight-depths.thinking.scene.html:976:16); at newRun (demo-torchlight-depths.thinking.scene.html:2221:3); at demo-torchlight-depths.thinking.scene.html:2401:1, missing window.__game with state() and act(name, args), game loop stalled (raf_frames=3), game frames did not animate (max_motion_delta=0.11) |

## 2026-12-26 13:57: run `20261226-135711-demo-suite`

Plan demo-suite, done; served as `Ling-3.3-flash-EXL3-2.5bpw`.

Serving: engine_commit `7ce16ac88c`; binary_sha256 `1ab79406035c3a7fef6be8a062e01ab2a63ffc263d4fbb52fbd45d06b8d98733`; served_model `{"object": "list", "data": [{"id": "Ling-3.3-flash-EXL3-2.5bpw", "object": "model", "creat`; checkpoint `Ling-3.3-flash-EXL3-2.5bpw (mul1, 191.86 GiB, from inclusionAI/Ling-3.3-flash@dc830a57e4d0`; chip `Apple M5 Ultra; 549755813888; 471040`

### gpu demos

| demo | category | mode | status | themes | shader errors | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---:|
| Event Horizon: Relativistic Black Hole | Relativistic Raytracing | both | PASS | 6/6 | 0 | 5.6 | 46.3 |
| Aurelia: Infinite Fractal Cathedral | SDF Fractal Raymarching | both | FAIL | 5/6 | 0 | 2.5 | 44.3 |
| Aether Drift: 100K GPU Curl-Noise Particles | GPGPU Particle Simulation | both | FAIL | 6/6 | 0 | 15.7 | 53.2 |
| Mercuria '94: Liquid Chrome & Prismatic Glass | PBR Raytraced Reflections & Dispersion | both | FAIL | 6/6 | 0 | 92.1 | 42.5 |
| Chroma Fluid: GPU Navier-Stokes & Cymatics | GPU PDE Fluid Dynamics | both | FAIL | 6/6 | 0 | 6.4 | 45.8 |

![Event Horizon: Relativistic Black Hole](demos/ling-33-flash-exl3-2p5bpw-dspark-m5-ultra-512/black-hole-lensing.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/ling-33-flash-exl3-2p5bpw-dspark-m5-ultra-512/black-hole-lensing.scene.html) · [local demo html](demos/ling-33-flash-exl3-2p5bpw-dspark-m5-ultra-512/black-hole-lensing.scene.html) · [8-frame storyboard](demos/ling-33-flash-exl3-2p5bpw-dspark-m5-ultra-512/black-hole-lensing.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene black-hole-lensing --open`

![Aurelia: Infinite Fractal Cathedral](demos/ling-33-flash-exl3-2p5bpw-dspark-m5-ultra-512/fractal-golden-cathedral.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/ling-33-flash-exl3-2p5bpw-dspark-m5-ultra-512/fractal-golden-cathedral.scene.html) · [local demo html](demos/ling-33-flash-exl3-2p5bpw-dspark-m5-ultra-512/fractal-golden-cathedral.scene.html) · [8-frame storyboard](demos/ling-33-flash-exl3-2p5bpw-dspark-m5-ultra-512/fractal-golden-cathedral.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene fractal-golden-cathedral --open`

![Aether Drift: 100K GPU Curl-Noise Particles](demos/ling-33-flash-exl3-2p5bpw-dspark-m5-ultra-512/gpu-curl-particles.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/ling-33-flash-exl3-2p5bpw-dspark-m5-ultra-512/gpu-curl-particles.scene.html) · [local demo html](demos/ling-33-flash-exl3-2p5bpw-dspark-m5-ultra-512/gpu-curl-particles.scene.html) · [8-frame storyboard](demos/ling-33-flash-exl3-2p5bpw-dspark-m5-ultra-512/gpu-curl-particles.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene gpu-curl-particles --open`

![Mercuria '94: Liquid Chrome & Prismatic Glass](demos/ling-33-flash-exl3-2p5bpw-dspark-m5-ultra-512/chrome-glass-kinetics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/ling-33-flash-exl3-2p5bpw-dspark-m5-ultra-512/chrome-glass-kinetics.scene.html) · [local demo html](demos/ling-33-flash-exl3-2p5bpw-dspark-m5-ultra-512/chrome-glass-kinetics.scene.html) · [8-frame storyboard](demos/ling-33-flash-exl3-2p5bpw-dspark-m5-ultra-512/chrome-glass-kinetics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene chrome-glass-kinetics --open`

![Chroma Fluid: GPU Navier-Stokes & Cymatics](demos/ling-33-flash-exl3-2p5bpw-dspark-m5-ultra-512/navier-stokes-cymatics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/ling-33-flash-exl3-2p5bpw-dspark-m5-ultra-512/navier-stokes-cymatics.scene.html) · [local demo html](demos/ling-33-flash-exl3-2p5bpw-dspark-m5-ultra-512/navier-stokes-cymatics.scene.html) · [8-frame storyboard](demos/ling-33-flash-exl3-2p5bpw-dspark-m5-ultra-512/navier-stokes-cymatics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene navier-stokes-cymatics --open`

### checks

| check | result |
|---|---|
| demo-black-hole-lensing | pass: 2/2 gpu-demo 'black-hole-lensing' clean, 2/2 rendered (46.3 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0 |
| demo-fractal-golden-cathedral | FAIL: 1/2 gpu-demo 'fractal-golden-cathedral' clean, 2/2 rendered (44.3 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: demo timeline did not animate (min_orbit_delta=0.0) |
| demo-gpu-curl-particles | FAIL: 0/2 gpu-demo 'gpu-curl-particles' clean, 1/2 rendered (53.2 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Uncaught); thinking: repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: shader: ERROR: 0:103: '-' : wrong operand types - no operation '-) |
| demo-chrome-glass-kinetics | FAIL: 1/2 gpu-demo 'chrome-glass-kinetics' clean, 1/2 rendered (42.5 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: Shader compile: ERROR: 0:47: 'half' : Illegal use of reserved word; ERROR: 0:47: 'half' : syntax error; at compile (demo-chrome-glass-kinetics.direct.scene.html:598:11); at demo-chrome-glass-kinetics.direct.scene.html:604:23) |
| demo-navier-stokes-cymatics | FAIL: 1/2 gpu-demo 'navier-stokes-cymatics' clean, 2/2 rendered (45.8 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: demo timeline did not animate (min_orbit_delta=0.0) |

## 2026-12-26 06:36: run `20261226-063631-logic`

Plan logic, done; served as `Ling-3.3-flash-EXL3-2.5bpw`.

Serving: engine_commit `7ce16ac88c`; binary_sha256 `1ab79406035c3a7fef6be8a062e01ab2a63ffc263d4fbb52fbd45d06b8d98733`; served_model `{"object": "list", "data": [{"id": "Ling-3.3-flash-EXL3-2.5bpw", "object": "model", "creat`; checkpoint `Ling-3.3-flash-EXL3-2.5bpw (mul1, 191.86 GiB, from inclusionAI/Ling-3.3-flash@dc830a57e4d0`; chip `Apple M5 Ultra; 549755813888; 471040`

### suite

| check | passed |
|---|---:|
| mmlu | 50/57 |
| gsm8k | 48/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 47.9 | 16384 | 963.8 | 0.0 | 20.14 | adversarial-pigeonhole |
| thinking on | 10/10 (100.0%) | 44.3 | 50176 | 1369.1 | 3711.8 | 30.93 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 33.0 | 48.3 | 1.47 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 47.0 | 15.2 | 3.09x | 4/4 | 3.39 tok/rnd (48%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: adversarial-pigeonhole); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 3711 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 50/57 (87.7%, 57 subj x 1); 0 errors, 2 cut, 41.6 tok/s (382s) |
| gsm8k | measured: gsm8k (thinking off): 48/50 (96.0%); 0 errors, 1 cut, 52.8 tok/s (244s) |
| prefill | pass: 4142 tokens 997.6 tok/s (4.152 s), 16428 tokens 1014.6 tok/s (16.192 s), 32813 tokens 975.2 tok/s (33.648 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 24025 tokens; turn1 13176 tok @ 905.3 tok/s (14.555s), warm cache 88.4% (avg ttft 3.42s), 31.7 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 33.0 tok/s |
| speculative | pass: drafted 47.0 vs plain 15.2 tok/s (3.09x); greedy parity 4/4 exact; engine 3.39 tok/rnd, 48% accept, 72.1 ms/rnd |

## 2026-12-26 06:15: run `20261226-061510-logic`

Plan logic, done; served as `Ling-3.3-flash-EXL3-2.5bpw`.

Serving: engine_commit `7ce16ac88c`; binary_sha256 `1ab79406035c3a7fef6be8a062e01ab2a63ffc263d4fbb52fbd45d06b8d98733`; served_model `{"object": "list", "data": [{"id": "Ling-3.3-flash-EXL3-2.5bpw", "object": "model", "creat`; checkpoint `Ling-3.3-flash-EXL3-2.5bpw (mul1, 191.86 GiB, from inclusionAI/Ling-3.3-flash@dc830a57e4d0`; chip `Apple M5 Ultra; 549755813888; 471040`

### suite

| check | passed |
|---|---:|
| mmlu | 48/57 |
| gsm8k | 48/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 67.6 | 16384 | 876.3 | 0.0 | 12.96 | adversarial-pigeonhole |
| thinking on | 10/10 (100.0%) | 53.0 | 50176 | 1562.1 | 4506.0 | 29.49 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 37.1 | 45.5 | 1.23 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 60.8 | 31.2 | 1.95x | 4/4 | 3.34 tok/rnd (47%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: adversarial-pigeonhole); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 4506 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 48/57 (84.2%, 57 subj x 1); 0 errors, 1 cut, 52.5 tok/s (308s) |
| gsm8k | measured: gsm8k (thinking off): 48/50 (96.0%); 0 errors, 1 cut, 65.3 tok/s (185s) |
| prefill | pass: 4144 tokens 1003.1 tok/s (4.131 s), 16431 tokens 1010.3 tok/s (16.264 s), 32816 tokens 978.7 tok/s (33.531 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 24046 tokens; turn1 13197 tok @ 907.6 tok/s (14.541s), warm cache 88.4% (avg ttft 3.29s), 31.1 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 37.1 tok/s |
| speculative | pass: drafted 60.8 vs plain 31.2 tok/s (1.95x); greedy parity 4/4 exact; engine 3.34 tok/rnd, 47% accept, 54.9 ms/rnd |

