# Hy4.1-flash FITQ 2.0 3.0bpw (fq3) on 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), TP=2 over dual-rail 200 GbE RoCE RDMA, Ubuntu Linux

Target `hy41-flash-fitq2-3bpw-2x-dgx-spark-roce`: tencent/Hy4.1-flash FITQ 2.0 fq3 (3.0 bpw routed experts, lossless BF16 backbone + 4x BF16 Engram O_DIRECT + 27L SigLIP2 ViT, from official BF16 rev e08355106a42), TensorFold native CUDA SM12.1 (TP=2 dual-rail 200 GbE RoCE RDMA, --context 131072 --parallel 1 --vision) on 2x NVIDIA DGX Spark (GB10, 128 GB unified each). Engine: TensorFold native, CUDA SM12.1 (hy4_flash FITQ 2.0 fq3 expert-parallel + BF16 backbone + O_DIRECT Engram + TP=2 dual-rail RoCE RDMA + vision). Weights: FITQ 2.0 3.0bpw (BF16 dense), 220.3B params. Rendered from `stats/hy41-flash-fitq2-3bpw-2x-dgx-spark-roce.json` (5 runs); aggregate tok/s, total (a stream).

## 2026-12-28 15:43: run `20261228-154306-demo-suite`

Plan demo-suite, done; served as `Hy4.1-flash-FITQ2-3.0bpw`.

Serving: engine_commit `25f2142880`; binary_sha256 `40b145cb4f0d4f1848501d26550ae8f21a440d3013e72063d0f14aaa255ecbb9`; served_model `{"object": "list", "data": [{"id": "Hy4.1-flash-FITQ2-3.0bpw", "object": "model", "created`; checkpoint `Hy4.1-flash-FITQ2-3.0bpw (fq3 routed experts from tencent/Hy4.1-flash@e08355106a4203e212bc`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### gpu demos

| demo | category | mode | status | themes | shader errors | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---:|
| Event Horizon: Relativistic Black Hole | Relativistic Raytracing | both | PASS | 6/6 | 0 | 17.0 | 24.4 |
| Aurelia: Infinite Fractal Cathedral | SDF Fractal Raymarching | both | FAIL | 6/6 | 0 | 28.4 | 25.5 |
| Aether Drift: 100K GPU Curl-Noise Particles | GPGPU Particle Simulation | both | FAIL | 6/6 | 0 | 9.9 | 26.2 |
| Mercuria '94: Liquid Chrome & Prismatic Glass | PBR Raytraced Reflections & Dispersion | both | FAIL | 6/6 | 0 | 37.2 | 47.5 |
| Chroma Fluid: GPU Navier-Stokes & Cymatics | GPU PDE Fluid Dynamics | both | FAIL | 6/6 | 0 | 0.0 | 47.7 |

![Event Horizon: Relativistic Black Hole](demos/hy41-flash-fitq2-3bpw-2x-dgx-spark-roce/black-hole-lensing.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/hy41-flash-fitq2-3bpw-2x-dgx-spark-roce/black-hole-lensing.scene.html) · [local demo html](demos/hy41-flash-fitq2-3bpw-2x-dgx-spark-roce/black-hole-lensing.scene.html) · [8-frame storyboard](demos/hy41-flash-fitq2-3bpw-2x-dgx-spark-roce/black-hole-lensing.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene black-hole-lensing --open`

![Aurelia: Infinite Fractal Cathedral](demos/hy41-flash-fitq2-3bpw-2x-dgx-spark-roce/fractal-golden-cathedral.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/hy41-flash-fitq2-3bpw-2x-dgx-spark-roce/fractal-golden-cathedral.scene.html) · [local demo html](demos/hy41-flash-fitq2-3bpw-2x-dgx-spark-roce/fractal-golden-cathedral.scene.html) · [8-frame storyboard](demos/hy41-flash-fitq2-3bpw-2x-dgx-spark-roce/fractal-golden-cathedral.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene fractal-golden-cathedral --open`

![Aether Drift: 100K GPU Curl-Noise Particles](demos/hy41-flash-fitq2-3bpw-2x-dgx-spark-roce/gpu-curl-particles.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/hy41-flash-fitq2-3bpw-2x-dgx-spark-roce/gpu-curl-particles.scene.html) · [local demo html](demos/hy41-flash-fitq2-3bpw-2x-dgx-spark-roce/gpu-curl-particles.scene.html) · [8-frame storyboard](demos/hy41-flash-fitq2-3bpw-2x-dgx-spark-roce/gpu-curl-particles.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene gpu-curl-particles --open`

![Mercuria '94: Liquid Chrome & Prismatic Glass](demos/hy41-flash-fitq2-3bpw-2x-dgx-spark-roce/chrome-glass-kinetics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/hy41-flash-fitq2-3bpw-2x-dgx-spark-roce/chrome-glass-kinetics.scene.html) · [local demo html](demos/hy41-flash-fitq2-3bpw-2x-dgx-spark-roce/chrome-glass-kinetics.scene.html) · [8-frame storyboard](demos/hy41-flash-fitq2-3bpw-2x-dgx-spark-roce/chrome-glass-kinetics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene chrome-glass-kinetics --open`

![Chroma Fluid: GPU Navier-Stokes & Cymatics](demos/hy41-flash-fitq2-3bpw-2x-dgx-spark-roce/navier-stokes-cymatics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/hy41-flash-fitq2-3bpw-2x-dgx-spark-roce/navier-stokes-cymatics.scene.html) · [local demo html](demos/hy41-flash-fitq2-3bpw-2x-dgx-spark-roce/navier-stokes-cymatics.scene.html) · [8-frame storyboard](demos/hy41-flash-fitq2-3bpw-2x-dgx-spark-roce/navier-stokes-cymatics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene navier-stokes-cymatics --open`

### checks

| check | result |
|---|---|
| demo-black-hole-lensing | pass: 2/2 gpu-demo 'black-hole-lensing' clean, 2/2 rendered (24.4 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0 |
| demo-fractal-golden-cathedral | FAIL: 1/2 gpu-demo 'fractal-golden-cathedral' clean, 1/2 rendered (25.5 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: ERROR: 0:70: 'constructor' : too many arguments; ERROR: 0:89: '*' : wrong operand types - no operation '*' exists that takes a left-hand operand of type 'highp 2X2 matrix of float' and a right operand of type 'highp 3-component vector) |
| demo-gpu-curl-particles | FAIL: 1/2 gpu-demo 'gpu-curl-particles' clean, 1/2 rendered (26.2 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: shader compile; at compile (demo-gpu-curl-particles.direct.scene.html:51:11); at program (demo-gpu-curl-particles.direct.scene.html:57:22); at demo-gpu-curl-particles.direct.scene.html:422:15; at demo-gpu-curl-particles.d) |
| demo-chrome-glass-kinetics | FAIL: 1/2 gpu-demo 'chrome-glass-kinetics' clean, 2/2 rendered (47.5 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: Shader compile failed: ERROR: 0:450: '*' : wrong operand types - ) |
| demo-navier-stokes-cymatics | FAIL: 0/2 gpu-demo 'navier-stokes-cymatics' clean, 2/2 rendered (47.7 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: repaired on attempt 2/2 (attempt 1: JS exception: TypeError: Failed to execute 'deleteTexture' on 'WebGL2RenderingContext': parameter 1 is not of type 'WebGLTexture'.; at al); thinking: demo timeline did not animate (min_orbit_delta=0.0) |

## 2026-12-28 14:47: run `20261228-144706-torchlight-depths`

Plan torchlight-depths, done; served as `Hy4.1-flash-FITQ2-3.0bpw`.

Serving: engine_commit `25f2142880`; binary_sha256 `40b145cb4f0d4f1848501d26550ae8f21a440d3013e72063d0f14aaa255ecbb9`; served_model `{"object": "list", "data": [{"id": "Hy4.1-flash-FITQ2-3.0bpw", "object": "model", "created`; checkpoint `Hy4.1-flash-FITQ2-3.0bpw (fq3 routed experts from tencent/Hy4.1-flash@e08355106a4203e212bc`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### 3d game benchmarks

| game | category | mode | status | themes | live fps | hero dist | handover | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---|---:|---:|
| Torchlight Depths: Self-Playing 3D Isometric Dungeon | 3D Isometric Action Game (Three.js) | both | FAIL | 8/8 | 60.2 | 4.8 | OK | 11.8 | 23.2 |

![Torchlight Depths: Self-Playing 3D Isometric Dungeon](demos/hy41-flash-fitq2-3bpw-2x-dgx-spark-roce/torchlight-depths.hero.png)

Artifacts: [play live game](https://recipes.c21r.com/demos/hy41-flash-fitq2-3bpw-2x-dgx-spark-roce/torchlight-depths.scene.html) · [local game html](demos/hy41-flash-fitq2-3bpw-2x-dgx-spark-roce/torchlight-depths.scene.html) · [8-frame gameplay storyboard](demos/hy41-flash-fitq2-3bpw-2x-dgx-spark-roce/torchlight-depths.turntable.png).

Prompt credit: [@loktar00](https://x.com/loktar00/status/2135188103421657434)

Run yourself: `python3 -m harness run <target> --plan torchlight-depths --no-restart`

### checks

| check | result |
|---|---|
| demo-torchlight-depths | FAIL: 1/2 gpu-demo 'torchlight-depths' clean, 2/2 rendered (23.2 tok/s); game live fps=60.2, hero_dist=21.07, motion=11.8; failed: direct: JS exception: TypeError: Cannot set properties of undefined (setting 'visible'); at heroAttack (demo-torchlight-depths.direct.scene.html:834:34); at updateAI (demo-torchlight-depths.direct.scene.html:1057:5); at update (demo-torchlight-depths.di |

## 2026-12-28 13:53: run `20261228-135316-voxel-demo94`

Plan voxel-demo94, done; served as `Hy4.1-flash-FITQ2-3.0bpw`.

Serving: engine_commit `25f2142880`; binary_sha256 `40b145cb4f0d4f1848501d26550ae8f21a440d3013e72063d0f14aaa255ecbb9`; served_model `{"object": "list", "data": [{"id": "Hy4.1-flash-FITQ2-3.0bpw", "object": "model", "created`; checkpoint `Hy4.1-flash-FITQ2-3.0bpw (fq3 routed experts from tencent/Hy4.1-flash@e08355106a4203e212bc`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Second Voxelity '94 (90s Voxel Demoscene) | both | FAIL | 6/6 | 0 | 0 | 0 | 30.4 | 34.5 |

![Second Voxelity '94 (90s Voxel Demoscene)](voxel/hy41-flash-fitq2-3bpw-2x-dgx-spark-roce/second-voxelity-94.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/hy41-flash-fitq2-3bpw-2x-dgx-spark-roce/second-voxelity-94.scene.html) · [local scene html](voxel/hy41-flash-fitq2-3bpw-2x-dgx-spark-roce/second-voxelity-94.scene.html) · [turntable / storyboard](voxel/hy41-flash-fitq2-3bpw-2x-dgx-spark-roce/second-voxelity-94.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene second-voxelity-94 --open`

### checks

| check | result |
|---|---|
| voxel-second-voxelity-94 | FAIL: 0/2 voxel 'second-voxelity-94' clean, 1/2 rendered (34.5 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: ERROR: 0:127: '^' : wrong operand types - no operation '^' exists that takes a left-hand operand of type 'highp float' and a right operand of type 'highp float' (or there is no acceptable conversion); ERROR: 0:194: 'BEAT' : undeclared); thinking: repaired on attempt 2/2 (attempt 1: console error: ERROR: 0:156: '<' : wrong operand types - no operation '<' exists that takes a left-hand operand of type 'highp int' and a ri) |

## 2026-12-28 13:17: run `20261228-131729-voxel`

Plan voxel, done; served as `Hy4.1-flash-FITQ2-3.0bpw`.

Serving: engine_commit `25f2142880`; binary_sha256 `40b145cb4f0d4f1848501d26550ae8f21a440d3013e72063d0f14aaa255ecbb9`; served_model `{"object": "list", "data": [{"id": "Hy4.1-flash-FITQ2-3.0bpw", "object": "model", "created`; checkpoint `Hy4.1-flash-FITQ2-3.0bpw (fq3 routed experts from tencent/Hy4.1-flash@e08355106a4203e212bc`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Terraced Aqueduct & Botanical Glasshouse | both | FAIL | 6/6 | 0 | 72 | 8 | 26.6 | 24.2 |

![The Terraced Aqueduct & Botanical Glasshouse](voxel/hy41-flash-fitq2-3bpw-2x-dgx-spark-roce/terraced-aqueduct-glasshouse.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/hy41-flash-fitq2-3bpw-2x-dgx-spark-roce/terraced-aqueduct-glasshouse.scene.html) · [local scene html](voxel/hy41-flash-fitq2-3bpw-2x-dgx-spark-roce/terraced-aqueduct-glasshouse.scene.html) · [turntable / storyboard](voxel/hy41-flash-fitq2-3bpw-2x-dgx-spark-roce/terraced-aqueduct-glasshouse.turntable.png) · [z-fighting heatmap](voxel/hy41-flash-fitq2-3bpw-2x-dgx-spark-roce/terraced-aqueduct-glasshouse.zfight-heatmap.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene terraced-aqueduct-glasshouse --open`

### checks

| check | result |
|---|---|
| voxel-terraced-aqueduct | FAIL: 0/2 voxel 'terraced-aqueduct-glasshouse' clean, 2/2 rendered (24.2 tok/s); z-fighting worst=8px, coplanar=72, dup_voxels=0; failed: direct: coplanar z-fighting face pairs (56 = 56 same-normal + 0 doubleside-opposing > 0); thinking: coplanar z-fighting face pairs (72 = 72 same-normal + 0 doubleside-opposing > 0) |

## 2026-12-28 12:34: run `20261228-123448-logic`

Plan logic, done; served as `Hy4.1-flash-FITQ2-3.0bpw`.

Serving: engine_commit `25f2142880`; binary_sha256 `40b145cb4f0d4f1848501d26550ae8f21a440d3013e72063d0f14aaa255ecbb9`; served_model `{"object": "list", "data": [{"id": "Hy4.1-flash-FITQ2-3.0bpw", "object": "model", "created`; checkpoint `Hy4.1-flash-FITQ2-3.0bpw (fq3 routed experts from tencent/Hy4.1-flash@e08355106a4203e212bc`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 50/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 21.6 | 16384 | 677.3 | 0.0 | 31.39 | adversarial-pigeonhole |
| thinking on | 10/10 (100.0%) | 20.9 | 50176 | 748.1 | 2256.8 | 35.81 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 18.1 | 73.3 | 4.05 | - |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: adversarial-pigeonhole); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2256 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 50/57 (87.7%, 57 subj x 1); 0 errors, 0 cut, 19.1 tok/s (374s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 20.7 tok/s (579s) |
| prefill | pass: 4723 tokens 344.4 tok/s (13.714 s), 18643 tokens 363.4 tok/s (51.305 s), 37181 tokens 367.2 tok/s (101.255 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21569 tokens; turn1 11787 tok @ 329.1 tok/s (35.821s), warm cache 0.0% (avg ttft 57.79s), 332.9 s |
| structured | pass: 18/18 obey; a bad regex -> 400 |
| tools | FAIL: 1/5 tool cases right; failed required (finish length); named (finish length); named/thinking (finish length); named/stream (finish length) |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 18.1 tok/s |

