# Hy4.1-flash Official Weights (BF16) on 4x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), TP=4 over dual-rail 200 GbE RoCE RDMA, Ubuntu Linux

Target `hy41-flash-bf16-4x-dgx-spark-roce`: tencent/Hy4.1-flash Official Weights (verbatim lossless BF16, revision e08355106a42, 220.26B total, 42L hybrid sliding/sparse MLA + LatentMoE 512E top-16 + 4x BF16 Engram O_DIRECT + built-in 5L DFly2.1 drafter + 27L SigLIP2 ViT), TensorFold native CUDA SM12.1 (TP=4 dual-rail 200 GbE RoCE RDMA, --context 131072 --parallel 1 --vision) on 4x NVIDIA DGX Spark (GB10, 128 GB unified each). Engine: TensorFold native, CUDA SM12.1 (hy4_flash lossless BF16 + grouped BF16 experts + O_DIRECT Engram + DFly2.1 + TP=4 dual-rail RoCE RDMA + vision). Weights: BF16 (Official), 220.3B params, 292.3 GiB weights, 410.3 GiB disk (292.3 GiB BF16 backbone/ViT/DFly2.1 (TP=4) + 118.0 GiB O_DIRECT Engram). Rendered from `stats/hy41-flash-bf16-4x-dgx-spark-roce.json` (7 runs); aggregate tok/s, total (a stream).

## 2026-12-30 23:13: run `20261230-231350-logic`

Plan logic, done; served as `Hy4.1-flash`.

Serving: engine_commit `b71b8a29d6`; binary_sha256 `8e412244e3a2187611c57b4ff5df1630e9ee8ee496d1f288e85d10f4909ebea8`; served_model `{"object": "list", "data": [{"id": "Hy4.1-flash", "object": "model", "created": 1798672431`; checkpoint `tencent/Hy4.1-flash@e08355106a4203e212bc512c809912a28d2509ff (official lossless BF16)`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`; gpu_rank2 `NVIDIA GB10, 580.196.07`; gpu_rank3 `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 45/57 |
| gsm8k | 44/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 29.6 | 16384 | 833.5 | 0.0 | 28.18 | - |
| thinking on | 10/10 (100.0%) | 30.5 | 50176 | 762.7 | 2287.4 | 25.0 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 5/6 (83.3%) | 29.9 | 190.0 | 6.35 | multi-image-compare |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 24.9 | 20.0 | 1.24x | 4/4 | 2.08 tok/rnd (31%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2287 chars), 0 leaks |
| mmlu | FAIL: mmlu (thinking off): 45/57 (78.9%, 57 subj x 1); 0 errors, 7 cut, 24.6 tok/s (705s) |
| gsm8k | measured: gsm8k (thinking off): 44/50 (88.0%); 0 errors, 5 cut, 30.9 tok/s (854s) |
| prefill | pass: 4710 tokens 246.4 tok/s (19.117 s), 18548 tokens 1466.2 tok/s (12.65 s), 37240 tokens 1842.5 tok/s (20.212 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21517 tokens; turn1 11751 tok @ 334.0 tok/s (35.178s), warm cache 0.0% (avg ttft 11.65s), 97.7 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | FAIL: vision: 5/6 right (missed: multi-image-compare); 0 errors, 1 cut, 29.9 tok/s |
| speculative | pass: drafted 24.9 vs plain 20.0 tok/s (1.24x); greedy parity 4/4 exact; engine 2.08 tok/rnd, 31% accept, 83.4 ms/rnd |

## 2026-12-30 09:50: run `20261230-095049-logic`

Plan logic, done; served as `Hy4.1-flash`.

Serving: engine_commit `7046a22a4c`; binary_sha256 `5a367fb85148086f450fb2fb4545fa3f8123fdc9fdb2076be4368e654be8490c`; served_model `{"object": "list", "data": [{"id": "Hy4.1-flash", "object": "model", "created": 1798624251`; checkpoint `tencent/Hy4.1-flash@e08355106a4203e212bc512c809912a28d2509ff (official lossless BF16)`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`; gpu_rank2 `NVIDIA GB10, 580.196.07`; gpu_rank3 `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 45/57 |
| gsm8k | 44/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 30.4 | 16384 | 833.5 | 0.0 | 27.46 | - |
| thinking on | 10/10 (100.0%) | 30.6 | 50176 | 762.7 | 2287.4 | 24.96 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 5/6 (83.3%) | 29.2 | 190.0 | 6.5 | multi-image-compare |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 24.1 | 19.9 | 1.21x | 4/4 | 1.98 tok/rnd (30%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2287 chars), 0 leaks |
| mmlu | FAIL: mmlu (thinking off): 45/57 (78.9%, 57 subj x 1); 0 errors, 7 cut, 24.9 tok/s (697s) |
| gsm8k | measured: gsm8k (thinking off): 44/50 (88.0%); 0 errors, 5 cut, 30.5 tok/s (866s) |
| prefill | pass: 4714 tokens 246.7 tok/s (19.106 s), 18639 tokens 1467.5 tok/s (12.701 s), 37256 tokens 2007.1 tok/s (18.562 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21464 tokens; turn1 11688 tok @ 337.7 tok/s (34.609s), warm cache 0.0% (avg ttft 10.69s), 92.8 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | FAIL: vision: 5/6 right (missed: multi-image-compare); 0 errors, 1 cut, 29.2 tok/s |
| speculative | pass: drafted 24.1 vs plain 19.9 tok/s (1.21x); greedy parity 4/4 exact; engine 1.98 tok/rnd, 30% accept, 82.3 ms/rnd |

## 2026-12-27 23:44: run `20261227-234425-demo-suite`

Plan demo-suite, done; served as `Hy4.1-flash`.

Serving: engine_commit `25f2142880`; binary_sha256 `8e0eb9dd19fb6ccde6fe3f3d79be057a3304640ed1a0741ecf3c2ac601957214`; served_model `{"object": "list", "data": [{"id": "Hy4.1-flash", "object": "model", "created": 1798415067`; checkpoint `tencent/Hy4.1-flash@e08355106a4203e212bc512c809912a28d2509ff (official lossless BF16)`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`; gpu_rank2 `NVIDIA GB10, 580.196.07`; gpu_rank3 `NVIDIA GB10, 580.196.07`

### gpu demos

| demo | category | mode | status | themes | shader errors | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---:|
| Event Horizon: Relativistic Black Hole | Relativistic Raytracing | both | PASS | 6/6 | 0 | 14.5 | 26.1 |
| Aurelia: Infinite Fractal Cathedral | SDF Fractal Raymarching | both | PASS | 6/6 | 0 | 27.2 | 26.6 |
| Aether Drift: 100K GPU Curl-Noise Particles | GPGPU Particle Simulation | both | FAIL | 6/6 | 0 | 3.1 | 48.1 |
| Mercuria '94: Liquid Chrome & Prismatic Glass | PBR Raytraced Reflections & Dispersion | both | FAIL | 6/6 | 0 | 58.8 | 49.0 |
| Chroma Fluid: GPU Navier-Stokes & Cymatics | GPU PDE Fluid Dynamics | both | FAIL | 6/6 | 0 | 2.9 | 55.7 |

![Event Horizon: Relativistic Black Hole](demos/hy41-flash-bf16-4x-dgx-spark-roce/black-hole-lensing.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/hy41-flash-bf16-4x-dgx-spark-roce/black-hole-lensing.scene.html) · [local demo html](demos/hy41-flash-bf16-4x-dgx-spark-roce/black-hole-lensing.scene.html) · [8-frame storyboard](demos/hy41-flash-bf16-4x-dgx-spark-roce/black-hole-lensing.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene black-hole-lensing --open`

![Aurelia: Infinite Fractal Cathedral](demos/hy41-flash-bf16-4x-dgx-spark-roce/fractal-golden-cathedral.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/hy41-flash-bf16-4x-dgx-spark-roce/fractal-golden-cathedral.scene.html) · [local demo html](demos/hy41-flash-bf16-4x-dgx-spark-roce/fractal-golden-cathedral.scene.html) · [8-frame storyboard](demos/hy41-flash-bf16-4x-dgx-spark-roce/fractal-golden-cathedral.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene fractal-golden-cathedral --open`

![Aether Drift: 100K GPU Curl-Noise Particles](demos/hy41-flash-bf16-4x-dgx-spark-roce/gpu-curl-particles.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/hy41-flash-bf16-4x-dgx-spark-roce/gpu-curl-particles.scene.html) · [local demo html](demos/hy41-flash-bf16-4x-dgx-spark-roce/gpu-curl-particles.scene.html) · [8-frame storyboard](demos/hy41-flash-bf16-4x-dgx-spark-roce/gpu-curl-particles.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene gpu-curl-particles --open`

![Mercuria '94: Liquid Chrome & Prismatic Glass](demos/hy41-flash-bf16-4x-dgx-spark-roce/chrome-glass-kinetics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/hy41-flash-bf16-4x-dgx-spark-roce/chrome-glass-kinetics.scene.html) · [local demo html](demos/hy41-flash-bf16-4x-dgx-spark-roce/chrome-glass-kinetics.scene.html) · [8-frame storyboard](demos/hy41-flash-bf16-4x-dgx-spark-roce/chrome-glass-kinetics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene chrome-glass-kinetics --open`

![Chroma Fluid: GPU Navier-Stokes & Cymatics](demos/hy41-flash-bf16-4x-dgx-spark-roce/navier-stokes-cymatics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/hy41-flash-bf16-4x-dgx-spark-roce/navier-stokes-cymatics.scene.html) · [local demo html](demos/hy41-flash-bf16-4x-dgx-spark-roce/navier-stokes-cymatics.scene.html) · [8-frame storyboard](demos/hy41-flash-bf16-4x-dgx-spark-roce/navier-stokes-cymatics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene navier-stokes-cymatics --open`

### checks

| check | result |
|---|---|
| demo-black-hole-lensing | pass: 2/2 gpu-demo 'black-hole-lensing' clean, 2/2 rendered (26.1 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0 |
| demo-fractal-golden-cathedral | pass: 2/2 gpu-demo 'fractal-golden-cathedral' clean, 2/2 rendered (26.6 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0 |
| demo-gpu-curl-particles | FAIL: 1/2 gpu-demo 'gpu-curl-particles' clean, 2/2 rendered (48.1 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: repaired on attempt 3/3 (attempt 1: timed out) |
| demo-chrome-glass-kinetics | FAIL: 1/2 gpu-demo 'chrome-glass-kinetics' clean, 2/2 rendered (49.0 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: demo timeline did not animate (min_orbit_delta=0.0), repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: ERROR: 0:233: '==' : wrong operand types - no operation '==' exis) |
| demo-navier-stokes-cymatics | FAIL: 0/2 gpu-demo 'navier-stokes-cymatics' clean, 2/2 rendered (55.7 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: repaired on attempt 2/2 (attempt 1: JS exception: TypeError: Cannot read properties of undefined (reading 'fbo'); at demo-navier-stokes-cymatics.direct.scene.html:497:48; ); thinking: repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: Shader Compile Error:; ERROR: 0:43: 'vUv' : undeclared identifier; ) |

## 2026-12-27 22:44: run `20261227-224436-torchlight-depths`

Plan torchlight-depths, done; served as `Hy4.1-flash`.

Serving: engine_commit `25f2142880`; binary_sha256 `8e0eb9dd19fb6ccde6fe3f3d79be057a3304640ed1a0741ecf3c2ac601957214`; served_model `{"object": "list", "data": [{"id": "Hy4.1-flash", "object": "model", "created": 1798411477`; checkpoint `tencent/Hy4.1-flash@e08355106a4203e212bc512c809912a28d2509ff (official lossless BF16)`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`; gpu_rank2 `NVIDIA GB10, 580.196.07`; gpu_rank3 `NVIDIA GB10, 580.196.07`

### 3d game benchmarks

| game | category | mode | status | themes | live fps | hero dist | handover | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---|---:|---:|
| Torchlight Depths: Self-Playing 3D Isometric Dungeon | 3D Isometric Action Game (Three.js) | both | FAIL | 8/8 | 55.8 | 22.5 | OK | 10.1 | 59.9 |

![Torchlight Depths: Self-Playing 3D Isometric Dungeon](demos/hy41-flash-bf16-4x-dgx-spark-roce/torchlight-depths.hero.png)

Artifacts: [play live game](https://recipes.c21r.com/demos/hy41-flash-bf16-4x-dgx-spark-roce/torchlight-depths.scene.html) · [local game html](demos/hy41-flash-bf16-4x-dgx-spark-roce/torchlight-depths.scene.html) · [8-frame gameplay storyboard](demos/hy41-flash-bf16-4x-dgx-spark-roce/torchlight-depths.turntable.png).

Prompt credit: [@loktar00](https://x.com/loktar00/status/2135188103421657434)

Run yourself: `python3 -m harness run <target> --plan torchlight-depths --no-restart`

### checks

| check | result |
|---|---|
| demo-torchlight-depths | FAIL: 0/2 gpu-demo 'torchlight-depths' clean, 2/2 rendered (59.9 tok/s); game live fps=56.0, hero_dist=22.49, motion=10.1; failed: direct: repaired on attempt 2/2 (attempt 1: JS exception: TypeError: Cannot read properties of undefined (reading '-1'); at generateDungeon (demo-torchlight-depths.direct.scene.html); thinking: repaired on attempt 2/2 (attempt 1: JS exception: TypeError: Assignment to constant variable.; at updateHUD (demo-torchlight-depths.thinking.scene.html:256:44); at buildF) |

## 2026-12-27 21:52: run `20261227-215242-voxel-demo94`

Plan voxel-demo94, done; served as `Hy4.1-flash`.

Serving: engine_commit `25f2142880`; binary_sha256 `8e0eb9dd19fb6ccde6fe3f3d79be057a3304640ed1a0741ecf3c2ac601957214`; served_model `{"object": "list", "data": [{"id": "Hy4.1-flash", "object": "model", "created": 1798408363`; checkpoint `tencent/Hy4.1-flash@e08355106a4203e212bc512c809912a28d2509ff (official lossless BF16)`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`; gpu_rank2 `NVIDIA GB10, 580.196.07`; gpu_rank3 `NVIDIA GB10, 580.196.07`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Second Voxelity '94 (90s Voxel Demoscene) | both | FAIL | 6/6 | 0 | 0 | 0 | 0.0 | 60.5 |

![Second Voxelity '94 (90s Voxel Demoscene)](voxel/hy41-flash-bf16-4x-dgx-spark-roce/second-voxelity-94.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/hy41-flash-bf16-4x-dgx-spark-roce/second-voxelity-94.scene.html) · [local scene html](voxel/hy41-flash-bf16-4x-dgx-spark-roce/second-voxelity-94.scene.html) · [turntable / storyboard](voxel/hy41-flash-bf16-4x-dgx-spark-roce/second-voxelity-94.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene second-voxelity-94 --open`

### checks

| check | result |
|---|---|
| voxel-second-voxelity-94 | FAIL: 0/2 voxel 'second-voxelity-94' clean, 2/2 rendered (60.5 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: demo timeline did not animate (min_orbit_delta=0.0), repaired on attempt 3/3 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: Shader compile error; at compile (voxel-second-voxelity-94.dir); thinking: repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: ERROR: 0:179: 'hash3' : no matching overloaded function found; ERR) |

## 2026-12-27 21:22: run `20261227-212257-voxel`

Plan voxel, done; served as `Hy4.1-flash`.

Serving: engine_commit `25f2142880`; binary_sha256 `8e0eb9dd19fb6ccde6fe3f3d79be057a3304640ed1a0741ecf3c2ac601957214`; served_model `{"object": "list", "data": [{"id": "Hy4.1-flash", "object": "model", "created": 1798406577`; checkpoint `tencent/Hy4.1-flash@e08355106a4203e212bc512c809912a28d2509ff (official lossless BF16)`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`; gpu_rank2 `NVIDIA GB10, 580.196.07`; gpu_rank3 `NVIDIA GB10, 580.196.07`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Terraced Aqueduct & Botanical Glasshouse | both | FAIL | 6/6 | 4 | 89 | 948 | 25.5 | 26.5 |

![The Terraced Aqueduct & Botanical Glasshouse](voxel/hy41-flash-bf16-4x-dgx-spark-roce/terraced-aqueduct-glasshouse.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/hy41-flash-bf16-4x-dgx-spark-roce/terraced-aqueduct-glasshouse.scene.html) · [local scene html](voxel/hy41-flash-bf16-4x-dgx-spark-roce/terraced-aqueduct-glasshouse.scene.html) · [turntable / storyboard](voxel/hy41-flash-bf16-4x-dgx-spark-roce/terraced-aqueduct-glasshouse.turntable.png) · [z-fighting heatmap](voxel/hy41-flash-bf16-4x-dgx-spark-roce/terraced-aqueduct-glasshouse.zfight-heatmap.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene terraced-aqueduct-glasshouse --open`

### checks

| check | result |
|---|---|
| voxel-terraced-aqueduct | FAIL: 0/2 voxel 'terraced-aqueduct-glasshouse' clean, 2/2 rendered (26.5 tok/s); z-fighting worst=948px, coplanar=89, dup_voxels=4; failed: direct: duplicate/overlapping voxels (1 > 0), coplanar z-fighting face pairs (89 = 89 same-normal + 0 doubleside-opposing > 0), visual z-fighting detected during 3D rotation (worst angle 346 px across 46 patches, threshold 32 px); thinking: duplicate/overlapping voxels (4 > 0), coplanar z-fighting face pairs (79 = 79 same-normal + 0 doubleside-opposing > 0), visual z-fighting detected during 3D rotation (worst angle 948 px across 26 patches, threshold 32 px) |

## 2026-12-27 20:24: run `20261227-202419-logic`

Plan logic, done; served as `Hy4.1-flash`.

Serving: engine_commit `25f2142880`; binary_sha256 `8e0eb9dd19fb6ccde6fe3f3d79be057a3304640ed1a0741ecf3c2ac601957214`; served_model `{"object": "list", "data": [{"id": "Hy4.1-flash", "object": "model", "created": 1798403059`; checkpoint `tencent/Hy4.1-flash@e08355106a4203e212bc512c809912a28d2509ff (official lossless BF16)`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`; gpu_rank2 `NVIDIA GB10, 580.196.07`; gpu_rank3 `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 50/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 23.5 | 16384 | 680.5 | 0.0 | 28.96 | - |
| thinking on | 10/10 (100.0%) | 24.0 | 50176 | 762.7 | 2287.4 | 31.72 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 20.8 | 55.8 | 2.69 | - |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2287 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 50/57 (87.7%, 57 subj x 1); 0 errors, 0 cut, 20.6 tok/s (358s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 24.2 tok/s (502s) |
| prefill | pass: 4680 tokens 255.0 tok/s (18.351 s), 18656 tokens 1134.7 tok/s (16.441 s), 37209 tokens 1305.1 tok/s (28.51 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21513 tokens; turn1 11748 tok @ 302.6 tok/s (38.823s), warm cache 0.0% (avg ttft 14.13s), 119.0 s |
| structured | pass: 18/18 obey; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 20.8 tok/s |

