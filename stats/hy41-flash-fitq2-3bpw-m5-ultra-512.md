# Hy4.1-flash FITQ 2.0 3.0bpw (fq3 + DFly2.1) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `hy41-flash-fitq2-3bpw-m5-ultra-512`: tencent/Hy4.1-flash FITQ 2.0 fq3 (3.0 bpw routed experts, lossless BF16 backbone + 4x BF16 Engram NVMe + 5L DFly2.1 built-in drafter + 27L SigLIP2 ViT, from official BF16 rev e08355106a42), TensorFold native Metal 4 NAX (--context 131072 --parallel 1 --vision) on one Apple M5 Ultra (512 GB unified, macOS). Engine: TensorFold native, Metal 4 NAX (hy4_flash FITQ 2.0 fq3 routed experts + BF16 backbone + DFly2.1 + vision). Weights: FITQ 2.0 3.0bpw (BF16 dense), 220.3B params. Rendered from `stats/hy41-flash-fitq2-3bpw-m5-ultra-512.json` (5 runs); aggregate tok/s, total (a stream).

## 2026-12-28 07:34: run `20261228-073447-demo-suite`

Plan demo-suite, done; served as `Hy4.1-flash-FITQ2-3.0bpw`.

Serving: engine_commit `25f2142880`; binary_sha256 `ea1a199ce72375388bf194d11c462854a13028f0ba460898143bc913ae6be644`; served_model `{"object": "list", "data": [{"id": "Hy4.1-flash-FITQ2-3.0bpw", "object": "model", "created`; checkpoint `Hy4.1-flash-FITQ2-3.0bpw (fq3 routed experts from tencent/Hy4.1-flash@e08355106a4203e212bc`; chip `Apple M5 Ultra; 549755813888; 491520`

### gpu demos

| demo | category | mode | status | themes | shader errors | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---:|
| Event Horizon: Relativistic Black Hole | Relativistic Raytracing | both | PASS | 6/6 | 0 | 11.7 | 42.5 |
| Aurelia: Infinite Fractal Cathedral | SDF Fractal Raymarching | both | FAIL | 6/6 | 0 | 26.7 | 48.7 |
| Aether Drift: 100K GPU Curl-Noise Particles | GPGPU Particle Simulation | both | PASS | 6/6 | 0 | 5.1 | 43.5 |
| Mercuria '94: Liquid Chrome & Prismatic Glass | PBR Raytraced Reflections & Dispersion | both | FAIL | 6/6 | 0 | 49.6 | 42.4 |
| Chroma Fluid: GPU Navier-Stokes & Cymatics | GPU PDE Fluid Dynamics | both | FAIL | 6/6 | 0 | 35.9 | 43.9 |

![Event Horizon: Relativistic Black Hole](demos/hy41-flash-fitq2-3bpw-m5-ultra-512/black-hole-lensing.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/hy41-flash-fitq2-3bpw-m5-ultra-512/black-hole-lensing.scene.html) · [local demo html](demos/hy41-flash-fitq2-3bpw-m5-ultra-512/black-hole-lensing.scene.html) · [8-frame storyboard](demos/hy41-flash-fitq2-3bpw-m5-ultra-512/black-hole-lensing.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene black-hole-lensing --open`

![Aurelia: Infinite Fractal Cathedral](demos/hy41-flash-fitq2-3bpw-m5-ultra-512/fractal-golden-cathedral.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/hy41-flash-fitq2-3bpw-m5-ultra-512/fractal-golden-cathedral.scene.html) · [local demo html](demos/hy41-flash-fitq2-3bpw-m5-ultra-512/fractal-golden-cathedral.scene.html) · [8-frame storyboard](demos/hy41-flash-fitq2-3bpw-m5-ultra-512/fractal-golden-cathedral.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene fractal-golden-cathedral --open`

![Aether Drift: 100K GPU Curl-Noise Particles](demos/hy41-flash-fitq2-3bpw-m5-ultra-512/gpu-curl-particles.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/hy41-flash-fitq2-3bpw-m5-ultra-512/gpu-curl-particles.scene.html) · [local demo html](demos/hy41-flash-fitq2-3bpw-m5-ultra-512/gpu-curl-particles.scene.html) · [8-frame storyboard](demos/hy41-flash-fitq2-3bpw-m5-ultra-512/gpu-curl-particles.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene gpu-curl-particles --open`

![Mercuria '94: Liquid Chrome & Prismatic Glass](demos/hy41-flash-fitq2-3bpw-m5-ultra-512/chrome-glass-kinetics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/hy41-flash-fitq2-3bpw-m5-ultra-512/chrome-glass-kinetics.scene.html) · [local demo html](demos/hy41-flash-fitq2-3bpw-m5-ultra-512/chrome-glass-kinetics.scene.html) · [8-frame storyboard](demos/hy41-flash-fitq2-3bpw-m5-ultra-512/chrome-glass-kinetics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene chrome-glass-kinetics --open`

![Chroma Fluid: GPU Navier-Stokes & Cymatics](demos/hy41-flash-fitq2-3bpw-m5-ultra-512/navier-stokes-cymatics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/hy41-flash-fitq2-3bpw-m5-ultra-512/navier-stokes-cymatics.scene.html) · [local demo html](demos/hy41-flash-fitq2-3bpw-m5-ultra-512/navier-stokes-cymatics.scene.html) · [8-frame storyboard](demos/hy41-flash-fitq2-3bpw-m5-ultra-512/navier-stokes-cymatics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene navier-stokes-cymatics --open`

### checks

| check | result |
|---|---|
| demo-black-hole-lensing | pass: 2/2 gpu-demo 'black-hole-lensing' clean, 2/2 rendered (42.5 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0 |
| demo-fractal-golden-cathedral | FAIL: 0/2 gpu-demo 'fractal-golden-cathedral' clean, 1/2 rendered (48.7 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: repaired on attempt 3/3 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: ERROR: 0:143: 'min' : no matching overloaded function found; ERROR); thinking: think-tag leak in content, HTML scene too short (24 non-empty lines), missing <html> / <!DOCTYPE html> wrapper, missing <script> block, missing Three.js or WebGL renderer setup, missing 3D voxel/mesh geometry or WebGL shader renderer, missing procedural pixel/canvas textures, missing 3D orbital rotation or timeline choreography logic |
| demo-gpu-curl-particles | pass: 2/2 gpu-demo 'gpu-curl-particles' clean, 2/2 rendered (43.5 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0 |
| demo-chrome-glass-kinetics | FAIL: 1/2 gpu-demo 'chrome-glass-kinetics' clean, 2/2 rendered (42.4 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: demo timeline did not animate (min_orbit_delta=0.16) |
| demo-navier-stokes-cymatics | FAIL: 1/2 gpu-demo 'navier-stokes-cymatics' clean, 2/2 rendered (43.9 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: demo timeline did not animate (min_orbit_delta=0.0) |

## 2026-12-28 06:44: run `20261228-064454-torchlight-depths`

Plan torchlight-depths, done; served as `Hy4.1-flash-FITQ2-3.0bpw`.

Serving: engine_commit `25f2142880`; binary_sha256 `ea1a199ce72375388bf194d11c462854a13028f0ba460898143bc913ae6be644`; served_model `{"object": "list", "data": [{"id": "Hy4.1-flash-FITQ2-3.0bpw", "object": "model", "created`; checkpoint `Hy4.1-flash-FITQ2-3.0bpw (fq3 routed experts from tencent/Hy4.1-flash@e08355106a4203e212bc`; chip `Apple M5 Ultra; 549755813888; 491520`

### 3d game benchmarks

| game | category | mode | status | themes | live fps | hero dist | handover | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---|---:|---:|
| Torchlight Depths: Self-Playing 3D Isometric Dungeon | 3D Isometric Action Game (Three.js) | both | FAIL | 8/8 | 60.2 | 0.5 | OK | 4.0 | 45.7 |

![Torchlight Depths: Self-Playing 3D Isometric Dungeon](demos/hy41-flash-fitq2-3bpw-m5-ultra-512/torchlight-depths.hero.png)

Artifacts: [play live game](https://recipes.c21r.com/demos/hy41-flash-fitq2-3bpw-m5-ultra-512/torchlight-depths.scene.html) · [local game html](demos/hy41-flash-fitq2-3bpw-m5-ultra-512/torchlight-depths.scene.html) · [8-frame gameplay storyboard](demos/hy41-flash-fitq2-3bpw-m5-ultra-512/torchlight-depths.turntable.png).

Prompt credit: [@loktar00](https://x.com/loktar00/status/2135188103421657434)

Run yourself: `python3 -m harness run <target> --plan torchlight-depths --no-restart`

### checks

| check | result |
|---|---|
| demo-torchlight-depths | FAIL: 1/2 gpu-demo 'torchlight-depths' clean, 2/2 rendered (45.7 tok/s); game live fps=60.3, hero_dist=39.73, motion=4.0; failed: thinking: JS exception: Uncaught TypeError: Cannot read properties of undefined (reading 'value'), repaired on attempt 2/3 (attempt 1: JS exception: TypeError: Cannot read properties of undefined (reading 'mesh'); at restartRun (demo-torchlight-depths.thinking.scene.html:) |

## 2026-12-28 06:06: run `20261228-060636-voxel-demo94`

Plan voxel-demo94, done; served as `Hy4.1-flash-FITQ2-3.0bpw`.

Serving: engine_commit `25f2142880`; binary_sha256 `ea1a199ce72375388bf194d11c462854a13028f0ba460898143bc913ae6be644`; served_model `{"object": "list", "data": [{"id": "Hy4.1-flash-FITQ2-3.0bpw", "object": "model", "created`; checkpoint `Hy4.1-flash-FITQ2-3.0bpw (fq3 routed experts from tencent/Hy4.1-flash@e08355106a4203e212bc`; chip `Apple M5 Ultra; 549755813888; 491520`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Second Voxelity '94 (90s Voxel Demoscene) | both | FAIL | 6/6 | 0 | 0 | 0 | 32.7 | 47.5 |

![Second Voxelity '94 (90s Voxel Demoscene)](voxel/hy41-flash-fitq2-3bpw-m5-ultra-512/second-voxelity-94.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/hy41-flash-fitq2-3bpw-m5-ultra-512/second-voxelity-94.scene.html) · [local scene html](voxel/hy41-flash-fitq2-3bpw-m5-ultra-512/second-voxelity-94.scene.html) · [turntable / storyboard](voxel/hy41-flash-fitq2-3bpw-m5-ultra-512/second-voxelity-94.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene second-voxelity-94 --open`

### checks

| check | result |
|---|---|
| voxel-second-voxelity-94 | FAIL: 0/2 voxel 'second-voxelity-94' clean, 1/2 rendered (47.5 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: ERROR: 0:175: '=' : cannot convert from 'bool' to 'highp float'; ERROR: 0:176: '&&' : Left hand side of && must be a scalar bool; ERROR: 0:176: '&&' : wrong operand types - no operation '&&' exists that takes a left-hand operand of typ); thinking: repaired on attempt 2/2 (attempt 1: console error: SHADER ERR:; ERROR: Recursive function call in the following call chain: shade) |

## 2026-12-28 05:48: run `20261228-054850-voxel`

Plan voxel, done; served as `Hy4.1-flash-FITQ2-3.0bpw`.

Serving: engine_commit `25f2142880`; binary_sha256 `ea1a199ce72375388bf194d11c462854a13028f0ba460898143bc913ae6be644`; served_model `{"object": "list", "data": [{"id": "Hy4.1-flash-FITQ2-3.0bpw", "object": "model", "created`; checkpoint `Hy4.1-flash-FITQ2-3.0bpw (fq3 routed experts from tencent/Hy4.1-flash@e08355106a4203e212bc`; chip `Apple M5 Ultra; 549755813888; 491520`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Terraced Aqueduct & Botanical Glasshouse | both | FAIL | 6/6 | 0 | 44 | 0 | 24.2 | 41.8 |

![The Terraced Aqueduct & Botanical Glasshouse](voxel/hy41-flash-fitq2-3bpw-m5-ultra-512/terraced-aqueduct-glasshouse.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/hy41-flash-fitq2-3bpw-m5-ultra-512/terraced-aqueduct-glasshouse.scene.html) · [local scene html](voxel/hy41-flash-fitq2-3bpw-m5-ultra-512/terraced-aqueduct-glasshouse.scene.html) · [turntable / storyboard](voxel/hy41-flash-fitq2-3bpw-m5-ultra-512/terraced-aqueduct-glasshouse.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene terraced-aqueduct-glasshouse --open`

### checks

| check | result |
|---|---|
| voxel-terraced-aqueduct | FAIL: 0/2 voxel 'terraced-aqueduct-glasshouse' clean, 2/2 rendered (41.8 tok/s); z-fighting worst=0px, coplanar=44, dup_voxels=0; failed: direct: coplanar z-fighting face pairs (12 = 12 same-normal + 0 doubleside-opposing > 0); thinking: coplanar z-fighting face pairs (44 = 44 same-normal + 0 doubleside-opposing > 0) |

## 2026-12-28 05:35: run `20261228-053518-logic`

Plan logic, done; served as `Hy4.1-flash-FITQ2-3.0bpw`.

Serving: engine_commit `25f2142880`; binary_sha256 `ea1a199ce72375388bf194d11c462854a13028f0ba460898143bc913ae6be644`; served_model `{"object": "list", "data": [{"id": "Hy4.1-flash-FITQ2-3.0bpw", "object": "model", "created`; checkpoint `Hy4.1-flash-FITQ2-3.0bpw (fq3 routed experts from tencent/Hy4.1-flash@e08355106a4203e212bc`; chip `Apple M5 Ultra; 549755813888; 491520`

### suite

| check | passed |
|---|---:|
| mmlu | 50/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 8/10 (80.0%) | 72.1 | 16384 | 719.0 | 0.0 | 9.97 | river-capacity, adversarial-pigeonhole |
| thinking on | 10/10 (100.0%) | 65.8 | 50176 | 838.6 | 2416.4 | 12.75 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 55.8 | 73.7 | 1.32 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 56.7 | 37.2 | 1.52x | 4/4 | 2.33 tok/rnd (36%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 8/10 right (missed: river-capacity, adversarial-pigeonhole); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2416 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 50/57 (87.7%, 57 subj x 1); 0 errors, 0 cut, 50.9 tok/s (128s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 77.3 tok/s (156s) |
| prefill | pass: 4709 tokens 1433.5 tok/s (3.285 s), 18652 tokens 1544.0 tok/s (12.08 s), 37162 tokens 1560.4 tok/s (23.815 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21559 tokens; turn1 11780 tok @ 1523.7 tok/s (7.731s), warm cache 88.5% (avg ttft 1.55s), 17.7 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | FAIL: 3/5 tool cases right; failed named (finish length); named/stream (finish length) |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 55.8 tok/s |
| speculative | pass: drafted 56.7 vs plain 37.2 tok/s (1.52x); greedy parity 4/4 exact; engine 2.33 tok/rnd, 36% accept, 41.1 ms/rnd |

