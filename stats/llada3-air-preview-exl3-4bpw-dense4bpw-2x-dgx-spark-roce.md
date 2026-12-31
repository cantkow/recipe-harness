# LLaDA3.0-Air-Preview (EXL3 4bpw + dense 4bpw) on 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), TP=2 over dual-rail 200 GbE RoCE RDMA, Ubuntu Linux

Target `llada3-air-preview-exl3-4bpw-dense4bpw-2x-dgx-spark-roce`: inclusionAI/LLaDA3.0-Air-Preview EXL3 4.0 bpw routed MoE + 4.0 bpw dense (mul1, 60.48 GiB across 84 shards, calibrated from official BF16 rev 153b62502953, lossless BF16/F32 vision/TVCE/embeddings/lm_head), TensorFold native CUDA SM 12.1 (TP=2 dual-rail 200 GbE RoCE RDMA + native Self-Spec Block Diffusion, --context 262144 --parallel 1 --vision) on 2x NVIDIA DGX Spark (GB10, 128 GB unified each, Ubuntu Linux). Engine: TensorFold native, CUDA SM12.1 (llada3_moe_vl EXL3 4bpw mul1 + dense 4bpw + TP=2 dual-rail RoCE RDMA + Self-Spec BiKDA/TVCE + vision). Weights: EXL3 4bpw + 4bpw dense, 60.5 GiB weights, 60.5 GiB disk. Rendered from `stats/llada3-air-preview-exl3-4bpw-dense4bpw-2x-dgx-spark-roce.json` (6 runs); aggregate tok/s, total (a stream).

## 2026-12-31 18:24: run `20261231-182432-demo-suite`

Plan demo-suite, aborted: the server died during demo-gpu-curl-particles; its result is discarded; served as `LLaDA3.0-Air-Preview-EXL3-4bpw-dense4bpw`.

Serving: engine_commit `f8838b215a`; binary_sha256 `93d47be31f45c22cb82f256229783ff07d83a33ea35f4291d5e32756aad796d7`; served_model `{"object": "list", "data": [{"id": "LLaDA3.0-Air-Preview-EXL3-4bpw-dense4bpw", "object": "`; checkpoint `LLaDA3.0-Air-Preview-EXL3-4bpw-dense4bpw (mul1 4bpw routed MoE + 4bpw dense, 60.48 GiB, fr`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### gpu demos

| demo | category | mode | status | themes | shader errors | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---:|
| Event Horizon: Relativistic Black Hole | Relativistic Raytracing | both | FAIL | 6/6 | 0 | 0.0 | 62.5 |
| Aurelia: Infinite Fractal Cathedral | SDF Fractal Raymarching | both | FAIL | 6/6 | 0 | 0.0 | 166.1 |

![Event Horizon: Relativistic Black Hole](demos/llada3-air-preview-exl3-4bpw-dense4bpw-2x-dgx-spark-roce/black-hole-lensing.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/llada3-air-preview-exl3-4bpw-dense4bpw-2x-dgx-spark-roce/black-hole-lensing.scene.html) · [local demo html](demos/llada3-air-preview-exl3-4bpw-dense4bpw-2x-dgx-spark-roce/black-hole-lensing.scene.html) · [8-frame storyboard](demos/llada3-air-preview-exl3-4bpw-dense4bpw-2x-dgx-spark-roce/black-hole-lensing.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene black-hole-lensing --open`

![Aurelia: Infinite Fractal Cathedral](demos/llada3-air-preview-exl3-4bpw-dense4bpw-2x-dgx-spark-roce/fractal-golden-cathedral.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/llada3-air-preview-exl3-4bpw-dense4bpw-2x-dgx-spark-roce/fractal-golden-cathedral.scene.html) · [local demo html](demos/llada3-air-preview-exl3-4bpw-dense4bpw-2x-dgx-spark-roce/fractal-golden-cathedral.scene.html) · [8-frame storyboard](demos/llada3-air-preview-exl3-4bpw-dense4bpw-2x-dgx-spark-roce/fractal-golden-cathedral.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene fractal-golden-cathedral --open`

### checks

| check | result |
|---|---|
| demo-black-hole-lensing | FAIL: 0/2 gpu-demo 'black-hole-lensing' clean, 1/2 rendered (62.5 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: shader compile failed; at compile (demo-black-hole-lensing.direct.scene.html:357:11); at program (demo-black-hole-lensing.direct.scene.html:364:22); at demo-black-hole-lensing.direct.scene.html:460:18); thinking: demo timeline did not animate (min_orbit_delta=0.0) |
| demo-fractal-golden-cathedral | FAIL: 0/2 gpu-demo 'fractal-golden-cathedral' clean, 2/2 rendered (166.1 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: demo timeline did not animate (min_orbit_delta=0.0), repaired on attempt 3/3 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: shader compile failed; at compile (demo-fractal-golden-cathedr); thinking: repaired on attempt 3/3 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: Shader compile failed: ERROR: 0:2: '; ' : #version directive must ) |

## 2026-12-31 17:59: run `20261231-175940-voxel-demo94`

Plan voxel-demo94, done; served as `LLaDA3.0-Air-Preview-EXL3-4bpw-dense4bpw`.

Serving: engine_commit `f8838b215a`; binary_sha256 `93d47be31f45c22cb82f256229783ff07d83a33ea35f4291d5e32756aad796d7`; served_model `{"object": "list", "data": [{"id": "LLaDA3.0-Air-Preview-EXL3-4bpw-dense4bpw", "object": "`; checkpoint `LLaDA3.0-Air-Preview-EXL3-4bpw-dense4bpw (mul1 4bpw routed MoE + 4bpw dense, 60.48 GiB, fr`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Second Voxelity '94 (90s Voxel Demoscene) | both | FAIL | 5/6 | 0 | 0 | 0 | 0.0 | 107.0 |

![Second Voxelity '94 (90s Voxel Demoscene)](voxel/llada3-air-preview-exl3-4bpw-dense4bpw-2x-dgx-spark-roce/second-voxelity-94.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/llada3-air-preview-exl3-4bpw-dense4bpw-2x-dgx-spark-roce/second-voxelity-94.scene.html) · [local scene html](voxel/llada3-air-preview-exl3-4bpw-dense4bpw-2x-dgx-spark-roce/second-voxelity-94.scene.html) · [turntable / storyboard](voxel/llada3-air-preview-exl3-4bpw-dense4bpw-2x-dgx-spark-roce/second-voxelity-94.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene second-voxelity-94 --open`

### checks

| check | result |
|---|---|
| voxel-second-voxelity-94 | FAIL: 0/2 voxel 'second-voxelity-94' clean, 1/2 rendered (107.0 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: JS exception: TypeError: Failed to execute 'bindFramebuffer' on 'WebGL2RenderingContext': parameter 2 is not of type 'WebGLFramebuffer'.; at renderSceneTo (voxel-second-voxelity-94.direct.scene.html:441:6); at render (voxel-second-voxelity-94.direc, demo timeline did not animate (min_orbit_delta=0.0), repaired on attempt 3/3 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: SyntaxError: Unexpected token ')')); thinking: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: shader; at makeShader (voxel-second-voxelity-94.thinking.scene.html:73:95); at makeProgram (voxel-second-voxelity-94.thinking.scene.html:78:21); at voxel-second-voxelity-94.thinking.scene.html:612:17) |

## 2026-12-31 17:44: run `20261231-174443-voxel-coral`

Plan voxel-coral, done; served as `LLaDA3.0-Air-Preview-EXL3-4bpw-dense4bpw`.

Serving: engine_commit `f8838b215a`; binary_sha256 `93d47be31f45c22cb82f256229783ff07d83a33ea35f4291d5e32756aad796d7`; served_model `{"object": "list", "data": [{"id": "LLaDA3.0-Air-Preview-EXL3-4bpw-dense4bpw", "object": "`; checkpoint `LLaDA3.0-Air-Preview-EXL3-4bpw-dense4bpw (mul1 4bpw routed MoE + 4bpw dense, 60.48 GiB, fr`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Sunken Coral Metro Station | both | FAIL | 6/6 | 3 | 5 | 0 | 0.0 | 78.7 |

![The Sunken Coral Metro Station](voxel/llada3-air-preview-exl3-4bpw-dense4bpw-2x-dgx-spark-roce/sunken-coral-metro.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/llada3-air-preview-exl3-4bpw-dense4bpw-2x-dgx-spark-roce/sunken-coral-metro.scene.html) · [local scene html](voxel/llada3-air-preview-exl3-4bpw-dense4bpw-2x-dgx-spark-roce/sunken-coral-metro.scene.html) · [turntable / storyboard](voxel/llada3-air-preview-exl3-4bpw-dense4bpw-2x-dgx-spark-roce/sunken-coral-metro.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene sunken-coral-metro --open`

### checks

| check | result |
|---|---|
| voxel-sunken-coral-metro | FAIL: 0/2 voxel 'sunken-coral-metro' clean, 2/2 rendered (78.7 tok/s); z-fighting worst=0px, coplanar=5, dup_voxels=3; failed: direct: JS exception: TypeError: S.rng is not a function; at pick (voxel-sunken-coral-metro.direct.scene.html:49:38); at speck (voxel-sunken-coral-metro.direct.scene.html:66:60); at voxel-sunken-coral-metro.direct.scene.html:126:71; at makeTex (voxel, camera did not orbit in 3D (min_orbit_delta=0.0); thinking: duplicate/overlapping voxels (3 > 0), coplanar z-fighting face pairs (5 = 5 same-normal + 0 doubleside-opposing > 0) |

## 2026-12-31 17:22: run `20261231-172226-voxel`

Plan voxel, done; served as `LLaDA3.0-Air-Preview-EXL3-4bpw-dense4bpw`.

Serving: engine_commit `f8838b215a`; binary_sha256 `93d47be31f45c22cb82f256229783ff07d83a33ea35f4291d5e32756aad796d7`; served_model `{"object": "list", "data": [{"id": "LLaDA3.0-Air-Preview-EXL3-4bpw-dense4bpw", "object": "`; checkpoint `LLaDA3.0-Air-Preview-EXL3-4bpw-dense4bpw (mul1 4bpw routed MoE + 4bpw dense, 60.48 GiB, fr`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Terraced Aqueduct & Botanical Glasshouse | both | FAIL | 6/6 | 7 | 46 | 0 | 26.3 | 100.2 |

![The Terraced Aqueduct & Botanical Glasshouse](voxel/llada3-air-preview-exl3-4bpw-dense4bpw-2x-dgx-spark-roce/terraced-aqueduct-glasshouse.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/llada3-air-preview-exl3-4bpw-dense4bpw-2x-dgx-spark-roce/terraced-aqueduct-glasshouse.scene.html) · [local scene html](voxel/llada3-air-preview-exl3-4bpw-dense4bpw-2x-dgx-spark-roce/terraced-aqueduct-glasshouse.scene.html) · [turntable / storyboard](voxel/llada3-air-preview-exl3-4bpw-dense4bpw-2x-dgx-spark-roce/terraced-aqueduct-glasshouse.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene terraced-aqueduct-glasshouse --open`

### checks

| check | result |
|---|---|
| voxel-terraced-aqueduct | FAIL: 0/2 voxel 'terraced-aqueduct-glasshouse' clean, 2/2 rendered (100.2 tok/s); z-fighting worst=0px, coplanar=46, dup_voxels=7; failed: direct: duplicate/overlapping voxels (7 > 0), coplanar z-fighting face pairs (28 = 28 same-normal + 0 doubleside-opposing > 0), repaired on attempt 2/2 (attempt 1: finish=length); thinking: console error: THREE.BufferGeometry.computeBoundingSphere(): Computed radius is NaN. The "position" attribute is likely to have NaN values. BoxGeometry, duplicate/overlapping voxels (2 > 0), coplanar z-fighting face pairs (46 = 46 same-normal + 0 doubleside-opposing > 0), repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: ReferenceError: z is not defined; at voxel-terraced-aqueduct.thinking) |

## 2026-12-31 16:37: run `20261231-163759-torchlight-depths`

Plan torchlight-depths, done; served as `LLaDA3.0-Air-Preview-EXL3-4bpw-dense4bpw`.

Serving: engine_commit `f8838b215a`; binary_sha256 `93d47be31f45c22cb82f256229783ff07d83a33ea35f4291d5e32756aad796d7`; served_model `{"object": "list", "data": [{"id": "LLaDA3.0-Air-Preview-EXL3-4bpw-dense4bpw", "object": "`; checkpoint `LLaDA3.0-Air-Preview-EXL3-4bpw-dense4bpw (mul1 4bpw routed MoE + 4bpw dense, 60.48 GiB, fr`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### 3d game benchmarks

| game | category | mode | status | themes | live fps | hero dist | handover | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---|---:|---:|
| Torchlight Depths: Self-Playing 3D Isometric Dungeon | 3D Isometric Action Game (Three.js) | both | FAIL | 8/8 | 58.9 | 3.6 | OK | 0.6 | 89.5 |

![Torchlight Depths: Self-Playing 3D Isometric Dungeon](demos/llada3-air-preview-exl3-4bpw-dense4bpw-2x-dgx-spark-roce/torchlight-depths.hero.png)

Artifacts: [play live game](https://recipes.c21r.com/demos/llada3-air-preview-exl3-4bpw-dense4bpw-2x-dgx-spark-roce/torchlight-depths.scene.html) · [local game html](demos/llada3-air-preview-exl3-4bpw-dense4bpw-2x-dgx-spark-roce/torchlight-depths.scene.html) · [8-frame gameplay storyboard](demos/llada3-air-preview-exl3-4bpw-dense4bpw-2x-dgx-spark-roce/torchlight-depths.turntable.png).

Prompt credit: [@loktar00](https://x.com/loktar00/status/2135188103421657434)

Run yourself: `python3 -m harness run <target> --plan torchlight-depths --no-restart`

### checks

| check | result |
|---|---|
| demo-torchlight-depths | FAIL: 0/2 gpu-demo 'torchlight-depths' clean, 2/2 rendered (89.5 tok/s); game live fps=58.9, hero_dist=3.56, motion=0.6; failed: direct: repaired on attempt 2/2 (attempt 1: finish=length); thinking: JS exception: TypeError: Cannot read properties of undefined (reading 'position'); at placeKeyChest (demo-torchlight-depths.thinking.scene.html:438:15); at genLevel (demo-torchlight-depths.thinking.scene.html:292:15); at start (demo-torchlight-d, game loop stalled (raf_frames=3), game frames did not animate (max_motion_delta=0.0), attract AI hero did not move during observation, repaired on attempt 2/3 (attempt 1: finish=length) |

## 2026-12-31 16:25: run `20261231-162535-logic`

Plan logic, done; served as `LLaDA3.0-Air-Preview-EXL3-4bpw-dense4bpw`.

Serving: engine_commit `f8838b215a`; binary_sha256 `93d47be31f45c22cb82f256229783ff07d83a33ea35f4291d5e32756aad796d7`; served_model `{"object": "list", "data": [{"id": "LLaDA3.0-Air-Preview-EXL3-4bpw-dense4bpw", "object": "`; checkpoint `LLaDA3.0-Air-Preview-EXL3-4bpw-dense4bpw (mul1 4bpw routed MoE + 4bpw dense, 60.48 GiB, fr`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 51/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 84.3 | 16384 | 372.5 | 0.0 | 4.42 | - |
| thinking on | 10/10 (100.0%) | 84.4 | 50176 | 760.5 | 1368.0 | 9.01 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 54.2 | 32.0 | 0.59 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 73.0 | 56.9 | 1.28x | 4/4 | 4.76 tok/rnd (57%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1368 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 51/57 (89.5%, 57 subj x 1); 0 errors, 1 cut, 66.8 tok/s (211s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 80.8 tok/s (145s) |
| prefill | pass: 4142 tokens 1840.9 tok/s (2.25 s), 16432 tokens 1947.6 tok/s (8.437 s), 32816 tokens 1861.2 tok/s (17.632 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 24222 tokens; turn1 13200 tok @ 1693.0 tok/s (7.797s), warm cache 88.2% (avg ttft 1.53s), 23.2 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 54.2 tok/s |
| speculative | pass: drafted 73.0 vs plain 56.9 tok/s (1.28x); greedy parity 4/4 exact; engine 4.76 tok/rnd, 57% accept, 65.2 ms/rnd |

