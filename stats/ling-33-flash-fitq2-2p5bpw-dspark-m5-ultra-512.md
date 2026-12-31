# Ling-3.3-flash (FITQ2 2.5bpw fq2p5 + DSpark) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `ling-33-flash-fitq2-2p5bpw-dspark-m5-ultra-512`: inclusionAI/Ling-3.3-flash FITQ 2.0 2.5 bpw (fq2p5 routed MoE, lossless BF16 backbone/CSA/vision via TF_LING_BACKBONE=bf16, 191.66 GiB) + official inclusionAI/Ling-3.3-flash-dspark BF16 drafter (clean weights rev 5f452e1905d3, config rev 209b980dcb8f), TensorFold native Metal (--context 1048576 --parallel 1 --vision --drafter) on 1x Apple M5 Ultra (512 GB unified, macOS). Engine: TensorFold native, Metal (Ling-3.3 FITQ2 2.5bpw fq2p5 + BF16 backbone + Metal 4 NAX + BailingCSAIndexer + DSpark + vision). Weights: FITQ 2.0 2.5bpw (FP8 backbone), 564.5B params, 177.9 GiB weights, 190.0 GiB disk (178.01 GiB FITQ 2.0 checkpoint + 11.97 GiB BF16 DSpark drafter). Recipe: [github.com/cantkow/ling-33-flash-fitq2-2p5bpw-m5-ultra](https://github.com/cantkow/ling-33-flash-fitq2-2p5bpw-m5-ultra). Rendered from `stats/ling-33-flash-fitq2-2p5bpw-dspark-m5-ultra-512.json` (7 runs); aggregate tok/s, total (a stream).

## 2026-12-26 21:42: run `20261226-214241-voxel-demo94`

Plan voxel-demo94, done; served as `Ling-3.3-flash-FITQ2-2.5bpw`.

Serving: engine_commit `7ce16ac88c`; binary_sha256 `1ab79406035c3a7fef6be8a062e01ab2a63ffc263d4fbb52fbd45d06b8d98733`; served_model `{"object": "list", "data": [{"id": "Ling-3.3-flash-FITQ2-2.5bpw", "object": "model", "crea`; checkpoint `Ling-3.3-flash-FITQ2-2.5bpw (fq2p5, 191.66 GiB, from inclusionAI/Ling-3.3-flash@dc830a57e4`; chip `Apple M5 Ultra; 549755813888; 491520`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Second Voxelity '94 (90s Voxel Demoscene) | both | FAIL | 6/6 | 0 | 0 | 0 | 1.8 | 83.8 |

![Second Voxelity '94 (90s Voxel Demoscene)](voxel/ling-33-flash-fitq2-2p5bpw-dspark-m5-ultra-512/second-voxelity-94.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/ling-33-flash-fitq2-2p5bpw-dspark-m5-ultra-512/second-voxelity-94.scene.html) · [local scene html](voxel/ling-33-flash-fitq2-2p5bpw-dspark-m5-ultra-512/second-voxelity-94.scene.html) · [turntable / storyboard](voxel/ling-33-flash-fitq2-2p5bpw-dspark-m5-ultra-512/second-voxelity-94.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene second-voxelity-94 --open`

### checks

| check | result |
|---|---|
| voxel-second-voxelity-94 | FAIL: 0/2 voxel 'second-voxelity-94' clean, 1/2 rendered (83.8 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Uncaught); thinking: demo timeline did not animate (min_orbit_delta=1.76), repaired on attempt 3/3 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: shader compile; at compile (voxel-second-voxelity-94.thinking.) |

## 2026-12-26 19:41: run `20261226-194147-voxel-demo94`

Plan voxel-demo94, done; served as `Ling-3.3-flash-FITQ2-2.5bpw`.

Serving: engine_commit `7ce16ac88c`; binary_sha256 `1ab79406035c3a7fef6be8a062e01ab2a63ffc263d4fbb52fbd45d06b8d98733`; served_model `{"object": "list", "data": [{"id": "Ling-3.3-flash-FITQ2-2.5bpw", "object": "model", "crea`; checkpoint `Ling-3.3-flash-FITQ2-2.5bpw (fq2p5, 191.66 GiB, from inclusionAI/Ling-3.3-flash@dc830a57e4`; chip `Apple M5 Ultra; 549755813888; 491520`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Second Voxelity '94 (90s Voxel Demoscene) | both | FAIL | 6/6 | 0 | 0 | 0 | - | 42.7 |

![Second Voxelity '94 (90s Voxel Demoscene)](voxel/ling-33-flash-fitq2-2p5bpw-dspark-m5-ultra-512/second-voxelity-94.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/ling-33-flash-fitq2-2p5bpw-dspark-m5-ultra-512/second-voxelity-94.scene.html) · [local scene html](voxel/ling-33-flash-fitq2-2p5bpw-dspark-m5-ultra-512/second-voxelity-94.scene.html).

Run yourself: `python3 -m harness voxel <target-or-url> --scene second-voxelity-94 --open`

### checks

| check | result |
|---|---|
| voxel-second-voxelity-94 | FAIL: 0/2 voxel 'second-voxelity-94' clean, 0/2 rendered (42.7 tok/s); failed: direct: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Uncaught); thinking: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: Shader compile failed: ERROR: 0:274: 'half' : Illegal use of reserved word; ERROR: 0:274: 'half' : syntax error; at compileShader (voxel-second-voxelity-94.thinking.scene.html:127:11); at makeProgram (voxel-second-voxelity-94.t) |

## 2026-12-26 19:00: run `20261226-190027-voxel-coral`

Plan voxel-coral, done; served as `Ling-3.3-flash-FITQ2-2.5bpw`.

Serving: engine_commit `7ce16ac88c`; binary_sha256 `1ab79406035c3a7fef6be8a062e01ab2a63ffc263d4fbb52fbd45d06b8d98733`; served_model `{"object": "list", "data": [{"id": "Ling-3.3-flash-FITQ2-2.5bpw", "object": "model", "crea`; checkpoint `Ling-3.3-flash-FITQ2-2.5bpw (fq2p5, 191.66 GiB, from inclusionAI/Ling-3.3-flash@dc830a57e4`; chip `Apple M5 Ultra; 549755813888; 491520`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Sunken Coral Metro Station | both | FAIL | 6/6 | 9 | 13 | 36 | 29.3 | 45.1 |

![The Sunken Coral Metro Station](voxel/ling-33-flash-fitq2-2p5bpw-dspark-m5-ultra-512/sunken-coral-metro.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/ling-33-flash-fitq2-2p5bpw-dspark-m5-ultra-512/sunken-coral-metro.scene.html) · [local scene html](voxel/ling-33-flash-fitq2-2p5bpw-dspark-m5-ultra-512/sunken-coral-metro.scene.html) · [turntable / storyboard](voxel/ling-33-flash-fitq2-2p5bpw-dspark-m5-ultra-512/sunken-coral-metro.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene sunken-coral-metro --open`

### checks

| check | result |
|---|---|
| voxel-sunken-coral-metro | FAIL: 0/2 voxel 'sunken-coral-metro' clean, 2/2 rendered (45.1 tok/s); z-fighting worst=36px, coplanar=13, dup_voxels=9; failed: direct: duplicate/overlapping voxels (9 > 0), coplanar z-fighting face pairs (13 = 13 same-normal + 0 doubleside-opposing > 0); thinking: duplicate/overlapping voxels (4 > 0), coplanar z-fighting face pairs (6 = 6 same-normal + 0 doubleside-opposing > 0), visual z-fighting detected during 3D rotation (worst angle 36 px across 2 patches, threshold 32 px) |

## 2026-12-26 18:32: run `20261226-183202-voxel`

Plan voxel, done; served as `Ling-3.3-flash-FITQ2-2.5bpw`.

Serving: engine_commit `7ce16ac88c`; binary_sha256 `1ab79406035c3a7fef6be8a062e01ab2a63ffc263d4fbb52fbd45d06b8d98733`; served_model `{"object": "list", "data": [{"id": "Ling-3.3-flash-FITQ2-2.5bpw", "object": "model", "crea`; checkpoint `Ling-3.3-flash-FITQ2-2.5bpw (fq2p5, 191.66 GiB, from inclusionAI/Ling-3.3-flash@dc830a57e4`; chip `Apple M5 Ultra; 549755813888; 491520`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Terraced Aqueduct & Botanical Glasshouse | both | FAIL | 6/6 | 33 | 90 | 280 | 24.6 | 42.0 |

![The Terraced Aqueduct & Botanical Glasshouse](voxel/ling-33-flash-fitq2-2p5bpw-dspark-m5-ultra-512/terraced-aqueduct-glasshouse.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/ling-33-flash-fitq2-2p5bpw-dspark-m5-ultra-512/terraced-aqueduct-glasshouse.scene.html) · [local scene html](voxel/ling-33-flash-fitq2-2p5bpw-dspark-m5-ultra-512/terraced-aqueduct-glasshouse.scene.html) · [turntable / storyboard](voxel/ling-33-flash-fitq2-2p5bpw-dspark-m5-ultra-512/terraced-aqueduct-glasshouse.turntable.png) · [z-fighting heatmap](voxel/ling-33-flash-fitq2-2p5bpw-dspark-m5-ultra-512/terraced-aqueduct-glasshouse.zfight-heatmap.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene terraced-aqueduct-glasshouse --open`

### checks

| check | result |
|---|---|
| voxel-terraced-aqueduct | FAIL: 0/2 voxel 'terraced-aqueduct-glasshouse' clean, 2/2 rendered (42.0 tok/s); z-fighting worst=280px, coplanar=90, dup_voxels=33; failed: direct: duplicate/overlapping voxels (33 > 0), coplanar z-fighting face pairs (90 = 90 same-normal + 0 doubleside-opposing > 0), visual z-fighting detected during 3D rotation (worst angle 34 px across 3 patches, threshold 32 px); thinking: duplicate/overlapping voxels (2 > 0), coplanar z-fighting face pairs (56 = 56 same-normal + 0 doubleside-opposing > 0), visual z-fighting detected during 3D rotation (worst angle 280 px across 17 patches, threshold 32 px) |

## 2026-12-26 17:24: run `20261226-172442-torchlight-depths`

Plan torchlight-depths, done; served as `Ling-3.3-flash-FITQ2-2.5bpw`.

Serving: engine_commit `7ce16ac88c`; binary_sha256 `1ab79406035c3a7fef6be8a062e01ab2a63ffc263d4fbb52fbd45d06b8d98733`; served_model `{"object": "list", "data": [{"id": "Ling-3.3-flash-FITQ2-2.5bpw", "object": "model", "crea`; checkpoint `Ling-3.3-flash-FITQ2-2.5bpw (fq2p5, 191.66 GiB, from inclusionAI/Ling-3.3-flash@dc830a57e4`; chip `Apple M5 Ultra; 549755813888; 491520`

### 3d game benchmarks

| game | category | mode | status | themes | live fps | hero dist | handover | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---|---:|---:|
| Torchlight Depths: Self-Playing 3D Isometric Dungeon | 3D Isometric Action Game (Three.js) | both | FAIL | 8/8 | 58.2 | 0.0 | OK | 2.6 | 82.8 |

![Torchlight Depths: Self-Playing 3D Isometric Dungeon](demos/ling-33-flash-fitq2-2p5bpw-dspark-m5-ultra-512/torchlight-depths.hero.png)

Artifacts: [play live game](https://recipes.c21r.com/demos/ling-33-flash-fitq2-2p5bpw-dspark-m5-ultra-512/torchlight-depths.scene.html) · [local game html](demos/ling-33-flash-fitq2-2p5bpw-dspark-m5-ultra-512/torchlight-depths.scene.html) · [8-frame gameplay storyboard](demos/ling-33-flash-fitq2-2p5bpw-dspark-m5-ultra-512/torchlight-depths.turntable.png).

Prompt credit: [@loktar00](https://x.com/loktar00/status/2135188103421657434)

Run yourself: `python3 -m harness run <target> --plan torchlight-depths --no-restart`

### checks

| check | result |
|---|---|
| demo-torchlight-depths | FAIL: 0/2 gpu-demo 'torchlight-depths' clean, 2/2 rendered (82.8 tok/s); game live fps=60.2, hero_dist=20.92, motion=2.6; failed: direct: attract AI hero did not move during observation, repaired on attempt 2/2 (attempt 1: JS exception: ReferenceError: Cannot access 'id' before initialization; at spawnEnemy (demo-torchlight-depths.direct.scene.html:662:62); ); thinking: repaired on attempt 3/3 (attempt 1: game did not render a WebGL canvas within 30s (exceptions: SyntaxError: missing ) after argument list)) |

## 2026-12-26 13:57: run `20261226-135711-demo-suite`

Plan demo-suite, done; served as `Ling-3.3-flash-FITQ2-2.5bpw`.

Serving: engine_commit `7ce16ac88c`; binary_sha256 `1ab79406035c3a7fef6be8a062e01ab2a63ffc263d4fbb52fbd45d06b8d98733`; served_model `{"object": "list", "data": [{"id": "Ling-3.3-flash-FITQ2-2.5bpw", "object": "model", "crea`; checkpoint `Ling-3.3-flash-FITQ2-2.5bpw (fq2p5, 191.66 GiB, from inclusionAI/Ling-3.3-flash@dc830a57e4`; chip `Apple M5 Ultra; 549755813888; 491520`

### gpu demos

| demo | category | mode | status | themes | shader errors | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---:|
| Event Horizon: Relativistic Black Hole | Relativistic Raytracing | both | PASS | 6/6 | 0 | 18.9 | 45.7 |
| Aurelia: Infinite Fractal Cathedral | SDF Fractal Raymarching | both | FAIL | 6/6 | 0 | 19.8 | 45.4 |
| Aether Drift: 100K GPU Curl-Noise Particles | GPGPU Particle Simulation | both | FAIL | 6/6 | 0 | 0.3 | 81.7 |
| Mercuria '94: Liquid Chrome & Prismatic Glass | PBR Raytraced Reflections & Dispersion | both | FAIL | 6/6 | 0 | 39.6 | 81.5 |
| Chroma Fluid: GPU Navier-Stokes & Cymatics | GPU PDE Fluid Dynamics | both | FAIL | 6/6 | 0 | 28.8 | 81.8 |

![Event Horizon: Relativistic Black Hole](demos/ling-33-flash-fitq2-2p5bpw-dspark-m5-ultra-512/black-hole-lensing.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/ling-33-flash-fitq2-2p5bpw-dspark-m5-ultra-512/black-hole-lensing.scene.html) · [local demo html](demos/ling-33-flash-fitq2-2p5bpw-dspark-m5-ultra-512/black-hole-lensing.scene.html) · [8-frame storyboard](demos/ling-33-flash-fitq2-2p5bpw-dspark-m5-ultra-512/black-hole-lensing.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene black-hole-lensing --open`

![Aurelia: Infinite Fractal Cathedral](demos/ling-33-flash-fitq2-2p5bpw-dspark-m5-ultra-512/fractal-golden-cathedral.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/ling-33-flash-fitq2-2p5bpw-dspark-m5-ultra-512/fractal-golden-cathedral.scene.html) · [local demo html](demos/ling-33-flash-fitq2-2p5bpw-dspark-m5-ultra-512/fractal-golden-cathedral.scene.html) · [8-frame storyboard](demos/ling-33-flash-fitq2-2p5bpw-dspark-m5-ultra-512/fractal-golden-cathedral.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene fractal-golden-cathedral --open`

![Aether Drift: 100K GPU Curl-Noise Particles](demos/ling-33-flash-fitq2-2p5bpw-dspark-m5-ultra-512/gpu-curl-particles.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/ling-33-flash-fitq2-2p5bpw-dspark-m5-ultra-512/gpu-curl-particles.scene.html) · [local demo html](demos/ling-33-flash-fitq2-2p5bpw-dspark-m5-ultra-512/gpu-curl-particles.scene.html) · [8-frame storyboard](demos/ling-33-flash-fitq2-2p5bpw-dspark-m5-ultra-512/gpu-curl-particles.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene gpu-curl-particles --open`

![Mercuria '94: Liquid Chrome & Prismatic Glass](demos/ling-33-flash-fitq2-2p5bpw-dspark-m5-ultra-512/chrome-glass-kinetics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/ling-33-flash-fitq2-2p5bpw-dspark-m5-ultra-512/chrome-glass-kinetics.scene.html) · [local demo html](demos/ling-33-flash-fitq2-2p5bpw-dspark-m5-ultra-512/chrome-glass-kinetics.scene.html) · [8-frame storyboard](demos/ling-33-flash-fitq2-2p5bpw-dspark-m5-ultra-512/chrome-glass-kinetics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene chrome-glass-kinetics --open`

![Chroma Fluid: GPU Navier-Stokes & Cymatics](demos/ling-33-flash-fitq2-2p5bpw-dspark-m5-ultra-512/navier-stokes-cymatics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/ling-33-flash-fitq2-2p5bpw-dspark-m5-ultra-512/navier-stokes-cymatics.scene.html) · [local demo html](demos/ling-33-flash-fitq2-2p5bpw-dspark-m5-ultra-512/navier-stokes-cymatics.scene.html) · [8-frame storyboard](demos/ling-33-flash-fitq2-2p5bpw-dspark-m5-ultra-512/navier-stokes-cymatics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene navier-stokes-cymatics --open`

### checks

| check | result |
|---|---|
| demo-black-hole-lensing | pass: 2/2 gpu-demo 'black-hole-lensing' clean, 2/2 rendered (45.7 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0 |
| demo-fractal-golden-cathedral | FAIL: 1/2 gpu-demo 'fractal-golden-cathedral' clean, 1/2 rendered (45.4 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Uncaught) |
| demo-gpu-curl-particles | FAIL: 0/2 gpu-demo 'gpu-curl-particles' clean, 1/2 rendered (81.7 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: demo timeline did not animate (min_orbit_delta=0.29), repaired on attempt 3/3 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: shader: ERROR: 0:98: '=' : dimension mismatch; ERROR: 0:98: '=' : ); thinking: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: SyntaxError: Unexpected identifier 'm') |
| demo-chrome-glass-kinetics | FAIL: 1/2 gpu-demo 'chrome-glass-kinetics' clean, 2/2 rendered (81.5 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: repaired on attempt 3/3 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: Shader compile: ERROR: 0:75: 'map' : no matching overloaded funct) |
| demo-navier-stokes-cymatics | FAIL: 1/2 gpu-demo 'navier-stokes-cymatics' clean, 2/2 rendered (81.8 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: Shader: ERROR: 0:17: '+' : wrong operand types - no operation '+') |

## 2026-12-26 11:14: run `20261226-111450-logic`

Plan logic, done; served as `Ling-3.3-flash-FITQ2-2.5bpw`.

Serving: engine_commit `7ce16ac88c`; binary_sha256 `1ab79406035c3a7fef6be8a062e01ab2a63ffc263d4fbb52fbd45d06b8d98733`; served_model `{"object": "list", "data": [{"id": "Ling-3.3-flash-FITQ2-2.5bpw", "object": "model", "crea`; checkpoint `Ling-3.3-flash-FITQ2-2.5bpw (fq2p5, 191.66 GiB, from inclusionAI/Ling-3.3-flash@dc830a57e4`; chip `Apple M5 Ultra; 549755813888; 491520`

### suite

| check | passed |
|---|---:|
| mmlu | 50/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 47.5 | 16384 | 905.3 | 0.0 | 19.07 | - |
| thinking on | 10/10 (100.0%) | 41.8 | 50176 | 1141.7 | 3076.4 | 27.29 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 35.5 | 63.5 | 1.79 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 48.6 | 14.0 | 3.47x | 4/4 | 3.42 tok/rnd (48%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 3076 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 50/57 (87.7%, 57 subj x 1); 0 errors, 2 cut, 41.4 tok/s (404s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 51.8 tok/s (220s) |
| prefill | pass: 4144 tokens 739.9 tok/s (5.601 s), 16431 tokens 742.9 tok/s (22.116 s), 32813 tokens 722.2 tok/s (45.432 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 24009 tokens; turn1 13160 tok @ 766.2 tok/s (17.175s), warm cache 88.4% (avg ttft 3.69s), 37.3 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 35.5 tok/s |
| speculative | pass: drafted 48.6 vs plain 14.0 tok/s (3.47x); greedy parity 4/4 exact; engine 3.42 tok/rnd, 48% accept, 70.5 ms/rnd |

