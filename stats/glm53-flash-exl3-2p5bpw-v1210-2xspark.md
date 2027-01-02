# GLM-5.3-Flash (EXL3 v2 2.5bpw + DFlash2, v1210) on 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), dual-rail 200 GbE RoCEv2 RDMA, Ubuntu Linux

Target `glm53-flash-exl3-2p5bpw-v1210-2xspark`: GLM-5.3-Flash EXL3 v2 2.5bpw (mul1 2.56 bpw avg + native 5/6-bit EXL3 dense/attention/head, 97 GiB) + DFlash2 4-bit drafter, MiaAI-Lab v1210 (TensorFold 81de26f649 + patches 0001-0096), TP=2 dual-rail 200 GbE RoCEv2 RDMA, FP8 paged KV (4.20M pool), 4 lanes, 1M context, vision, structured output on 2x NVIDIA DGX Spark (GB10 SM12.1). Engine: TensorFold native (Zig 0.17.0, CUDA SM12.1): 81de26f649 + MiaAI-Lab v1210 (patches 0001-0096, mul1 + FP8-TC prefill + DFlash2 4-bit + FP8 paged KV + vision + libtfgrammar). Weights: EXL3 2.5bpw, 97.0 GiB weights. Recipe: [github.com/MiaAI-Lab/GLM-5.3-Flash-1210-DGX-Spark](https://github.com/MiaAI-Lab/GLM-5.3-Flash-1210-DGX-Spark). Rendered from `stats/glm53-flash-exl3-2p5bpw-v1210-2xspark.json` (6 runs); aggregate tok/s, total (a stream).

## 2027-01-02 05:40: run `20270102-054049-voxel-demo94`

Plan voxel-demo94, done; served as `GLM-5.3-Flash`.

Serving: image `54e30639159b7c9a`; engine_commit `81de26f64967`; patches `d9244d16f2dc`; pack `92285add16af371f`; served_model `{"object": "list", "data": [{"id": "GLM-5.3-Flash", "object": "model", "created": 17988684`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Second Voxelity '94 (90s Voxel Demoscene) | both | FAIL | 6/6 | 0 | 0 | 0 | 10.6 | 88.2 |

![Second Voxelity '94 (90s Voxel Demoscene)](voxel/glm53-flash-exl3-2p5bpw-v1210-2xspark/second-voxelity-94.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/glm53-flash-exl3-2p5bpw-v1210-2xspark/second-voxelity-94.scene.html) · [local scene html](voxel/glm53-flash-exl3-2p5bpw-v1210-2xspark/second-voxelity-94.scene.html) · [turntable / storyboard](voxel/glm53-flash-exl3-2p5bpw-v1210-2xspark/second-voxelity-94.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene second-voxelity-94 --open`

### checks

| check | result |
|---|---|
| voxel-second-voxelity-94 | FAIL: 0/2 voxel 'second-voxelity-94' clean, 1/2 rendered (88.2 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: ERROR: 0:17: 'xz' : vector field selection out of range; ERROR: 0:17: 'h21' : no matching overloaded function found; ERROR: 0:19: 'xz' : vector field selection out of range; ERROR: 0:19: 'h21' : no matching overloaded function found; 1:); thinking: think-tag leak in content, repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: SyntaxError: missing ) after argument list)) |

## 2027-01-02 05:26: run `20270102-052623-voxel-coral`

Plan voxel-coral, done; served as `GLM-5.3-Flash`.

Serving: image `54e30639159b7c9a`; engine_commit `81de26f64967`; patches `d9244d16f2dc`; pack `92285add16af371f`; served_model `{"object": "list", "data": [{"id": "GLM-5.3-Flash", "object": "model", "created": 17988675`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Sunken Coral Metro Station | both | FAIL | 6/6 | 21 | 32 | 11 | 18.1 | 73.5 |

![The Sunken Coral Metro Station](voxel/glm53-flash-exl3-2p5bpw-v1210-2xspark/sunken-coral-metro.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/glm53-flash-exl3-2p5bpw-v1210-2xspark/sunken-coral-metro.scene.html) · [local scene html](voxel/glm53-flash-exl3-2p5bpw-v1210-2xspark/sunken-coral-metro.scene.html) · [turntable / storyboard](voxel/glm53-flash-exl3-2p5bpw-v1210-2xspark/sunken-coral-metro.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene sunken-coral-metro --open`

### checks

| check | result |
|---|---|
| voxel-sunken-coral-metro | FAIL: 0/2 voxel 'sunken-coral-metro' clean, 2/2 rendered (73.5 tok/s); z-fighting worst=11px, coplanar=32, dup_voxels=21; failed: direct: think-tag leak in content, duplicate/overlapping voxels (16 > 0), coplanar z-fighting face pairs (32 = 32 same-normal + 0 doubleside-opposing > 0); thinking: duplicate/overlapping voxels (21 > 0), coplanar z-fighting face pairs (26 = 26 same-normal + 0 doubleside-opposing > 0) |

## 2027-01-02 05:02: run `20270102-050225-voxel-aqueduct`

Plan voxel-aqueduct, done; served as `GLM-5.3-Flash`.

Serving: image `54e30639159b7c9a`; engine_commit `81de26f64967`; patches `d9244d16f2dc`; pack `92285add16af371f`; served_model `{"object": "list", "data": [{"id": "GLM-5.3-Flash", "object": "model", "created": 17988661`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Terraced Aqueduct & Botanical Glasshouse | both | FAIL | 6/6 | 10 | 356 | 8 | 18.8 | 93.9 |

![The Terraced Aqueduct & Botanical Glasshouse](voxel/glm53-flash-exl3-2p5bpw-v1210-2xspark/terraced-aqueduct-glasshouse.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/glm53-flash-exl3-2p5bpw-v1210-2xspark/terraced-aqueduct-glasshouse.scene.html) · [local scene html](voxel/glm53-flash-exl3-2p5bpw-v1210-2xspark/terraced-aqueduct-glasshouse.scene.html) · [turntable / storyboard](voxel/glm53-flash-exl3-2p5bpw-v1210-2xspark/terraced-aqueduct-glasshouse.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene terraced-aqueduct-glasshouse --open`

### checks

| check | result |
|---|---|
| voxel-terraced-aqueduct | FAIL: 0/2 voxel 'terraced-aqueduct-glasshouse' clean, 2/2 rendered (93.9 tok/s); z-fighting worst=8px, coplanar=356, dup_voxels=10; failed: direct: duplicate/overlapping voxels (10 > 0), coplanar z-fighting face pairs (356 = 356 same-normal + 0 doubleside-opposing > 0); thinking: duplicate/overlapping voxels (3 > 0), coplanar z-fighting face pairs (4 = 4 same-normal + 0 doubleside-opposing > 0), repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: ReferenceError: waterMeshes is not defined; at voxel-terraced-aqueduc) |

## 2027-01-02 03:59: run `20270102-035951-torchlight-depths`

Plan torchlight-depths, done; served as `GLM-5.3-Flash`.

Serving: image `54e30639159b7c9a`; engine_commit `81de26f64967`; patches `d9244d16f2dc`; pack `92285add16af371f`; served_model `{"object": "list", "data": [{"id": "GLM-5.3-Flash", "object": "model", "created": 17988623`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### 3d game benchmarks

| game | category | mode | status | themes | live fps | hero dist | handover | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---|---:|---:|
| Torchlight Depths: Self-Playing 3D Isometric Dungeon | 3D Isometric Action Game (Three.js) | both | FAIL | 8/8 | 0.2 | 0.0 | OK | 0.0 | 102.5 |

![Torchlight Depths: Self-Playing 3D Isometric Dungeon](demos/glm53-flash-exl3-2p5bpw-v1210-2xspark/torchlight-depths.hero.png)

Artifacts: [play live game](https://recipes.c21r.com/demos/glm53-flash-exl3-2p5bpw-v1210-2xspark/torchlight-depths.scene.html) · [local game html](demos/glm53-flash-exl3-2p5bpw-v1210-2xspark/torchlight-depths.scene.html) · [8-frame gameplay storyboard](demos/glm53-flash-exl3-2p5bpw-v1210-2xspark/torchlight-depths.turntable.png).

Prompt credit: [@loktar00](https://x.com/loktar00/status/2135188103421657434)

Run yourself: `python3 -m harness run <target> --plan torchlight-depths --no-restart`

### checks

| check | result |
|---|---|
| demo-torchlight-depths | FAIL: 0/2 gpu-demo 'torchlight-depths' clean, 1/2 rendered (102.5 tok/s); game live fps=0.2, hero_dist=0.00, motion=0.0; failed: direct: JS exception: ReferenceError: r is not defined; at buildLevel (demo-torchlight-depths.direct.scene.html:256:29); at startLevel (demo-torchlight-depths.direct.scene.html:1003:1); at demo-torchlight-depths.direct.scene.html:1080:1; at demo-torc, game loop stalled (raf_frames=3), game frames did not animate (max_motion_delta=0.0), attract AI hero did not move during observation, repaired on attempt 3/3 (attempt 1: finish=length); thinking: finish=length, missing real-time game loop (requestAnimationFrame / setAnimationLoop), missing window.__game with state() and act(name, args), game loop stalled (raf_frames=3), game frames did not animate (max_motion_delta=0.0) |

## 2027-01-02 01:46: run `20270102-014627-demo-suite`

Plan demo-suite, done; served as `GLM-5.3-Flash`.

Serving: image `54e30639159b7c9a`; engine_commit `81de26f64967`; patches `d9244d16f2dc`; pack `92285add16af371f`; served_model `{"object": "list", "data": [{"id": "GLM-5.3-Flash", "object": "model", "created": 17988543`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### gpu demos

| demo | category | mode | status | themes | shader errors | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---:|
| Event Horizon: Relativistic Black Hole | Relativistic Raytracing | both | FAIL | 6/6 | 0 | 8.1 | 71.4 |
| Aurelia: Infinite Fractal Cathedral | SDF Fractal Raymarching | both | FAIL | 6/6 | 0 | 6.0 | 90.3 |
| Aether Drift: 100K GPU Curl-Noise Particles | GPGPU Particle Simulation | both | FAIL | 6/6 | 0 | 0.3 | 96.5 |
| Mercuria '94: Liquid Chrome & Prismatic Glass | PBR Raytraced Reflections & Dispersion | both | FAIL | 6/6 | 0 | 42.9 | 66.2 |
| Chroma Fluid: GPU Navier-Stokes & Cymatics | GPU PDE Fluid Dynamics | both | FAIL | 6/6 | 0 | 10.4 | 122.2 |

![Event Horizon: Relativistic Black Hole](demos/glm53-flash-exl3-2p5bpw-v1210-2xspark/black-hole-lensing.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/glm53-flash-exl3-2p5bpw-v1210-2xspark/black-hole-lensing.scene.html) · [local demo html](demos/glm53-flash-exl3-2p5bpw-v1210-2xspark/black-hole-lensing.scene.html) · [8-frame storyboard](demos/glm53-flash-exl3-2p5bpw-v1210-2xspark/black-hole-lensing.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene black-hole-lensing --open`

![Aurelia: Infinite Fractal Cathedral](demos/glm53-flash-exl3-2p5bpw-v1210-2xspark/fractal-golden-cathedral.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/glm53-flash-exl3-2p5bpw-v1210-2xspark/fractal-golden-cathedral.scene.html) · [local demo html](demos/glm53-flash-exl3-2p5bpw-v1210-2xspark/fractal-golden-cathedral.scene.html) · [8-frame storyboard](demos/glm53-flash-exl3-2p5bpw-v1210-2xspark/fractal-golden-cathedral.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene fractal-golden-cathedral --open`

![Aether Drift: 100K GPU Curl-Noise Particles](demos/glm53-flash-exl3-2p5bpw-v1210-2xspark/gpu-curl-particles.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/glm53-flash-exl3-2p5bpw-v1210-2xspark/gpu-curl-particles.scene.html) · [local demo html](demos/glm53-flash-exl3-2p5bpw-v1210-2xspark/gpu-curl-particles.scene.html) · [8-frame storyboard](demos/glm53-flash-exl3-2p5bpw-v1210-2xspark/gpu-curl-particles.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene gpu-curl-particles --open`

![Mercuria '94: Liquid Chrome & Prismatic Glass](demos/glm53-flash-exl3-2p5bpw-v1210-2xspark/chrome-glass-kinetics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/glm53-flash-exl3-2p5bpw-v1210-2xspark/chrome-glass-kinetics.scene.html) · [local demo html](demos/glm53-flash-exl3-2p5bpw-v1210-2xspark/chrome-glass-kinetics.scene.html) · [8-frame storyboard](demos/glm53-flash-exl3-2p5bpw-v1210-2xspark/chrome-glass-kinetics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene chrome-glass-kinetics --open`

![Chroma Fluid: GPU Navier-Stokes & Cymatics](demos/glm53-flash-exl3-2p5bpw-v1210-2xspark/navier-stokes-cymatics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/glm53-flash-exl3-2p5bpw-v1210-2xspark/navier-stokes-cymatics.scene.html) · [local demo html](demos/glm53-flash-exl3-2p5bpw-v1210-2xspark/navier-stokes-cymatics.scene.html) · [8-frame storyboard](demos/glm53-flash-exl3-2p5bpw-v1210-2xspark/navier-stokes-cymatics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene navier-stokes-cymatics --open`

### checks

| check | result |
|---|---|
| demo-black-hole-lensing | FAIL: 1/2 gpu-demo 'black-hole-lensing' clean, 2/2 rendered (71.4 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: console error: ERROR: 0:75: '-' : wrong operand types - no operation '-' exists that takes a left-hand operand of type 'highp 3-component vector of float' and a right operand of type 'highp 2-component vector of float' (or there is no acceptable conversio, demo timeline did not animate (min_orbit_delta=0.0) |
| demo-fractal-golden-cathedral | FAIL: 0/2 gpu-demo 'fractal-golden-cathedral' clean, 2/2 rendered (90.3 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: repaired on attempt 2/2 (attempt 1: finish=length); thinking: repaired on attempt 3/3 (attempt 1: finish=length) |
| demo-gpu-curl-particles | FAIL: 0/2 gpu-demo 'gpu-curl-particles' clean, 1/2 rendered (96.5 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: ERROR: 0:8: '=' : dimension mismatch; ERROR: 0:8: 'assign' : cannot convert from 'highp 3-component vector of float' to 'out highp 2-component vector of float'; #version 300 es; precision highp float;; layout(location=0) in vec2 aP;; uni); thinking: demo timeline did not animate (min_orbit_delta=0.31), repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: Shader compile error (sim.fs):; ERROR: 0:60: 'assign' : cannot con) |
| demo-chrome-glass-kinetics | FAIL: 1/2 gpu-demo 'chrome-glass-kinetics' clean, 1/2 rendered (66.2 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: SyntaxError: Unexpected end of input) |
| demo-navier-stokes-cymatics | FAIL: 0/2 gpu-demo 'navier-stokes-cymatics' clean, 1/2 rendered (122.2 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: think-tag leak in content, scene did not expose window.__VOXEL_HARNESS within 30s, repaired on attempt 2/3 (attempt 1: JS exception: ReferenceError: sim is not defined; at Object.setSize (demo-navier-stokes-cymatics.direct.scene.html:52:26); at <anonymo); thinking: repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: shader compile failed: ERROR: 0:13: 'decodeSim' : no matching ove) |

## 2027-01-02 01:39: run `20270102-013932-logic`

Plan logic, done; served as `GLM-5.3-Flash`.

Serving: image `54e30639159b7c9a`; engine_commit `81de26f64967`; patches `d9244d16f2dc`; pack `92285add16af371f`; served_model `{"object": "list", "data": [{"id": "GLM-5.3-Flash", "object": "model", "created": 17988539`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 51/57 |
| gsm8k | 48/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 33.0 | 16384 | 329.7 | 0.0 | 10.0 | - |
| thinking on | 10/10 (100.0%) | 37.5 | 50176 | 576.1 | 1322.8 | 15.37 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 34.9 | 23.5 | 0.67 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 83.7 | 38.3 | 2.19x | 4/4 | 3.64 tok/rnd (71%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1322 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 51/57 (89.5%, 57 subj x 1); 0 errors, 1 cut, 26.4 tok/s (84s) |
| gsm8k | measured: gsm8k (thinking off): 48/50 (96.0%); 0 errors, 0 cut, 29.5 tok/s (62s) |
| prefill | pass: 4401 tokens 1889.7 tok/s (2.329 s), 17450 tokens 2049.3 tok/s (8.515 s), 35004 tokens 2080.7 tok/s (16.823 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21460 tokens; turn1 12002 tok @ 1945.5 tok/s (6.169s), warm cache 83.0% (avg ttft 1.8s), 17.9 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 34.9 tok/s |
| speculative | pass: drafted 83.7 vs plain 38.3 tok/s (2.19x); greedy parity 4/4 exact; engine 3.64 tok/rnd, 71% accept, 43.5 ms/rnd |

