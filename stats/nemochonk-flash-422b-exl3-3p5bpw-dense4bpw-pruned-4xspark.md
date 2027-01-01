# Mistral 5 Flash (NemoChonk-422B-A24B EXL3 3.5bpw + d4 Pruned) on 4x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), 200 GbE RoCE RDMA, Ubuntu Linux

Target `nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-4xspark`: Mistral 5 Flash (NemoChonk-422B-A24B EXL3 3.5bpw + d4 Pruned, 3.5 bpw mul1 routed + 4.0 bpw mcg dense, 160.09 GiB, TP=4+EP=4 over 200 GbE RoCE RDMA, upstream-native MXFP8 KV cache, bit-exact MTP speculative decoding, Pixtral vision, xgrammar structured output, prompt caching, thinking_budget, --no-thinking default, 1M native context, 1 stream) on TensorFold native CUDA SM12.1 (4x NVIDIA DGX Spark). Engine: TensorFold native, CUDA SM12.1 (nemochonk EXL3 3.5bpw + d4 + dead-neuron-pruned EP=4 MoE + TP=4 RoCE RDMA + MXFP8 KV + lossless LBF11 BF16, MTP, Tekken v15). Weights: MXFP8 (Official), 422B-A24B params, 160.1 GiB weights. Rendered from `stats/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-4xspark.json` (7 runs); aggregate tok/s, total (a stream).

## 2027-01-01 21:23: run `20270101-212349-logic`

Plan logic, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense4bpw-Pruned`.

Serving: engine_commit `b897df64b2`; binary_sha256 `bf9f0c713ea5714d6e09520d481e40bd317b627a36923d7e8b71fa077186d221`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense4bpw-Pr`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`; gpu_rank2 `NVIDIA GB10, 580.196.07`; gpu_rank3 `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 51/57 |
| gsm8k | 48/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 53.2 | 16384 | 747.8 | 0.0 | 14.06 | - |
| thinking on | 10/10 (100.0%) | 48.3 | 50176 | 436.5 | 1150.2 | 9.04 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 25.5 | 22.2 | 0.87 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 56.3 | 31.8 | 1.77x | 4/4 | 2.57 tok/rnd (63%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1150 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 51/57 (89.5%, 57 subj x 1); 0 errors, 0 cut, 44.8 tok/s (115s) |
| gsm8k | measured: gsm8k (thinking off): 48/50 (96.0%); 0 errors, 1 cut, 54.6 tok/s (232s) |
| prefill | pass: 4410 tokens 1042.6 tok/s (4.23 s), 17502 tokens 1254.9 tok/s (13.947 s), 35008 tokens 1195.8 tok/s (29.275 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21141 tokens; turn1 11698 tok @ 921.5 tok/s (12.695s), warm cache 88.3% (avg ttft 2.25s), 25.7 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 25.5 tok/s |
| speculative | pass: drafted 56.3 vs plain 31.8 tok/s (1.77x); greedy parity 4/4 exact; engine 2.57 tok/rnd, 63% accept, 45.7 ms/rnd |

## 2027-01-01 18:28: run `20270101-182803-voxel-demo94`

Plan voxel-demo94, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense4bpw-Pruned`.

Serving: engine_commit `bf8385c215`; binary_sha256 `42caae72359531882d0543840993d350295e2f31b2d6a66c3904d68e7ed9f926`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense4bpw-Pr`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`; gpu_rank2 `NVIDIA GB10, 580.196.07`; gpu_rank3 `NVIDIA GB10, 580.196.07`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Second Voxelity '94 (90s Voxel Demoscene) | both | FAIL | 6/6 | 0 | 0 | 0 | 8.0 | 57.0 |

![Second Voxelity '94 (90s Voxel Demoscene)](voxel/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-4xspark/second-voxelity-94.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-4xspark/second-voxelity-94.scene.html) · [local scene html](voxel/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-4xspark/second-voxelity-94.scene.html) · [turntable / storyboard](voxel/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-4xspark/second-voxelity-94.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene second-voxelity-94 --open`

### checks

| check | result |
|---|---|
| voxel-second-voxelity-94 | FAIL: 1/2 voxel 'second-voxelity-94' clean, 2/2 rendered (57.0 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: thinking: repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: SyntaxError: Invalid or unexpected token)) |

## 2027-01-01 17:56: run `20270101-175614-voxel-coral`

Plan voxel-coral, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense4bpw-Pruned`.

Serving: engine_commit `bf8385c215`; binary_sha256 `42caae72359531882d0543840993d350295e2f31b2d6a66c3904d68e7ed9f926`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense4bpw-Pr`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`; gpu_rank2 `NVIDIA GB10, 580.196.07`; gpu_rank3 `NVIDIA GB10, 580.196.07`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Sunken Coral Metro Station | both | FAIL | 6/6 | 8 | 12 | 28 | 41.6 | 55.0 |

![The Sunken Coral Metro Station](voxel/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-4xspark/sunken-coral-metro.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-4xspark/sunken-coral-metro.scene.html) · [local scene html](voxel/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-4xspark/sunken-coral-metro.scene.html) · [turntable / storyboard](voxel/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-4xspark/sunken-coral-metro.turntable.png) · [z-fighting heatmap](voxel/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-4xspark/sunken-coral-metro.zfight-heatmap.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene sunken-coral-metro --open`

### checks

| check | result |
|---|---|
| voxel-sunken-coral-metro | FAIL: 0/2 voxel 'sunken-coral-metro' clean, 2/2 rendered (55.0 tok/s); z-fighting worst=28px, coplanar=12, dup_voxels=8; failed: direct: duplicate/overlapping voxels (8 > 0), coplanar z-fighting face pairs (12 = 12 same-normal + 0 doubleside-opposing > 0); thinking: duplicate/overlapping voxels (4 > 0), coplanar z-fighting face pairs (8 = 8 same-normal + 0 doubleside-opposing > 0), repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: SyntaxError: Invalid or unexpected token)) |

## 2027-01-01 17:32: run `20270101-173235-voxel-aqueduct`

Plan voxel-aqueduct, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense4bpw-Pruned`.

Serving: engine_commit `bf8385c215`; binary_sha256 `42caae72359531882d0543840993d350295e2f31b2d6a66c3904d68e7ed9f926`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense4bpw-Pr`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`; gpu_rank2 `NVIDIA GB10, 580.196.07`; gpu_rank3 `NVIDIA GB10, 580.196.07`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Terraced Aqueduct & Botanical Glasshouse | both | FAIL | 6/6 | 101 | 205 | 53 | 18.9 | 46.5 |

![The Terraced Aqueduct & Botanical Glasshouse](voxel/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-4xspark/terraced-aqueduct-glasshouse.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-4xspark/terraced-aqueduct-glasshouse.scene.html) · [local scene html](voxel/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-4xspark/terraced-aqueduct-glasshouse.scene.html) · [turntable / storyboard](voxel/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-4xspark/terraced-aqueduct-glasshouse.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene terraced-aqueduct-glasshouse --open`

### checks

| check | result |
|---|---|
| voxel-terraced-aqueduct | FAIL: 0/2 voxel 'terraced-aqueduct-glasshouse' clean, 2/2 rendered (46.5 tok/s); z-fighting worst=53px, coplanar=205, dup_voxels=101; failed: direct: duplicate/overlapping voxels (101 > 0), coplanar z-fighting face pairs (205 = 205 same-normal + 0 doubleside-opposing > 0); thinking: coplanar z-fighting face pairs (52 = 52 same-normal + 0 doubleside-opposing > 0), visual z-fighting detected during 3D rotation (worst angle 53 px across 4 patches, threshold 32 px) |

## 2027-01-01 16:36: run `20270101-163600-torchlight-depths`

Plan torchlight-depths, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense4bpw-Pruned`.

Serving: engine_commit `bf8385c215`; binary_sha256 `42caae72359531882d0543840993d350295e2f31b2d6a66c3904d68e7ed9f926`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense4bpw-Pr`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`; gpu_rank2 `NVIDIA GB10, 580.196.07`; gpu_rank3 `NVIDIA GB10, 580.196.07`

### 3d game benchmarks

| game | category | mode | status | themes | live fps | hero dist | handover | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---|---:|---:|
| Torchlight Depths: Self-Playing 3D Isometric Dungeon | 3D Isometric Action Game (Three.js) | both | FAIL | 8/8 | 59.0 | 11.1 | OK | 6.2 | 46.4 |

![Torchlight Depths: Self-Playing 3D Isometric Dungeon](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-4xspark/torchlight-depths.hero.png)

Artifacts: [play live game](https://recipes.c21r.com/demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-4xspark/torchlight-depths.scene.html) · [local game html](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-4xspark/torchlight-depths.scene.html) · [8-frame gameplay storyboard](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-4xspark/torchlight-depths.turntable.png).

Prompt credit: [@loktar00](https://x.com/loktar00/status/2135188103421657434)

Run yourself: `python3 -m harness run <target> --plan torchlight-depths --no-restart`

### checks

| check | result |
|---|---|
| demo-torchlight-depths | FAIL: 1/2 gpu-demo 'torchlight-depths' clean, 2/2 rendered (46.4 tok/s); game live fps=59.9, hero_dist=31.45, motion=6.2; failed: thinking: repaired on attempt 2/2 (attempt 1: finish=length) |

## 2027-01-01 14:47: run `20270101-144744-demo-suite`

Plan demo-suite, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense4bpw-Pruned`.

Serving: engine_commit `bf8385c215`; binary_sha256 `42caae72359531882d0543840993d350295e2f31b2d6a66c3904d68e7ed9f926`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense4bpw-Pr`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`; gpu_rank2 `NVIDIA GB10, 580.196.07`; gpu_rank3 `NVIDIA GB10, 580.196.07`

### gpu demos

| demo | category | mode | status | themes | shader errors | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---:|
| Event Horizon: Relativistic Black Hole | Relativistic Raytracing | both | PASS | 6/6 | 0 | 29.0 | 47.5 |
| Aurelia: Infinite Fractal Cathedral | SDF Fractal Raymarching | both | PASS | 6/6 | 0 | 12.3 | 45.9 |
| Aether Drift: 100K GPU Curl-Noise Particles | GPGPU Particle Simulation | both | FAIL | 6/6 | 0 | 7.5 | 83.8 |
| Mercuria '94: Liquid Chrome & Prismatic Glass | PBR Raytraced Reflections & Dispersion | both | FAIL | 6/6 | 0 | 29.4 | 87.9 |
| Chroma Fluid: GPU Navier-Stokes & Cymatics | GPU PDE Fluid Dynamics | both | FAIL | 6/6 | 0 | 19.1 | 62.1 |

![Event Horizon: Relativistic Black Hole](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-4xspark/black-hole-lensing.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-4xspark/black-hole-lensing.scene.html) · [local demo html](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-4xspark/black-hole-lensing.scene.html) · [8-frame storyboard](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-4xspark/black-hole-lensing.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene black-hole-lensing --open`

![Aurelia: Infinite Fractal Cathedral](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-4xspark/fractal-golden-cathedral.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-4xspark/fractal-golden-cathedral.scene.html) · [local demo html](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-4xspark/fractal-golden-cathedral.scene.html) · [8-frame storyboard](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-4xspark/fractal-golden-cathedral.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene fractal-golden-cathedral --open`

![Aether Drift: 100K GPU Curl-Noise Particles](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-4xspark/gpu-curl-particles.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-4xspark/gpu-curl-particles.scene.html) · [local demo html](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-4xspark/gpu-curl-particles.scene.html) · [8-frame storyboard](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-4xspark/gpu-curl-particles.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene gpu-curl-particles --open`

![Mercuria '94: Liquid Chrome & Prismatic Glass](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-4xspark/chrome-glass-kinetics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-4xspark/chrome-glass-kinetics.scene.html) · [local demo html](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-4xspark/chrome-glass-kinetics.scene.html) · [8-frame storyboard](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-4xspark/chrome-glass-kinetics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene chrome-glass-kinetics --open`

![Chroma Fluid: GPU Navier-Stokes & Cymatics](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-4xspark/navier-stokes-cymatics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-4xspark/navier-stokes-cymatics.scene.html) · [local demo html](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-4xspark/navier-stokes-cymatics.scene.html) · [8-frame storyboard](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-4xspark/navier-stokes-cymatics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene navier-stokes-cymatics --open`

### checks

| check | result |
|---|---|
| demo-black-hole-lensing | pass: 2/2 gpu-demo 'black-hole-lensing' clean, 2/2 rendered (47.5 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0 |
| demo-fractal-golden-cathedral | pass: 2/2 gpu-demo 'fractal-golden-cathedral' clean, 2/2 rendered (45.9 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0 |
| demo-gpu-curl-particles | FAIL: 1/2 gpu-demo 'gpu-curl-particles' clean, 2/2 rendered (83.8 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: Shader compile failed: ERROR: 0:2: '' : No precision specified fo) |
| demo-chrome-glass-kinetics | FAIL: 1/2 gpu-demo 'chrome-glass-kinetics' clean, 2/2 rendered (87.9 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: Shader compile failed: ERROR: 0:411: 'r' : redefinition; ERROR: 0:) |
| demo-navier-stokes-cymatics | FAIL: 1/2 gpu-demo 'navier-stokes-cymatics' clean, 2/2 rendered (62.1 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: thinking: repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: ERROR: 0:80: '*' : wrong operand types - no operation '*' exists ) |

## 2027-01-01 12:16: run `20270101-121621-logic`

Plan logic, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense4bpw-Pruned`.

Serving: engine_commit `bf8385c215`; binary_sha256 `42caae72359531882d0543840993d350295e2f31b2d6a66c3904d68e7ed9f926`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense4bpw-Pr`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`; gpu_rank2 `NVIDIA GB10, 580.196.07`; gpu_rank3 `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 51/57 |
| gsm8k | 48/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 53.3 | 16384 | 569.9 | 0.0 | 10.69 | - |
| thinking on | 10/10 (100.0%) | 49.1 | 50176 | 436.5 | 1150.2 | 8.89 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 26.6 | 22.2 | 0.83 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 61.1 | 34.1 | 1.79x | 4/4 | 2.60 tok/rnd (61%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1150 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 51/57 (89.5%, 57 subj x 1); 0 errors, 0 cut, 46.1 tok/s (112s) |
| gsm8k | measured: gsm8k (thinking off): 48/50 (96.0%); 0 errors, 1 cut, 53.7 tok/s (236s) |
| prefill | pass: 4373 tokens 911.2 tok/s (4.799 s), 17481 tokens 1148.2 tok/s (15.225 s), 34999 tokens 1183.8 tok/s (29.564 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21111 tokens; turn1 11668 tok @ 935.6 tok/s (12.471s), warm cache 88.2% (avg ttft 2.27s), 25.6 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 26.6 tok/s |
| speculative | pass: drafted 61.1 vs plain 34.1 tok/s (1.79x); greedy parity 4/4 exact; engine 2.60 tok/rnd, 61% accept, 42.5 ms/rnd |

