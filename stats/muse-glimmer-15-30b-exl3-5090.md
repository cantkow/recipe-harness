# Muse-Glimmer-1.5-30B-DERISKED (EXL3 4bpw + INT4 drafter) on 1x NVIDIA RTX 5090 (32 GB)

Target `muse-glimmer-15-30b-exl3-5090`: Muse-Glimmer-1.5-30B-DERISKED (EXL3 4bpw mcg + INT4 assistant drafter + vision, 1M context, 24 GiB prompt cache) on TensorFold native CUDA (1x NVIDIA RTX 5090). Engine: TensorFold native, CUDA (EXL3 4bpw mcg + INT4 drafter). Weights: EXL3 4.0bpw, 30B params, 16.5 GiB weights, 16.6 GiB disk. Rendered from `stats/muse-glimmer-15-30b-exl3-5090.json` (2 runs); aggregate tok/s, total (a stream).

## 2026-12-22 01:02: run `20261222-voxel-demo94`

Plan voxel, failed; served as `Muse-Glimmer-1.5-30B-DERISKED-EXL3-4bpw-mcg`.

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Second Voxelity '94 (90s Voxel Demoscene) | both | FAIL | 6/6 | 0 | 0 | 0 | 13.7 | 423.4 |

![Second Voxelity '94 (90s Voxel Demoscene)](voxel/muse-glimmer-15-30b-exl3-5090/second-voxelity-94.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/muse-glimmer-15-30b-exl3-5090/second-voxelity-94.scene.html) · [local scene html](voxel/muse-glimmer-15-30b-exl3-5090/second-voxelity-94.scene.html) · [turntable / storyboard](voxel/muse-glimmer-15-30b-exl3-5090/second-voxelity-94.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene second-voxelity-94 --open`

### checks

| check | result |
|---|---|
| voxel-second-voxelity-94 | FAIL: 0/2 voxel 'second-voxelity-94' clean, 2/2 rendered (423.4 tok/s); failed: direct: demo timeline did not animate (min_orbit_delta=0.0), repaired on attempt 3/3 (attempt 1: console error: ERROR: 0:71: 'hash' : no matching overloaded function found); thinking: repaired on attempt 2/2 (attempt 1: console error: ERROR: 0:16: 'riverX' : no matching overloaded function found; ERROR: 0:211: 'gl_ActiveTexture' : undeclared identifier) |

## 2026-12-22 00:41: run `20261222-demo-suite`

Plan demo-suite, failed; served as `Muse-Glimmer-1.5-30B-DERISKED-EXL3-4bpw-mcg`.

### gpu demos

| demo | category | mode | status | themes | shader errors | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---:|
| Event Horizon: Relativistic Black Hole | Relativistic Raytracing | both | FAIL | 6/6 | 0 | 11.4 | 226.7 |
| Aurelia: Infinite Fractal Cathedral | SDF Fractal Raymarching | both | FAIL | 6/6 | 0 | 4.6 | 193.9 |
| Aether Drift: 100K GPU Curl-Noise Particles | GPGPU Particle Simulation | both | FAIL | 6/6 | 0 | 4.1 | 543.3 |
| Mercuria '94: Liquid Chrome & Prismatic Glass | PBR Raytraced Reflections & Dispersion | both | FAIL | 5/6 | 0 | 32.6 | 233.9 |
| Chroma Fluid: GPU Navier-Stokes & Cymatics | GPU PDE Fluid Dynamics | both | FAIL | 6/6 | 0 | 12.6 | 255.2 |

![Event Horizon: Relativistic Black Hole](demos/muse-glimmer-15-30b-exl3-5090/black-hole-lensing.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/muse-glimmer-15-30b-exl3-5090/black-hole-lensing.scene.html) · [local demo html](demos/muse-glimmer-15-30b-exl3-5090/black-hole-lensing.scene.html) · [8-frame storyboard](demos/muse-glimmer-15-30b-exl3-5090/black-hole-lensing.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene black-hole-lensing --open`

![Aurelia: Infinite Fractal Cathedral](demos/muse-glimmer-15-30b-exl3-5090/fractal-golden-cathedral.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/muse-glimmer-15-30b-exl3-5090/fractal-golden-cathedral.scene.html) · [local demo html](demos/muse-glimmer-15-30b-exl3-5090/fractal-golden-cathedral.scene.html) · [8-frame storyboard](demos/muse-glimmer-15-30b-exl3-5090/fractal-golden-cathedral.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene fractal-golden-cathedral --open`

![Aether Drift: 100K GPU Curl-Noise Particles](demos/muse-glimmer-15-30b-exl3-5090/gpu-curl-particles.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/muse-glimmer-15-30b-exl3-5090/gpu-curl-particles.scene.html) · [local demo html](demos/muse-glimmer-15-30b-exl3-5090/gpu-curl-particles.scene.html) · [8-frame storyboard](demos/muse-glimmer-15-30b-exl3-5090/gpu-curl-particles.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene gpu-curl-particles --open`

![Mercuria '94: Liquid Chrome & Prismatic Glass](demos/muse-glimmer-15-30b-exl3-5090/chrome-glass-kinetics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/muse-glimmer-15-30b-exl3-5090/chrome-glass-kinetics.scene.html) · [local demo html](demos/muse-glimmer-15-30b-exl3-5090/chrome-glass-kinetics.scene.html) · [8-frame storyboard](demos/muse-glimmer-15-30b-exl3-5090/chrome-glass-kinetics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene chrome-glass-kinetics --open`

![Chroma Fluid: GPU Navier-Stokes & Cymatics](demos/muse-glimmer-15-30b-exl3-5090/navier-stokes-cymatics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/muse-glimmer-15-30b-exl3-5090/navier-stokes-cymatics.scene.html) · [local demo html](demos/muse-glimmer-15-30b-exl3-5090/navier-stokes-cymatics.scene.html) · [8-frame storyboard](demos/muse-glimmer-15-30b-exl3-5090/navier-stokes-cymatics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene navier-stokes-cymatics --open`

### checks

| check | result |
|---|---|
| demo-black-hole-lensing | FAIL: 1/2 gpu-demo 'black-hole-lensing' clean, 2/2 rendered (226.7 tok/s); failed: direct: demo timeline did not animate (min_orbit_delta=0.0), repaired on attempt 2/2 (attempt 1: JS exception: Error: FBO alloc failed; at allocTargets (demo-black-hole-lensing.direct.scene.html:318:34); at resize (demo-black-hole-lensing.direct.scene.html:375:5); at ) |
| demo-fractal-golden-cathedral | FAIL: 1/2 gpu-demo 'fractal-golden-cathedral' clean, 2/2 rendered (193.9 tok/s); failed: thinking: demo timeline did not animate (min_orbit_delta=0.43), repaired on attempt 3/3 (attempt 1: console error: ERROR: 0:81: 'z' : vector field selection out of range; ERROR: 0:81: 'z' : vector field selection out of range; ERROR: 0:81: 'z' : vector field selection out of range; ) |
| demo-gpu-curl-particles | FAIL: 0/2 gpu-demo 'gpu-curl-particles' clean, 2/2 rendered (543.3 tok/s); failed: direct: demo timeline did not animate (min_orbit_delta=1.41), repaired on attempt 3/3 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: shader compile failed; at compile (demo-gpu-curl-particles.direct.scene.html:134:11); at demo-gpu-c); thinking: repaired on attempt 3/3 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: TypeError: gl.texData2D is not a function; at makeTex (demo-gpu-curl-particles.thinking.scene.html:70:6); ) |
| demo-chrome-glass-kinetics | FAIL: 0/2 gpu-demo 'chrome-glass-kinetics' clean, 2/2 rendered (233.9 tok/s); failed: direct: repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: shader compile failed; at compile (demo-chrome-glass-kinetics.direct.scene.html:576:11); at demo-ch); thinking: demo timeline did not animate (min_orbit_delta=0.0) |
| demo-navier-stokes-cymatics | FAIL: 0/2 gpu-demo 'navier-stokes-cymatics' clean, 2/2 rendered (255.2 tok/s); failed: direct: demo timeline did not animate (min_orbit_delta=0.0), repaired on attempt 2/2 (attempt 1: finish=length); thinking: repaired on attempt 3/3 (attempt 1: console error: ERROR: 0:5: '/' : wrong operand types - no operation '/' exists that takes a left-hand operand of type 'const float' and a right operand of type 'highp int' (or ther) |

