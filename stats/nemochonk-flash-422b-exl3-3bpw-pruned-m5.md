# Mistral 5 Flash (NemoChonk-422B-A24B EXL3 3bpw Pruned) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `nemochonk-flash-422b-exl3-3bpw-pruned-m5`: Mistral 5 Flash (NemoChonk-422B-A24B 3.0 bpw EXL3 dead-neuron-pruned 138.2 GiB, bit-exact Tree-MTP speculative decoding, Pixtral vision, xgrammar structured output, prompt caching, thinking_budget, --no-thinking default, 1M native context, 1 stream) on TensorFold native Metal 4 NAX (Apple M5 Ultra). Engine: TensorFold native, Metal 4 NAX (nemochonk EXL3 3bpw + dead-neuron-pruned MoE + lossless LBF11 BF16, Tree-MTP, Pixtral vision, Tekken v15). Recipe: [github.com/cantkow/NemoChonk-Flash-422B-A24B-EXL3-3bpw-Pruned](https://github.com/cantkow/NemoChonk-Flash-422B-A24B-EXL3-3bpw-Pruned). Rendered from `stats/nemochonk-flash-422b-exl3-3bpw-pruned-m5.json` (2 runs); aggregate tok/s, total (a stream).

## 2026-12-22 02:42: run `20261222-024254-demo`

Plan demo-suite, failed; served as `NemoChonk.2026.Flash.422BA24B.EXL3-3bpw-Pruned`.

### gpu demos

| demo | category | mode | status | themes | shader errors | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---:|
| Event Horizon: Relativistic Black Hole | Relativistic Raytracing | both | PASS | 6/6 | 0 | 16.0 | 76.3 |
| Aurelia: Infinite Fractal Cathedral | SDF Fractal Raymarching | both | FAIL | 6/6 | 0 | 24.8 | 76.4 |
| Aether Drift: 100K GPU Curl-Noise Particles | GPGPU Particle Simulation | both | FAIL | 6/6 | 0 | 9.8 | 71.6 |
| Mercuria '94: Liquid Chrome & Prismatic Glass | PBR Raytraced Reflections & Dispersion | both | FAIL | 6/6 | 0 | 0.0 | 114.3 |
| Chroma Fluid: GPU Navier-Stokes & Cymatics | GPU PDE Fluid Dynamics | both | PASS | 6/6 | 0 | 26.6 | 70.2 |

![Event Horizon: Relativistic Black Hole](demos/nemochonk-flash-422b-exl3-3bpw-pruned-m5/black-hole-lensing.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/nemochonk-flash-422b-exl3-3bpw-pruned-m5/black-hole-lensing.scene.html) · [local demo html](demos/nemochonk-flash-422b-exl3-3bpw-pruned-m5/black-hole-lensing.scene.html) · [8-frame storyboard](demos/nemochonk-flash-422b-exl3-3bpw-pruned-m5/black-hole-lensing.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene black-hole-lensing --open`

![Aurelia: Infinite Fractal Cathedral](demos/nemochonk-flash-422b-exl3-3bpw-pruned-m5/fractal-golden-cathedral.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/nemochonk-flash-422b-exl3-3bpw-pruned-m5/fractal-golden-cathedral.scene.html) · [local demo html](demos/nemochonk-flash-422b-exl3-3bpw-pruned-m5/fractal-golden-cathedral.scene.html) · [8-frame storyboard](demos/nemochonk-flash-422b-exl3-3bpw-pruned-m5/fractal-golden-cathedral.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene fractal-golden-cathedral --open`

![Aether Drift: 100K GPU Curl-Noise Particles](demos/nemochonk-flash-422b-exl3-3bpw-pruned-m5/gpu-curl-particles.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/nemochonk-flash-422b-exl3-3bpw-pruned-m5/gpu-curl-particles.scene.html) · [local demo html](demos/nemochonk-flash-422b-exl3-3bpw-pruned-m5/gpu-curl-particles.scene.html) · [8-frame storyboard](demos/nemochonk-flash-422b-exl3-3bpw-pruned-m5/gpu-curl-particles.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene gpu-curl-particles --open`

![Mercuria '94: Liquid Chrome & Prismatic Glass](demos/nemochonk-flash-422b-exl3-3bpw-pruned-m5/chrome-glass-kinetics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/nemochonk-flash-422b-exl3-3bpw-pruned-m5/chrome-glass-kinetics.scene.html) · [local demo html](demos/nemochonk-flash-422b-exl3-3bpw-pruned-m5/chrome-glass-kinetics.scene.html) · [8-frame storyboard](demos/nemochonk-flash-422b-exl3-3bpw-pruned-m5/chrome-glass-kinetics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene chrome-glass-kinetics --open`

![Chroma Fluid: GPU Navier-Stokes & Cymatics](demos/nemochonk-flash-422b-exl3-3bpw-pruned-m5/navier-stokes-cymatics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/nemochonk-flash-422b-exl3-3bpw-pruned-m5/navier-stokes-cymatics.scene.html) · [local demo html](demos/nemochonk-flash-422b-exl3-3bpw-pruned-m5/navier-stokes-cymatics.scene.html) · [8-frame storyboard](demos/nemochonk-flash-422b-exl3-3bpw-pruned-m5/navier-stokes-cymatics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene navier-stokes-cymatics --open`

### checks

| check | result |
|---|---|
| demo-black-hole-lensing | pass: 2/2 gpu-demo 'black-hole-lensing' clean, 2/2 rendered (76.3 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0 |
| demo-fractal-golden-cathedral | FAIL: 1/2 gpu-demo 'fractal-golden-cathedral' clean, 2/2 rendered (76.4 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: demo timeline did not animate (min_orbit_delta=0.0) |
| demo-gpu-curl-particles | FAIL: 1/2 gpu-demo 'gpu-curl-particles' clean, 1/2 rendered (71.6 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: Shader compile failed; at compileShader (demo-gpu-curl-particles.direct.scene.html:104:11); at createProgram (demo-gpu-curl-particles.direct.scene.html:111:22); at demo-gpu-curl-particles.direct.scene.html:350:18; at demo) |
| demo-chrome-glass-kinetics | FAIL: 0/2 gpu-demo 'chrome-glass-kinetics' clean, 2/2 rendered (114.3 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (console: Shader compile error: ERROR: 0:606: 'r' : redefinition; ERROR: 0:607: 'envCo); thinking: demo timeline did not animate (min_orbit_delta=0.0) |
| demo-navier-stokes-cymatics | pass: 2/2 gpu-demo 'navier-stokes-cymatics' clean, 2/2 rendered (70.2 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0 |

## 2026-12-22 02:31: run `20261222-023114-quick`

Plan quick, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-3bpw-Pruned`.

Serving: engine_commit `b3d747e9ee`; binary_sha256 `3c235f5e517fbb330b666f277ba39cd67d9ba98eb42798d29e705b283a855de9`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-3bpw-Pruned", "obje`; chip `Apple M5 Ultra; 549755813888`

### suite

| check | passed |
|---|---:|
| mmlu | 48/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 82.9 | 16384 | 806.7 | 0.0 | 9.73 | - |
| thinking on | 10/10 (100.0%) | 76.1 | 50176 | 520.8 | 1492.7 | 6.84 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 13.9 | 11.3 | 0.81 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 96.5 | 52.3 | 1.85x | 4/4 | 3.56 tok/rnd (35%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 96%; total = 0.00M  used |
| ttft-hello | pass: cold-direct: 1486ms (cached=0/17) [OK]; hello-direct: 36ms (cached=2/7) [OK]; warm-direct: 34ms (cached=2/7) [OK]; hello-thinking: 136ms (content 749ms) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1492 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 48/57 (84.2%, 57 subj x 1); 0 errors, 1 cut, 70.2 tok/s (70s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 92.2 tok/s (133s) |
| prefill | pass: 4405 tokens 1621.9 tok/s (2.716 s), 8755 tokens 1807.8 tok/s (4.843 s), 17492 tokens 1904.6 tok/s (9.184 s), 35002 tokens 1919.0 tok/s (18.24 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21169 tokens; turn1 11724 tok @ 1562.0 tok/s (7.506s), warm cache 88.3% (avg ttft 1.55s), 16.2 s |
| story | pass: direct: 66.4 tok/s, 261w, ttft=0.21s [OK]; thinking: 87.0 tok/s, 500w, rt=4518, ttft=56.48s [OK] |
| chain | pass: 4/4 chained turns; hello: ttft=437ms, cached=15/16 [OK]; gay-frogs-story: 506w @ 89.2 tok/s, ttft=90ms [OK]; linux-x86-asm: ttft=1121ms, cached=283/779 [OK]; baker-fisherman-breakup: ttft=426ms, cached=778/986 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 13.9 tok/s |
| speculative | pass: drafted 96.5 vs plain 52.3 tok/s (1.85x); greedy parity 4/4 exact; engine 3.56 tok/rnd, 35% accept, 36.9 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 4877 prompt tokens (cached 4298) against 4876; cached 4810 of 4876; ttft resumed 0.246s, cold 0.825s |
| urls | pass: public 200; loopback 400; http 400 |

