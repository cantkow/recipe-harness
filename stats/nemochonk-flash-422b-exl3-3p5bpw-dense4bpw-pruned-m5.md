# Mistral 5 Flash (NemoChonk-422B-A24B EXL3 3.5bpw + d4 Pruned) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5`: Mistral 5 Flash (NemoChonk-422B-A24B EXL3 3.5bpw + d4 Pruned, 3.5 bpw mul1 routed + 4.0 bpw mcg dense, 160.09 GiB, bit-exact Tree-MTP speculative decoding, Pixtral vision, xgrammar structured output, prompt caching, thinking_budget, --no-thinking default, 1M native context, 1 stream) on TensorFold native Metal 4 NAX (Apple M5 Ultra). Engine: TensorFold native, Metal 4 NAX (nemochonk EXL3 3.5bpw + d4 + dead-neuron-pruned MoE + lossless LBF11 BF16, Tree-MTP, Pixtral vision, Tekken v15). Weights: EXL3 3.5bpw + 4bpw dense, 422B-A24B params, 160.1 GiB weights. Recipe: [github.com/cantkow/nemochonk-flash-422b-exl3-m5-ultra](https://github.com/cantkow/nemochonk-flash-422b-exl3-m5-ultra). Rendered from `stats/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5.json` (19 runs); aggregate tok/s, total (a stream).

## 2027-01-02 04:28: run `20270102-042849-voxel-demo94`

Plan voxel-demo94, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense4bpw-Pruned`.

Serving: engine_commit `f98a6d356e`; binary_sha256 `53f25c279cdf01090f5c544b7ef2eb6676392730775b6ff4f02bd884a51a37a6`; chip `Apple M5 Ultra; 549755813888`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Second Voxelity '94 (90s Voxel Demoscene) | both | FAIL | 6/6 | 0 | 0 | 0 | 15.6 | 144.8 |

![Second Voxelity '94 (90s Voxel Demoscene)](voxel/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/second-voxelity-94.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/second-voxelity-94.scene.html) · [local scene html](voxel/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/second-voxelity-94.scene.html) · [turntable / storyboard](voxel/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/second-voxelity-94.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene second-voxelity-94 --open`

### checks

| check | result |
|---|---|
| voxel-second-voxelity-94 | FAIL: 0/2 voxel 'second-voxelity-94' clean, 2/2 rendered (144.8 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: demo timeline did not animate (min_orbit_delta=0.0), repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: SyntaxError: Unexpected identifier 'prog')); thinking: repaired on attempt 3/3 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: SyntaxError: Missing catch or finally after try)) |

## 2027-01-02 04:10: run `20270102-041034-voxel-coral`

Plan voxel-coral, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense4bpw-Pruned`.

Serving: engine_commit `f98a6d356e`; binary_sha256 `53f25c279cdf01090f5c544b7ef2eb6676392730775b6ff4f02bd884a51a37a6`; chip `Apple M5 Ultra; 549755813888`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Sunken Coral Metro Station | both | FAIL | 6/6 | 8 | 4 | 0 | 21.3 | 104.4 |

![The Sunken Coral Metro Station](voxel/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/sunken-coral-metro.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/sunken-coral-metro.scene.html) · [local scene html](voxel/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/sunken-coral-metro.scene.html) · [turntable / storyboard](voxel/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/sunken-coral-metro.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene sunken-coral-metro --open`

### checks

| check | result |
|---|---|
| voxel-sunken-coral-metro | FAIL: 0/2 voxel 'sunken-coral-metro' clean, 1/2 rendered (104.4 tok/s); z-fighting worst=0px, coplanar=4, dup_voxels=8; failed: direct: repetition loop in content, scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: SyntaxError: Invalid or unexpected token), repaired on attempt 2/3 (attempt 1: missing 3D voxel/mesh geometry or WebGL shader renderer); thinking: duplicate/overlapping voxels (8 > 0), coplanar z-fighting face pairs (4 = 4 same-normal + 0 doubleside-opposing > 0), repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: TypeError: THREE.HemmiLight is not a constructor; at voxel-sunken-cor) |

## 2027-01-02 03:44: run `20270102-034432-voxel-aqueduct`

Plan voxel-aqueduct, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense4bpw-Pruned`.

Serving: engine_commit `f98a6d356e`; binary_sha256 `53f25c279cdf01090f5c544b7ef2eb6676392730775b6ff4f02bd884a51a37a6`; chip `Apple M5 Ultra; 549755813888`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Terraced Aqueduct & Botanical Glasshouse | both | FAIL | 6/6 | 26 | 72 | 16 | 29.8 | 117.1 |

![The Terraced Aqueduct & Botanical Glasshouse](voxel/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/terraced-aqueduct-glasshouse.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/terraced-aqueduct-glasshouse.scene.html) · [local scene html](voxel/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/terraced-aqueduct-glasshouse.scene.html) · [turntable / storyboard](voxel/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/terraced-aqueduct-glasshouse.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene terraced-aqueduct-glasshouse --open`

### checks

| check | result |
|---|---|
| voxel-terraced-aqueduct | FAIL: 0/2 voxel 'terraced-aqueduct-glasshouse' clean, 2/2 rendered (117.1 tok/s); z-fighting worst=16px, coplanar=72, dup_voxels=26; failed: direct: duplicate/overlapping voxels (26 > 0), coplanar z-fighting face pairs (66 = 66 same-normal + 0 doubleside-opposing > 0), repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: TypeError: THREE.HemmiLight is not a constructor; at buildLighting (v); thinking: coplanar z-fighting face pairs (72 = 72 same-normal + 0 doubleside-opposing > 0), repaired on attempt 2/2 (attempt 1: finish=length) |

## 2027-01-02 03:06: run `20270102-030649-torchlight-depths`

Plan torchlight-depths, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense4bpw-Pruned`.

Serving: engine_commit `f98a6d356e`; binary_sha256 `53f25c279cdf01090f5c544b7ef2eb6676392730775b6ff4f02bd884a51a37a6`; chip `Apple M5 Ultra; 549755813888`

### 3d game benchmarks

| game | category | mode | status | themes | live fps | hero dist | handover | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---|---:|---:|
| Torchlight Depths: Self-Playing 3D Isometric Dungeon | 3D Isometric Action Game (Three.js) | both | FAIL | 8/8 | 60.2 | 3.7 | OK | 2.8 | 145.1 |

![Torchlight Depths: Self-Playing 3D Isometric Dungeon](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/torchlight-depths.hero.png)

Artifacts: [play live game](https://recipes.c21r.com/demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/torchlight-depths.scene.html) · [local game html](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/torchlight-depths.scene.html) · [8-frame gameplay storyboard](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/torchlight-depths.turntable.png).

Prompt credit: [@loktar00](https://x.com/loktar00/status/2135188103421657434)

Run yourself: `python3 -m harness run <target> --plan torchlight-depths --no-restart`

### checks

| check | result |
|---|---|
| demo-torchlight-depths | FAIL: 0/2 gpu-demo 'torchlight-depths' clean, 2/2 rendered (145.1 tok/s); game live fps=60.2, hero_dist=3.68, motion=3.8; failed: direct: repaired on attempt 2/2 (attempt 1: JS exception: TypeError: THREE.Hemlight is not a constructor; at demo-torchlight-depths.direct.scene.html:224:12; at demo-torchlight-d); thinking: repaired on attempt 3/3 (attempt 1: finish=length) |

## 2027-01-02 01:59: run `20270102-015903-demo-suite`

Plan demo-suite, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense4bpw-Pruned`.

Serving: engine_commit `f98a6d356e`; binary_sha256 `53f25c279cdf01090f5c544b7ef2eb6676392730775b6ff4f02bd884a51a37a6`; chip `Apple M5 Ultra; 549755813888`

### gpu demos

| demo | category | mode | status | themes | shader errors | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---:|
| Event Horizon: Relativistic Black Hole | Relativistic Raytracing | both | PASS | 6/6 | 0 | 16.4 | 76.5 |
| Aurelia: Infinite Fractal Cathedral | SDF Fractal Raymarching | both | FAIL | 6/6 | 0 | 7.8 | 82.9 |
| Aether Drift: 100K GPU Curl-Noise Particles | GPGPU Particle Simulation | both | FAIL | 6/6 | 0 | 13.6 | 119.7 |
| Mercuria '94: Liquid Chrome & Prismatic Glass | PBR Raytraced Reflections & Dispersion | both | FAIL | 6/6 | 0 | 53.1 | 119.3 |
| Chroma Fluid: GPU Navier-Stokes & Cymatics | GPU PDE Fluid Dynamics | both | FAIL | 6/6 | 0 | 6.2 | 88.9 |

![Event Horizon: Relativistic Black Hole](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/black-hole-lensing.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/black-hole-lensing.scene.html) · [local demo html](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/black-hole-lensing.scene.html) · [8-frame storyboard](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/black-hole-lensing.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene black-hole-lensing --open`

![Aurelia: Infinite Fractal Cathedral](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/fractal-golden-cathedral.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/fractal-golden-cathedral.scene.html) · [local demo html](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/fractal-golden-cathedral.scene.html) · [8-frame storyboard](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/fractal-golden-cathedral.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene fractal-golden-cathedral --open`

![Aether Drift: 100K GPU Curl-Noise Particles](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/gpu-curl-particles.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/gpu-curl-particles.scene.html) · [local demo html](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/gpu-curl-particles.scene.html) · [8-frame storyboard](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/gpu-curl-particles.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene gpu-curl-particles --open`

![Mercuria '94: Liquid Chrome & Prismatic Glass](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/chrome-glass-kinetics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/chrome-glass-kinetics.scene.html) · [local demo html](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/chrome-glass-kinetics.scene.html) · [8-frame storyboard](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/chrome-glass-kinetics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene chrome-glass-kinetics --open`

![Chroma Fluid: GPU Navier-Stokes & Cymatics](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/navier-stokes-cymatics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/navier-stokes-cymatics.scene.html) · [local demo html](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/navier-stokes-cymatics.scene.html) · [8-frame storyboard](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/navier-stokes-cymatics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene navier-stokes-cymatics --open`

### checks

| check | result |
|---|---|
| demo-black-hole-lensing | pass: 2/2 gpu-demo 'black-hole-lensing' clean, 2/2 rendered (76.5 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0 |
| demo-fractal-golden-cathedral | FAIL: 0/2 gpu-demo 'fractal-golden-cathedral' clean, 2/2 rendered (82.9 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: demo timeline did not animate (min_orbit_delta=0.0); thinking: repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: SyntaxError: Unexpected token ')')) |
| demo-gpu-curl-particles | FAIL: 1/2 gpu-demo 'gpu-curl-particles' clean, 2/2 rendered (119.7 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: repaired on attempt 2/2 (attempt 1: console error: FBO incomplete: 0x8cd6) |
| demo-chrome-glass-kinetics | FAIL: 1/2 gpu-demo 'chrome-glass-kinetics' clean, 2/2 rendered (119.3 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: Shader compile failed: ERROR: Recursive function call in the foll) |
| demo-navier-stokes-cymatics | FAIL: 1/2 gpu-demo 'navier-stokes-cymatics' clean, 2/2 rendered (88.9 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: thinking: repaired on attempt 2/2 (attempt 1: JS exception: TypeError: Cannot read properties of null (reading 'program'); at step (demo-navier-stokes-cymatics.thinking.scene.html:919) |

## 2027-01-02 01:50: run `20270102-015008-logic`

Plan logic, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense4bpw-Pruned`.

Serving: engine_commit `f98a6d356e`; binary_sha256 `53f25c279cdf01090f5c544b7ef2eb6676392730775b6ff4f02bd884a51a37a6`; chip `Apple M5 Ultra; 549755813888`

### suite

| check | passed |
|---|---:|
| mmlu | 50/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 80.8 | 16384 | 481.4 | 0.0 | 5.96 | river-capacity |
| thinking on | 10/10 (100.0%) | 79.7 | 50176 | 512.1 | 1345.4 | 6.42 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 25.0 | 23.5 | 0.94 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 90.0 | 50.5 | 1.78x | 4/4 | 3.30 tok/rnd (37%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: river-capacity); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1345 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 50/57 (87.7%, 57 subj x 1); 0 errors, 1 cut, 62.9 tok/s (127s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 84.3 tok/s (152s) |
| prefill | pass: 4378 tokens 1584.5 tok/s (2.763 s), 17501 tokens 1838.0 tok/s (9.522 s), 35015 tokens 1894.9 tok/s (18.479 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21123 tokens; turn1 11681 tok @ 1526.9 tok/s (7.65s), warm cache 88.6% (avg ttft 1.67s), 16.7 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 25.0 tok/s |
| speculative | pass: drafted 90.0 vs plain 50.5 tok/s (1.78x); greedy parity 4/4 exact; engine 3.30 tok/rnd, 37% accept, 36.7 ms/rnd |

## 2027-01-01 23:40: run `20270101-234020-voxel-demo94`

Plan voxel-demo94, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense4bpw-Pruned`.

Serving: engine_commit `b897df64b2`; binary_sha256 `70bc3d72273871e9506832d447954781056daccce71c123b810dfc7cb5f219a0`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense4bpw-Pr`; chip `Apple M5 Ultra; 549755813888`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Second Voxelity '94 (90s Voxel Demoscene) | both | FAIL | 6/6 | 0 | 0 | 0 | 17.7 | 133.1 |

![Second Voxelity '94 (90s Voxel Demoscene)](voxel/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/second-voxelity-94.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/second-voxelity-94.scene.html) · [local scene html](voxel/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/second-voxelity-94.scene.html) · [turntable / storyboard](voxel/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/second-voxelity-94.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene second-voxelity-94 --open`

### checks

| check | result |
|---|---|
| voxel-second-voxelity-94 | FAIL: 0/2 voxel 'second-voxelity-94' clean, 2/2 rendered (133.1 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: repaired on attempt 3/3 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: Shader compile failed: ERROR: 0:227: 'fbm' : no matching overload); thinking: repaired on attempt 2/2 (attempt 1: missing 3D orbital rotation or timeline choreography logic) |

## 2027-01-01 23:24: run `20270101-232419-voxel-coral`

Plan voxel-coral, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense4bpw-Pruned`.

Serving: engine_commit `b897df64b2`; binary_sha256 `70bc3d72273871e9506832d447954781056daccce71c123b810dfc7cb5f219a0`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense4bpw-Pr`; chip `Apple M5 Ultra; 549755813888`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Sunken Coral Metro Station | both | FAIL | 6/6 | 42 | 61 | 55 | 35.0 | 84.2 |

![The Sunken Coral Metro Station](voxel/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/sunken-coral-metro.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/sunken-coral-metro.scene.html) · [local scene html](voxel/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/sunken-coral-metro.scene.html) · [turntable / storyboard](voxel/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/sunken-coral-metro.turntable.png) · [z-fighting heatmap](voxel/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/sunken-coral-metro.zfight-heatmap.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene sunken-coral-metro --open`

### checks

| check | result |
|---|---|
| voxel-sunken-coral-metro | FAIL: 0/2 voxel 'sunken-coral-metro' clean, 2/2 rendered (84.2 tok/s); z-fighting worst=55px, coplanar=61, dup_voxels=42; failed: direct: repetition loop in content, duplicate/overlapping voxels (2 > 0), coplanar z-fighting face pairs (16 = 16 same-normal + 0 doubleside-opposing > 0), repaired on attempt 2/3 (attempt 1: missing 3D voxel/mesh geometry or WebGL shader renderer); thinking: duplicate/overlapping voxels (42 > 0), coplanar z-fighting face pairs (61 = 61 same-normal + 0 doubleside-opposing > 0), visual z-fighting detected during 3D rotation (worst angle 55 px across 5 patches, threshold 32 px) |

## 2027-01-01 23:08: run `20270101-230813-voxel-aqueduct`

Plan voxel-aqueduct, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense4bpw-Pruned`.

Serving: engine_commit `b897df64b2`; binary_sha256 `70bc3d72273871e9506832d447954781056daccce71c123b810dfc7cb5f219a0`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense4bpw-Pr`; chip `Apple M5 Ultra; 549755813888`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Terraced Aqueduct & Botanical Glasshouse | both | FAIL | 6/6 | 1 | 56 | 0 | 26.2 | 127.4 |

![The Terraced Aqueduct & Botanical Glasshouse](voxel/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/terraced-aqueduct-glasshouse.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/terraced-aqueduct-glasshouse.scene.html) · [local scene html](voxel/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/terraced-aqueduct-glasshouse.scene.html) · [turntable / storyboard](voxel/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/terraced-aqueduct-glasshouse.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene terraced-aqueduct-glasshouse --open`

### checks

| check | result |
|---|---|
| voxel-terraced-aqueduct | FAIL: 0/2 voxel 'terraced-aqueduct-glasshouse' clean, 2/2 rendered (127.4 tok/s); z-fighting worst=0px, coplanar=56, dup_voxels=1; failed: direct: duplicate/overlapping voxels (1 > 0), coplanar z-fighting face pairs (56 = 56 same-normal + 0 doubleside-opposing > 0), repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: TypeError: THREE.Hemlight is not a constructor; at voxel-terraced-aqu); thinking: duplicate/overlapping voxels (1 > 0), coplanar z-fighting face pairs (29 = 29 same-normal + 0 doubleside-opposing > 0) |

## 2027-01-01 22:46: run `20270101-224624-torchlight-depths`

Plan torchlight-depths, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense4bpw-Pruned`.

Serving: engine_commit `b897df64b2`; binary_sha256 `70bc3d72273871e9506832d447954781056daccce71c123b810dfc7cb5f219a0`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense4bpw-Pr`; chip `Apple M5 Ultra; 549755813888`

### 3d game benchmarks

| game | category | mode | status | themes | live fps | hero dist | handover | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---|---:|---:|
| Torchlight Depths: Self-Playing 3D Isometric Dungeon | 3D Isometric Action Game (Three.js) | both | FAIL | 8/8 | 55.0 | 34.7 | OK | 12.6 | 122.1 |

![Torchlight Depths: Self-Playing 3D Isometric Dungeon](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/torchlight-depths.hero.png)

Artifacts: [play live game](https://recipes.c21r.com/demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/torchlight-depths.scene.html) · [local game html](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/torchlight-depths.scene.html) · [8-frame gameplay storyboard](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/torchlight-depths.turntable.png).

Prompt credit: [@loktar00](https://x.com/loktar00/status/2135188103421657434)

Run yourself: `python3 -m harness run <target> --plan torchlight-depths --no-restart`

### checks

| check | result |
|---|---|
| demo-torchlight-depths | FAIL: 1/2 gpu-demo 'torchlight-depths' clean, 2/2 rendered (122.1 tok/s); game live fps=58.1, hero_dist=50.13, motion=12.6; failed: direct: repaired on attempt 2/2 (attempt 1: game did not render a WebGL canvas within 30s (exceptions: SyntaxError: Invalid or unexpected token)) |

## 2027-01-01 21:42: run `20270101-214251-demo-suite`

Plan demo-suite, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense4bpw-Pruned`.

Serving: engine_commit `b897df64b2`; binary_sha256 `70bc3d72273871e9506832d447954781056daccce71c123b810dfc7cb5f219a0`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense4bpw-Pr`; chip `Apple M5 Ultra; 549755813888`

### gpu demos

| demo | category | mode | status | themes | shader errors | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---:|
| Event Horizon: Relativistic Black Hole | Relativistic Raytracing | both | PASS | 6/6 | 0 | 21.3 | 79.5 |
| Aurelia: Infinite Fractal Cathedral | SDF Fractal Raymarching | both | FAIL | 6/6 | 0 | 26.9 | 93.7 |
| Aether Drift: 100K GPU Curl-Noise Particles | GPGPU Particle Simulation | both | FAIL | 6/6 | 0 | 5.7 | 83.6 |
| Mercuria '94: Liquid Chrome & Prismatic Glass | PBR Raytraced Reflections & Dispersion | both | FAIL | 6/6 | 0 | 47.3 | 131.5 |
| Chroma Fluid: GPU Navier-Stokes & Cymatics | GPU PDE Fluid Dynamics | both | FAIL | 6/6 | 0 | 3.9 | 132.8 |

![Event Horizon: Relativistic Black Hole](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/black-hole-lensing.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/black-hole-lensing.scene.html) · [local demo html](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/black-hole-lensing.scene.html) · [8-frame storyboard](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/black-hole-lensing.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene black-hole-lensing --open`

![Aurelia: Infinite Fractal Cathedral](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/fractal-golden-cathedral.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/fractal-golden-cathedral.scene.html) · [local demo html](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/fractal-golden-cathedral.scene.html) · [8-frame storyboard](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/fractal-golden-cathedral.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene fractal-golden-cathedral --open`

![Aether Drift: 100K GPU Curl-Noise Particles](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/gpu-curl-particles.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/gpu-curl-particles.scene.html) · [local demo html](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/gpu-curl-particles.scene.html) · [8-frame storyboard](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/gpu-curl-particles.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene gpu-curl-particles --open`

![Mercuria '94: Liquid Chrome & Prismatic Glass](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/chrome-glass-kinetics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/chrome-glass-kinetics.scene.html) · [local demo html](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/chrome-glass-kinetics.scene.html) · [8-frame storyboard](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/chrome-glass-kinetics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene chrome-glass-kinetics --open`

![Chroma Fluid: GPU Navier-Stokes & Cymatics](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/navier-stokes-cymatics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/navier-stokes-cymatics.scene.html) · [local demo html](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/navier-stokes-cymatics.scene.html) · [8-frame storyboard](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/navier-stokes-cymatics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene navier-stokes-cymatics --open`

### checks

| check | result |
|---|---|
| demo-black-hole-lensing | pass: 2/2 gpu-demo 'black-hole-lensing' clean, 2/2 rendered (79.5 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0 |
| demo-fractal-golden-cathedral | FAIL: 0/2 gpu-demo 'fractal-golden-cathedral' clean, 2/2 rendered (93.7 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: demo timeline did not animate (min_orbit_delta=0.0); thinking: repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: SyntaxError: Unexpected identifier 'console')) |
| demo-gpu-curl-particles | FAIL: 1/2 gpu-demo 'gpu-curl-particles' clean, 2/2 rendered (83.6 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: console error: FBO incomplete: 0x8cd6, demo timeline did not animate (min_orbit_delta=0.4) |
| demo-chrome-glass-kinetics | FAIL: 1/2 gpu-demo 'chrome-glass-kinetics' clean, 2/2 rendered (131.5 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: Shader compile failed: ERROR: 0:244: 'sdBox' : no matching overlo) |
| demo-navier-stokes-cymatics | FAIL: 1/2 gpu-demo 'navier-stokes-cymatics' clean, 2/2 rendered (132.8 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: demo timeline did not animate (min_orbit_delta=0.43), repaired on attempt 2/2 (attempt 1: JS exception: ReferenceError: TAU is not defined; at currentModeA (demo-navier-stokes-cymatics.direct.scene.html:1024:50); at stepSimu) |

## 2027-01-01 21:23: run `20270101-212348-logic`

Plan logic, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense4bpw-Pruned`.

Serving: engine_commit `b897df64b2`; binary_sha256 `70bc3d72273871e9506832d447954781056daccce71c123b810dfc7cb5f219a0`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense4bpw-Pr`; chip `Apple M5 Ultra; 549755813888`

### suite

| check | passed |
|---|---:|
| mmlu | 50/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 80.7 | 16384 | 481.4 | 0.0 | 5.96 | river-capacity |
| thinking on | 10/10 (100.0%) | 80.0 | 50176 | 512.1 | 1345.4 | 6.4 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 24.3 | 23.5 | 0.97 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 84.9 | 49.2 | 1.73x | 4/4 | 3.30 tok/rnd (37%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: river-capacity); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1345 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 50/57 (87.7%, 57 subj x 1); 0 errors, 1 cut, 62.3 tok/s (128s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 83.3 tok/s (154s) |
| prefill | pass: 4423 tokens 1566.2 tok/s (2.824 s), 17546 tokens 1786.2 tok/s (9.823 s), 34947 tokens 1817.3 tok/s (19.23 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21175 tokens; turn1 11733 tok @ 1486.3 tok/s (7.894s), warm cache 88.5% (avg ttft 1.67s), 17.0 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 24.3 tok/s |
| speculative | pass: drafted 84.9 vs plain 49.2 tok/s (1.73x); greedy parity 4/4 exact; engine 3.30 tok/rnd, 37% accept, 38.9 ms/rnd |

## 2027-01-01 16:52: run `20270101-165255-voxel-demo94`

Plan voxel-demo94, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense4bpw-Pruned`.

Serving: engine_commit `bf8385c215`; binary_sha256 `5d20eef6eb10774091e56f85d86aecc1a49a5f12c2227523dd7388e217786d60`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense4bpw-Pr`; chip `Apple M5 Ultra; 549755813888`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Second Voxelity '94 (90s Voxel Demoscene) | both | FAIL | 6/6 | 0 | 0 | 0 | 15.2 | 75.3 |

![Second Voxelity '94 (90s Voxel Demoscene)](voxel/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/second-voxelity-94.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/second-voxelity-94.scene.html) · [local scene html](voxel/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/second-voxelity-94.scene.html) · [turntable / storyboard](voxel/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/second-voxelity-94.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene second-voxelity-94 --open`

### checks

| check | result |
|---|---|
| voxel-second-voxelity-94 | FAIL: 1/2 voxel 'second-voxelity-94' clean, 2/2 rendered (75.3 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: console error: Shader compile error: ERROR: 0:207: 'fbm' : no matching overloaded function found; 1: #version 300 es; 2: precision highp float;; 3: precision highp int;; 4:; 5: in vec2 vUv;; 6: layout(location=0) out vec4 outColor;; 7: layout(location=1) out, demo timeline did not animate (min_orbit_delta=0.0) |

## 2027-01-01 16:37: run `20270101-163737-voxel-coral`

Plan voxel-coral, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense4bpw-Pruned`.

Serving: engine_commit `bf8385c215`; binary_sha256 `5d20eef6eb10774091e56f85d86aecc1a49a5f12c2227523dd7388e217786d60`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense4bpw-Pr`; chip `Apple M5 Ultra; 549755813888`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Sunken Coral Metro Station | both | FAIL | 6/6 | 1031 | 1037 | 15 | 33.3 | 128.6 |

![The Sunken Coral Metro Station](voxel/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/sunken-coral-metro.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/sunken-coral-metro.scene.html) · [local scene html](voxel/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/sunken-coral-metro.scene.html) · [turntable / storyboard](voxel/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/sunken-coral-metro.turntable.png) · [z-fighting heatmap](voxel/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/sunken-coral-metro.zfight-heatmap.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene sunken-coral-metro --open`

### checks

| check | result |
|---|---|
| voxel-sunken-coral-metro | FAIL: 0/2 voxel 'sunken-coral-metro' clean, 2/2 rendered (128.6 tok/s); z-fighting worst=15px, coplanar=1037, dup_voxels=1031; failed: direct: repaired on attempt 3/3 (attempt 1: missing 3D voxel/mesh geometry or WebGL shader renderer); thinking: duplicate/overlapping voxels (1031 > 0), coplanar z-fighting face pairs (1037 = 1037 same-normal + 0 doubleside-opposing > 0) |

## 2027-01-01 16:18: run `20270101-161813-voxel-aqueduct`

Plan voxel-aqueduct, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense4bpw-Pruned`.

Serving: engine_commit `bf8385c215`; binary_sha256 `5d20eef6eb10774091e56f85d86aecc1a49a5f12c2227523dd7388e217786d60`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense4bpw-Pr`; chip `Apple M5 Ultra; 549755813888`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Terraced Aqueduct & Botanical Glasshouse | both | FAIL | 6/6 | 91 | 253 | 431 | 20.6 | 133.8 |

![The Terraced Aqueduct & Botanical Glasshouse](voxel/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/terraced-aqueduct-glasshouse.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/terraced-aqueduct-glasshouse.scene.html) · [local scene html](voxel/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/terraced-aqueduct-glasshouse.scene.html) · [turntable / storyboard](voxel/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/terraced-aqueduct-glasshouse.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene terraced-aqueduct-glasshouse --open`

### checks

| check | result |
|---|---|
| voxel-terraced-aqueduct | FAIL: 0/2 voxel 'terraced-aqueduct-glasshouse' clean, 2/2 rendered (133.8 tok/s); z-fighting worst=431px, coplanar=253, dup_voxels=91; failed: direct: duplicate/overlapping voxels (25 > 0), coplanar z-fighting face pairs (95 = 95 same-normal + 0 doubleside-opposing > 0), repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: SyntaxError: Invalid or unexpected token)); thinking: duplicate/overlapping voxels (91 > 0), coplanar z-fighting face pairs (253 = 253 same-normal + 0 doubleside-opposing > 0), visual z-fighting detected during 3D rotation (worst angle 431 px across 48 patches, threshold 32 px), repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: TypeError: THREE.HemosphericLight is not a constructor; at setupLight) |

## 2027-01-01 15:57: run `20270101-155736-torchlight-depths`

Plan torchlight-depths, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense4bpw-Pruned`.

Serving: engine_commit `bf8385c215`; binary_sha256 `5d20eef6eb10774091e56f85d86aecc1a49a5f12c2227523dd7388e217786d60`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense4bpw-Pr`; chip `Apple M5 Ultra; 549755813888`

### 3d game benchmarks

| game | category | mode | status | themes | live fps | hero dist | handover | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---|---:|---:|
| Torchlight Depths: Self-Playing 3D Isometric Dungeon | 3D Isometric Action Game (Three.js) | both | FAIL | 8/8 | 57.9 | 3.1 | OK | 12.9 | 123.2 |

![Torchlight Depths: Self-Playing 3D Isometric Dungeon](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/torchlight-depths.hero.png)

Artifacts: [play live game](https://recipes.c21r.com/demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/torchlight-depths.scene.html) · [local game html](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/torchlight-depths.scene.html) · [8-frame gameplay storyboard](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/torchlight-depths.turntable.png).

Prompt credit: [@loktar00](https://x.com/loktar00/status/2135188103421657434)

Run yourself: `python3 -m harness run <target> --plan torchlight-depths --no-restart`

### checks

| check | result |
|---|---|
| demo-torchlight-depths | FAIL: 1/2 gpu-demo 'torchlight-depths' clean, 2/2 rendered (123.2 tok/s); game live fps=60.2, hero_dist=8.42, motion=12.9; failed: direct: repaired on attempt 2/2 (attempt 1: JS exception: TypeError: THREE.Hemlight is not a constructor; at demo-torchlight-depths.direct.scene.html:177:12) |

## 2027-01-01 14:47: run `20270101-144734-demo-suite`

Plan demo-suite, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense4bpw-Pruned`.

Serving: engine_commit `bf8385c215`; binary_sha256 `5d20eef6eb10774091e56f85d86aecc1a49a5f12c2227523dd7388e217786d60`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense4bpw-Pr`; chip `Apple M5 Ultra; 549755813888`

### gpu demos

| demo | category | mode | status | themes | shader errors | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---:|
| Event Horizon: Relativistic Black Hole | Relativistic Raytracing | both | PASS | 6/6 | 0 | 6.8 | 78.9 |
| Aurelia: Infinite Fractal Cathedral | SDF Fractal Raymarching | both | FAIL | 6/6 | 0 | 36.3 | 139.7 |
| Aether Drift: 100K GPU Curl-Noise Particles | GPGPU Particle Simulation | both | FAIL | 6/6 | 0 | 4.3 | 142.2 |
| Mercuria '94: Liquid Chrome & Prismatic Glass | PBR Raytraced Reflections & Dispersion | both | PASS | 6/6 | 0 | 33.7 | 86.9 |
| Chroma Fluid: GPU Navier-Stokes & Cymatics | GPU PDE Fluid Dynamics | both | FAIL | 6/6 | 0 | 4.7 | 123.5 |

![Event Horizon: Relativistic Black Hole](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/black-hole-lensing.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/black-hole-lensing.scene.html) · [local demo html](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/black-hole-lensing.scene.html) · [8-frame storyboard](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/black-hole-lensing.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene black-hole-lensing --open`

![Aurelia: Infinite Fractal Cathedral](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/fractal-golden-cathedral.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/fractal-golden-cathedral.scene.html) · [local demo html](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/fractal-golden-cathedral.scene.html) · [8-frame storyboard](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/fractal-golden-cathedral.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene fractal-golden-cathedral --open`

![Aether Drift: 100K GPU Curl-Noise Particles](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/gpu-curl-particles.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/gpu-curl-particles.scene.html) · [local demo html](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/gpu-curl-particles.scene.html) · [8-frame storyboard](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/gpu-curl-particles.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene gpu-curl-particles --open`

![Mercuria '94: Liquid Chrome & Prismatic Glass](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/chrome-glass-kinetics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/chrome-glass-kinetics.scene.html) · [local demo html](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/chrome-glass-kinetics.scene.html) · [8-frame storyboard](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/chrome-glass-kinetics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene chrome-glass-kinetics --open`

![Chroma Fluid: GPU Navier-Stokes & Cymatics](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/navier-stokes-cymatics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/navier-stokes-cymatics.scene.html) · [local demo html](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/navier-stokes-cymatics.scene.html) · [8-frame storyboard](demos/nemochonk-flash-422b-exl3-3p5bpw-dense4bpw-pruned-m5/navier-stokes-cymatics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene navier-stokes-cymatics --open`

### checks

| check | result |
|---|---|
| demo-black-hole-lensing | pass: 2/2 gpu-demo 'black-hole-lensing' clean, 2/2 rendered (78.9 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0 |
| demo-fractal-golden-cathedral | FAIL: 0/2 gpu-demo 'fractal-golden-cathedral' clean, 2/2 rendered (139.7 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: demo timeline did not animate (min_orbit_delta=0.0), repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: shader compile failed; at compile (demo-fractal-golden-cathedr); thinking: repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: SyntaxError: Unexpected token ')')) |
| demo-gpu-curl-particles | FAIL: 0/2 gpu-demo 'gpu-curl-particles' clean, 2/2 rendered (142.2 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: repaired on attempt 2/2 (attempt 1: console error: FBO incomplete: 0x8cd6); thinking: repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (console: Shader compile error: ERROR: 0:7: 'sampler3D' : No precision specified; #ve) |
| demo-chrome-glass-kinetics | pass: 2/2 gpu-demo 'chrome-glass-kinetics' clean, 2/2 rendered (86.9 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0 |
| demo-navier-stokes-cymatics | FAIL: 0/2 gpu-demo 'navier-stokes-cymatics' clean, 2/2 rendered (123.5 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (console: Shader compile error:; ERROR: 0:167: 'r' : undeclared identifier; --- source); thinking: demo timeline did not animate (min_orbit_delta=0.76) |

## 2027-01-01 12:16: run `20270101-121611-logic`

Plan logic, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense4bpw-Pruned`.

Serving: engine_commit `bf8385c215`; binary_sha256 `5d20eef6eb10774091e56f85d86aecc1a49a5f12c2227523dd7388e217786d60`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense4bpw-Pr`; chip `Apple M5 Ultra; 549755813888`

### suite

| check | passed |
|---|---:|
| mmlu | 50/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 81.5 | 16384 | 485.4 | 0.0 | 5.95 | river-capacity |
| thinking on | 10/10 (100.0%) | 80.1 | 50176 | 512.1 | 1345.4 | 6.39 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 25.1 | 23.5 | 0.94 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 89.8 | 50.5 | 1.78x | 4/4 | 3.30 tok/rnd (37%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: river-capacity); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1345 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 50/57 (87.7%, 57 subj x 1); 0 errors, 1 cut, 65.3 tok/s (122s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 84.2 tok/s (152s) |
| prefill | pass: 4383 tokens 1612.6 tok/s (2.718 s), 17561 tokens 1847.7 tok/s (9.504 s), 34955 tokens 1913.4 tok/s (18.269 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21166 tokens; turn1 11722 tok @ 1596.8 tok/s (7.341s), warm cache 88.6% (avg ttft 1.65s), 16.4 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 25.1 tok/s |
| speculative | pass: drafted 89.8 vs plain 50.5 tok/s (1.78x); greedy parity 4/4 exact; engine 3.30 tok/rnd, 37% accept, 36.8 ms/rnd |

## 2027-01-01 00:46: run `20270101-004653-logic`

Plan logic, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense4bpw-Pruned`.

Serving: engine_commit `b7793a5926`; binary_sha256 `30890ff68cac26e0e73fa42a10c66138188f73877f2301f1e19415c8482fc549`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-3.5bpw-dense4bpw-Pr`; chip `Apple M5 Ultra; 549755813888`

### suite

| check | passed |
|---|---:|
| mmlu | 51/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 76.0 | 16384 | 603.3 | 0.0 | 7.93 | - |
| thinking on | 10/10 (100.0%) | 74.5 | 50176 | 508.8 | 1311.9 | 6.83 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 28.0 | 29.0 | 1.04 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 81.0 | 50.2 | 1.61x | 4/4 |  |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1311 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 51/57 (89.5%, 57 subj x 1); 0 errors, 0 cut, 58.3 tok/s (136s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 76.7 tok/s (171s) |
| prefill | pass: 4400 tokens 1657.3 tok/s (2.655 s), 17552 tokens 1776.5 tok/s (9.88 s), 34965 tokens 1803.5 tok/s (19.387 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21155 tokens; turn1 11713 tok @ 1421.7 tok/s (8.239s), warm cache 88.6% (avg ttft 1.84s), 18.3 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 28.0 tok/s |
| speculative | pass: drafted 81.0 vs plain 50.2 tok/s (1.61x); greedy parity 4/4 exact |

