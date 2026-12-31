# Hy4.1-flash Official Weights (BF16 + DFly2.1) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `hy41-flash-bf16-m5-ultra-512`: tencent/Hy4.1-flash Official Weights (verbatim lossless BF16, revision e08355106a42, 220.26B total, 42L hybrid sliding/sparse MLA + LatentMoE 512E top-16 + 4x BF16 Engram NVMe + 5L DFly2.1 built-in drafter + 27L SigLIP2 ViT), TensorFold native Metal 4 NAX (--context 131072 --parallel 1 --vision) on one Apple M5 Ultra (512 GB unified, macOS). Engine: TensorFold native, Metal 4 NAX (hy4_flash lossless BF16 + NAX prefill/MoE + DFly2.1 + vision). Weights: BF16 (Official), 220.3B params, 292.3 GiB weights, 410.3 GiB disk (292.3 GiB resident BF16 + 118.0 GiB NVMe lazy-mmap Engram). Rendered from `stats/hy41-flash-bf16-m5-ultra-512.json` (5 runs); aggregate tok/s, total (a stream).

## 2026-12-27 23:50: run `20261227-235026-demo-suite`

Plan demo-suite, done; served as `Hy4.1-flash`.

Serving: engine_commit `25f2142880`; binary_sha256 `1052e4dc7920ffaaa21c10fe98997cd51f0e3c53cdae04f5f44fa4937e1c91b5`; served_model `{"object": "list", "data": [{"id": "Hy4.1-flash", "object": "model", "created": 1798415427`; checkpoint `tencent/Hy4.1-flash@e08355106a4203e212bc512c809912a28d2509ff (official lossless BF16)`; chip `Apple M5 Ultra; 549755813888; 491520`

### gpu demos

| demo | category | mode | status | themes | shader errors | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---:|
| Event Horizon: Relativistic Black Hole | Relativistic Raytracing | both | FAIL | 6/6 | 0 | 27.6 | 32.5 |
| Aurelia: Infinite Fractal Cathedral | SDF Fractal Raymarching | both | FAIL | 6/6 | 0 | 7.5 | 36.8 |
| Aether Drift: 100K GPU Curl-Noise Particles | GPGPU Particle Simulation | both | FAIL | 5/6 | 0 | 6.1 | 36.5 |
| Mercuria '94: Liquid Chrome & Prismatic Glass | PBR Raytraced Reflections & Dispersion | both | FAIL | 6/6 | 0 | 46.2 | 37.3 |
| Chroma Fluid: GPU Navier-Stokes & Cymatics | GPU PDE Fluid Dynamics | both | FAIL | 6/6 | 0 | 8.8 | 36.0 |

![Event Horizon: Relativistic Black Hole](demos/hy41-flash-bf16-m5-ultra-512/black-hole-lensing.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/hy41-flash-bf16-m5-ultra-512/black-hole-lensing.scene.html) · [local demo html](demos/hy41-flash-bf16-m5-ultra-512/black-hole-lensing.scene.html) · [8-frame storyboard](demos/hy41-flash-bf16-m5-ultra-512/black-hole-lensing.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene black-hole-lensing --open`

![Aurelia: Infinite Fractal Cathedral](demos/hy41-flash-bf16-m5-ultra-512/fractal-golden-cathedral.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/hy41-flash-bf16-m5-ultra-512/fractal-golden-cathedral.scene.html) · [local demo html](demos/hy41-flash-bf16-m5-ultra-512/fractal-golden-cathedral.scene.html) · [8-frame storyboard](demos/hy41-flash-bf16-m5-ultra-512/fractal-golden-cathedral.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene fractal-golden-cathedral --open`

![Aether Drift: 100K GPU Curl-Noise Particles](demos/hy41-flash-bf16-m5-ultra-512/gpu-curl-particles.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/hy41-flash-bf16-m5-ultra-512/gpu-curl-particles.scene.html) · [local demo html](demos/hy41-flash-bf16-m5-ultra-512/gpu-curl-particles.scene.html) · [8-frame storyboard](demos/hy41-flash-bf16-m5-ultra-512/gpu-curl-particles.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene gpu-curl-particles --open`

![Mercuria '94: Liquid Chrome & Prismatic Glass](demos/hy41-flash-bf16-m5-ultra-512/chrome-glass-kinetics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/hy41-flash-bf16-m5-ultra-512/chrome-glass-kinetics.scene.html) · [local demo html](demos/hy41-flash-bf16-m5-ultra-512/chrome-glass-kinetics.scene.html) · [8-frame storyboard](demos/hy41-flash-bf16-m5-ultra-512/chrome-glass-kinetics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene chrome-glass-kinetics --open`

![Chroma Fluid: GPU Navier-Stokes & Cymatics](demos/hy41-flash-bf16-m5-ultra-512/navier-stokes-cymatics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/hy41-flash-bf16-m5-ultra-512/navier-stokes-cymatics.scene.html) · [local demo html](demos/hy41-flash-bf16-m5-ultra-512/navier-stokes-cymatics.scene.html) · [8-frame storyboard](demos/hy41-flash-bf16-m5-ultra-512/navier-stokes-cymatics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene navier-stokes-cymatics --open`

### checks

| check | result |
|---|---|
| demo-black-hole-lensing | FAIL: 1/2 gpu-demo 'black-hole-lensing' clean, 2/2 rendered (32.5 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: demo timeline did not animate (min_orbit_delta=0.64) |
| demo-fractal-golden-cathedral | FAIL: 1/2 gpu-demo 'fractal-golden-cathedral' clean, 2/2 rendered (36.8 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: demo timeline did not animate (min_orbit_delta=0.0), repaired on attempt 3/3 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: SyntaxError: Unexpected identifier 'p')) |
| demo-gpu-curl-particles | FAIL: 1/2 gpu-demo 'gpu-curl-particles' clean, 2/2 rendered (36.5 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: shader compile; at sh (demo-gpu-curl-particles.direct.scene.ht) |
| demo-chrome-glass-kinetics | FAIL: 1/2 gpu-demo 'chrome-glass-kinetics' clean, 2/2 rendered (37.3 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: demo timeline did not animate (min_orbit_delta=0.0), repaired on attempt 3/3 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (console: Error: ERROR: 0:122: 'half' : Illegal use of reserved word; ERROR: 0:122: 'h) |
| demo-navier-stokes-cymatics | FAIL: 1/2 gpu-demo 'navier-stokes-cymatics' clean, 2/2 rendered (36.0 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: demo timeline did not animate (min_orbit_delta=1.8), repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: ERROR: 0:28: 'vUv' : undeclared identifier; ERROR: 0:28: 'texture') |

## 2026-12-27 22:48: run `20261227-224824-torchlight-depths`

Plan torchlight-depths, done; served as `Hy4.1-flash`.

Serving: engine_commit `25f2142880`; binary_sha256 `1052e4dc7920ffaaa21c10fe98997cd51f0e3c53cdae04f5f44fa4937e1c91b5`; served_model `{"object": "list", "data": [{"id": "Hy4.1-flash", "object": "model", "created": 1798411705`; checkpoint `tencent/Hy4.1-flash@e08355106a4203e212bc512c809912a28d2509ff (official lossless BF16)`; chip `Apple M5 Ultra; 549755813888; 491520`

### 3d game benchmarks

| game | category | mode | status | themes | live fps | hero dist | handover | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---|---:|---:|
| Torchlight Depths: Self-Playing 3D Isometric Dungeon | 3D Isometric Action Game (Three.js) | both | FAIL | 8/8 | 50.8 | 43.0 | OK | 2.0 | 39.0 |

![Torchlight Depths: Self-Playing 3D Isometric Dungeon](demos/hy41-flash-bf16-m5-ultra-512/torchlight-depths.hero.png)

Artifacts: [play live game](https://recipes.c21r.com/demos/hy41-flash-bf16-m5-ultra-512/torchlight-depths.scene.html) · [local game html](demos/hy41-flash-bf16-m5-ultra-512/torchlight-depths.scene.html) · [8-frame gameplay storyboard](demos/hy41-flash-bf16-m5-ultra-512/torchlight-depths.turntable.png).

Prompt credit: [@loktar00](https://x.com/loktar00/status/2135188103421657434)

Run yourself: `python3 -m harness run <target> --plan torchlight-depths --no-restart`

### checks

| check | result |
|---|---|
| demo-torchlight-depths | FAIL: 0/2 gpu-demo 'torchlight-depths' clean, 2/2 rendered (39.0 tok/s); game live fps=60.2, hero_dist=43.01, motion=10.5; failed: direct: repaired on attempt 2/2 (attempt 1: console error: THREE.WebGLProgram: Shader Error 0 - VALIDATE_STATUS false; Program Info Log: Fragment shader is not compiled.; FRAGMENT; ERR); thinking: repaired on attempt 2/2 (attempt 1: JS exception: TypeError: Cannot read properties of undefined (reading 'emissive'); at Object.update (demo-torchlight-depths.thinking.scen) |

## 2026-12-27 21:45: run `20261227-214534-voxel-demo94`

Plan voxel-demo94, done; served as `Hy4.1-flash`.

Serving: engine_commit `25f2142880`; binary_sha256 `1052e4dc7920ffaaa21c10fe98997cd51f0e3c53cdae04f5f44fa4937e1c91b5`; served_model `{"object": "list", "data": [{"id": "Hy4.1-flash", "object": "model", "created": 1798407935`; checkpoint `tencent/Hy4.1-flash@e08355106a4203e212bc512c809912a28d2509ff (official lossless BF16)`; chip `Apple M5 Ultra; 549755813888; 491520`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Second Voxelity '94 (90s Voxel Demoscene) | both | FAIL | 6/6 | 0 | 0 | 0 | 26.0 | 35.3 |

![Second Voxelity '94 (90s Voxel Demoscene)](voxel/hy41-flash-bf16-m5-ultra-512/second-voxelity-94.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/hy41-flash-bf16-m5-ultra-512/second-voxelity-94.scene.html) · [local scene html](voxel/hy41-flash-bf16-m5-ultra-512/second-voxelity-94.scene.html) · [turntable / storyboard](voxel/hy41-flash-bf16-m5-ultra-512/second-voxelity-94.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene second-voxelity-94 --open`

### checks

| check | result |
|---|---|
| voxel-second-voxelity-94 | FAIL: 0/2 voxel 'second-voxelity-94' clean, 1/2 rendered (35.3 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: shader compile; at sh (voxel-second-voxelity-94.direct.scene.html:74:11); at prog (voxel-second-voxelity-94.direct.scene.html:79:98); at voxel-second-voxelity-94.direct.scene.html:610:16); thinking: repaired on attempt 3/3 (attempt 1: console error: ERROR: 0:269: '{' : syntax error) |

## 2026-12-27 21:22: run `20261227-212254-voxel`

Plan voxel, done; served as `Hy4.1-flash`.

Serving: engine_commit `25f2142880`; binary_sha256 `1052e4dc7920ffaaa21c10fe98997cd51f0e3c53cdae04f5f44fa4937e1c91b5`; served_model `{"object": "list", "data": [{"id": "Hy4.1-flash", "object": "model", "created": 1798406575`; checkpoint `tencent/Hy4.1-flash@e08355106a4203e212bc512c809912a28d2509ff (official lossless BF16)`; chip `Apple M5 Ultra; 549755813888; 491520`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Terraced Aqueduct & Botanical Glasshouse | both | FAIL | 6/6 | 10 | 42 | 127 | 26.3 | 32.7 |

![The Terraced Aqueduct & Botanical Glasshouse](voxel/hy41-flash-bf16-m5-ultra-512/terraced-aqueduct-glasshouse.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/hy41-flash-bf16-m5-ultra-512/terraced-aqueduct-glasshouse.scene.html) · [local scene html](voxel/hy41-flash-bf16-m5-ultra-512/terraced-aqueduct-glasshouse.scene.html) · [turntable / storyboard](voxel/hy41-flash-bf16-m5-ultra-512/terraced-aqueduct-glasshouse.turntable.png) · [z-fighting heatmap](voxel/hy41-flash-bf16-m5-ultra-512/terraced-aqueduct-glasshouse.zfight-heatmap.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene terraced-aqueduct-glasshouse --open`

### checks

| check | result |
|---|---|
| voxel-terraced-aqueduct | FAIL: 0/2 voxel 'terraced-aqueduct-glasshouse' clean, 2/2 rendered (32.7 tok/s); z-fighting worst=127px, coplanar=42, dup_voxels=10; failed: direct: coplanar z-fighting face pairs (28 = 28 same-normal + 0 doubleside-opposing > 0), visual z-fighting detected during 3D rotation (worst angle 97 px across 2 patches, threshold 32 px); thinking: duplicate/overlapping voxels (10 > 0), coplanar z-fighting face pairs (42 = 42 same-normal + 0 doubleside-opposing > 0), visual z-fighting detected during 3D rotation (worst angle 127 px across 6 patches, threshold 32 px) |

## 2026-12-27 17:58: run `20261227-175810-logic`

Plan logic, done; served as `Hy4.1-flash`.

Serving: engine_commit `25f2142880`; binary_sha256 `1052e4dc7920ffaaa21c10fe98997cd51f0e3c53cdae04f5f44fa4937e1c91b5`; served_model `{"object": "list", "data": [{"id": "Hy4.1-flash", "object": "model", "created": 1798394291`; checkpoint `tencent/Hy4.1-flash@e08355106a4203e212bc512c809912a28d2509ff (official lossless BF16)`; chip `Apple M5 Ultra; 549755813888; 491520`

### suite

| check | passed |
|---|---:|
| mmlu | 50/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 46.3 | 16384 | 745.5 | 0.0 | 16.1 | - |
| thinking on | 10/10 (100.0%) | 42.1 | 50176 | 809.2 | 2323.3 | 19.23 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 33.1 | 57.3 | 1.73 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 37.5 | 14.0 | 2.68x | 4/4 | 2.26 tok/rnd (42%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2323 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 50/57 (87.7%, 57 subj x 1); 0 errors, 0 cut, 33.5 tok/s (217s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 49.2 tok/s (242s) |
| prefill | pass: 4700 tokens 968.3 tok/s (4.854 s), 18567 tokens 1028.1 tok/s (18.059 s), 37159 tokens 1041.2 tok/s (35.689 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21538 tokens; turn1 11759 tok @ 884.3 tok/s (13.298s), warm cache 88.5% (avg ttft 2.54s), 29.3 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 33.1 tok/s |
| speculative | pass: drafted 37.5 vs plain 14.0 tok/s (2.68x); greedy parity 4/4 exact; engine 2.26 tok/rnd, 42% accept, 60.3 ms/rnd |

