# Blackfrost NemoChonk-Nano-95B-A7B-Preview-Derisked (MXFP4/LBF11 + Tree-DFlash2) on 1x Apple M5 Ultra (256 GB unified), macOS

Target `nemochonk-nano-95b-derisked-mxfp4-m5`: Blackfrost NemoChonk-Nano-95B-A7B-Preview-Derisked (MXFP4 + lossless LBF11 BF16, Tree-DFlash2 + copies 100% lossless speculative decoding, Pixtral vision, xgrammar structured output, prompt caching, --thinking default, 1M native context, 1 stream) on TensorFold native Metal 4 NAX (Apple M5 Ultra). Engine: TensorFold native, Metal 4 NAX (nemochonk MXFP4 + lossless LBF11 BF16, Tree-DFlash2 + copies, Pixtral vision, Tekken v15, origin/main 30a38f33a8). Weights: MXFP4 (DERISKED), 95B-A7B params, 59.0 GiB weights, 59.0 GiB disk. Rendered from `stats/nemochonk-nano-95b-derisked-mxfp4-m5.json` (11 runs); aggregate tok/s, total (a stream).

## 2027-01-01 06:14: run `20270101-061455-voxel-demo94`

Plan voxel-demo94, done; served as `NemoChonk-Nano-95B-A7B-Preview-Derisked`.

Serving: engine_commit `30a38f33a8`; binary_sha256 `65fea5f1b342b5adc283dd616455b31276360061d8e0bb2447ca8180477aac5f`; served_model `{"object": "list", "data": [{"id": "NemoChonk-Nano-95B-A7B-Preview-Derisked", "object": "m`; chip `Apple M5 Ultra; 274877906944`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Second Voxelity '94 (90s Voxel Demoscene) | both | FAIL | 6/6 | 0 | 0 | 0 | 0.0 | 258.8 |

![Second Voxelity '94 (90s Voxel Demoscene)](voxel/nemochonk-nano-95b-derisked-mxfp4-m5/second-voxelity-94.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/nemochonk-nano-95b-derisked-mxfp4-m5/second-voxelity-94.scene.html) · [local scene html](voxel/nemochonk-nano-95b-derisked-mxfp4-m5/second-voxelity-94.scene.html) · [turntable / storyboard](voxel/nemochonk-nano-95b-derisked-mxfp4-m5/second-voxelity-94.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene second-voxelity-94 --open`

### checks

| check | result |
|---|---|
| voxel-second-voxelity-94 | FAIL: 0/2 voxel 'second-voxelity-94' clean, 2/2 rendered (258.8 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: demo timeline did not animate (min_orbit_delta=0.0), repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: ERROR: 0:337: 'camYaw' : undeclared identifier; ERROR: 0:337: 'cam); thinking: repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: ERROR: 0:104: 'hash3' : no matching overloaded function found; ERR) |

## 2027-01-01 06:04: run `20270101-060442-voxel-coral`

Plan voxel-coral, done; served as `NemoChonk-Nano-95B-A7B-Preview-Derisked`.

Serving: engine_commit `30a38f33a8`; binary_sha256 `65fea5f1b342b5adc283dd616455b31276360061d8e0bb2447ca8180477aac5f`; served_model `{"object": "list", "data": [{"id": "NemoChonk-Nano-95B-A7B-Preview-Derisked", "object": "m`; chip `Apple M5 Ultra; 274877906944`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Sunken Coral Metro Station | both | FAIL | 6/6 | 1 | 4 | 209 | 28.4 | 109.6 |

![The Sunken Coral Metro Station](voxel/nemochonk-nano-95b-derisked-mxfp4-m5/sunken-coral-metro.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/nemochonk-nano-95b-derisked-mxfp4-m5/sunken-coral-metro.scene.html) · [local scene html](voxel/nemochonk-nano-95b-derisked-mxfp4-m5/sunken-coral-metro.scene.html) · [turntable / storyboard](voxel/nemochonk-nano-95b-derisked-mxfp4-m5/sunken-coral-metro.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene sunken-coral-metro --open`

### checks

| check | result |
|---|---|
| voxel-sunken-coral-metro | FAIL: 1/2 voxel 'sunken-coral-metro' clean, 2/2 rendered (109.6 tok/s); z-fighting worst=209px, coplanar=4, dup_voxels=1; failed: thinking: duplicate/overlapping voxels (1 > 0), coplanar z-fighting face pairs (4 = 4 same-normal + 0 doubleside-opposing > 0), visual z-fighting detected during 3D rotation (worst angle 209 px across 6 patches, threshold 32 px) |

## 2027-01-01 05:53: run `20270101-055345-voxel`

Plan voxel, done; served as `NemoChonk-Nano-95B-A7B-Preview-Derisked`.

Serving: engine_commit `30a38f33a8`; binary_sha256 `65fea5f1b342b5adc283dd616455b31276360061d8e0bb2447ca8180477aac5f`; served_model `{"object": "list", "data": [{"id": "NemoChonk-Nano-95B-A7B-Preview-Derisked", "object": "m`; chip `Apple M5 Ultra; 274877906944`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Terraced Aqueduct & Botanical Glasshouse | both | FAIL | 6/6 | 52 | 360 | 0 | 17.6 | 131.4 |

![The Terraced Aqueduct & Botanical Glasshouse](voxel/nemochonk-nano-95b-derisked-mxfp4-m5/terraced-aqueduct-glasshouse.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/nemochonk-nano-95b-derisked-mxfp4-m5/terraced-aqueduct-glasshouse.scene.html) · [local scene html](voxel/nemochonk-nano-95b-derisked-mxfp4-m5/terraced-aqueduct-glasshouse.scene.html) · [turntable / storyboard](voxel/nemochonk-nano-95b-derisked-mxfp4-m5/terraced-aqueduct-glasshouse.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene terraced-aqueduct-glasshouse --open`

### checks

| check | result |
|---|---|
| voxel-terraced-aqueduct | FAIL: 0/2 voxel 'terraced-aqueduct-glasshouse' clean, 2/2 rendered (131.4 tok/s); z-fighting worst=0px, coplanar=360, dup_voxels=52; failed: direct: duplicate/overlapping voxels (52 > 0), coplanar z-fighting face pairs (360 = 360 same-normal + 0 doubleside-opposing > 0); thinking: repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: ReferenceError: pad is not defined; at boxClear (voxel-terraced-aqued) |

## 2027-01-01 05:31: run `20270101-053126-torchlight-depths`

Plan torchlight-depths, done; served as `NemoChonk-Nano-95B-A7B-Preview-Derisked`.

Serving: engine_commit `30a38f33a8`; binary_sha256 `65fea5f1b342b5adc283dd616455b31276360061d8e0bb2447ca8180477aac5f`; served_model `{"object": "list", "data": [{"id": "NemoChonk-Nano-95B-A7B-Preview-Derisked", "object": "m`; chip `Apple M5 Ultra; 274877906944`

### 3d game benchmarks

| game | category | mode | status | themes | live fps | hero dist | handover | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---|---:|---:|
| Torchlight Depths: Self-Playing 3D Isometric Dungeon | 3D Isometric Action Game (Three.js) | both | FAIL | 8/8 | 60.2 | 25.8 | OK | 2.1 | 229.8 |

![Torchlight Depths: Self-Playing 3D Isometric Dungeon](demos/nemochonk-nano-95b-derisked-mxfp4-m5/torchlight-depths.hero.png)

Artifacts: [play live game](https://recipes.c21r.com/demos/nemochonk-nano-95b-derisked-mxfp4-m5/torchlight-depths.scene.html) · [local game html](demos/nemochonk-nano-95b-derisked-mxfp4-m5/torchlight-depths.scene.html) · [8-frame gameplay storyboard](demos/nemochonk-nano-95b-derisked-mxfp4-m5/torchlight-depths.turntable.png).

Prompt credit: [@loktar00](https://x.com/loktar00/status/2135188103421657434)

Run yourself: `python3 -m harness run <target> --plan torchlight-depths --no-restart`

### checks

| check | result |
|---|---|
| demo-torchlight-depths | FAIL: 0/2 gpu-demo 'torchlight-depths' clean, 2/2 rendered (229.8 tok/s); game live fps=60.2, hero_dist=25.80, motion=2.1; failed: direct: repaired on attempt 2/2 (attempt 1: JS exception: TypeError: Cannot read properties of undefined (reading 'set'); at generateDungeon (demo-torchlight-depths.direct.scene.htm); thinking: JS exception: TypeError: Cannot read properties of null (reading 'x'); at buildLevel (demo-torchlight-depths.thinking.scene.html:317:101); at startRun (demo-torchlight-depths.thinking.scene.html:251:3); at init (demo-torchlight-depths.thinking.s, game loop stalled (raf_frames=3), game frames did not animate (max_motion_delta=0.0), attract AI hero did not move during observation, repaired on attempt 3/3 (attempt 1: think-tag leak in content) |

## 2027-01-01 04:53: run `20270101-045319-demo-suite`

Plan demo-suite, done; served as `NemoChonk-Nano-95B-A7B-Preview-Derisked`.

Serving: engine_commit `30a38f33a8`; binary_sha256 `65fea5f1b342b5adc283dd616455b31276360061d8e0bb2447ca8180477aac5f`; served_model `{"object": "list", "data": [{"id": "NemoChonk-Nano-95B-A7B-Preview-Derisked", "object": "m`; chip `Apple M5 Ultra; 274877906944`

### gpu demos

| demo | category | mode | status | themes | shader errors | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---:|
| Event Horizon: Relativistic Black Hole | Relativistic Raytracing | both | PASS | 6/6 | 0 | 8.9 | 121.0 |
| Aurelia: Infinite Fractal Cathedral | SDF Fractal Raymarching | both | FAIL | 6/6 | 0 | 0.0 | 120.1 |
| Aether Drift: 100K GPU Curl-Noise Particles | GPGPU Particle Simulation | both | FAIL | 6/6 | 0 | 1.1 | 115.6 |
| Mercuria '94: Liquid Chrome & Prismatic Glass | PBR Raytraced Reflections & Dispersion | both | FAIL | 6/6 | 0 | 36.4 | 202.2 |
| Chroma Fluid: GPU Navier-Stokes & Cymatics | GPU PDE Fluid Dynamics | both | PASS | 6/6 | 0 | 11.7 | 117.4 |

![Event Horizon: Relativistic Black Hole](demos/nemochonk-nano-95b-derisked-mxfp4-m5/black-hole-lensing.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/nemochonk-nano-95b-derisked-mxfp4-m5/black-hole-lensing.scene.html) · [local demo html](demos/nemochonk-nano-95b-derisked-mxfp4-m5/black-hole-lensing.scene.html) · [8-frame storyboard](demos/nemochonk-nano-95b-derisked-mxfp4-m5/black-hole-lensing.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene black-hole-lensing --open`

![Aurelia: Infinite Fractal Cathedral](demos/nemochonk-nano-95b-derisked-mxfp4-m5/fractal-golden-cathedral.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/nemochonk-nano-95b-derisked-mxfp4-m5/fractal-golden-cathedral.scene.html) · [local demo html](demos/nemochonk-nano-95b-derisked-mxfp4-m5/fractal-golden-cathedral.scene.html) · [8-frame storyboard](demos/nemochonk-nano-95b-derisked-mxfp4-m5/fractal-golden-cathedral.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene fractal-golden-cathedral --open`

![Aether Drift: 100K GPU Curl-Noise Particles](demos/nemochonk-nano-95b-derisked-mxfp4-m5/gpu-curl-particles.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/nemochonk-nano-95b-derisked-mxfp4-m5/gpu-curl-particles.scene.html) · [local demo html](demos/nemochonk-nano-95b-derisked-mxfp4-m5/gpu-curl-particles.scene.html) · [8-frame storyboard](demos/nemochonk-nano-95b-derisked-mxfp4-m5/gpu-curl-particles.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene gpu-curl-particles --open`

![Mercuria '94: Liquid Chrome & Prismatic Glass](demos/nemochonk-nano-95b-derisked-mxfp4-m5/chrome-glass-kinetics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/nemochonk-nano-95b-derisked-mxfp4-m5/chrome-glass-kinetics.scene.html) · [local demo html](demos/nemochonk-nano-95b-derisked-mxfp4-m5/chrome-glass-kinetics.scene.html) · [8-frame storyboard](demos/nemochonk-nano-95b-derisked-mxfp4-m5/chrome-glass-kinetics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene chrome-glass-kinetics --open`

![Chroma Fluid: GPU Navier-Stokes & Cymatics](demos/nemochonk-nano-95b-derisked-mxfp4-m5/navier-stokes-cymatics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/nemochonk-nano-95b-derisked-mxfp4-m5/navier-stokes-cymatics.scene.html) · [local demo html](demos/nemochonk-nano-95b-derisked-mxfp4-m5/navier-stokes-cymatics.scene.html) · [8-frame storyboard](demos/nemochonk-nano-95b-derisked-mxfp4-m5/navier-stokes-cymatics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene navier-stokes-cymatics --open`

### checks

| check | result |
|---|---|
| demo-black-hole-lensing | pass: 2/2 gpu-demo 'black-hole-lensing' clean, 2/2 rendered (121.0 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0 |
| demo-fractal-golden-cathedral | FAIL: 0/2 gpu-demo 'fractal-golden-cathedral' clean, 2/2 rendered (120.1 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: demo timeline did not animate (min_orbit_delta=0.0); thinking: repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: ERROR: 0:236: 'spec' : redefinition; at compile (demo-fractal) |
| demo-gpu-curl-particles | FAIL: 0/2 gpu-demo 'gpu-curl-particles' clean, 1/2 rendered (115.6 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: FBO incomplete: 36054; at makeFBO (demo-gpu-curl-particles.direct.scene.html:109:45); at demo-gpu-curl-particles.direct.scene.html:135:15); thinking: demo timeline did not animate (min_orbit_delta=1.14) |
| demo-chrome-glass-kinetics | FAIL: 1/2 gpu-demo 'chrome-glass-kinetics' clean, 2/2 rendered (202.2 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: demo timeline did not animate (min_orbit_delta=0.0), repaired on attempt 3/3 (attempt 1: console error: ERROR: 0:232: 'shadeGlass' : no matching overloaded function found; ERROR: 0:232: '=' : dimension mismatch; ERROR: 0:232: 'assi) |
| demo-navier-stokes-cymatics | pass: 2/2 gpu-demo 'navier-stokes-cymatics' clean, 2/2 rendered (117.4 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0 |

## 2027-01-01 04:49: run `20270101-044924-logic`

Plan logic, done; served as `NemoChonk-Nano-95B-A7B-Preview-Derisked`.

Serving: engine_commit `30a38f33a8`; binary_sha256 `65fea5f1b342b5adc283dd616455b31276360061d8e0bb2447ca8180477aac5f`; served_model `{"object": "list", "data": [{"id": "NemoChonk-Nano-95B-A7B-Preview-Derisked", "object": "m`; chip `Apple M5 Ultra; 274877906944`

### suite

| check | passed |
|---|---:|
| mmlu | 44/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 168.4 | 16384 | 490.1 | 0.0 | 2.91 | scheduling-csp |
| thinking on | 10/10 (100.0%) | 139.5 | 50176 | 580.5 | 1834.1 | 4.16 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 42.5 | 10.3 | 0.24 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 164.6 | 105.0 | 1.57x | 4/4 | 2.58 tok/rnd (33%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: scheduling-csp); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1834 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 44/57 (77.2%, 57 subj x 1); 0 errors, 0 cut, 135.7 tok/s (31s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 177.7 tok/s (72s) |
| prefill | pass: 4399 tokens 5960.7 tok/s (0.738 s), 17521 tokens 6075.2 tok/s (2.884 s), 35003 tokens 6824.5 tok/s (5.129 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21207 tokens; turn1 11776 tok @ 4846.1 tok/s (2.43s), warm cache 88.3% (avg ttft 0.48s), 6.2 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 42.5 tok/s |
| speculative | pass: drafted 164.6 vs plain 105.0 tok/s (1.57x); greedy parity 4/4 exact; engine 2.58 tok/rnd, 33% accept, 15.7 ms/rnd |

## 2026-12-22 12:51: run `20261222-125135-voxel-demo94`

Plan voxel-demo94, done; served as `NemoChonk-Nano-95B-A7B-Preview-Derisked`.

Serving: engine_commit `6e6305b384`; binary_sha256 `c1fb3b3b151e23138612c9bb102b99b7b7da11a83216a7bb7f410f0517233824`; served_model `{"object": "list", "data": [{"id": "NemoChonk-Nano-95B-A7B-Preview-Derisked", "object": "m`; chip `Apple M5 Ultra; 274877906944`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Second Voxelity '94 (90s Voxel Demoscene) | both | FAIL | 5/6 | 0 | 0 | 0 | - | 169.4 |

![Second Voxelity '94 (90s Voxel Demoscene)](voxel/nemochonk-nano-95b-derisked-mxfp4-m5/second-voxelity-94.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/nemochonk-nano-95b-derisked-mxfp4-m5/second-voxelity-94.scene.html) · [local scene html](voxel/nemochonk-nano-95b-derisked-mxfp4-m5/second-voxelity-94.scene.html).

Run yourself: `python3 -m harness voxel <target-or-url> --scene second-voxelity-94 --open`

### checks

| check | result |
|---|---|
| voxel-second-voxelity-94 | FAIL: 0/2 voxel 'second-voxelity-94' clean, 0/2 rendered (169.4 tok/s); failed: direct: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: ERROR: 0:52: 'constructor' : too many arguments; ERROR: 0:73: '=' : cannot convert from 'bool' to 'highp float'; ERROR: 0:74: '' : boolean expression expected; ERROR: 0:74: '' : boolean expression expected; ERROR: 0:75: '' : boolean expr); thinking: scene did not expose window.__VOXEL_HARNESS within 30s, repaired on attempt 2/3 (attempt 1: missing 3D orbital rotation or timeline choreography logic) |

## 2026-12-22 12:42: run `20261222-124259-voxel-coral`

Plan voxel-coral, done; served as `NemoChonk-Nano-95B-A7B-Preview-Derisked`.

Serving: engine_commit `6e6305b384`; binary_sha256 `c1fb3b3b151e23138612c9bb102b99b7b7da11a83216a7bb7f410f0517233824`; served_model `{"object": "list", "data": [{"id": "NemoChonk-Nano-95B-A7B-Preview-Derisked", "object": "m`; chip `Apple M5 Ultra; 274877906944`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Sunken Coral Metro Station | both | FAIL | 6/6 | 1027 | 1094 | 0 | 21.4 | 196.4 |

![The Sunken Coral Metro Station](voxel/nemochonk-nano-95b-derisked-mxfp4-m5/sunken-coral-metro.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/nemochonk-nano-95b-derisked-mxfp4-m5/sunken-coral-metro.scene.html) · [local scene html](voxel/nemochonk-nano-95b-derisked-mxfp4-m5/sunken-coral-metro.scene.html) · [turntable / storyboard](voxel/nemochonk-nano-95b-derisked-mxfp4-m5/sunken-coral-metro.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene sunken-coral-metro --open`

### checks

| check | result |
|---|---|
| voxel-sunken-coral-metro | FAIL: 0/2 voxel 'sunken-coral-metro' clean, 2/2 rendered (196.4 tok/s); z-fighting worst=0px, coplanar=1094, dup_voxels=1027; failed: direct: duplicate/overlapping voxels (1027 > 0), coplanar z-fighting face pairs (1094 = 1094 same-normal + 0 doubleside-opposing > 0); thinking: repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: SyntaxError: Invalid or unexpected token)) |

## 2026-12-22 12:36: run `20261222-123624-voxel`

Plan voxel, done; served as `NemoChonk-Nano-95B-A7B-Preview-Derisked`.

Serving: engine_commit `6e6305b384`; binary_sha256 `c1fb3b3b151e23138612c9bb102b99b7b7da11a83216a7bb7f410f0517233824`; served_model `{"object": "list", "data": [{"id": "NemoChonk-Nano-95B-A7B-Preview-Derisked", "object": "m`; chip `Apple M5 Ultra; 274877906944`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Terraced Aqueduct & Botanical Glasshouse | both | FAIL | 6/6 | 52 | 151 | 391 | 28.2 | 148.3 |

![The Terraced Aqueduct & Botanical Glasshouse](voxel/nemochonk-nano-95b-derisked-mxfp4-m5/terraced-aqueduct-glasshouse.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/nemochonk-nano-95b-derisked-mxfp4-m5/terraced-aqueduct-glasshouse.scene.html) · [local scene html](voxel/nemochonk-nano-95b-derisked-mxfp4-m5/terraced-aqueduct-glasshouse.scene.html) · [turntable / storyboard](voxel/nemochonk-nano-95b-derisked-mxfp4-m5/terraced-aqueduct-glasshouse.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene terraced-aqueduct-glasshouse --open`

### checks

| check | result |
|---|---|
| voxel-terraced-aqueduct | FAIL: 1/2 voxel 'terraced-aqueduct-glasshouse' clean, 2/2 rendered (148.3 tok/s); z-fighting worst=391px, coplanar=151, dup_voxels=52; failed: direct: duplicate/overlapping voxels (52 > 0), coplanar z-fighting face pairs (151 = 151 same-normal + 0 doubleside-opposing > 0), visual z-fighting detected during 3D rotation (worst angle 391 px across 48 patches, threshold 32 px) |

## 2026-12-22 12:08: run `20261222-120805-demo-suite`

Plan demo-suite, done; served as `NemoChonk-Nano-95B-A7B-Preview-Derisked`.

Serving: engine_commit `6e6305b384`; binary_sha256 `c1fb3b3b151e23138612c9bb102b99b7b7da11a83216a7bb7f410f0517233824`; served_model `{"object": "list", "data": [{"id": "NemoChonk-Nano-95B-A7B-Preview-Derisked", "object": "m`; chip `Apple M5 Ultra; 274877906944`

### gpu demos

| demo | category | mode | status | themes | shader errors | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---:|
| Event Horizon: Relativistic Black Hole | Relativistic Raytracing | both | FAIL | 6/6 | 0 | 11.1 | 160.8 |
| Aurelia: Infinite Fractal Cathedral | SDF Fractal Raymarching | both | FAIL | 6/6 | 0 | 20.4 | 381.2 |
| Aether Drift: 100K GPU Curl-Noise Particles | GPGPU Particle Simulation | both | FAIL | 6/6 | 0 | 0.0 | 163.8 |
| Mercuria '94: Liquid Chrome & Prismatic Glass | PBR Raytraced Reflections & Dispersion | both | FAIL | 6/6 | 0 | 1.9 | 421.0 |
| Chroma Fluid: GPU Navier-Stokes & Cymatics | GPU PDE Fluid Dynamics | both | FAIL | 6/6 | 0 | 48.7 | 150.6 |

![Event Horizon: Relativistic Black Hole](demos/nemochonk-nano-95b-derisked-mxfp4-m5/black-hole-lensing.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/nemochonk-nano-95b-derisked-mxfp4-m5/black-hole-lensing.scene.html) · [local demo html](demos/nemochonk-nano-95b-derisked-mxfp4-m5/black-hole-lensing.scene.html) · [8-frame storyboard](demos/nemochonk-nano-95b-derisked-mxfp4-m5/black-hole-lensing.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene black-hole-lensing --open`

![Aurelia: Infinite Fractal Cathedral](demos/nemochonk-nano-95b-derisked-mxfp4-m5/fractal-golden-cathedral.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/nemochonk-nano-95b-derisked-mxfp4-m5/fractal-golden-cathedral.scene.html) · [local demo html](demos/nemochonk-nano-95b-derisked-mxfp4-m5/fractal-golden-cathedral.scene.html) · [8-frame storyboard](demos/nemochonk-nano-95b-derisked-mxfp4-m5/fractal-golden-cathedral.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene fractal-golden-cathedral --open`

![Aether Drift: 100K GPU Curl-Noise Particles](demos/nemochonk-nano-95b-derisked-mxfp4-m5/gpu-curl-particles.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/nemochonk-nano-95b-derisked-mxfp4-m5/gpu-curl-particles.scene.html) · [local demo html](demos/nemochonk-nano-95b-derisked-mxfp4-m5/gpu-curl-particles.scene.html) · [8-frame storyboard](demos/nemochonk-nano-95b-derisked-mxfp4-m5/gpu-curl-particles.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene gpu-curl-particles --open`

![Mercuria '94: Liquid Chrome & Prismatic Glass](demos/nemochonk-nano-95b-derisked-mxfp4-m5/chrome-glass-kinetics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/nemochonk-nano-95b-derisked-mxfp4-m5/chrome-glass-kinetics.scene.html) · [local demo html](demos/nemochonk-nano-95b-derisked-mxfp4-m5/chrome-glass-kinetics.scene.html) · [8-frame storyboard](demos/nemochonk-nano-95b-derisked-mxfp4-m5/chrome-glass-kinetics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene chrome-glass-kinetics --open`

![Chroma Fluid: GPU Navier-Stokes & Cymatics](demos/nemochonk-nano-95b-derisked-mxfp4-m5/navier-stokes-cymatics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/nemochonk-nano-95b-derisked-mxfp4-m5/navier-stokes-cymatics.scene.html) · [local demo html](demos/nemochonk-nano-95b-derisked-mxfp4-m5/navier-stokes-cymatics.scene.html) · [8-frame storyboard](demos/nemochonk-nano-95b-derisked-mxfp4-m5/navier-stokes-cymatics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene navier-stokes-cymatics --open`

### checks

| check | result |
|---|---|
| demo-black-hole-lensing | FAIL: 1/2 gpu-demo 'black-hole-lensing' clean, 2/2 rendered (160.8 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: demo timeline did not animate (min_orbit_delta=0.0) |
| demo-fractal-golden-cathedral | FAIL: 1/2 gpu-demo 'fractal-golden-cathedral' clean, 2/2 rendered (381.2 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: demo timeline did not animate (min_orbit_delta=0.47), repaired on attempt 2/2 (attempt 1: console error: ERROR: 0:165: 'PI' : undeclared identifier; #version 300 es; precision highp float;; in vec2 vUv; out vec4 outColor;; uniform ve) |
| demo-gpu-curl-particles | FAIL: 0/2 gpu-demo 'gpu-curl-particles' clean, 1/2 rendered (163.8 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: ERROR: 0:4: 'outPos' : when EXT_blend_func_extended extension is not enabled, must explicitly specify all locations when using multiple fragment outputs; ERROR: 0:5: 'outVel' : when EXT_blend_func_extended extension is not enabled, mu); thinking: demo timeline did not animate (min_orbit_delta=0.0) |
| demo-chrome-glass-kinetics | FAIL: 0/2 gpu-demo 'chrome-glass-kinetics' clean, 2/2 rendered (421.0 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: demo timeline did not animate (min_orbit_delta=1.87), repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: Shader compile error; at compile (demo-chrome-glass-kinetics.d); thinking: repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (console: Error: ERROR: 0:316: 'active' : Illegal use of reserved word; ERROR: 0:316: ) |
| demo-navier-stokes-cymatics | FAIL: 1/2 gpu-demo 'navier-stokes-cymatics' clean, 1/2 rendered (150.6 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: Shader: ERROR: 0:4: 'in' : storage qualifier supported in GLSL ES 3.00 and above only; ERROR: 0:5: 'out' : storage qualifier supported in GLSL ES 3.00 and above only; ERROR: 0:26: 'texture' : no matching overloaded function found; ERROR) |

## 2026-12-22 11:59: run `20261222-115920-logic`

Plan logic, done; served as `NemoChonk-Nano-95B-A7B-Preview-Derisked`.

Serving: engine_commit `6e6305b384`; binary_sha256 `c1fb3b3b151e23138612c9bb102b99b7b7da11a83216a7bb7f410f0517233824`; served_model `{"object": "list", "data": [{"id": "NemoChonk-Nano-95B-A7B-Preview-Derisked", "object": "m`; chip `Apple M5 Ultra; 274877906944`

### suite

| check | passed |
|---|---:|
| mmlu | 44/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 123.8 | 16384 | 455.0 | 0.0 | 3.67 | scheduling-csp |
| thinking on | 10/10 (100.0%) | 109.5 | 50176 | 738.6 | 2370.7 | 6.74 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 47.4 | 10.3 | 0.22 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 153.7 | 107.2 | 1.43x | 4/4 | 2.56 tok/rnd (25%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: scheduling-csp); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2370 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 44/57 (77.2%, 57 subj x 1); 0 errors, 0 cut, 102.6 tok/s (21s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 126.7 tok/s (51s) |
| prefill | pass: 4408 tokens 5235.2 tok/s (0.842 s), 17472 tokens 6447.2 tok/s (2.71 s), 34982 tokens 6622.9 tok/s (5.282 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21159 tokens; turn1 11723 tok @ 4973.7 tok/s (2.357s), warm cache 88.3% (avg ttft 0.51s), 6.2 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 47.4 tok/s |
| speculative | pass: drafted 153.7 vs plain 107.2 tok/s (1.43x); greedy parity 4/4 exact; engine 2.56 tok/rnd, 25% accept, 16.7 ms/rnd |

