# Qwen3.8-Flash-Next Official (EXL3 4.0 bpw v3) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `qwen38-flashnext-exl3-4bpw-v3-m5-ultra-512`: BobClawblaw/Qwen3.8-Flash-Next-EXL3-4bpw (rev 7dc4d30c96e1, EXL3 4.00 bpw v3 mul1 routed experts + verbatim BF16 backbone/MTP/vision + disk-mapped FP8 PLE) + incoai/Qwen3.8-Flash-Next-DFlash2, TensorFold native Metal 4 NAX (origin/main 7089c04f9d + feat/qwen38-exl3-metal4-main f6564d4f70, Q8 backbone, fused m8 EXL3, vision, PDF, 1M context, 64 GiB prompt cache, 1 stream) on one 512 GB Apple M5 Ultra. Engine: TensorFold native, Metal 4 NAX (main 7089c04f9d + Qwen3.8 Flash-Next Metal 4 NAX + Q8 backbone + DFlash2). Weights: EXL3 4.0bpw. Recipe: [github.com/cantkow/qwen38-flashnext-vision-m5-ultra](https://github.com/cantkow/qwen38-flashnext-vision-m5-ultra). Rendered from `stats/qwen38-flashnext-exl3-4bpw-v3-m5-ultra-512.json` (6 runs); aggregate tok/s, total (a stream).

## 2027-01-01 11:23: run `20270101-112336-voxel-demo94`

Plan voxel-demo94, done; served as `Qwen3.8-Flash-Next-EXL3-4bpw-v3`.

Serving: engine_commit `1dae9bc757`; binary_sha256 `84acafa8aa86006d22973c53af96420e7a67727c9dbaaaee3c0a3f5a414221d0`; served_model `{"object": "list", "data": [{"id": "Qwen3.8-Flash-Next-EXL3-4bpw-v3", "object": "model", "`; checkpoint `BobClawblaw/Qwen3.8-Flash-Next-EXL3-4bpw@7dc4d30c96e1 (EXL3 4.0 bpw v3 mul1 + BF16 backbon`; chip `Apple M5 Ultra; 549755813888; 471040`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Second Voxelity '94 (90s Voxel Demoscene) | both | FAIL | 6/6 | 0 | 0 | 0 | 4.0 | 187.1 |

![Second Voxelity '94 (90s Voxel Demoscene)](voxel/qwen38-flashnext-exl3-4bpw-v3-m5-ultra-512/second-voxelity-94.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/qwen38-flashnext-exl3-4bpw-v3-m5-ultra-512/second-voxelity-94.scene.html) · [local scene html](voxel/qwen38-flashnext-exl3-4bpw-v3-m5-ultra-512/second-voxelity-94.scene.html) · [turntable / storyboard](voxel/qwen38-flashnext-exl3-4bpw-v3-m5-ultra-512/second-voxelity-94.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene second-voxelity-94 --open`

### checks

| check | result |
|---|---|
| voxel-second-voxelity-94 | FAIL: 0/2 voxel 'second-voxelity-94' clean, 1/2 rendered (187.1 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: missing 3D orbital rotation or timeline choreography logic, scene did not expose window.__VOXEL_HARNESS within 30s, repaired on attempt 2/3 (attempt 1: finish=length); thinking: repaired on attempt 3/3 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: 0)) |

## 2027-01-01 11:17: run `20270101-111705-voxel-coral`

Plan voxel-coral, done; served as `Qwen3.8-Flash-Next-EXL3-4bpw-v3`.

Serving: engine_commit `1dae9bc757`; binary_sha256 `84acafa8aa86006d22973c53af96420e7a67727c9dbaaaee3c0a3f5a414221d0`; served_model `{"object": "list", "data": [{"id": "Qwen3.8-Flash-Next-EXL3-4bpw-v3", "object": "model", "`; checkpoint `BobClawblaw/Qwen3.8-Flash-Next-EXL3-4bpw@7dc4d30c96e1 (EXL3 4.0 bpw v3 mul1 + BF16 backbon`; chip `Apple M5 Ultra; 549755813888; 471040`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Sunken Coral Metro Station | both | FAIL | 6/6 | 1055 | 1057 | 163 | 44.8 | 115.2 |

![The Sunken Coral Metro Station](voxel/qwen38-flashnext-exl3-4bpw-v3-m5-ultra-512/sunken-coral-metro.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/qwen38-flashnext-exl3-4bpw-v3-m5-ultra-512/sunken-coral-metro.scene.html) · [local scene html](voxel/qwen38-flashnext-exl3-4bpw-v3-m5-ultra-512/sunken-coral-metro.scene.html) · [turntable / storyboard](voxel/qwen38-flashnext-exl3-4bpw-v3-m5-ultra-512/sunken-coral-metro.turntable.png) · [z-fighting heatmap](voxel/qwen38-flashnext-exl3-4bpw-v3-m5-ultra-512/sunken-coral-metro.zfight-heatmap.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene sunken-coral-metro --open`

### checks

| check | result |
|---|---|
| voxel-sunken-coral-metro | FAIL: 1/2 voxel 'sunken-coral-metro' clean, 2/2 rendered (115.2 tok/s); z-fighting worst=163px, coplanar=1057, dup_voxels=1055; failed: direct: duplicate/overlapping voxels (1055 > 0), coplanar z-fighting face pairs (1057 = 1057 same-normal + 0 doubleside-opposing > 0), visual z-fighting detected during 3D rotation (worst angle 163 px across 13 patches, threshold 32 px) |

## 2027-01-01 11:09: run `20270101-110945-voxel`

Plan voxel, done; served as `Qwen3.8-Flash-Next-EXL3-4bpw-v3`.

Serving: engine_commit `1dae9bc757`; binary_sha256 `84acafa8aa86006d22973c53af96420e7a67727c9dbaaaee3c0a3f5a414221d0`; served_model `{"object": "list", "data": [{"id": "Qwen3.8-Flash-Next-EXL3-4bpw-v3", "object": "model", "`; checkpoint `BobClawblaw/Qwen3.8-Flash-Next-EXL3-4bpw@7dc4d30c96e1 (EXL3 4.0 bpw v3 mul1 + BF16 backbon`; chip `Apple M5 Ultra; 549755813888; 471040`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Terraced Aqueduct & Botanical Glasshouse | both | FAIL | 6/6 | 1091 | 1240 | 243 | 19.8 | 196.3 |

![The Terraced Aqueduct & Botanical Glasshouse](voxel/qwen38-flashnext-exl3-4bpw-v3-m5-ultra-512/terraced-aqueduct-glasshouse.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/qwen38-flashnext-exl3-4bpw-v3-m5-ultra-512/terraced-aqueduct-glasshouse.scene.html) · [local scene html](voxel/qwen38-flashnext-exl3-4bpw-v3-m5-ultra-512/terraced-aqueduct-glasshouse.scene.html) · [turntable / storyboard](voxel/qwen38-flashnext-exl3-4bpw-v3-m5-ultra-512/terraced-aqueduct-glasshouse.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene terraced-aqueduct-glasshouse --open`

### checks

| check | result |
|---|---|
| voxel-terraced-aqueduct | FAIL: 0/2 voxel 'terraced-aqueduct-glasshouse' clean, 2/2 rendered (196.3 tok/s); z-fighting worst=243px, coplanar=1240, dup_voxels=1091; failed: direct: duplicate/overlapping voxels (1024 > 0), coplanar z-fighting face pairs (1088 = 1088 same-normal + 0 doubleside-opposing > 0); thinking: duplicate/overlapping voxels (1091 > 0), coplanar z-fighting face pairs (1240 = 1240 same-normal + 0 doubleside-opposing > 0), visual z-fighting detected during 3D rotation (worst angle 243 px across 18 patches, threshold 32 px), repaired on attempt 3/3 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: ReferenceError: Cannot access 'scene' before initialization; at voxel) |

## 2027-01-01 10:47: run `20270101-104716-torchlight-depths`

Plan torchlight-depths, done; served as `Qwen3.8-Flash-Next-EXL3-4bpw-v3`.

Serving: engine_commit `1dae9bc757`; binary_sha256 `84acafa8aa86006d22973c53af96420e7a67727c9dbaaaee3c0a3f5a414221d0`; served_model `{"object": "list", "data": [{"id": "Qwen3.8-Flash-Next-EXL3-4bpw-v3", "object": "model", "`; checkpoint `BobClawblaw/Qwen3.8-Flash-Next-EXL3-4bpw@7dc4d30c96e1 (EXL3 4.0 bpw v3 mul1 + BF16 backbon`; chip `Apple M5 Ultra; 549755813888; 471040`

### 3d game benchmarks

| game | category | mode | status | themes | live fps | hero dist | handover | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---|---:|---:|
| Torchlight Depths: Self-Playing 3D Isometric Dungeon | 3D Isometric Action Game (Three.js) | both | FAIL | 8/8 | 60.2 | 3.2 | OK | 4.5 | 189.9 |

![Torchlight Depths: Self-Playing 3D Isometric Dungeon](demos/qwen38-flashnext-exl3-4bpw-v3-m5-ultra-512/torchlight-depths.hero.png)

Artifacts: [play live game](https://recipes.c21r.com/demos/qwen38-flashnext-exl3-4bpw-v3-m5-ultra-512/torchlight-depths.scene.html) · [local game html](demos/qwen38-flashnext-exl3-4bpw-v3-m5-ultra-512/torchlight-depths.scene.html) · [8-frame gameplay storyboard](demos/qwen38-flashnext-exl3-4bpw-v3-m5-ultra-512/torchlight-depths.turntable.png).

Prompt credit: [@loktar00](https://x.com/loktar00/status/2135188103421657434)

Run yourself: `python3 -m harness run <target> --plan torchlight-depths --no-restart`

### checks

| check | result |
|---|---|
| demo-torchlight-depths | FAIL: 0/2 gpu-demo 'torchlight-depths' clean, 1/2 rendered (189.9 tok/s); game live fps=60.2, hero_dist=3.16, motion=4.5; failed: direct: repaired on attempt 3/3 (attempt 1: JS exception: ReferenceError: centers is not defined; at addDoorToLast (demo-torchlight-depths.direct.scene.html:411:112); at buildDun); thinking: game did not render a WebGL canvas within 30s (exceptions: SyntaxError: Unexpected token ',') |

## 2027-01-01 10:07: run `20270101-100748-demo-suite`

Plan demo-suite, done; served as `Qwen3.8-Flash-Next-EXL3-4bpw-v3`.

Serving: engine_commit `1dae9bc757`; binary_sha256 `84acafa8aa86006d22973c53af96420e7a67727c9dbaaaee3c0a3f5a414221d0`; served_model `{"object": "list", "data": [{"id": "Qwen3.8-Flash-Next-EXL3-4bpw-v3", "object": "model", "`; checkpoint `BobClawblaw/Qwen3.8-Flash-Next-EXL3-4bpw@7dc4d30c96e1 (EXL3 4.0 bpw v3 mul1 + BF16 backbon`; chip `Apple M5 Ultra; 549755813888; 471040`

### gpu demos

| demo | category | mode | status | themes | shader errors | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---:|
| Event Horizon: Relativistic Black Hole | Relativistic Raytracing | both | FAIL | 6/6 | 0 | 0.0 | 252.3 |
| Aurelia: Infinite Fractal Cathedral | SDF Fractal Raymarching | both | FAIL | 6/6 | 0 | 31.0 | 272.6 |
| Aether Drift: 100K GPU Curl-Noise Particles | GPGPU Particle Simulation | both | FAIL | 6/6 | 0 | 0.6 | 247.3 |
| Mercuria '94: Liquid Chrome & Prismatic Glass | PBR Raytraced Reflections & Dispersion | both | FAIL | 6/6 | 0 | 15.8 | 189.6 |
| Chroma Fluid: GPU Navier-Stokes & Cymatics | GPU PDE Fluid Dynamics | both | FAIL | 6/6 | 0 | 0.0 | 192.8 |

![Event Horizon: Relativistic Black Hole](demos/qwen38-flashnext-exl3-4bpw-v3-m5-ultra-512/black-hole-lensing.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/qwen38-flashnext-exl3-4bpw-v3-m5-ultra-512/black-hole-lensing.scene.html) · [local demo html](demos/qwen38-flashnext-exl3-4bpw-v3-m5-ultra-512/black-hole-lensing.scene.html) · [8-frame storyboard](demos/qwen38-flashnext-exl3-4bpw-v3-m5-ultra-512/black-hole-lensing.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene black-hole-lensing --open`

![Aurelia: Infinite Fractal Cathedral](demos/qwen38-flashnext-exl3-4bpw-v3-m5-ultra-512/fractal-golden-cathedral.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/qwen38-flashnext-exl3-4bpw-v3-m5-ultra-512/fractal-golden-cathedral.scene.html) · [local demo html](demos/qwen38-flashnext-exl3-4bpw-v3-m5-ultra-512/fractal-golden-cathedral.scene.html) · [8-frame storyboard](demos/qwen38-flashnext-exl3-4bpw-v3-m5-ultra-512/fractal-golden-cathedral.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene fractal-golden-cathedral --open`

![Aether Drift: 100K GPU Curl-Noise Particles](demos/qwen38-flashnext-exl3-4bpw-v3-m5-ultra-512/gpu-curl-particles.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/qwen38-flashnext-exl3-4bpw-v3-m5-ultra-512/gpu-curl-particles.scene.html) · [local demo html](demos/qwen38-flashnext-exl3-4bpw-v3-m5-ultra-512/gpu-curl-particles.scene.html) · [8-frame storyboard](demos/qwen38-flashnext-exl3-4bpw-v3-m5-ultra-512/gpu-curl-particles.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene gpu-curl-particles --open`

![Mercuria '94: Liquid Chrome & Prismatic Glass](demos/qwen38-flashnext-exl3-4bpw-v3-m5-ultra-512/chrome-glass-kinetics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/qwen38-flashnext-exl3-4bpw-v3-m5-ultra-512/chrome-glass-kinetics.scene.html) · [local demo html](demos/qwen38-flashnext-exl3-4bpw-v3-m5-ultra-512/chrome-glass-kinetics.scene.html) · [8-frame storyboard](demos/qwen38-flashnext-exl3-4bpw-v3-m5-ultra-512/chrome-glass-kinetics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene chrome-glass-kinetics --open`

![Chroma Fluid: GPU Navier-Stokes & Cymatics](demos/qwen38-flashnext-exl3-4bpw-v3-m5-ultra-512/navier-stokes-cymatics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/qwen38-flashnext-exl3-4bpw-v3-m5-ultra-512/navier-stokes-cymatics.scene.html) · [local demo html](demos/qwen38-flashnext-exl3-4bpw-v3-m5-ultra-512/navier-stokes-cymatics.scene.html) · [8-frame storyboard](demos/qwen38-flashnext-exl3-4bpw-v3-m5-ultra-512/navier-stokes-cymatics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene navier-stokes-cymatics --open`

### checks

| check | result |
|---|---|
| demo-black-hole-lensing | FAIL: 0/2 gpu-demo 'black-hole-lensing' clean, 2/2 rendered (252.3 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: demo timeline did not animate (min_orbit_delta=0.03), repaired on attempt 3/3 (attempt 1: JS exception: TypeError: Assignment to constant variable.; at lookAt (demo-black-hole-lensing.direct.scene.html:448:39); at computeCam); thinking: repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: ERROR: 0:7: 'float' : invalid method; ERROR: 0:7: '/' : wrong oper) |
| demo-fractal-golden-cathedral | FAIL: 0/2 gpu-demo 'fractal-golden-cathedral' clean, 2/2 rendered (272.6 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: repaired on attempt 3/3 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: ERROR: 0:66: 'sdTorus' : no matching overloaded function found; ER); thinking: repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: ERROR: 0:190: 'DUR' : undeclared identifier; #version 300 es; prec) |
| demo-gpu-curl-particles | FAIL: 0/2 gpu-demo 'gpu-curl-particles' clean, 2/2 rendered (247.3 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: demo timeline did not animate (min_orbit_delta=0.56), repaired on attempt 3/3 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (console: ERROR: 0:6: 'textureSize' : no matching overloaded function found; ERROR: 0:); thinking: repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: ERROR: 0:15: 'return' : function return is not matching type:; 1:) |
| demo-chrome-glass-kinetics | FAIL: 1/2 gpu-demo 'chrome-glass-kinetics' clean, 2/2 rendered (189.6 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: console error: ERROR: 0:27: 'return' : function return is not matching type:; ERROR: 0:101: 'blob' : no matching overloaded function found; ERROR: 0:375: 'uBloomTex' : undeclared identifier; ERROR: 0:375: 'texture' : no matching overloaded function found; ERR, demo timeline did not animate (min_orbit_delta=0.0), repaired on attempt 2/3 (attempt 1: JS exception: TypeError: Cannot set property clientWidth of #<Element> which has only a getter; at Object.setSize (demo-chrome-glass-kine) |
| demo-navier-stokes-cymatics | FAIL: 0/2 gpu-demo 'navier-stokes-cymatics' clean, 2/2 rendered (192.8 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: console error: ERROR: 0:46: 'DYE_MAX' : undeclared identifier; ERROR: 0:47: 'DYE_MAX' : undeclared identifier; ERROR: 0:48: 'DYE_MAX' : undeclared identifier; ERROR: 0:84: '*' : wrong operand types - no operation '*' exists that takes a left-hand operand of , demo timeline did not animate (min_orbit_delta=0.0), repaired on attempt 2/3 (attempt 1: JS exception: ReferenceError: hue2rgb is not defined; at updateChoreo (demo-navier-stokes-cymatics.direct.scene.html:549:13); at step ); thinking: demo timeline did not animate (min_orbit_delta=0.0) |

## 2027-01-01 05:02: run `20270101-050249-logic`

Plan logic, done; served as `Qwen3.8-Flash-Next-EXL3-4bpw-v3`.

Serving: engine_commit `f6564d4f70`; binary_sha256 `84acafa8aa86006d22973c53af96420e7a67727c9dbaaaee3c0a3f5a414221d0`; served_model `{"object": "list", "data": [{"id": "Qwen3.8-Flash-Next-EXL3-4bpw-v3", "object": "model", "`; checkpoint `BobClawblaw/Qwen3.8-Flash-Next-EXL3-4bpw@7dc4d30c96e1 (EXL3 4.0 bpw v3 mul1 + BF16 backbon`; chip `Apple M5 Ultra; 549755813888; 471040`

### suite

| check | passed |
|---|---:|
| mmlu | 51/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 145.6 | 16384 | 910.1 | 0.0 | 6.25 | - |
| thinking on | 10/10 (100.0%) | 123.7 | 50176 | 501.7 | 1314.5 | 4.05 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 60.7 | 40.7 | 0.67 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 142.1 | 74.4 | 1.91x | 4/4 | 3.41 tok/rnd (57%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1314 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 51/57 (89.5%, 57 subj x 1); 0 errors, 2 cut, 117.7 tok/s (214s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 143.8 tok/s (123s) |
| prefill | pass: 4395 tokens 2714.6 tok/s (1.619 s), 17549 tokens 2895.4 tok/s (6.061 s), 34961 tokens 2865.2 tok/s (12.202 s) |
| agentic-hermes | pass: right; 7 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 23736 tokens; turn1 13173 tok @ 2438.5 tok/s (5.402s), warm cache 90.2% (avg ttft 1.03s), 12.9 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 60.7 tok/s |
| speculative | pass: drafted 142.1 vs plain 74.4 tok/s (1.91x); greedy parity 4/4 exact; engine 3.41 tok/rnd, 57% accept, 24.0 ms/rnd |

