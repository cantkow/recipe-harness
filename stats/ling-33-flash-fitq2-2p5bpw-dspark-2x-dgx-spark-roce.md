# Ling-3.3-flash (FITQ2 2.5bpw fq2p5 + DSpark) on 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), TP=2 over dual-rail 200 GbE RoCE RDMA, Ubuntu Linux

Target `ling-33-flash-fitq2-2p5bpw-dspark-2x-dgx-spark-roce`: inclusionAI/Ling-3.3-flash FITQ 2.0 2.5 bpw (fq2p5 routed MoE + verbatim official FP8 backbone/CSA + BF16 vision, 177.92 GiB) + official inclusionAI/Ling-3.3-flash-dspark BF16 drafter (clean weights rev 5f452e1905d3, config rev 209b980dcb8f), TensorFold native CUDA SM12.1 (TP=2 dual-rail 200 GbE RoCE RDMA, --context 262144 --parallel 1 --vision --drafter) on 2x NVIDIA DGX Spark (GB10, 128 GB unified each). Engine: TensorFold native, CUDA SM12.1 (Ling-3.3 FITQ2 2.5bpw fq2p5 + official FP8 backbone + BailingCSAIndexer + TP=2 dual-rail RoCE RDMA + DSpark + vision). Weights: FITQ 2.0 2.5bpw (FP8 backbone), 564.5B params, 177.9 GiB weights, 190.0 GiB disk (178.01 GiB FITQ 2.0 checkpoint + 11.97 GiB BF16 DSpark drafter). Recipe: [github.com/cantkow/ling-33-flash-fitq2-2p5bpw-2x-dgx-sparks](https://github.com/cantkow/ling-33-flash-fitq2-2p5bpw-2x-dgx-sparks). Rendered from `stats/ling-33-flash-fitq2-2p5bpw-dspark-2x-dgx-spark-roce.json` (7 runs); aggregate tok/s, total (a stream).

## 2026-12-28 03:01: run `20261228-030120-logic`

Plan logic, done; served as `Ling-3.3-flash-FITQ2-2.5bpw-fp8bb`.

Serving: engine_commit `a461b5467a`; binary_sha256 `921c799ab5432d4e19c8df6e14cdef40383ad741c739bd1d34f09af2e44abd8b`; served_model `{"object": "list", "data": [{"id": "Ling-3.3-flash-FITQ2-2.5bpw-fp8bb", "object": "model",`; checkpoint `Ling-3.3-flash-FITQ2-2.5bpw-fp8bb (fq2p5 routed MoE + verbatim official FP8 backbone, 177.`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 50/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 31.6 | 16384 | 1016.7 | 0.0 | 32.22 | - |
| thinking on | 10/10 (100.0%) | 24.7 | 50176 | 860.4 | 2285.9 | 34.77 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 19.7 | 75.8 | 3.86 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 35.8 | 15.8 | 2.27x | 4/4 | 3.37 tok/rnd (58%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2285 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 50/57 (87.7%, 57 subj x 1); 0 errors, 2 cut, 28.0 tok/s (555s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 33.5 tok/s (356s) |
| prefill | pass: 4140 tokens 599.1 tok/s (6.91 s), 16431 tokens 480.9 tok/s (34.167 s), 32812 tokens 386.1 tok/s (84.98 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 23938 tokens; turn1 13089 tok @ 501.4 tok/s (26.103s), warm cache 0.0% (avg ttft 46.21s), 259.8 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 19.7 tok/s |
| speculative | pass: drafted 35.8 vs plain 15.8 tok/s (2.27x); greedy parity 4/4 exact; engine 3.37 tok/rnd, 58% accept, 94.1 ms/rnd |

## 2026-12-26 23:52: run `20261226-235215-voxel-demo94`

Plan voxel-demo94, done; served as `Ling-3.3-flash-FITQ2-2.5bpw-fp8bb`.

Serving: engine_commit `b73f0d4996`; binary_sha256 `75831134477f39dcdc9a187da06197e3a7c96b027f49e7b07fae03c97c20ddbb`; served_model `{"object": "list", "data": [{"id": "Ling-3.3-flash-FITQ2-2.5bpw-fp8bb", "object": "model",`; checkpoint `Ling-3.3-flash-FITQ2-2.5bpw-fp8bb (fq2p5 routed MoE + verbatim official FP8 backbone, 177.`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Second Voxelity '94 (90s Voxel Demoscene) | both | FAIL | 6/6 | 0 | 0 | 0 | - | 27.6 |

![Second Voxelity '94 (90s Voxel Demoscene)](voxel/ling-33-flash-fitq2-2p5bpw-dspark-2x-dgx-spark-roce/second-voxelity-94.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/ling-33-flash-fitq2-2p5bpw-dspark-2x-dgx-spark-roce/second-voxelity-94.scene.html) · [local scene html](voxel/ling-33-flash-fitq2-2p5bpw-dspark-2x-dgx-spark-roce/second-voxelity-94.scene.html).

Run yourself: `python3 -m harness voxel <target-or-url> --scene second-voxelity-94 --open`

### checks

| check | result |
|---|---|
| voxel-second-voxelity-94 | FAIL: 0/2 voxel 'second-voxelity-94' clean, 0/2 rendered (27.6 tok/s); failed: direct: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: ERROR: 0:34: '>' : comparison operator only defined for scalars; ERROR: 0:34: '>' : wrong operand types - no operation '>' exists that takes a left-hand operand of type 'highp 3-component vector of float' and a right operand of type '); thinking: think-tag leak in content, scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: SHADER: ERROR: 0:156: '=' : dimension mismatch; ERROR: 0:156: '=' : cannot convert from 'highp 3-component vector of float' to 'highp float'; ERROR: 0:157: 'hash13' : no matching overloaded function found; ERROR: 0:413: 'ACT_LEN' : unde), repaired on attempt 3/3 (attempt 1: finish=length) |

## 2026-12-26 22:01: run `20261226-220126-voxel-coral`

Plan voxel-coral, done; served as `Ling-3.3-flash-FITQ2-2.5bpw-fp8bb`.

Serving: engine_commit `b73f0d4996`; binary_sha256 `75831134477f39dcdc9a187da06197e3a7c96b027f49e7b07fae03c97c20ddbb`; served_model `{"object": "list", "data": [{"id": "Ling-3.3-flash-FITQ2-2.5bpw-fp8bb", "object": "model",`; checkpoint `Ling-3.3-flash-FITQ2-2.5bpw-fp8bb (fq2p5 routed MoE + verbatim official FP8 backbone, 177.`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Sunken Coral Metro Station | both | FAIL | 6/6 | 20 | 80 | 444 | 24.5 | 29.1 |

![The Sunken Coral Metro Station](voxel/ling-33-flash-fitq2-2p5bpw-dspark-2x-dgx-spark-roce/sunken-coral-metro.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/ling-33-flash-fitq2-2p5bpw-dspark-2x-dgx-spark-roce/sunken-coral-metro.scene.html) · [local scene html](voxel/ling-33-flash-fitq2-2p5bpw-dspark-2x-dgx-spark-roce/sunken-coral-metro.scene.html) · [turntable / storyboard](voxel/ling-33-flash-fitq2-2p5bpw-dspark-2x-dgx-spark-roce/sunken-coral-metro.turntable.png) · [z-fighting heatmap](voxel/ling-33-flash-fitq2-2p5bpw-dspark-2x-dgx-spark-roce/sunken-coral-metro.zfight-heatmap.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene sunken-coral-metro --open`

### checks

| check | result |
|---|---|
| voxel-sunken-coral-metro | FAIL: 0/2 voxel 'sunken-coral-metro' clean, 1/2 rendered (29.1 tok/s); z-fighting worst=444px, coplanar=80, dup_voxels=20; failed: direct: timed out; thinking: duplicate/overlapping voxels (20 > 0), coplanar z-fighting face pairs (80 = 80 same-normal + 0 doubleside-opposing > 0), visual z-fighting detected during 3D rotation (worst angle 444 px across 11 patches, threshold 32 px) |

## 2026-12-26 21:24: run `20261226-212417-voxel`

Plan voxel, done; served as `Ling-3.3-flash-FITQ2-2.5bpw-fp8bb`.

Serving: engine_commit `b73f0d4996`; binary_sha256 `75831134477f39dcdc9a187da06197e3a7c96b027f49e7b07fae03c97c20ddbb`; served_model `{"object": "list", "data": [{"id": "Ling-3.3-flash-FITQ2-2.5bpw-fp8bb", "object": "model",`; checkpoint `Ling-3.3-flash-FITQ2-2.5bpw-fp8bb (fq2p5 routed MoE + verbatim official FP8 backbone, 177.`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Terraced Aqueduct & Botanical Glasshouse | both | FAIL | 6/6 | 2 | 88 | 0 | 29.5 | 31.3 |

![The Terraced Aqueduct & Botanical Glasshouse](voxel/ling-33-flash-fitq2-2p5bpw-dspark-2x-dgx-spark-roce/terraced-aqueduct-glasshouse.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/ling-33-flash-fitq2-2p5bpw-dspark-2x-dgx-spark-roce/terraced-aqueduct-glasshouse.scene.html) · [local scene html](voxel/ling-33-flash-fitq2-2p5bpw-dspark-2x-dgx-spark-roce/terraced-aqueduct-glasshouse.scene.html) · [turntable / storyboard](voxel/ling-33-flash-fitq2-2p5bpw-dspark-2x-dgx-spark-roce/terraced-aqueduct-glasshouse.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene terraced-aqueduct-glasshouse --open`

### checks

| check | result |
|---|---|
| voxel-terraced-aqueduct | FAIL: 0/2 voxel 'terraced-aqueduct-glasshouse' clean, 2/2 rendered (31.3 tok/s); z-fighting worst=0px, coplanar=88, dup_voxels=2; failed: direct: coplanar z-fighting face pairs (88 = 88 same-normal + 0 doubleside-opposing > 0); thinking: duplicate/overlapping voxels (2 > 0), coplanar z-fighting face pairs (57 = 57 same-normal + 0 doubleside-opposing > 0) |

## 2026-12-26 19:30: run `20261226-193050-torchlight-depths`

Plan torchlight-depths, done; served as `Ling-3.3-flash-FITQ2-2.5bpw-fp8bb`.

Serving: engine_commit `b73f0d4996`; binary_sha256 `75831134477f39dcdc9a187da06197e3a7c96b027f49e7b07fae03c97c20ddbb`; served_model `{"object": "list", "data": [{"id": "Ling-3.3-flash-FITQ2-2.5bpw-fp8bb", "object": "model",`; checkpoint `Ling-3.3-flash-FITQ2-2.5bpw-fp8bb (fq2p5 routed MoE + verbatim official FP8 backbone, 177.`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### 3d game benchmarks

| game | category | mode | status | themes | live fps | hero dist | handover | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---|---:|---:|
| Torchlight Depths: Self-Playing 3D Isometric Dungeon | 3D Isometric Action Game (Three.js) | both | FAIL | 8/8 | 53.2 | 21.2 | OK | 2.2 | 51.9 |

![Torchlight Depths: Self-Playing 3D Isometric Dungeon](demos/ling-33-flash-fitq2-2p5bpw-dspark-2x-dgx-spark-roce/torchlight-depths.hero.png)

Artifacts: [play live game](https://recipes.c21r.com/demos/ling-33-flash-fitq2-2p5bpw-dspark-2x-dgx-spark-roce/torchlight-depths.scene.html) · [local game html](demos/ling-33-flash-fitq2-2p5bpw-dspark-2x-dgx-spark-roce/torchlight-depths.scene.html) · [8-frame gameplay storyboard](demos/ling-33-flash-fitq2-2p5bpw-dspark-2x-dgx-spark-roce/torchlight-depths.turntable.png).

Prompt credit: [@loktar00](https://x.com/loktar00/status/2135188103421657434)

Run yourself: `python3 -m harness run <target> --plan torchlight-depths --no-restart`

### checks

| check | result |
|---|---|
| demo-torchlight-depths | FAIL: 0/2 gpu-demo 'torchlight-depths' clean, 2/2 rendered (51.9 tok/s); game live fps=60.3, hero_dist=46.39, motion=2.2; failed: direct: repaired on attempt 2/2 (attempt 1: JS exception: TypeError: Cannot read properties of undefined (reading 'locked'); at aiThink (demo-torchlight-depths.direct.scene.html:805); thinking: console error: THREE.WebGLProgram: Shader Error 0 - VALIDATE_STATUS false; Program Info Log: Fragment shader is not compiled.; FRAGMENT; ERROR: 0:146: 'mod' : no matching overloaded function found; ERROR: 0:146: 'mod' : no matching overloaded function foun, repaired on attempt 2/3 (attempt 1: finish=length) |

## 2026-12-26 13:57: run `20261226-135712-demo-suite`

Plan demo-suite, done; served as `Ling-3.3-flash-FITQ2-2.5bpw-fp8bb`.

Serving: engine_commit `b73f0d4996`; binary_sha256 `75831134477f39dcdc9a187da06197e3a7c96b027f49e7b07fae03c97c20ddbb`; served_model `{"object": "list", "data": [{"id": "Ling-3.3-flash-FITQ2-2.5bpw-fp8bb", "object": "model",`; checkpoint `Ling-3.3-flash-FITQ2-2.5bpw-fp8bb (fq2p5 routed MoE + verbatim official FP8 backbone, 177.`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### gpu demos

| demo | category | mode | status | themes | shader errors | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---:|
| Event Horizon: Relativistic Black Hole | Relativistic Raytracing | both | FAIL | 6/6 | 0 | 10.6 | 35.5 |
| Aurelia: Infinite Fractal Cathedral | SDF Fractal Raymarching | both | FAIL | 6/6 | 0 | 1.6 | 42.3 |
| Aether Drift: 100K GPU Curl-Noise Particles | GPGPU Particle Simulation | both | FAIL | 6/6 | 0 | 0.4 | 50.9 |
| Mercuria '94: Liquid Chrome & Prismatic Glass | PBR Raytraced Reflections & Dispersion | both | FAIL | 6/6 | 0 | 36.7 | 48.6 |
| Chroma Fluid: GPU Navier-Stokes & Cymatics | GPU PDE Fluid Dynamics | both | FAIL | 6/6 | 0 | - | 34.5 |

![Event Horizon: Relativistic Black Hole](demos/ling-33-flash-fitq2-2p5bpw-dspark-2x-dgx-spark-roce/black-hole-lensing.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/ling-33-flash-fitq2-2p5bpw-dspark-2x-dgx-spark-roce/black-hole-lensing.scene.html) · [local demo html](demos/ling-33-flash-fitq2-2p5bpw-dspark-2x-dgx-spark-roce/black-hole-lensing.scene.html) · [8-frame storyboard](demos/ling-33-flash-fitq2-2p5bpw-dspark-2x-dgx-spark-roce/black-hole-lensing.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene black-hole-lensing --open`

![Aurelia: Infinite Fractal Cathedral](demos/ling-33-flash-fitq2-2p5bpw-dspark-2x-dgx-spark-roce/fractal-golden-cathedral.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/ling-33-flash-fitq2-2p5bpw-dspark-2x-dgx-spark-roce/fractal-golden-cathedral.scene.html) · [local demo html](demos/ling-33-flash-fitq2-2p5bpw-dspark-2x-dgx-spark-roce/fractal-golden-cathedral.scene.html) · [8-frame storyboard](demos/ling-33-flash-fitq2-2p5bpw-dspark-2x-dgx-spark-roce/fractal-golden-cathedral.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene fractal-golden-cathedral --open`

![Aether Drift: 100K GPU Curl-Noise Particles](demos/ling-33-flash-fitq2-2p5bpw-dspark-2x-dgx-spark-roce/gpu-curl-particles.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/ling-33-flash-fitq2-2p5bpw-dspark-2x-dgx-spark-roce/gpu-curl-particles.scene.html) · [local demo html](demos/ling-33-flash-fitq2-2p5bpw-dspark-2x-dgx-spark-roce/gpu-curl-particles.scene.html) · [8-frame storyboard](demos/ling-33-flash-fitq2-2p5bpw-dspark-2x-dgx-spark-roce/gpu-curl-particles.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene gpu-curl-particles --open`

![Mercuria '94: Liquid Chrome & Prismatic Glass](demos/ling-33-flash-fitq2-2p5bpw-dspark-2x-dgx-spark-roce/chrome-glass-kinetics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/ling-33-flash-fitq2-2p5bpw-dspark-2x-dgx-spark-roce/chrome-glass-kinetics.scene.html) · [local demo html](demos/ling-33-flash-fitq2-2p5bpw-dspark-2x-dgx-spark-roce/chrome-glass-kinetics.scene.html) · [8-frame storyboard](demos/ling-33-flash-fitq2-2p5bpw-dspark-2x-dgx-spark-roce/chrome-glass-kinetics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene chrome-glass-kinetics --open`

![Chroma Fluid: GPU Navier-Stokes & Cymatics](demos/ling-33-flash-fitq2-2p5bpw-dspark-2x-dgx-spark-roce/navier-stokes-cymatics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/ling-33-flash-fitq2-2p5bpw-dspark-2x-dgx-spark-roce/navier-stokes-cymatics.scene.html) · [local demo html](demos/ling-33-flash-fitq2-2p5bpw-dspark-2x-dgx-spark-roce/navier-stokes-cymatics.scene.html).

Run yourself: `python3 -m harness demo <target-or-url> --scene navier-stokes-cymatics --open`

### checks

| check | result |
|---|---|
| demo-black-hole-lensing | FAIL: 0/2 gpu-demo 'black-hole-lensing' clean, 1/2 rendered (35.5 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: Shader: ERROR: 0:153: 'constructor' : too many arguments; ERROR: 0:204: 'a' : vector field selection out of range; ERROR: 0:205: 'a' : vector field selection out of range; at compile (demo-black-hole-lensing.direct.scene.html:69:11); thinking: repaired on attempt 2/2 (attempt 1: finish=length) |
| demo-fractal-golden-cathedral | FAIL: 0/2 gpu-demo 'fractal-golden-cathedral' clean, 1/2 rendered (42.3 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: ERROR: 0:78: 'constructor' : too many arguments; ERROR: 0:94: 'constructor' : too many arguments; at compile (demo-fractal-golden-cathedral.direct.scene.html:453:11); at program (demo-fractal-golden-cathedral.direct.scene.html:); thinking: demo timeline did not animate (min_orbit_delta=1.56), repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: Shader: ERROR: 0:189: 'assign' : l-value required (can't modify a) |
| demo-gpu-curl-particles | FAIL: 0/2 gpu-demo 'gpu-curl-particles' clean, 1/2 rendered (50.9 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: demo timeline did not animate (min_orbit_delta=0.4), repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: shader: ERROR: 0:52: 'sm' : no matching overloaded function found); thinking: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: Shader: ERROR: 0:126: 'outPos' : when EXT_blend_func_extended extension is not enabled, must explicitly specify all locations when using multiple fragment outputs; ERROR: 0:126: 'outVel' : when EXT_blend_func_extended extension is not) |
| demo-chrome-glass-kinetics | FAIL: 0/2 gpu-demo 'chrome-glass-kinetics' clean, 2/2 rendered (48.6 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: console error: Error: Framebuffer incomplete: 36054; at allocTargets (demo-chrome-glass-kinetics.direct.scene.html:696:11); at resize (demo-chrome-glass-kinetics.direct.scene.html:746:11); at demo-chrome-glass-kinetics.direct.scene.html:1019:1, repaired on attempt 3/3 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: Shader compile error: ERROR: 0:71: 'half' : Illegal use of reserv); thinking: think-tag leak in content |
| demo-navier-stokes-cymatics | FAIL: 0/2 gpu-demo 'navier-stokes-cymatics' clean, 0/2 rendered (34.5 tok/s); failed: direct: JS exception: TypeError: Cannot read properties of undefined (reading 'p'); at setStepUniforms (demo-navier-stokes-cymatics.direct.scene.html:448:22); at simStep (demo-navier-stokes-cymatics.direct.scene.html:470:15); at warmup (demo-navier-stokes-cymatics.direct.scene.html:641:5); at Object.setTime (demo-n; thinking: scene did not expose window.__VOXEL_HARNESS within 30s |

## 2026-12-26 11:59: run `20261226-115909-logic`

Plan logic, done; served as `Ling-3.3-flash-FITQ2-2.5bpw-fp8bb`.

Serving: engine_commit `b73f0d4996`; binary_sha256 `75831134477f39dcdc9a187da06197e3a7c96b027f49e7b07fae03c97c20ddbb`; served_model `{"object": "list", "data": [{"id": "Ling-3.3-flash-FITQ2-2.5bpw-fp8bb", "object": "model",`; checkpoint `Ling-3.3-flash-FITQ2-2.5bpw-fp8bb (fq2p5 routed MoE + verbatim official FP8 backbone, 177.`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 50/57 |
| gsm8k | 48/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 29.5 | 16384 | 701.5 | 0.0 | 23.74 | - |
| thinking on | 10/10 (100.0%) | 25.7 | 50176 | 806.6 | 1836.0 | 31.41 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 21.0 | 51.8 | 2.47 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 30.6 | 13.8 | 2.22x | 4/4 | 3.21 tok/rnd (56%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1836 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 50/57 (87.7%, 57 subj x 1); 0 errors, 2 cut, 27.6 tok/s (642s) |
| gsm8k | measured: gsm8k (thinking off): 48/50 (96.0%); 0 errors, 1 cut, 37.1 tok/s (330s) |
| prefill | pass: 4143 tokens 178.6 tok/s (23.194 s), 16430 tokens 149.2 tok/s (110.146 s), 32813 tokens 157.2 tok/s (208.685 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 24014 tokens; turn1 13165 tok @ 182.9 tok/s (71.983s), warm cache 0.0% (avg ttft 105.18s), 602.4 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 21.0 tok/s |
| speculative | pass: drafted 30.6 vs plain 13.8 tok/s (2.22x); greedy parity 4/4 exact; engine 3.21 tok/rnd, 56% accept, 104.9 ms/rnd |

