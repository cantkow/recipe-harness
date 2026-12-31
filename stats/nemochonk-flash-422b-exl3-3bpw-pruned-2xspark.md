# Mistral 5 Flash (NemoChonk-422B-A24B EXL3 3bpw Pruned) on 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), 200 GbE RoCE RDMA, Ubuntu Linux

Target `nemochonk-flash-422b-exl3-3bpw-pruned-2xspark`: Mistral 5 Flash (NemoChonk-422B-A24B 3.0 bpw EXL3 dead-neuron-pruned 138.2 GiB, TP=2+EP=2 over 200 GbE RoCE RDMA, upstream-native MXFP8 KV cache, bit-exact MTP speculative decoding, Pixtral vision, xgrammar structured output, prompt caching, thinking_budget, --no-thinking default, 1M native context, 1 stream) on TensorFold native CUDA SM12.1 (2x NVIDIA DGX Spark). Engine: TensorFold native, CUDA SM12.1 (nemochonk EXL3 3bpw + dead-neuron-pruned EP=2 MoE + TP=2 RoCE RDMA + MXFP8 KV + lossless LBF11 BF16, MTP, Pixtral vision, Tekken v15). Weights: EXL3 3.0bpw (Pruned), 422B-A24B params, 138.2 GiB weights, 138.2 GiB disk. Recipe: [github.com/cantkow/nemochonk-flash-422b-exl3-3bpw-2x-dgx-sparks](https://github.com/cantkow/nemochonk-flash-422b-exl3-3bpw-2x-dgx-sparks). Rendered from `stats/nemochonk-flash-422b-exl3-3bpw-pruned-2xspark.json` (6 runs); aggregate tok/s, total (a stream).

## 2026-12-22 11:34: run `20261222-113436-speculative`

Plan speculative, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-3bpw-Pruned`.

Serving: engine_commit `b3d747e9ee`; binary_sha256 `7c4344ff9e17d6f42c6333747452c7a9671c9cd8145ac9c6b938c9e1a3dd3657`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-3bpw-Pruned", "obje`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 48.9 | 26.3 | 1.86x | 4/4 | 2.59 tok/rnd (70%) |

### checks

| check | result |
|---|---|
| speculative | pass: drafted 48.9 vs plain 26.3 tok/s (1.86x); greedy parity 4/4 exact; engine 2.59 tok/rnd, 70% accept, 53.0 ms/rnd |

## 2026-12-22 07:01: run `20261222-070150-voxel`

Plan voxel, failed; served as `NemoChonk.2026.Flash.422BA24B.EXL3-3bpw-Pruned`.

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Second Voxelity '94 (90s Voxel Demoscene) | both | FAIL | 6/6 | 0 | 0 | 0 | 3.4 | 31.6 |

![Second Voxelity '94 (90s Voxel Demoscene)](voxel/nemochonk-flash-422b-exl3-3bpw-pruned-2xspark/second-voxelity-94.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/nemochonk-flash-422b-exl3-3bpw-pruned-2xspark/second-voxelity-94.scene.html) · [local scene html](voxel/nemochonk-flash-422b-exl3-3bpw-pruned-2xspark/second-voxelity-94.scene.html) · [turntable / storyboard](voxel/nemochonk-flash-422b-exl3-3bpw-pruned-2xspark/second-voxelity-94.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene second-voxelity-94 --open`

### checks

| check | result |
|---|---|
| voxel-second-voxelity-94 | FAIL: 1/2 voxel 'second-voxelity-94' clean, 2/2 rendered (31.6 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: demo timeline did not animate (min_orbit_delta=0.02) |

## 2026-12-22 06:27: run `20261222-062740-voxel`

Plan voxel, failed; served as `NemoChonk.2026.Flash.422BA24B.EXL3-3bpw-Pruned`.

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Sunken Coral Metro Station | both | FAIL | 6/6 | 6 | 12 | 30 | 41.1 | 31.5 |

![The Sunken Coral Metro Station](voxel/nemochonk-flash-422b-exl3-3bpw-pruned-2xspark/sunken-coral-metro.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/nemochonk-flash-422b-exl3-3bpw-pruned-2xspark/sunken-coral-metro.scene.html) · [local scene html](voxel/nemochonk-flash-422b-exl3-3bpw-pruned-2xspark/sunken-coral-metro.scene.html) · [turntable / storyboard](voxel/nemochonk-flash-422b-exl3-3bpw-pruned-2xspark/sunken-coral-metro.turntable.png) · [z-fighting heatmap](voxel/nemochonk-flash-422b-exl3-3bpw-pruned-2xspark/sunken-coral-metro.zfight-heatmap.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene sunken-coral-metro --open`

### checks

| check | result |
|---|---|
| voxel-sunken-coral-metro | FAIL: 1/2 voxel 'sunken-coral-metro' clean, 2/2 rendered (31.5 tok/s); z-fighting worst=30px, coplanar=12, dup_voxels=6; failed: direct: duplicate/overlapping voxels (6 > 0), coplanar z-fighting face pairs (12 = 12 same-normal + 0 doubleside-opposing > 0) |

## 2026-12-22 05:52: run `20261222-055226-voxel`

Plan voxel, failed; served as `NemoChonk.2026.Flash.422BA24B.EXL3-3bpw-Pruned`.

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Terraced Aqueduct & Botanical Glasshouse | both | FAIL | 6/6 | 73 | 109 | 264 | 48.0 | 54.0 |

![The Terraced Aqueduct & Botanical Glasshouse](voxel/nemochonk-flash-422b-exl3-3bpw-pruned-2xspark/terraced-aqueduct-glasshouse.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/nemochonk-flash-422b-exl3-3bpw-pruned-2xspark/terraced-aqueduct-glasshouse.scene.html) · [local scene html](voxel/nemochonk-flash-422b-exl3-3bpw-pruned-2xspark/terraced-aqueduct-glasshouse.scene.html) · [turntable / storyboard](voxel/nemochonk-flash-422b-exl3-3bpw-pruned-2xspark/terraced-aqueduct-glasshouse.turntable.png) · [z-fighting heatmap](voxel/nemochonk-flash-422b-exl3-3bpw-pruned-2xspark/terraced-aqueduct-glasshouse.zfight-heatmap.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene terraced-aqueduct-glasshouse --open`

### checks

| check | result |
|---|---|
| voxel-terraced-aqueduct-glasshouse | FAIL: 0/2 voxel 'terraced-aqueduct-glasshouse' clean, 2/2 rendered (54.0 tok/s); z-fighting worst=264px, coplanar=109, dup_voxels=73; failed: direct: duplicate/overlapping voxels (73 > 0), coplanar z-fighting face pairs (109 = 109 same-normal + 0 doubleside-opposing > 0), visual z-fighting detected during 3D rotation (worst angle 36 px across 5 patches, threshold 32 px), repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: ReferenceError: Cannot access 'waterMeshes' before initialization; at); thinking: duplicate/overlapping voxels (1 > 0), coplanar z-fighting face pairs (105 = 105 same-normal + 0 doubleside-opposing > 0), visual z-fighting detected during 3D rotation (worst angle 264 px across 23 patches, threshold 32 px) |

## 2026-12-22 02:58: run `20261222-025857-demo`

Plan demo-suite, failed; served as `NemoChonk.2026.Flash.422BA24B.EXL3-3bpw-Pruned`.

### gpu demos

| demo | category | mode | status | themes | shader errors | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---:|
| Event Horizon: Relativistic Black Hole | Relativistic Raytracing | both | PASS | 6/6 | 0 | 13.7 | 36.4 |
| Aurelia: Infinite Fractal Cathedral | SDF Fractal Raymarching | both | FAIL | 6/6 | 0 | 13.4 | 34.1 |
| Aether Drift: 100K GPU Curl-Noise Particles | GPGPU Particle Simulation | both | FAIL | 6/6 | 0 | 13.3 | 33.2 |
| Mercuria '94: Liquid Chrome & Prismatic Glass | PBR Raytraced Reflections & Dispersion | both | FAIL | 6/6 | 0 | 37.2 | 32.6 |
| Chroma Fluid: GPU Navier-Stokes & Cymatics | GPU PDE Fluid Dynamics | both | FAIL | 6/6 | 0 | 3.2 | 34.4 |

![Event Horizon: Relativistic Black Hole](demos/nemochonk-flash-422b-exl3-3bpw-pruned-2xspark/black-hole-lensing.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/nemochonk-flash-422b-exl3-3bpw-pruned-2xspark/black-hole-lensing.scene.html) · [local demo html](demos/nemochonk-flash-422b-exl3-3bpw-pruned-2xspark/black-hole-lensing.scene.html) · [8-frame storyboard](demos/nemochonk-flash-422b-exl3-3bpw-pruned-2xspark/black-hole-lensing.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene black-hole-lensing --open`

![Aurelia: Infinite Fractal Cathedral](demos/nemochonk-flash-422b-exl3-3bpw-pruned-2xspark/fractal-golden-cathedral.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/nemochonk-flash-422b-exl3-3bpw-pruned-2xspark/fractal-golden-cathedral.scene.html) · [local demo html](demos/nemochonk-flash-422b-exl3-3bpw-pruned-2xspark/fractal-golden-cathedral.scene.html) · [8-frame storyboard](demos/nemochonk-flash-422b-exl3-3bpw-pruned-2xspark/fractal-golden-cathedral.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene fractal-golden-cathedral --open`

![Aether Drift: 100K GPU Curl-Noise Particles](demos/nemochonk-flash-422b-exl3-3bpw-pruned-2xspark/gpu-curl-particles.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/nemochonk-flash-422b-exl3-3bpw-pruned-2xspark/gpu-curl-particles.scene.html) · [local demo html](demos/nemochonk-flash-422b-exl3-3bpw-pruned-2xspark/gpu-curl-particles.scene.html) · [8-frame storyboard](demos/nemochonk-flash-422b-exl3-3bpw-pruned-2xspark/gpu-curl-particles.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene gpu-curl-particles --open`

![Mercuria '94: Liquid Chrome & Prismatic Glass](demos/nemochonk-flash-422b-exl3-3bpw-pruned-2xspark/chrome-glass-kinetics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/nemochonk-flash-422b-exl3-3bpw-pruned-2xspark/chrome-glass-kinetics.scene.html) · [local demo html](demos/nemochonk-flash-422b-exl3-3bpw-pruned-2xspark/chrome-glass-kinetics.scene.html) · [8-frame storyboard](demos/nemochonk-flash-422b-exl3-3bpw-pruned-2xspark/chrome-glass-kinetics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene chrome-glass-kinetics --open`

![Chroma Fluid: GPU Navier-Stokes & Cymatics](demos/nemochonk-flash-422b-exl3-3bpw-pruned-2xspark/navier-stokes-cymatics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/nemochonk-flash-422b-exl3-3bpw-pruned-2xspark/navier-stokes-cymatics.scene.html) · [local demo html](demos/nemochonk-flash-422b-exl3-3bpw-pruned-2xspark/navier-stokes-cymatics.scene.html) · [8-frame storyboard](demos/nemochonk-flash-422b-exl3-3bpw-pruned-2xspark/navier-stokes-cymatics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene navier-stokes-cymatics --open`

### checks

| check | result |
|---|---|
| demo-black-hole-lensing | pass: 2/2 gpu-demo 'black-hole-lensing' clean, 2/2 rendered (36.4 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0 |
| demo-fractal-golden-cathedral | FAIL: 1/2 gpu-demo 'fractal-golden-cathedral' clean, 1/2 rendered (34.1 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: Shader compile failed: ERROR: 0:162: 'noise3' : no matching overloaded function found; at compileShader (demo-fractal-golden-cathedral.direct.scene.html:56:11); at makeProgram (demo-fractal-golden-cathedral.direct.scene.html:6) |
| demo-gpu-curl-particles | FAIL: 1/2 gpu-demo 'gpu-curl-particles' clean, 2/2 rendered (33.2 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: demo timeline did not animate (min_orbit_delta=0.5) |
| demo-chrome-glass-kinetics | FAIL: 1/2 gpu-demo 'chrome-glass-kinetics' clean, 2/2 rendered (32.6 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: repaired on attempt 2/2 (attempt 1: repetition loop in content) |
| demo-navier-stokes-cymatics | FAIL: 1/2 gpu-demo 'navier-stokes-cymatics' clean, 2/2 rendered (34.4 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: demo timeline did not animate (min_orbit_delta=0.4) |

## 2026-12-22 02:31: run `20261222-023143-quick`

Plan quick, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-3bpw-Pruned`.

Serving: engine_commit `b3d747e9ee`; binary_sha256 `7c4344ff9e17d6f42c6333747452c7a9671c9cd8145ac9c6b938c9e1a3dd3657`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-3bpw-Pruned", "obje`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 48/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 34.8 | 16384 | 598.6 | 0.0 | 17.23 | - |
| thinking on | 10/10 (100.0%) | 32.4 | 50176 | 511.0 | 1442.4 | 15.77 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 9.3 | 7.7 | 0.82 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 41.2 | 22.4 | 1.84x | 4/4 | 2.59 tok/rnd (69%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: rank0: Mem:           121Gi        92Gi        25Gi       1.9Gi    ; rank1: Mem:           121Gi        88Gi        28Gi       1.8Gi |
| ttft-hello | pass: cold-direct: 212ms (cached=0/17) [OK]; hello-direct: 99ms (cached=2/7) [OK]; warm-direct: 98ms (cached=2/7) [OK]; hello-thinking: 272ms (content 1825ms) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1442 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 48/57 (84.2%, 57 subj x 1); 0 errors, 1 cut, 30.4 tok/s (167s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 37.1 tok/s (338s) |
| prefill | pass: 4404 tokens 991.0 tok/s (4.444 s), 8748 tokens 1089.4 tok/s (8.03 s), 17470 tokens 1125.4 tok/s (15.524 s), 34952 tokens 1246.5 tok/s (28.041 s) |
| agentic-hermes | pass: right; 8 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21195 tokens; turn1 11664 tok @ 906.7 tok/s (12.864s), warm cache 90.4% (avg ttft 2.1s), 29.9 s |
| story | pass: direct: 28.5 tok/s, 452w, ttft=0.32s [OK]; thinking: 36.3 tok/s, 500w, rt=5359, ttft=159.42s [OK] |
| chain | pass: 4/4 chained turns; hello: ttft=158ms, cached=15/16 [OK]; gay-frogs-story: 500w @ 39.2 tok/s, ttft=299ms [OK]; linux-x86-asm: ttft=1288ms, cached=15/747 [OK]; baker-fisherman-breakup: ttft=638ms, cached=746/951 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 9.3 tok/s |
| speculative | pass: drafted 41.2 vs plain 22.4 tok/s (1.84x); greedy parity 4/4 exact; engine 2.59 tok/rnd, 69% accept, 62.8 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 4876 prompt tokens (cached 4298) against 4875; cached 4810 of 4875; ttft resumed 0.435s, cold 1.339s |
| urls | pass: public 200; loopback 400; http 400 |

