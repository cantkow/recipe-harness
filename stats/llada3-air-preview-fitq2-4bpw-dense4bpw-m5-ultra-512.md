# LLaDA3.0-Air-Preview (FITQ 2.0 4bpw + dense 4bpw) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `llada3-air-preview-fitq2-4bpw-dense4bpw-m5-ultra-512`: inclusionAI/LLaDA3.0-Air-Preview FITQ 2.0 fq4 (4.0 bpw) routed MoE + fq4 (4.0 bpw) dense (60.41 GiB across 84 shards, signed fitq_manifest.json, calibrated from official BF16 rev 153b62502953, lossless BF16/F32 vision/TVCE/embeddings/lm_head), TensorFold native Metal 4 NAX + native Self-Spec Block Diffusion (--context 262144 --parallel 1 --vision) on one Apple M5 Ultra (512 GB unified, macOS). Engine: TensorFold native, Metal 4 NAX (llada3_moe_vl FITQ 2.0 fq4 + dense fq4 + Self-Spec BiKDA/TVCE + vision). Weights: FITQ 2.0 4bpw + 4bpw dense, 60.4 GiB weights, 60.4 GiB disk. Rendered from `stats/llada3-air-preview-fitq2-4bpw-dense4bpw-m5-ultra-512.json` (4 runs); aggregate tok/s, total (a stream).

## 2026-12-31 19:52: run `20261231-195241-demo-fluid`

Plan demo-fluid, done; served as `LLaDA3.0-Air-Preview-FITQ2-4bpw-dense4bpw`.

Serving: engine_commit `f8838b215a`; binary_sha256 `100dbc054ce0c20b1aa1d2ace304f3d6343a2b3a538ec49748d3b9a326cc0b07`; served_model `{"object": "list", "data": [{"id": "LLaDA3.0-Air-Preview-FITQ2-4bpw-dense4bpw", "object": `; checkpoint `LLaDA3.0-Air-Preview-FITQ2-4bpw-dense4bpw (FITQ 2.0 fq4 routed MoE + fq4 dense, 60.41 GiB,`; chip `Apple M5 Ultra; 549755813888; 491520`

### gpu demos

| demo | category | mode | status | themes | shader errors | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---:|
| Chroma Fluid: GPU Navier-Stokes & Cymatics | GPU PDE Fluid Dynamics | both | FAIL | 6/6 | 0 | 19.6 | 88.1 |

![Chroma Fluid: GPU Navier-Stokes & Cymatics](demos/llada3-air-preview-fitq2-4bpw-dense4bpw-m5-ultra-512/navier-stokes-cymatics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/llada3-air-preview-fitq2-4bpw-dense4bpw-m5-ultra-512/navier-stokes-cymatics.scene.html) · [local demo html](demos/llada3-air-preview-fitq2-4bpw-dense4bpw-m5-ultra-512/navier-stokes-cymatics.scene.html) · [8-frame storyboard](demos/llada3-air-preview-fitq2-4bpw-dense4bpw-m5-ultra-512/navier-stokes-cymatics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene navier-stokes-cymatics --open`

### checks

| check | result |
|---|---|
| demo-navier-stokes-cymatics | FAIL: 0/2 gpu-demo 'navier-stokes-cymatics' clean, 1/2 rendered (88.1 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: shader compile failed; at compileShader (demo-navier-stokes-cymatics.direct.scene.html:392:11); at createProgram (demo-navier-stokes-cymatics.direct.scene.html:400:14); at init (demo-navier-stokes-cymatics.direct.scene.html:); thinking: console error: FS: ERROR: 0:79: 'jetField' : no matching overloaded function found; ERROR: 0:80: '+' : wrong operand types - no operation '+' exists that takes a left-hand operand of type 'highp 3-component vector of float' and a right operand of type 'hig |

## 2026-12-31 19:42: run `20261231-194255-demo-chrome`

Plan demo-chrome, done; served as `LLaDA3.0-Air-Preview-FITQ2-4bpw-dense4bpw`.

Serving: engine_commit `f8838b215a`; binary_sha256 `100dbc054ce0c20b1aa1d2ace304f3d6343a2b3a538ec49748d3b9a326cc0b07`; served_model `{"object": "list", "data": [{"id": "LLaDA3.0-Air-Preview-FITQ2-4bpw-dense4bpw", "object": `; checkpoint `LLaDA3.0-Air-Preview-FITQ2-4bpw-dense4bpw (FITQ 2.0 fq4 routed MoE + fq4 dense, 60.41 GiB,`; chip `Apple M5 Ultra; 549755813888; 491520`

### gpu demos

| demo | category | mode | status | themes | shader errors | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---:|
| Mercuria '94: Liquid Chrome & Prismatic Glass | PBR Raytraced Reflections & Dispersion | both | FAIL | 6/6 | 0 | 0.0 | 134.9 |

![Mercuria '94: Liquid Chrome & Prismatic Glass](demos/llada3-air-preview-fitq2-4bpw-dense4bpw-m5-ultra-512/chrome-glass-kinetics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/llada3-air-preview-fitq2-4bpw-dense4bpw-m5-ultra-512/chrome-glass-kinetics.scene.html) · [local demo html](demos/llada3-air-preview-fitq2-4bpw-dense4bpw-m5-ultra-512/chrome-glass-kinetics.scene.html) · [8-frame storyboard](demos/llada3-air-preview-fitq2-4bpw-dense4bpw-m5-ultra-512/chrome-glass-kinetics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene chrome-glass-kinetics --open`

### checks

| check | result |
|---|---|
| demo-chrome-glass-kinetics | FAIL: 0/2 gpu-demo 'chrome-glass-kinetics' clean, 1/2 rendered (134.9 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: demo timeline did not animate (min_orbit_delta=0.0), repaired on attempt 2/2 (attempt 1: JS exception: ReferenceError: PI is not defined; at Object.setTime (demo-chrome-glass-kinetics.direct.scene.html:539:64); at <anonymou); thinking: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: shader compile failed; at compileShader (demo-chrome-glass-kinetics.thinking.scene.html:365:11); at makeProgram (demo-chrome-glass-kinetics.thinking.scene.html:372:22); at demo-chrome-glass-kinetics.thinking.scene.html:380:2) |

## 2026-12-31 19:30: run `20261231-193033-demo-particles`

Plan demo-particles, done; served as `LLaDA3.0-Air-Preview-FITQ2-4bpw-dense4bpw`.

Serving: engine_commit `f8838b215a`; binary_sha256 `100dbc054ce0c20b1aa1d2ace304f3d6343a2b3a538ec49748d3b9a326cc0b07`; served_model `{"object": "list", "data": [{"id": "LLaDA3.0-Air-Preview-FITQ2-4bpw-dense4bpw", "object": `; checkpoint `LLaDA3.0-Air-Preview-FITQ2-4bpw-dense4bpw (FITQ 2.0 fq4 routed MoE + fq4 dense, 60.41 GiB,`; chip `Apple M5 Ultra; 549755813888; 491520`

### gpu demos

| demo | category | mode | status | themes | shader errors | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---:|
| Aether Drift: 100K GPU Curl-Noise Particles | GPGPU Particle Simulation | both | FAIL | 6/6 | 0 | 0.0 | 89.3 |

![Aether Drift: 100K GPU Curl-Noise Particles](demos/llada3-air-preview-fitq2-4bpw-dense4bpw-m5-ultra-512/gpu-curl-particles.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/llada3-air-preview-fitq2-4bpw-dense4bpw-m5-ultra-512/gpu-curl-particles.scene.html) · [local demo html](demos/llada3-air-preview-fitq2-4bpw-dense4bpw-m5-ultra-512/gpu-curl-particles.scene.html) · [8-frame storyboard](demos/llada3-air-preview-fitq2-4bpw-dense4bpw-m5-ultra-512/gpu-curl-particles.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene gpu-curl-particles --open`

### checks

| check | result |
|---|---|
| demo-gpu-curl-particles | FAIL: 0/2 gpu-demo 'gpu-curl-particles' clean, 1/2 rendered (89.3 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: scene did not expose window.__VOXEL_HARNESS within 30s (console: Error: shader: ERROR: 0:6: 'vUv' : undeclared identifier; ERROR: 0:6: 'texture' : no matching overloaded function found; ERROR: 0:6: '=' : dimension mismatch; ERROR: 0:6: 'assign' : cannot convert from 'const mediump float' to 'out highp 4-com); thinking: demo timeline did not animate (min_orbit_delta=0.0) |

## 2026-12-31 19:15: run `20261231-191532-logic`

Plan logic, done; served as `LLaDA3.0-Air-Preview-FITQ2-4bpw-dense4bpw`.

Serving: engine_commit `f8838b215a`; binary_sha256 `100dbc054ce0c20b1aa1d2ace304f3d6343a2b3a538ec49748d3b9a326cc0b07`; served_model `{"object": "list", "data": [{"id": "LLaDA3.0-Air-Preview-FITQ2-4bpw-dense4bpw", "object": `; checkpoint `LLaDA3.0-Air-Preview-FITQ2-4bpw-dense4bpw (FITQ 2.0 fq4 routed MoE + fq4 dense, 60.41 GiB,`; chip `Apple M5 Ultra; 549755813888; 491520`

### suite

| check | passed |
|---|---:|
| mmlu | 49/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 96.5 | 16384 | 326.1 | 0.0 | 3.38 | adversarial-pigeonhole |
| thinking on | 10/10 (100.0%) | 99.0 | 50176 | 696.3 | 1281.2 | 7.03 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 43.7 | 28.3 | 0.65 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 92.3 | 55.8 | 1.65x | 4/4 | 4.66 tok/rnd (51%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: adversarial-pigeonhole); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1281 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 49/57 (86.0%, 57 subj x 1); 0 errors, 0 cut, 76.0 tok/s (184s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 102.2 tok/s (105s) |
| prefill | pass: 4143 tokens 1964.4 tok/s (2.109 s), 16429 tokens 1400.6 tok/s (11.73 s), 32815 tokens 938.0 tok/s (34.985 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 23999 tokens; turn1 13136 tok @ 1606.1 tok/s (8.179s), warm cache 88.3% (avg ttft 3.0s), 26.4 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 43.7 tok/s |
| speculative | pass: drafted 92.3 vs plain 55.8 tok/s (1.65x); greedy parity 4/4 exact; engine 4.66 tok/rnd, 51% accept, 50.4 ms/rnd |

