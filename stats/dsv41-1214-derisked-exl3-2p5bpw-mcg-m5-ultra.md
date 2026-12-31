# DeepSeek-V4.1-Flash-1214-DERISKED (EXL3 2.5bpw mcg + 6bpw dense + DSpark) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `dsv41-1214-derisked-exl3-2p5bpw-mcg-m5-ultra`: DeepSeek-V4.1-Flash-1214-DERISKED EXL3 2.5bpw mcg + 6bpw dense + 8bpw head + hybrid DSpark + vision (1M context, Metal 4 NAX Wave 5+) on one 512 GB Apple M5 Ultra. Engine: TensorFold native, Metal 4 NAX (dsv41_metal EXL3 NAX Wave 5+ + hybrid DSpark). Weights: EXL3 2.5bpw mcg + 6bpw dense, 763B params, 175.3 GiB weights, 364.2 GiB disk (175.35 GiB EXL3 2.5bpw + 188.83 GiB packed Engram). Recipe: [github.com/cantkow/deepseek-v41-flash-1214-exl3-m5-ultra](https://github.com/cantkow/deepseek-v41-flash-1214-exl3-m5-ultra). Rendered from `stats/dsv41-1214-derisked-exl3-2p5bpw-mcg-m5-ultra.json` (5 runs); aggregate tok/s, total (a stream).

## 2026-12-22 01:28: run `20261222-voxel-demo94`

Plan voxel, failed; served as `DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-2.5bpw-mcg`.

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Second Voxelity '94 (90s Voxel Demoscene) | both | FAIL | 6/6 | 0 | 0 | 0 | 10.8 | 156.3 |

![Second Voxelity '94 (90s Voxel Demoscene)](voxel/dsv41-1214-derisked-exl3-2p5bpw-mcg-m5-ultra/second-voxelity-94.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/dsv41-1214-derisked-exl3-2p5bpw-mcg-m5-ultra/second-voxelity-94.scene.html) · [local scene html](voxel/dsv41-1214-derisked-exl3-2p5bpw-mcg-m5-ultra/second-voxelity-94.scene.html) · [turntable / storyboard](voxel/dsv41-1214-derisked-exl3-2p5bpw-mcg-m5-ultra/second-voxelity-94.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene second-voxelity-94 --open`

### checks

| check | result |
|---|---|
| voxel-second-voxelity-94 | FAIL: 1/2 voxel 'second-voxelity-94' clean, 2/2 rendered (156.3 tok/s); failed: thinking: repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: Shader compile failed; at compileShader (voxel-second-voxelity-94.thinking.scene.html:902:13); at c) |

## 2026-12-22 00:36: run `20261222-demo-suite`

Plan demo-suite, failed; served as `DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-2.5bpw-mcg`.

### gpu demos

| demo | category | mode | status | themes | shader errors | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---:|
| Event Horizon: Relativistic Black Hole | Relativistic Raytracing | both | PASS | 6/6 | 0 | 9.6 | 103.8 |
| Aurelia: Infinite Fractal Cathedral | SDF Fractal Raymarching | both | PASS | 6/6 | 0 | 29.9 | 105.4 |
| Aether Drift: 100K GPU Curl-Noise Particles | GPGPU Particle Simulation | both | FAIL | 6/6 | 0 | 9.6 | 162.3 |
| Mercuria '94: Liquid Chrome & Prismatic Glass | PBR Raytraced Reflections & Dispersion | both | FAIL | 6/6 | 0 | 51.2 | 131.8 |
| Chroma Fluid: GPU Navier-Stokes & Cymatics | GPU PDE Fluid Dynamics | both | FAIL | 6/6 | 0 | 10.5 | 146.1 |

![Event Horizon: Relativistic Black Hole](demos/dsv41-1214-derisked-exl3-2p5bpw-mcg-m5-ultra/black-hole-lensing.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/dsv41-1214-derisked-exl3-2p5bpw-mcg-m5-ultra/black-hole-lensing.scene.html) · [local demo html](demos/dsv41-1214-derisked-exl3-2p5bpw-mcg-m5-ultra/black-hole-lensing.scene.html) · [8-frame storyboard](demos/dsv41-1214-derisked-exl3-2p5bpw-mcg-m5-ultra/black-hole-lensing.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene black-hole-lensing --open`

![Aurelia: Infinite Fractal Cathedral](demos/dsv41-1214-derisked-exl3-2p5bpw-mcg-m5-ultra/fractal-golden-cathedral.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/dsv41-1214-derisked-exl3-2p5bpw-mcg-m5-ultra/fractal-golden-cathedral.scene.html) · [local demo html](demos/dsv41-1214-derisked-exl3-2p5bpw-mcg-m5-ultra/fractal-golden-cathedral.scene.html) · [8-frame storyboard](demos/dsv41-1214-derisked-exl3-2p5bpw-mcg-m5-ultra/fractal-golden-cathedral.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene fractal-golden-cathedral --open`

![Aether Drift: 100K GPU Curl-Noise Particles](demos/dsv41-1214-derisked-exl3-2p5bpw-mcg-m5-ultra/gpu-curl-particles.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/dsv41-1214-derisked-exl3-2p5bpw-mcg-m5-ultra/gpu-curl-particles.scene.html) · [local demo html](demos/dsv41-1214-derisked-exl3-2p5bpw-mcg-m5-ultra/gpu-curl-particles.scene.html) · [8-frame storyboard](demos/dsv41-1214-derisked-exl3-2p5bpw-mcg-m5-ultra/gpu-curl-particles.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene gpu-curl-particles --open`

![Mercuria '94: Liquid Chrome & Prismatic Glass](demos/dsv41-1214-derisked-exl3-2p5bpw-mcg-m5-ultra/chrome-glass-kinetics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/dsv41-1214-derisked-exl3-2p5bpw-mcg-m5-ultra/chrome-glass-kinetics.scene.html) · [local demo html](demos/dsv41-1214-derisked-exl3-2p5bpw-mcg-m5-ultra/chrome-glass-kinetics.scene.html) · [8-frame storyboard](demos/dsv41-1214-derisked-exl3-2p5bpw-mcg-m5-ultra/chrome-glass-kinetics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene chrome-glass-kinetics --open`

![Chroma Fluid: GPU Navier-Stokes & Cymatics](demos/dsv41-1214-derisked-exl3-2p5bpw-mcg-m5-ultra/navier-stokes-cymatics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/dsv41-1214-derisked-exl3-2p5bpw-mcg-m5-ultra/navier-stokes-cymatics.scene.html) · [local demo html](demos/dsv41-1214-derisked-exl3-2p5bpw-mcg-m5-ultra/navier-stokes-cymatics.scene.html) · [8-frame storyboard](demos/dsv41-1214-derisked-exl3-2p5bpw-mcg-m5-ultra/navier-stokes-cymatics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene navier-stokes-cymatics --open`

### checks

| check | result |
|---|---|
| demo-black-hole-lensing | pass: 2/2 gpu-demo 'black-hole-lensing' clean, 2/2 rendered (103.8 tok/s) |
| demo-fractal-golden-cathedral | pass: 2/2 gpu-demo 'fractal-golden-cathedral' clean, 2/2 rendered (105.4 tok/s) |
| demo-gpu-curl-particles | FAIL: 1/2 gpu-demo 'gpu-curl-particles' clean, 2/2 rendered (162.3 tok/s); failed: direct: repaired on attempt 3/3 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: shader compile failed; at compile (demo-gpu-curl-particles.direct.scene.html:53:11); at program (de) |
| demo-chrome-glass-kinetics | FAIL: 1/2 gpu-demo 'chrome-glass-kinetics' clean, 2/2 rendered (131.8 tok/s); failed: thinking: repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: ERROR: Recursive function call in the following call chain: shadeRay2 <- refractTrace <- shadeRay1 <- ref) |
| demo-navier-stokes-cymatics | FAIL: 1/2 gpu-demo 'navier-stokes-cymatics' clean, 2/2 rendered (146.1 tok/s); failed: thinking: demo timeline did not animate (min_orbit_delta=1.03), repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: Shader compile error: ERROR: 0:107: 'constructor' : too many arguments; at compileShader (demo-navier) |

## 2026-12-15 19:39: run `20261215-193948-structured`

Plan structured, done; served as `DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-2.5bpw-mcg`.

Serving: engine_commit `6b371a12f`; binary_sha256 `02b6fcd9b396278f05c8465aafb7a3e1f8cf1dc3ce1e5e1fa97c1c2ba4e48766`; served_model `{"object": "list", "data": [{"id": "DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-2.5bpw-mcg", "o`; chip `Apple M5 Ultra; 549755813888; 491520`

### checks

| check | result |
|---|---|
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |

## 2026-12-15 15:55: run `20261215-155544-quick`

Plan quick, done; served as `DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-2.5bpw-mcg`.

Serving: engine_commit `8a08d817a`; binary_sha256 `6c891deaf2be3c4736250b6d422eda15bd50edd2e411d8b523f331104926591e`; served_model `{"object": "list", "data": [{"id": "DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-2.5bpw-mcg", "o`; chip `Apple M5 Ultra; 549755813888; 491520`

### suite

| check | passed |
|---|---:|
| mmlu | 48/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 66.6 | 16384 | 550.6 | 0.0 | 8.27 | - |
| thinking on | 10/10 (100.0%) | 52.3 | 50176 | 375.7 | 1047.7 | 7.19 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 34.0 | 29.5 | 0.87 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 114.6 | 54.0 | 2.12x | 4/4 | 3.05 tok/rnd (62%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 54%; total = 1024.00M  us |
| ttft-hello | pass: cold-direct: 62ms (cached=0/15) [OK]; hello-direct: 48ms (cached=0/6) [OK]; warm-direct: 4ms (cached=6/6) [OK]; hello-thinking: 147ms (content 563ms) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1047 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 48/57 (84.2%, 57 subj x 1); 0 errors, 0 cut, 37.4 tok/s (36s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 58.1 tok/s (41s) |
| prefill | pass: 4123 tokens 2835.6 tok/s (1.454 s), 8215 tokens 3579.5 tok/s (2.295 s), 16405 tokens 4044.6 tok/s (4.056 s), 32791 tokens 4222.9 tok/s (7.765 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 22068 tokens; turn1 12201 tok @ 3467.2 tok/s (3.519s), warm cache 88.8% (avg ttft 0.95s), 9.4 s |
| story | pass: direct: 67.2 tok/s, 554w, ttft=0.11s [OK]; thinking: 119.6 tok/s, 502w, rt=2944, ttft=27.47s [OK] |
| chain | pass: 4/4 chained turns; hello: ttft=45ms, cached=31/32 [OK]; gay-frogs-story: 501w @ 121.0 tok/s, ttft=132ms [OK]; linux-x86-asm: ttft=533ms, cached=54/765 [OK]; baker-fisherman-breakup: ttft=430ms, cached=764/1262 [OK] |
| tools | pass: 1/1 tool cases right; not tested (features.structured = false): required, named, named/thinking, named/stream |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 34.0 tok/s |
| speculative | pass: drafted 114.6 vs plain 54.0 tok/s (2.12x); greedy parity 4/4 exact; engine 3.05 tok/rnd, 62% accept, 26.6 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 4600 prompt tokens (cached 4508) against 4599; cached 4590 of 4599; ttft resumed 0.064s, cold 0.212s |
| urls | pass: public 200; loopback 400; http 400 |

## 2026-12-15 14:25: run `20261215-142540-quick`

Plan quick, done; served as `DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-2.5bpw-mcg`.

Serving: engine_commit `8a08d817a`; binary_sha256 `ecfecd71b0935c6107c34fb0da0b654c545f4cb58d8ebe4ddd1bbc1c911f6eee`; served_model `{"object": "list", "data": [{"id": "DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-2.5bpw-mcg", "o`; chip `Apple M5 Ultra; 549755813888; 491520`

### suite

| check | passed |
|---|---:|
| mmlu | 47/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 68.1 | 16384 | 566.3 | 0.0 | 8.32 | - |
| thinking on | 10/10 (100.0%) | 50.3 | 50176 | 343.0 | 967.4 | 6.82 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 34.0 | 29.5 | 0.87 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 115.1 | 54.1 | 2.13x | 4/4 | 3.04 tok/rnd (63%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 58%; total = 1024.00M  us |
| ttft-hello | pass: cold-direct: 223ms (cached=0/15) [OK]; hello-direct: 48ms (cached=0/6) [OK]; warm-direct: 4ms (cached=6/6) [OK]; hello-thinking: 147ms (content 562ms) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 967 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 47/57 (82.5%, 57 subj x 1); 0 errors, 0 cut, 36.6 tok/s (35s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 58.9 tok/s (41s) |
| prefill | pass: 4120 tokens 2895.3 tok/s (1.423 s), 8216 tokens 3587.8 tok/s (2.29 s), 16408 tokens 3974.8 tok/s (4.128 s), 32791 tokens 4182.5 tok/s (7.84 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 22084 tokens; turn1 12217 tok @ 3381.4 tok/s (3.613s), warm cache 88.8% (avg ttft 0.97s), 9.5 s |
| story | pass: direct: 66.8 tok/s, 554w, ttft=0.11s [OK]; thinking: 120.0 tok/s, 502w, rt=2944, ttft=27.37s [OK] |
| chain | pass: 4/4 chained turns; hello: ttft=43ms, cached=31/32 [OK]; gay-frogs-story: 501w @ 120.5 tok/s, ttft=138ms [OK]; linux-x86-asm: ttft=537ms, cached=54/765 [OK]; baker-fisherman-breakup: ttft=408ms, cached=764/1215 [OK] |
| tools | pass: 1/1 tool cases right; not tested (features.structured = false): required, named, named/thinking, named/stream |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 34.0 tok/s |
| speculative | pass: drafted 115.1 vs plain 54.1 tok/s (2.13x); greedy parity 4/4 exact; engine 3.04 tok/rnd, 63% accept, 26.4 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 4557 prompt tokens (cached 4508) against 4556; cached 4549 of 4556; ttft resumed 0.06s, cold 0.165s |
| urls | pass: public 200; loopback 400; http 400 |

