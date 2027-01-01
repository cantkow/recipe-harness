# Gemini Neon on Cloud Reference (Frontier)

Target `gemini-4-neon`: Gemini Neon frontier reference benchmark for the 3D voxel diorama & 90s voxel demoscene suite, the 5-demo Real-Time WebGL2 GPU Shaders & Simulation suite, and the Torchlight Depths 3D isometric game benchmark. Engine: Google DeepMind Gemini Neon. Weights: Cloud API (Cloud frontier reference endpoint). Rendered from `stats/gemini-4-neon.json` (9 runs); aggregate tok/s, total (a stream).

## 2026-12-22 14:18: run `20261222-141805-demo-torchlight-depths`

Plan gpu-demo, done; served as `Gemini Neon`.

### 3d game benchmarks

| game | category | mode | status | themes | live fps | hero dist | handover | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---|---:|---:|
| Torchlight Depths: Self-Playing 3D Isometric Dungeon | 3D Isometric Action Game (Three.js) | reference | PASS | 8/8 | 60.2 | 30.4 | OK | 19.3 | - |

![Torchlight Depths: Self-Playing 3D Isometric Dungeon](demos/gemini-4-neon/torchlight-depths.hero.png)

Artifacts: [play live game](https://recipes.c21r.com/demos/gemini-4-neon/torchlight-depths.scene.html) · [local game html](demos/gemini-4-neon/torchlight-depths.scene.html) · [8-frame gameplay storyboard](demos/gemini-4-neon/torchlight-depths.turntable.png).

Prompt credit: [@loktar00](https://x.com/loktar00/status/2135188103421657434)

Run yourself: `python3 -m harness run <target> --plan torchlight-depths --no-restart`

### checks

| check | result |
|---|---|
| demo-torchlight-depths | pass: 1/1 gpu-demo 'torchlight-depths' clean; fps=60.2, hero_dist=30.362, motion=19.34 |

## 2026-12-22 00:02: run `20261222-000221-demo-navier-stokes-cymatics`

Plan gpu-demo, done; served as `Gemini Neon`.

### gpu demos

| demo | category | mode | status | themes | shader errors | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---:|
| Chroma Fluid: GPU Navier-Stokes & Cymatics | GPU PDE Fluid Dynamics | reference | PASS | 6/6 | 0 | 45.3 | - |

![Chroma Fluid: GPU Navier-Stokes & Cymatics](demos/gemini-4-neon/navier-stokes-cymatics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/gemini-4-neon/navier-stokes-cymatics.scene.html) · [local demo html](demos/gemini-4-neon/navier-stokes-cymatics.scene.html) · [8-frame storyboard](demos/gemini-4-neon/navier-stokes-cymatics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene navier-stokes-cymatics --open`

### checks

| check | result |
|---|---|
| demo-navier-stokes-cymatics | pass: 1/1 gpu-demo 'navier-stokes-cymatics' clean; shader_errors=0, motion=45.28 |

## 2026-12-22 00:02: run `20261222-000219-demo-chrome-glass-kinetics`

Plan gpu-demo, done; served as `Gemini Neon`.

### gpu demos

| demo | category | mode | status | themes | shader errors | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---:|
| Mercuria '94: Liquid Chrome & Prismatic Glass | PBR Raytraced Reflections & Dispersion | reference | PASS | 6/6 | 0 | 51.3 | - |

![Mercuria '94: Liquid Chrome & Prismatic Glass](demos/gemini-4-neon/chrome-glass-kinetics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/gemini-4-neon/chrome-glass-kinetics.scene.html) · [local demo html](demos/gemini-4-neon/chrome-glass-kinetics.scene.html) · [8-frame storyboard](demos/gemini-4-neon/chrome-glass-kinetics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene chrome-glass-kinetics --open`

### checks

| check | result |
|---|---|
| demo-chrome-glass-kinetics | pass: 1/1 gpu-demo 'chrome-glass-kinetics' clean; shader_errors=0, motion=51.32 |

## 2026-12-22 00:02: run `20261222-000218-demo-gpu-curl-particles`

Plan gpu-demo, done; served as `Gemini Neon`.

### gpu demos

| demo | category | mode | status | themes | shader errors | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---:|
| Aether Drift: 100K GPU Curl-Noise Particles | GPGPU Particle Simulation | reference | PASS | 6/6 | 0 | 21.6 | - |

![Aether Drift: 100K GPU Curl-Noise Particles](demos/gemini-4-neon/gpu-curl-particles.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/gemini-4-neon/gpu-curl-particles.scene.html) · [local demo html](demos/gemini-4-neon/gpu-curl-particles.scene.html) · [8-frame storyboard](demos/gemini-4-neon/gpu-curl-particles.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene gpu-curl-particles --open`

### checks

| check | result |
|---|---|
| demo-gpu-curl-particles | pass: 1/1 gpu-demo 'gpu-curl-particles' clean; shader_errors=0, motion=21.57 |

## 2026-12-22 00:02: run `20261222-000216-demo-fractal-golden-cathedral`

Plan gpu-demo, done; served as `Gemini Neon`.

### gpu demos

| demo | category | mode | status | themes | shader errors | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---:|
| Aurelia: Infinite Fractal Cathedral | SDF Fractal Raymarching | reference | PASS | 6/6 | 0 | 24.8 | - |

![Aurelia: Infinite Fractal Cathedral](demos/gemini-4-neon/fractal-golden-cathedral.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/gemini-4-neon/fractal-golden-cathedral.scene.html) · [local demo html](demos/gemini-4-neon/fractal-golden-cathedral.scene.html) · [8-frame storyboard](demos/gemini-4-neon/fractal-golden-cathedral.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene fractal-golden-cathedral --open`

### checks

| check | result |
|---|---|
| demo-fractal-golden-cathedral | pass: 1/1 gpu-demo 'fractal-golden-cathedral' clean; shader_errors=0, motion=24.75 |

## 2026-12-22 00:02: run `20261222-000214-demo-black-hole-lensing`

Plan gpu-demo, done; served as `Gemini Neon`.

### gpu demos

| demo | category | mode | status | themes | shader errors | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---:|
| Event Horizon: Relativistic Black Hole | Relativistic Raytracing | reference | PASS | 6/6 | 0 | 18.9 | - |

![Event Horizon: Relativistic Black Hole](demos/gemini-4-neon/black-hole-lensing.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/gemini-4-neon/black-hole-lensing.scene.html) · [local demo html](demos/gemini-4-neon/black-hole-lensing.scene.html) · [8-frame storyboard](demos/gemini-4-neon/black-hole-lensing.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene black-hole-lensing --open`

### checks

| check | result |
|---|---|
| demo-black-hole-lensing | pass: 1/1 gpu-demo 'black-hole-lensing' clean; shader_errors=0, motion=18.94 |

## 2026-12-22 00:02: run `20261222-000212-voxel-second-voxelity-94`

Plan voxel, done; served as `Gemini Neon`.

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Second Voxelity '94 (90s Voxel Demoscene) | reference | PASS | 6/6 | 0 | 0 | 0 | 32.8 | - |

![Second Voxelity '94 (90s Voxel Demoscene)](voxel/gemini-4-neon/second-voxelity-94.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/gemini-4-neon/second-voxelity-94.scene.html) · [local scene html](voxel/gemini-4-neon/second-voxelity-94.scene.html) · [turntable / storyboard](voxel/gemini-4-neon/second-voxelity-94.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene second-voxelity-94 --open`

### checks

| check | result |
|---|---|
| voxel-second-voxelity-94 | pass: 1/1 voxel 'second-voxelity-94' clean; shader_errors=0, motion=32.78 |

## 2026-12-13 17:38: run `20261213-173830-voxel`

Plan voxel, done; served as `Gemini 4 Neon`.

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Sunken Coral Metro Station | reference | PASS | 6/6 | 0 | 0 | 0 | 36.3 | - |

![The Sunken Coral Metro Station](voxel/gemini-4-neon/sunken-coral-metro.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/gemini-4-neon/sunken-coral-metro.scene.html) · [local scene html](voxel/gemini-4-neon/sunken-coral-metro.scene.html) · [turntable / storyboard](voxel/gemini-4-neon/sunken-coral-metro.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene sunken-coral-metro --open`

### checks

| check | result |
|---|---|
| voxel-sunken-coral-metro | pass: 1/1 voxel 'sunken-coral-metro' clean; z-fighting worst=0px, coplanar=0, dup_voxels=0 |

## 2026-12-13 16:56: run `20261213-165617-voxel`

Plan voxel, done; served as `Gemini 4 Neon`.

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Terraced Aqueduct & Botanical Glasshouse | reference | PASS | 6/6 | 0 | 0 | 0 | 25.3 | - |

![The Terraced Aqueduct & Botanical Glasshouse](voxel/gemini-4-neon/terraced-aqueduct-glasshouse.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/gemini-4-neon/terraced-aqueduct-glasshouse.scene.html) · [local scene html](voxel/gemini-4-neon/terraced-aqueduct-glasshouse.scene.html) · [turntable / storyboard](voxel/gemini-4-neon/terraced-aqueduct-glasshouse.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene terraced-aqueduct-glasshouse --open`

### checks

| check | result |
|---|---|
| voxel-terraced-aqueduct-glasshouse | pass: 1/1 voxel 'terraced-aqueduct-glasshouse' clean; z-fighting worst=0px, coplanar=0, dup_voxels=0 |

