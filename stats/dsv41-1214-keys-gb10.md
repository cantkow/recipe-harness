# DeepSeek-V4.1-Flash-1214 Keys EXL3 2.92bpw on 2x NVIDIA DGX Spark (GB10, 128 GB unified each), TP=2 over dual-rail RoCE (MTU 4096)

Target `dsv41-1214-keys-gb10`: DeepSeek-V4.1-Flash-1214 EXL3 2.92 bpw (mul1) + drowzeys Keys L10-35 wo_b overlay on MiaAI-Lab v1.4.5 (TensorFold 83b5b7f1 + patches 0001-0110) + npushkarev patches 0111-0114 (FP8 MoE prefill, BF16 down2, TC router, persistent 4K ws, FP8 Engram W_K/W_V, CUDA fuse_dec), TP=2 dual-rail RoCE, 4 slots, 1M context, 1.5M replicated FP8 MLA KV pool. Engine: TensorFold native (Zig 0.17.0, CUDA 13.3 compat): 83b5b7f1 + MiaAI-Lab v1.4.5 (0001-0110) + npushkarev 0111-0114, DSpark drafts, vision sidecar, libtfgrammar, 4 slots. Weights: EXL3 2.92bpw + Keys overlay, 763B params. Recipe: [github.com/MiaAI-Lab/DeepSeek-V4.1-Flash-1214-2x-DGX-Sparks](https://github.com/MiaAI-Lab/DeepSeek-V4.1-Flash-1214-2x-DGX-Sparks). Rendered from `stats/dsv41-1214-keys-gb10.json` (5 runs); aggregate tok/s, total (a stream).

## 2026-12-22 01:30: run `20261222-voxel-demo94`

Plan voxel, failed; served as `DeepSeek-V4.1-Flash-1214`.

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Second Voxelity '94 (90s Voxel Demoscene) | both | FAIL | 6/6 | 0 | 0 | 0 | 18.1 | 94.9 |

![Second Voxelity '94 (90s Voxel Demoscene)](voxel/dsv41-1214-keys-gb10/second-voxelity-94.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/dsv41-1214-keys-gb10/second-voxelity-94.scene.html) · [local scene html](voxel/dsv41-1214-keys-gb10/second-voxelity-94.scene.html) · [turntable / storyboard](voxel/dsv41-1214-keys-gb10/second-voxelity-94.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene second-voxelity-94 --open`

### checks

| check | result |
|---|---|
| voxel-second-voxelity-94 | FAIL: 1/2 voxel 'second-voxelity-94' clean, 2/2 rendered (94.9 tok/s); failed: direct: demo timeline did not animate (min_orbit_delta=0.0) |

## 2026-12-22 00:36: run `20261222-demo-suite`

Plan demo-suite, failed; served as `DeepSeek-V4.1-Flash-1214`.

### gpu demos

| demo | category | mode | status | themes | shader errors | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---:|
| Event Horizon: Relativistic Black Hole | Relativistic Raytracing | both | PASS | 6/6 | 0 | 18.5 | 96.8 |
| Aurelia: Infinite Fractal Cathedral | SDF Fractal Raymarching | both | FAIL | 6/6 | 0 | 52.2 | 85.7 |
| Aether Drift: 100K GPU Curl-Noise Particles | GPGPU Particle Simulation | both | FAIL | 6/6 | 0 | 0.0 | 144.4 |
| Mercuria '94: Liquid Chrome & Prismatic Glass | PBR Raytraced Reflections & Dispersion | both | PASS | 6/6 | 0 | 18.3 | 95.2 |
| Chroma Fluid: GPU Navier-Stokes & Cymatics | GPU PDE Fluid Dynamics | both | FAIL | 6/6 | 0 | 33.8 | 98.4 |

![Event Horizon: Relativistic Black Hole](demos/dsv41-1214-keys-gb10/black-hole-lensing.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/dsv41-1214-keys-gb10/black-hole-lensing.scene.html) · [local demo html](demos/dsv41-1214-keys-gb10/black-hole-lensing.scene.html) · [8-frame storyboard](demos/dsv41-1214-keys-gb10/black-hole-lensing.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene black-hole-lensing --open`

![Aurelia: Infinite Fractal Cathedral](demos/dsv41-1214-keys-gb10/fractal-golden-cathedral.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/dsv41-1214-keys-gb10/fractal-golden-cathedral.scene.html) · [local demo html](demos/dsv41-1214-keys-gb10/fractal-golden-cathedral.scene.html) · [8-frame storyboard](demos/dsv41-1214-keys-gb10/fractal-golden-cathedral.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene fractal-golden-cathedral --open`

![Aether Drift: 100K GPU Curl-Noise Particles](demos/dsv41-1214-keys-gb10/gpu-curl-particles.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/dsv41-1214-keys-gb10/gpu-curl-particles.scene.html) · [local demo html](demos/dsv41-1214-keys-gb10/gpu-curl-particles.scene.html) · [8-frame storyboard](demos/dsv41-1214-keys-gb10/gpu-curl-particles.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene gpu-curl-particles --open`

![Mercuria '94: Liquid Chrome & Prismatic Glass](demos/dsv41-1214-keys-gb10/chrome-glass-kinetics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/dsv41-1214-keys-gb10/chrome-glass-kinetics.scene.html) · [local demo html](demos/dsv41-1214-keys-gb10/chrome-glass-kinetics.scene.html) · [8-frame storyboard](demos/dsv41-1214-keys-gb10/chrome-glass-kinetics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene chrome-glass-kinetics --open`

![Chroma Fluid: GPU Navier-Stokes & Cymatics](demos/dsv41-1214-keys-gb10/navier-stokes-cymatics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/dsv41-1214-keys-gb10/navier-stokes-cymatics.scene.html) · [local demo html](demos/dsv41-1214-keys-gb10/navier-stokes-cymatics.scene.html) · [8-frame storyboard](demos/dsv41-1214-keys-gb10/navier-stokes-cymatics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene navier-stokes-cymatics --open`

### checks

| check | result |
|---|---|
| demo-black-hole-lensing | pass: 2/2 gpu-demo 'black-hole-lensing' clean, 2/2 rendered (96.8 tok/s) |
| demo-fractal-golden-cathedral | FAIL: 1/2 gpu-demo 'fractal-golden-cathedral' clean, 2/2 rendered (85.7 tok/s); failed: direct: demo timeline did not animate (min_orbit_delta=0.4) |
| demo-gpu-curl-particles | FAIL: 0/2 gpu-demo 'gpu-curl-particles' clean, 2/2 rendered (144.4 tok/s); failed: direct: demo timeline did not animate (min_orbit_delta=0.0), repaired on attempt 3/3 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: shader compile; at compile (demo-gpu-curl-particles.direct.scene.html:72:11); at program (demo-gpu-); thinking: console error: Shader compile error: ERROR: 0:4: 'outPos' : when EXT_blend_func_extended extension is not enabled, must explicitly specify all locations when using multiple fragment outputs; ERROR: 0:5: 'outVel' : when EXT_blend_func_extended extension is , demo timeline did not animate (min_orbit_delta=0.71) |
| demo-chrome-glass-kinetics | pass: 2/2 gpu-demo 'chrome-glass-kinetics' clean, 2/2 rendered (95.2 tok/s) |
| demo-navier-stokes-cymatics | FAIL: 1/2 gpu-demo 'navier-stokes-cymatics' clean, 2/2 rendered (98.4 tok/s); failed: direct: demo timeline did not animate (min_orbit_delta=0.0) |

## 2026-12-19 00:34: run `20261219-003408-dsv41-speed`

Plan dsv41-speed, done; served as `DeepSeek-V4.1-Flash-1214`.

Serving: image `79bc3b4fdbe9bfc9`; engine_commit `83b5b7f18657`; pack `7d5f29731f58b888`; overlay_meta `04cd13374c35a969`; suite_commit `9d39dccadad6`

### ruler-streams

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 63.5 (63.5) | 107.4 (107.4) | 81.2 (81.2) | 100.9 (100.9) | 0.16-0.21 s |
| 2 | 94.5 (47.2) | 143.6 (71.8) | 114.4 (57.2) | 176.0 (88.0) | 0.23-0.32 s |
| 4 | 125.2 (31.2) | 188.7 (47.0) | 154.1 (38.1) | 221.2 (55.2) | 0.39-0.53 s |

Engine rounds (ruler-streams):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 3.109 | 3.005 | 70% | 35.23 | 12 |
| 2 | 3.199 | 2.918 | 75% | 48.42 | 25 |
| 4 | 3.051 | 2.592 | 79% | 71.15 | 50 |

### checks

| check | result |
|---|---|
| memory-idle | measured: head 3.7 GiB available; worker 5.0 GiB available |

## 2026-12-19 00:32: run `20261219-003216-prefill`

Plan prefill, done; served as `DeepSeek-V4.1-Flash-1214`.

Serving: image `79bc3b4fdbe9bfc9`; engine_commit `83b5b7f18657`; pack `7d5f29731f58b888`; overlay_meta `04cd13374c35a969`; suite_commit `9d39dccadad6`

### checks

| check | result |
|---|---|
| memory-idle | measured: head 3.8 GiB available; worker 5.1 GiB available |
| prefill-off | pass: 2070 tokens 2103.7 tok/s (0.984 s), 8216 tokens 3199.4 tok/s (2.568 s), 32793 tokens 3486.8 tok/s (9.405 s), 131096 tokens 3180.1 tok/s (41.224 s) |
| prefill-thinking | pass: 2096 tokens 2603.7 tok/s (0.805 s), 8242 tokens 3383.4 tok/s (2.436 s), 32816 tokens 3538.5 tok/s (9.274 s), 131119 tokens 3157.3 tok/s (41.529 s) |
| memory-busy | measured: head 3.7 GiB available; worker 5.0 GiB available |

## 2026-12-19 00:26: run `20261219-002642-logic`

Plan logic, done; served as `DeepSeek-V4.1-Flash-1214`.

Serving: image `79bc3b4fdbe9bfc9`; engine_commit `83b5b7f18657`; pack `7d5f29731f58b888`; overlay_meta `04cd13374c35a969`; suite_commit `9d39dccadad6`

### suite

| check | passed |
|---|---:|
| mmlu | 48/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 38.7 | 16384 | 510.9 | 0.0 | 13.19 | - |
| thinking on | 10/10 (100.0%) | 31.1 | 50176 | 322.6 | 855.2 | 10.37 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 14.0 | 27.8 | 1.99 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 80.9 | 45.5 | 1.78x | 0/4 | 2.79 tok/rnd (66%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 855 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 48/57 (84.2%, 57 subj x 1); 0 errors, 1 cut, 25.4 tok/s (73s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 35.5 tok/s (67s) |
| prefill | pass: 4118 tokens 2129.3 tok/s (1.934 s), 16407 tokens 3389.2 tok/s (4.841 s), 32791 tokens 2996.5 tok/s (10.943 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 22088 tokens; turn1 12221 tok @ 2347.9 tok/s (5.205s), warm cache 88.5% (avg ttft 1.47s), 14.0 s |
| structured | FAIL: 18/18 obey, drafted == plain 10/12; a bad regex -> 400; failed json_schema/sampled drafted != plain, guided_json/sampled drafted != plain |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 14.0 tok/s |
| speculative | FAIL: drafted 80.9 vs plain 45.5 tok/s (1.78x); greedy parity 0/4 (diff: prose, code, structured, list); engine 2.79 tok/rnd, 66% accept, 34.5 ms/rnd |

