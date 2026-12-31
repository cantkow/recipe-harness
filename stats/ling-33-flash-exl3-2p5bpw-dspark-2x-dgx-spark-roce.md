# Ling-3.3-flash (EXL3 2.5bpw mul1 + DSpark) on 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), TP=2 over dual-rail 200 GbE RoCE RDMA, Ubuntu Linux

Target `ling-33-flash-exl3-2p5bpw-dspark-2x-dgx-spark-roce`: inclusionAI/Ling-3.3-flash EXL3 2.5 bpw (mul1 routed MoE + verbatim official FP8 backbone/CSA + BF16 vision, 178.08 GiB) + official inclusionAI/Ling-3.3-flash-dspark BF16 drafter (clean weights rev 5f452e1905d3, config rev 209b980dcb8f), TensorFold native CUDA SM12.1 (TP=2 dual-rail 200 GbE RoCE RDMA, --context 262144 --parallel 1 --vision --drafter) on 2x NVIDIA DGX Spark (GB10, 128 GB unified each). Engine: TensorFold native, CUDA SM12.1 (Ling-3.3 EXL3 2.5bpw mul1 + official FP8 backbone + BailingCSAIndexer + TP=2 dual-rail RoCE RDMA + DSpark + vision). Weights: EXL3 2.5bpw (FP8 backbone), 564.5B params, 178.1 GiB weights, 190.1 GiB disk (178.12 GiB EXL3 checkpoint + 11.97 GiB BF16 DSpark drafter). Recipe: [github.com/cantkow/ling-33-flash-exl3-2p5bpw-2x-dgx-sparks](https://github.com/cantkow/ling-33-flash-exl3-2p5bpw-2x-dgx-sparks). Rendered from `stats/ling-33-flash-exl3-2p5bpw-dspark-2x-dgx-spark-roce.json` (8 runs); aggregate tok/s, total (a stream).

## 2026-12-28 03:44: run `20261228-034442-logic`

Plan logic, done; served as `Ling-3.3-flash-EXL3-2.5bpw-fp8bb`.

Serving: engine_commit `a461b5467a`; binary_sha256 `921c799ab5432d4e19c8df6e14cdef40383ad741c739bd1d34f09af2e44abd8b`; served_model `{"object": "list", "data": [{"id": "Ling-3.3-flash-EXL3-2.5bpw-fp8bb", "object": "model", `; checkpoint `Ling-3.3-flash-EXL3-2.5bpw-fp8bb (mul1 routed MoE + verbatim official FP8 backbone, 178.08`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 52/57 |
| gsm8k | 48/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 33.6 | 16384 | 1192.7 | 0.0 | 35.49 | - |
| thinking on | 10/10 (100.0%) | 27.5 | 50176 | 887.5 | 2318.6 | 32.32 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 25.9 | 63.7 | 2.46 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 29.8 | 14.2 | 2.10x | 4/4 | 3.03 tok/rnd (53%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2318 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 52/57 (91.2%, 57 subj x 1); 0 errors, 2 cut, 27.7 tok/s (581s) |
| gsm8k | measured: gsm8k (thinking off): 48/50 (96.0%); 0 errors, 0 cut, 36.1 tok/s (313s) |
| prefill | pass: 4142 tokens 544.6 tok/s (7.606 s), 16429 tokens 470.0 tok/s (34.954 s), 32813 tokens 445.7 tok/s (73.62 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 24034 tokens; turn1 13185 tok @ 414.0 tok/s (31.846s), warm cache 0.0% (avg ttft 48.94s), 276.6 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 25.9 tok/s |
| speculative | pass: drafted 29.8 vs plain 14.2 tok/s (2.10x); greedy parity 4/4 exact; engine 3.03 tok/rnd, 53% accept, 101.7 ms/rnd |

## 2026-12-27 10:18: run `20261227-101855-voxel-demo94`

Plan voxel-demo94, done; served as `Ling-3.3-flash-EXL3-2.5bpw-fp8bb`.

Serving: engine_commit `b73f0d4996`; binary_sha256 `75831134477f39dcdc9a187da06197e3a7c96b027f49e7b07fae03c97c20ddbb`; served_model `{"object": "list", "data": [{"id": "Ling-3.3-flash-EXL3-2.5bpw-fp8bb", "object": "model", `; checkpoint `Ling-3.3-flash-EXL3-2.5bpw-fp8bb (mul1 routed MoE + verbatim official FP8 backbone, 178.08`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Second Voxelity '94 (90s Voxel Demoscene) | both | FAIL | 6/6 | 0 | 0 | 0 | - | 33.2 |

![Second Voxelity '94 (90s Voxel Demoscene)](voxel/ling-33-flash-exl3-2p5bpw-dspark-2x-dgx-spark-roce/second-voxelity-94.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/ling-33-flash-exl3-2p5bpw-dspark-2x-dgx-spark-roce/second-voxelity-94.scene.html) · [local scene html](voxel/ling-33-flash-exl3-2p5bpw-dspark-2x-dgx-spark-roce/second-voxelity-94.scene.html).

Run yourself: `python3 -m harness voxel <target-or-url> --scene second-voxelity-94 --open`

### checks

| check | result |
|---|---|
| voxel-second-voxelity-94 | FAIL: 0/2 voxel 'second-voxelity-94' clean, 0/2 rendered (33.2 tok/s); live WebGL render skipped; failed: direct: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: SyntaxError: Invalid or unexpected token); thinking: finish=length, HTML scene too short (14 non-empty lines), missing <html> / <!DOCTYPE html> wrapper, missing <script> block, missing Three.js or WebGL renderer setup, missing 3D voxel/mesh geometry or WebGL shader renderer, missing procedural pixel/canvas textures, missing 3D orbital rotation or timeline choreography logic |

## 2026-12-27 09:31: run `20261227-093142-voxel-coral`

Plan voxel-coral, done; served as `Ling-3.3-flash-EXL3-2.5bpw-fp8bb`.

Serving: engine_commit `b73f0d4996`; binary_sha256 `75831134477f39dcdc9a187da06197e3a7c96b027f49e7b07fae03c97c20ddbb`; served_model `{"object": "list", "data": [{"id": "Ling-3.3-flash-EXL3-2.5bpw-fp8bb", "object": "model", `; checkpoint `Ling-3.3-flash-EXL3-2.5bpw-fp8bb (mul1 routed MoE + verbatim official FP8 backbone, 178.08`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Sunken Coral Metro Station | both | FAIL | 6/6 | 6 | 13 | 4203 | 25.2 | 54.8 |

![The Sunken Coral Metro Station](voxel/ling-33-flash-exl3-2p5bpw-dspark-2x-dgx-spark-roce/sunken-coral-metro.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/ling-33-flash-exl3-2p5bpw-dspark-2x-dgx-spark-roce/sunken-coral-metro.scene.html) · [local scene html](voxel/ling-33-flash-exl3-2p5bpw-dspark-2x-dgx-spark-roce/sunken-coral-metro.scene.html) · [turntable / storyboard](voxel/ling-33-flash-exl3-2p5bpw-dspark-2x-dgx-spark-roce/sunken-coral-metro.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene sunken-coral-metro --open`

### checks

| check | result |
|---|---|
| voxel-sunken-coral-metro | FAIL: 0/2 voxel 'sunken-coral-metro' clean, 2/2 rendered (54.8 tok/s); z-fighting worst=4203px, coplanar=13, dup_voxels=6; failed: direct: duplicate/overlapping voxels (6 > 0), coplanar z-fighting face pairs (13 = 13 same-normal + 0 doubleside-opposing > 0), visual z-fighting detected during 3D rotation (worst angle 4203 px across 4 patches, threshold 32 px), repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: ReferenceError: shimmer is not defined; at buildWater (voxel-sunken-c); thinking: think-tag leak in content |

## 2026-12-27 08:47: run `20261227-084717-voxel`

Plan voxel, done; served as `Ling-3.3-flash-EXL3-2.5bpw-fp8bb`.

Serving: engine_commit `b73f0d4996`; binary_sha256 `75831134477f39dcdc9a187da06197e3a7c96b027f49e7b07fae03c97c20ddbb`; served_model `{"object": "list", "data": [{"id": "Ling-3.3-flash-EXL3-2.5bpw-fp8bb", "object": "model", `; checkpoint `Ling-3.3-flash-EXL3-2.5bpw-fp8bb (mul1 routed MoE + verbatim official FP8 backbone, 178.08`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Terraced Aqueduct & Botanical Glasshouse | both | FAIL | 6/6 | 2 | 52 | 0 | 20.5 | 32.9 |

![The Terraced Aqueduct & Botanical Glasshouse](voxel/ling-33-flash-exl3-2p5bpw-dspark-2x-dgx-spark-roce/terraced-aqueduct-glasshouse.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/ling-33-flash-exl3-2p5bpw-dspark-2x-dgx-spark-roce/terraced-aqueduct-glasshouse.scene.html) · [local scene html](voxel/ling-33-flash-exl3-2p5bpw-dspark-2x-dgx-spark-roce/terraced-aqueduct-glasshouse.scene.html) · [turntable / storyboard](voxel/ling-33-flash-exl3-2p5bpw-dspark-2x-dgx-spark-roce/terraced-aqueduct-glasshouse.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene terraced-aqueduct-glasshouse --open`

### checks

| check | result |
|---|---|
| voxel-terraced-aqueduct | FAIL: 0/2 voxel 'terraced-aqueduct-glasshouse' clean, 2/2 rendered (32.9 tok/s); z-fighting worst=0px, coplanar=52, dup_voxels=2; failed: direct: duplicate/overlapping voxels (2 > 0), coplanar z-fighting face pairs (40 = 40 same-normal + 0 doubleside-opposing > 0); thinking: think-tag leak in content, coplanar z-fighting face pairs (52 = 52 same-normal + 0 doubleside-opposing > 0) |

## 2026-12-27 06:57: run `20261227-065719-torchlight-depths`

Plan torchlight-depths, done; served as `Ling-3.3-flash-EXL3-2.5bpw-fp8bb`.

Serving: engine_commit `b73f0d4996`; binary_sha256 `75831134477f39dcdc9a187da06197e3a7c96b027f49e7b07fae03c97c20ddbb`; served_model `{"object": "list", "data": [{"id": "Ling-3.3-flash-EXL3-2.5bpw-fp8bb", "object": "model", `; checkpoint `Ling-3.3-flash-EXL3-2.5bpw-fp8bb (mul1 routed MoE + verbatim official FP8 backbone, 178.08`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### 3d game benchmarks

| game | category | mode | status | themes | live fps | hero dist | handover | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---|---:|---:|
| Torchlight Depths: Self-Playing 3D Isometric Dungeon | 3D Isometric Action Game (Three.js) | both | FAIL | 8/8 | 60.2 | 16.8 | OK | 4.6 | 53.9 |

![Torchlight Depths: Self-Playing 3D Isometric Dungeon](demos/ling-33-flash-exl3-2p5bpw-dspark-2x-dgx-spark-roce/torchlight-depths.hero.png)

Artifacts: [play live game](https://recipes.c21r.com/demos/ling-33-flash-exl3-2p5bpw-dspark-2x-dgx-spark-roce/torchlight-depths.scene.html) · [local game html](demos/ling-33-flash-exl3-2p5bpw-dspark-2x-dgx-spark-roce/torchlight-depths.scene.html) · [8-frame gameplay storyboard](demos/ling-33-flash-exl3-2p5bpw-dspark-2x-dgx-spark-roce/torchlight-depths.turntable.png).

Prompt credit: [@loktar00](https://x.com/loktar00/status/2135188103421657434)

Run yourself: `python3 -m harness run <target> --plan torchlight-depths --no-restart`

### checks

| check | result |
|---|---|
| demo-torchlight-depths | FAIL: 0/2 gpu-demo 'torchlight-depths' clean, 2/2 rendered (53.9 tok/s); game live fps=60.2, hero_dist=16.82, motion=4.6; failed: direct: repaired on attempt 3/3 (attempt 1: finish=length); thinking: think-tag leak in content, JS exception: TypeError: Cannot set properties of undefined (setting 'x'); at Enemy.build (demo-torchlight-depths.thinking.scene.html:575:85); at new Enemy (demo-torchlight-depths.thinking.scene.html:545:37); at genLevel (demo-torchlight-depths., window.__game.state() error: TypeError: Cannot read properties of null (reading 'pos'), game loop stalled (raf_frames=3), game frames did not animate (max_motion_delta=0.0), repaired on attempt 2/3 (attempt 1: finish=length) |

## 2026-12-27 02:16: run `20261227-021623-demo-suite`

Plan demo-suite, done; served as `Ling-3.3-flash-EXL3-2.5bpw-fp8bb`.

Serving: engine_commit `b73f0d4996`; binary_sha256 `75831134477f39dcdc9a187da06197e3a7c96b027f49e7b07fae03c97c20ddbb`; served_model `{"object": "list", "data": [{"id": "Ling-3.3-flash-EXL3-2.5bpw-fp8bb", "object": "model", `; checkpoint `Ling-3.3-flash-EXL3-2.5bpw-fp8bb (mul1 routed MoE + verbatim official FP8 backbone, 178.08`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### gpu demos

| demo | category | mode | status | themes | shader errors | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---:|
| Event Horizon: Relativistic Black Hole | Relativistic Raytracing | both | FAIL | 6/6 | 0 | 6.5 | 29.4 |
| Aurelia: Infinite Fractal Cathedral | SDF Fractal Raymarching | both | FAIL | 6/6 | 0 | 0.0 | 39.0 |
| Aether Drift: 100K GPU Curl-Noise Particles | GPGPU Particle Simulation | both | FAIL | 6/6 | 0 | 0.0 | 62.1 |
| Mercuria '94: Liquid Chrome & Prismatic Glass | PBR Raytraced Reflections & Dispersion | both | FAIL | 6/6 | 0 | 0.0 | 33.8 |
| Chroma Fluid: GPU Navier-Stokes & Cymatics | GPU PDE Fluid Dynamics | both | FAIL | 6/6 | 0 | 15.7 | 35.9 |

![Event Horizon: Relativistic Black Hole](demos/ling-33-flash-exl3-2p5bpw-dspark-2x-dgx-spark-roce/black-hole-lensing.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/ling-33-flash-exl3-2p5bpw-dspark-2x-dgx-spark-roce/black-hole-lensing.scene.html) · [local demo html](demos/ling-33-flash-exl3-2p5bpw-dspark-2x-dgx-spark-roce/black-hole-lensing.scene.html) · [8-frame storyboard](demos/ling-33-flash-exl3-2p5bpw-dspark-2x-dgx-spark-roce/black-hole-lensing.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene black-hole-lensing --open`

![Aurelia: Infinite Fractal Cathedral](demos/ling-33-flash-exl3-2p5bpw-dspark-2x-dgx-spark-roce/fractal-golden-cathedral.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/ling-33-flash-exl3-2p5bpw-dspark-2x-dgx-spark-roce/fractal-golden-cathedral.scene.html) · [local demo html](demos/ling-33-flash-exl3-2p5bpw-dspark-2x-dgx-spark-roce/fractal-golden-cathedral.scene.html) · [8-frame storyboard](demos/ling-33-flash-exl3-2p5bpw-dspark-2x-dgx-spark-roce/fractal-golden-cathedral.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene fractal-golden-cathedral --open`

![Aether Drift: 100K GPU Curl-Noise Particles](demos/ling-33-flash-exl3-2p5bpw-dspark-2x-dgx-spark-roce/gpu-curl-particles.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/ling-33-flash-exl3-2p5bpw-dspark-2x-dgx-spark-roce/gpu-curl-particles.scene.html) · [local demo html](demos/ling-33-flash-exl3-2p5bpw-dspark-2x-dgx-spark-roce/gpu-curl-particles.scene.html) · [8-frame storyboard](demos/ling-33-flash-exl3-2p5bpw-dspark-2x-dgx-spark-roce/gpu-curl-particles.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene gpu-curl-particles --open`

![Mercuria '94: Liquid Chrome & Prismatic Glass](demos/ling-33-flash-exl3-2p5bpw-dspark-2x-dgx-spark-roce/chrome-glass-kinetics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/ling-33-flash-exl3-2p5bpw-dspark-2x-dgx-spark-roce/chrome-glass-kinetics.scene.html) · [local demo html](demos/ling-33-flash-exl3-2p5bpw-dspark-2x-dgx-spark-roce/chrome-glass-kinetics.scene.html) · [8-frame storyboard](demos/ling-33-flash-exl3-2p5bpw-dspark-2x-dgx-spark-roce/chrome-glass-kinetics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene chrome-glass-kinetics --open`

![Chroma Fluid: GPU Navier-Stokes & Cymatics](demos/ling-33-flash-exl3-2p5bpw-dspark-2x-dgx-spark-roce/navier-stokes-cymatics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/ling-33-flash-exl3-2p5bpw-dspark-2x-dgx-spark-roce/navier-stokes-cymatics.scene.html) · [local demo html](demos/ling-33-flash-exl3-2p5bpw-dspark-2x-dgx-spark-roce/navier-stokes-cymatics.scene.html) · [8-frame storyboard](demos/ling-33-flash-exl3-2p5bpw-dspark-2x-dgx-spark-roce/navier-stokes-cymatics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene navier-stokes-cymatics --open`

### checks

| check | result |
|---|---|
| demo-black-hole-lensing | FAIL: 1/2 gpu-demo 'black-hole-lensing' clean, 1/2 rendered (29.4 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: thinking: think-tag leak in content, HTML scene too short (18 non-empty lines), missing <html> / <!DOCTYPE html> wrapper, missing <script> block, missing Three.js or WebGL renderer setup, missing 3D voxel/mesh geometry or WebGL shader renderer, missing procedural pixel/canvas textures, missing 3D orbital rotation or timeline choreography logic |
| demo-fractal-golden-cathedral | FAIL: 0/2 gpu-demo 'fractal-golden-cathedral' clean, 1/2 rendered (39.0 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: SyntaxError: Unexpected token '['); thinking: demo timeline did not animate (min_orbit_delta=0.0), repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s) |
| demo-gpu-curl-particles | FAIL: 0/2 gpu-demo 'gpu-curl-particles' clean, 2/2 rendered (62.1 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: demo timeline did not animate (min_orbit_delta=0.0), repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: TypeError: undefined is not iterable (cannot read property Symbol(Symbol); thinking: demo timeline did not animate (min_orbit_delta=1.17), repaired on attempt 2/2 (attempt 1: think-tag leak in content) |
| demo-chrome-glass-kinetics | FAIL: 0/2 gpu-demo 'chrome-glass-kinetics' clean, 1/2 rendered (33.8 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: Shader compile: ERROR: 0:151: '=' : dimension mismatch; ERROR: 0:151: '=' : cannot convert from 'highp 3-component vector of float' to 'highp float'; at compile (demo-chrome-glass-kinetics.direct.scene.html:424:11); at demo-chr); thinking: demo timeline did not animate (min_orbit_delta=0.0), repaired on attempt 3/3 (attempt 1: finish=length) |
| demo-navier-stokes-cymatics | FAIL: 0/2 gpu-demo 'navier-stokes-cymatics' clean, 1/2 rendered (35.9 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: shader compile: ERROR: 0:14: 'constructor' : too many arguments; #version 300 es; precision highp float;; uniform sampler2D uTarget; uniform sampler2D uVel;; uniform vec2 uTexel; uniform float uTime; uniform float uAspect;; out vec4 o;; v), repaired on attempt 2/3 (attempt 1: finish=length); thinking: repaired on attempt 2/2 (attempt 1: finish=length) |

## 2026-12-26 08:23: run `20261226-082329-logic`

Plan logic, done; served as `Ling-3.3-flash-EXL3-2.5bpw-fp8bb`.

Serving: engine_commit `b73f0d4996`; binary_sha256 `75831134477f39dcdc9a187da06197e3a7c96b027f49e7b07fae03c97c20ddbb`; served_model `{"object": "list", "data": [{"id": "Ling-3.3-flash-EXL3-2.5bpw-fp8bb", "object": "model", `; checkpoint `Ling-3.3-flash-EXL3-2.5bpw-fp8bb (mul1 routed MoE + verbatim official FP8 backbone, 178.08`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 51/57 |
| gsm8k | 48/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 38.4 | 16384 | 703.1 | 0.0 | 18.29 | - |
| thinking on | 10/10 (100.0%) | 30.0 | 50176 | 1306.9 | 3654.1 | 43.57 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 26.7 | 44.5 | 1.67 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 33.0 | 14.8 | 2.23x | 4/4 | 3.18 tok/rnd (56%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 3654 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 51/57 (89.5%, 57 subj x 1); 0 errors, 2 cut, 31.0 tok/s (530s) |
| gsm8k | measured: gsm8k (thinking off): 48/50 (96.0%); 0 errors, 0 cut, 39.1 tok/s (280s) |
| prefill | pass: 4140 tokens 550.3 tok/s (7.523 s), 16428 tokens 411.7 tok/s (39.898 s), 32814 tokens 335.7 tok/s (97.735 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 24047 tokens; turn1 13198 tok @ 347.1 tok/s (38.027s), warm cache 0.0% (avg ttft 55.27s), 314.4 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 26.7 tok/s |
| speculative | pass: drafted 33.0 vs plain 14.8 tok/s (2.23x); greedy parity 4/4 exact; engine 3.18 tok/rnd, 56% accept, 96.4 ms/rnd |

## 2026-12-26 07:29: run `20261226-072941-logic`

Plan logic, done; served as `Ling-3.3-flash-EXL3-2.5bpw-fp8bb`.

Serving: engine_commit `4740f5b1bc`; binary_sha256 `bbe727955843ce4fe5457712823bde1f67d72d06037a8170edc5482a3ba79acb`; served_model `{"object": "list", "data": [{"id": "Ling-3.3-flash-EXL3-2.5bpw-fp8bb", "object": "model", `; checkpoint `Ling-3.3-flash-EXL3-2.5bpw-fp8bb (mul1 routed MoE + verbatim official FP8 backbone, 178.08`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 51/57 |
| gsm8k | 48/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 39.2 | 16384 | 703.1 | 0.0 | 17.92 | - |
| thinking on | 10/10 (100.0%) | 30.3 | 50176 | 1306.9 | 3654.1 | 43.18 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 23.5 | 44.5 | 1.9 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 32.7 | 14.6 | 2.24x | 4/4 | 3.18 tok/rnd (56%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 3654 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 51/57 (89.5%, 57 subj x 1); 0 errors, 2 cut, 28.6 tok/s (574s) |
| gsm8k | measured: gsm8k (thinking off): 48/50 (96.0%); 0 errors, 0 cut, 38.9 tok/s (282s) |
| prefill | pass: 4142 tokens 506.1 tok/s (8.184 s), 16431 tokens 452.1 tok/s (36.345 s), 32811 tokens 361.9 tok/s (90.674 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 24073 tokens; turn1 13224 tok @ 390.0 tok/s (33.904s), warm cache 0.0% (avg ttft 51.55s), 291.6 s |
| structured | FAIL: 0/18 obey, drafted == plain 12/12; a bad regex -> 400; failed json_object/greedy, json_object/sampled, json_object/thinking, json_schema/greedy, json_schema/sampled, json_schema/thinking, guided_json/greedy, guided_json/sampled, guided_json/thinking, regex/greedy, regex/sampled, regex/thinking, choice/greedy, choice/sampled, choice/thinking, grammar/greedy, grammar/sampled, grammar/thinking |
| tools | FAIL: 1/5 tool cases right; failed required (400 {"error": {"message": "backend 'cuda' cannot enforce tool_choice \"required\" or a named function: it has no token grammar support; send \"auto\" or \"none\"", "type": "invalid_request_error"}}); named (400 {"error": {"message": "backend 'cuda' cannot enforce tool_choice \"required\" or a named function: it has no token grammar support; send \"auto\" or \"none\"", "type": "invalid_request_error"}}); named/thinking (400 {"error": {"message": "backend 'cuda' cannot enforce tool_choice \"required\" or a named function: it has no token grammar support; send \"auto\" or \"none\"", "type": "invalid_request_error"}}); named/stream (400 {"error": {"message": "backend 'cuda' cannot enforce tool_choice \"required\" or a named function: it has no token grammar support; send \"auto\" or \"none\"", "type": "invalid_request_error"}}) |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 23.5 tok/s |
| speculative | pass: drafted 32.7 vs plain 14.6 tok/s (2.24x); greedy parity 4/4 exact; engine 3.18 tok/rnd, 56% accept, 97.2 ms/rnd |

