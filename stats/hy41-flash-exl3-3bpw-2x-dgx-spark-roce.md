# Hy4.1-flash EXL3 3.0bpw (mul1) on 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), TP=2 over dual-rail 200 GbE RoCE RDMA, Ubuntu Linux

Target `hy41-flash-exl3-3bpw-2x-dgx-spark-roce`: tencent/Hy4.1-flash EXL3 mul1 (3.0 bpw routed experts, lossless BF16 backbone + 4x BF16 Engram O_DIRECT + 27L SigLIP2 ViT, from official BF16 rev e08355106a42), TensorFold native CUDA SM12.1 (TP=2 dual-rail 200 GbE RoCE RDMA, --context 131072 --parallel 1 --vision) on 2x NVIDIA DGX Spark (GB10, 128 GB unified each). Engine: TensorFold native, CUDA SM12.1 (hy4_flash EXL3 mul1 expert-parallel + BF16 backbone + O_DIRECT Engram + TP=2 dual-rail RoCE RDMA + vision). Weights: EXL3 3.0bpw (BF16 dense), 220.3B params. Rendered from `stats/hy41-flash-exl3-3bpw-2x-dgx-spark-roce.json` (5 runs); aggregate tok/s, total (a stream).

## 2026-12-29 01:48: run `20261229-014829-demo-suite`

Plan demo-suite, done; served as `Hy4.1-flash-EXL3-3.0bpw`.

Serving: engine_commit `25f2142880`; binary_sha256 `40b145cb4f0d4f1848501d26550ae8f21a440d3013e72063d0f14aaa255ecbb9`; served_model `{"object": "list", "data": [{"id": "Hy4.1-flash-EXL3-3.0bpw", "object": "model", "created"`; checkpoint `Hy4.1-flash-EXL3-3.0bpw (mul1 routed experts from tencent/Hy4.1-flash@e08355106a4203e212bc`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### gpu demos

| demo | category | mode | status | themes | shader errors | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---:|
| Event Horizon: Relativistic Black Hole | Relativistic Raytracing | both | PASS | 6/6 | 0 | 8.5 | 25.1 |
| Aurelia: Infinite Fractal Cathedral | SDF Fractal Raymarching | both | FAIL | 6/6 | 0 | 26.7 | 60.6 |
| Aether Drift: 100K GPU Curl-Noise Particles | GPGPU Particle Simulation | both | FAIL | 6/6 | 0 | 11.2 | 55.4 |
| Mercuria '94: Liquid Chrome & Prismatic Glass | PBR Raytraced Reflections & Dispersion | both | FAIL | 6/6 | 0 | 47.6 | 52.2 |
| Chroma Fluid: GPU Navier-Stokes & Cymatics | GPU PDE Fluid Dynamics | both | FAIL | 6/6 | 0 | 0.3 | 28.2 |

![Event Horizon: Relativistic Black Hole](demos/hy41-flash-exl3-3bpw-2x-dgx-spark-roce/black-hole-lensing.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/hy41-flash-exl3-3bpw-2x-dgx-spark-roce/black-hole-lensing.scene.html) · [local demo html](demos/hy41-flash-exl3-3bpw-2x-dgx-spark-roce/black-hole-lensing.scene.html) · [8-frame storyboard](demos/hy41-flash-exl3-3bpw-2x-dgx-spark-roce/black-hole-lensing.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene black-hole-lensing --open`

![Aurelia: Infinite Fractal Cathedral](demos/hy41-flash-exl3-3bpw-2x-dgx-spark-roce/fractal-golden-cathedral.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/hy41-flash-exl3-3bpw-2x-dgx-spark-roce/fractal-golden-cathedral.scene.html) · [local demo html](demos/hy41-flash-exl3-3bpw-2x-dgx-spark-roce/fractal-golden-cathedral.scene.html) · [8-frame storyboard](demos/hy41-flash-exl3-3bpw-2x-dgx-spark-roce/fractal-golden-cathedral.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene fractal-golden-cathedral --open`

![Aether Drift: 100K GPU Curl-Noise Particles](demos/hy41-flash-exl3-3bpw-2x-dgx-spark-roce/gpu-curl-particles.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/hy41-flash-exl3-3bpw-2x-dgx-spark-roce/gpu-curl-particles.scene.html) · [local demo html](demos/hy41-flash-exl3-3bpw-2x-dgx-spark-roce/gpu-curl-particles.scene.html) · [8-frame storyboard](demos/hy41-flash-exl3-3bpw-2x-dgx-spark-roce/gpu-curl-particles.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene gpu-curl-particles --open`

![Mercuria '94: Liquid Chrome & Prismatic Glass](demos/hy41-flash-exl3-3bpw-2x-dgx-spark-roce/chrome-glass-kinetics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/hy41-flash-exl3-3bpw-2x-dgx-spark-roce/chrome-glass-kinetics.scene.html) · [local demo html](demos/hy41-flash-exl3-3bpw-2x-dgx-spark-roce/chrome-glass-kinetics.scene.html) · [8-frame storyboard](demos/hy41-flash-exl3-3bpw-2x-dgx-spark-roce/chrome-glass-kinetics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene chrome-glass-kinetics --open`

![Chroma Fluid: GPU Navier-Stokes & Cymatics](demos/hy41-flash-exl3-3bpw-2x-dgx-spark-roce/navier-stokes-cymatics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/hy41-flash-exl3-3bpw-2x-dgx-spark-roce/navier-stokes-cymatics.scene.html) · [local demo html](demos/hy41-flash-exl3-3bpw-2x-dgx-spark-roce/navier-stokes-cymatics.scene.html) · [8-frame storyboard](demos/hy41-flash-exl3-3bpw-2x-dgx-spark-roce/navier-stokes-cymatics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene navier-stokes-cymatics --open`

### checks

| check | result |
|---|---|
| demo-black-hole-lensing | pass: 2/2 gpu-demo 'black-hole-lensing' clean, 2/2 rendered (25.1 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0 |
| demo-fractal-golden-cathedral | FAIL: 1/2 gpu-demo 'fractal-golden-cathedral' clean, 2/2 rendered (60.6 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: demo timeline did not animate (min_orbit_delta=0.4), repaired on attempt 2/2 (attempt 1: JS exception: ReferenceError: TAU is not defined; at camera (demo-fractal-golden-cathedral.direct.scene.html:532:34); at render (demo-) |
| demo-gpu-curl-particles | FAIL: 1/2 gpu-demo 'gpu-curl-particles' clean, 2/2 rendered (55.4 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: ERROR: 0:160: 'gl_PointCoord' : undeclared identifier; ERROR: 0:16) |
| demo-chrome-glass-kinetics | FAIL: 1/2 gpu-demo 'chrome-glass-kinetics' clean, 2/2 rendered (52.2 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: demo timeline did not animate (min_orbit_delta=0.0), repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: ERROR: 0:361: 'envStudio' : no matching overloaded function found) |
| demo-navier-stokes-cymatics | FAIL: 0/2 gpu-demo 'navier-stokes-cymatics' clean, 2/2 rendered (28.2 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: demo timeline did not animate (min_orbit_delta=0.33); thinking: demo timeline did not animate (min_orbit_delta=0.56), repaired on attempt 3/3 (attempt 1: JS exception: TypeError: curlFBO.clear is not a function; at setTime (demo-navier-stokes-cymatics.thinking.scene.html:573:62); at resi) |

## 2026-12-29 00:00: run `20261229-000020-torchlight-depths`

Plan torchlight-depths, done; served as `Hy4.1-flash-EXL3-3.0bpw`.

Serving: engine_commit `25f2142880`; binary_sha256 `40b145cb4f0d4f1848501d26550ae8f21a440d3013e72063d0f14aaa255ecbb9`; served_model `{"object": "list", "data": [{"id": "Hy4.1-flash-EXL3-3.0bpw", "object": "model", "created"`; checkpoint `Hy4.1-flash-EXL3-3.0bpw (mul1 routed experts from tencent/Hy4.1-flash@e08355106a4203e212bc`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### 3d game benchmarks

| game | category | mode | status | themes | live fps | hero dist | handover | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---|---:|---:|
| Torchlight Depths: Self-Playing 3D Isometric Dungeon | 3D Isometric Action Game (Three.js) | both | FAIL | 8/8 | 48.3 | 27.6 | OK | 12.9 | 23.6 |

![Torchlight Depths: Self-Playing 3D Isometric Dungeon](demos/hy41-flash-exl3-3bpw-2x-dgx-spark-roce/torchlight-depths.hero.png)

Artifacts: [play live game](https://recipes.c21r.com/demos/hy41-flash-exl3-3bpw-2x-dgx-spark-roce/torchlight-depths.scene.html) · [local game html](demos/hy41-flash-exl3-3bpw-2x-dgx-spark-roce/torchlight-depths.scene.html) · [8-frame gameplay storyboard](demos/hy41-flash-exl3-3bpw-2x-dgx-spark-roce/torchlight-depths.turntable.png).

Prompt credit: [@loktar00](https://x.com/loktar00/status/2135188103421657434)

Run yourself: `python3 -m harness run <target> --plan torchlight-depths --no-restart`

### checks

| check | result |
|---|---|
| demo-torchlight-depths | FAIL: 1/2 gpu-demo 'torchlight-depths' clean, 1/2 rendered (23.6 tok/s); game live fps=48.3, hero_dist=27.63, motion=12.9; failed: thinking: game did not render a WebGL canvas within 30s (exceptions: SyntaxError: Identifier 'woodTex' has already been declared), repaired on attempt 2/3 (attempt 1: finish=length) |

## 2026-12-28 23:07: run `20261228-230704-voxel-demo94`

Plan voxel-demo94, done; served as `Hy4.1-flash-EXL3-3.0bpw`.

Serving: engine_commit `25f2142880`; binary_sha256 `40b145cb4f0d4f1848501d26550ae8f21a440d3013e72063d0f14aaa255ecbb9`; served_model `{"object": "list", "data": [{"id": "Hy4.1-flash-EXL3-3.0bpw", "object": "model", "created"`; checkpoint `Hy4.1-flash-EXL3-3.0bpw (mul1 routed experts from tencent/Hy4.1-flash@e08355106a4203e212bc`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Second Voxelity '94 (90s Voxel Demoscene) | both | FAIL | 5/6 | 0 | 0 | 0 | 0.0 | 42.5 |

![Second Voxelity '94 (90s Voxel Demoscene)](voxel/hy41-flash-exl3-3bpw-2x-dgx-spark-roce/second-voxelity-94.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/hy41-flash-exl3-3bpw-2x-dgx-spark-roce/second-voxelity-94.scene.html) · [local scene html](voxel/hy41-flash-exl3-3bpw-2x-dgx-spark-roce/second-voxelity-94.scene.html) · [turntable / storyboard](voxel/hy41-flash-exl3-3bpw-2x-dgx-spark-roce/second-voxelity-94.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene second-voxelity-94 --open`

### checks

| check | result |
|---|---|
| voxel-second-voxelity-94 | FAIL: 0/2 voxel 'second-voxelity-94' clean, 1/2 rendered (42.5 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: Shader compile failed; at compile (voxel-second-voxelity-94.direct.scene.html:95:11); at program (voxel-second-voxelity-94.direct.scene.html:102:22); at voxel-second-voxelity-94.direct.scene.html:733:16; at voxel-second-v); thinking: JS exception: TypeError: Cannot read properties of undefined (reading 'name'); at updateHUD (voxel-second-voxelity-94.thinking.scene.html:647:71); at loop (voxel-second-voxelity-94.thinking.scene.html:691:13), demo timeline did not animate (min_orbit_delta=0.0), repaired on attempt 3/3 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: ERROR: 0:57: '*' : wrong operand types - no operation '*' exists ) |

## 2026-12-28 22:32: run `20261228-223251-voxel`

Plan voxel, done; served as `Hy4.1-flash-EXL3-3.0bpw`.

Serving: engine_commit `25f2142880`; binary_sha256 `40b145cb4f0d4f1848501d26550ae8f21a440d3013e72063d0f14aaa255ecbb9`; served_model `{"object": "list", "data": [{"id": "Hy4.1-flash-EXL3-3.0bpw", "object": "model", "created"`; checkpoint `Hy4.1-flash-EXL3-3.0bpw (mul1 routed experts from tencent/Hy4.1-flash@e08355106a4203e212bc`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Terraced Aqueduct & Botanical Glasshouse | both | FAIL | 6/6 | 0 | 60 | 9 | 23.1 | 24.6 |

![The Terraced Aqueduct & Botanical Glasshouse](voxel/hy41-flash-exl3-3bpw-2x-dgx-spark-roce/terraced-aqueduct-glasshouse.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/hy41-flash-exl3-3bpw-2x-dgx-spark-roce/terraced-aqueduct-glasshouse.scene.html) · [local scene html](voxel/hy41-flash-exl3-3bpw-2x-dgx-spark-roce/terraced-aqueduct-glasshouse.scene.html) · [turntable / storyboard](voxel/hy41-flash-exl3-3bpw-2x-dgx-spark-roce/terraced-aqueduct-glasshouse.turntable.png) · [z-fighting heatmap](voxel/hy41-flash-exl3-3bpw-2x-dgx-spark-roce/terraced-aqueduct-glasshouse.zfight-heatmap.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene terraced-aqueduct-glasshouse --open`

### checks

| check | result |
|---|---|
| voxel-terraced-aqueduct | FAIL: 0/2 voxel 'terraced-aqueduct-glasshouse' clean, 2/2 rendered (24.6 tok/s); z-fighting worst=9px, coplanar=60, dup_voxels=0; failed: direct: coplanar z-fighting face pairs (56 = 56 same-normal + 0 doubleside-opposing > 0); thinking: coplanar z-fighting face pairs (60 = 60 same-normal + 0 doubleside-opposing > 0) |

## 2026-12-28 21:58: run `20261228-215838-logic`

Plan logic, done; served as `Hy4.1-flash-EXL3-3.0bpw`.

Serving: engine_commit `25f2142880`; binary_sha256 `40b145cb4f0d4f1848501d26550ae8f21a440d3013e72063d0f14aaa255ecbb9`; served_model `{"object": "list", "data": [{"id": "Hy4.1-flash-EXL3-3.0bpw", "object": "model", "created"`; checkpoint `Hy4.1-flash-EXL3-3.0bpw (mul1 routed experts from tencent/Hy4.1-flash@e08355106a4203e212bc`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 50/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 21.9 | 16384 | 574.7 | 0.0 | 26.24 | - |
| thinking on | 10/10 (100.0%) | 22.2 | 50176 | 891.7 | 2725.4 | 40.15 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 19.7 | 70.8 | 3.6 | - |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2725 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 50/57 (87.7%, 57 subj x 1); 0 errors, 0 cut, 19.9 tok/s (401s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 21.9 tok/s (558s) |
| prefill | pass: 4664 tokens 677.1 tok/s (6.888 s), 18533 tokens 1199.5 tok/s (15.451 s), 37176 tokens 1098.0 tok/s (33.858 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21508 tokens; turn1 11735 tok @ 417.9 tok/s (28.083s), warm cache 0.0% (avg ttft 18.25s), 129.5 s |
| structured | pass: 18/18 obey; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 19.7 tok/s |

