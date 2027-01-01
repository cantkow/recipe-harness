# Ajax-9B (Official Weights BF16 + PEFT LoRA + MTP) on 1x NVIDIA RTX 5090 (32 GB), Ubuntu 24.04

Target `ajax-9b-bf16-rtx5090`: pewdsiepie/Ajax-9B (Official Weights BF16 rev 9a1334a670f8 + runtime PEFT LoRA ajax-adapter r=32 scale=2.0 + MTP + vision, 65,536 context, 2 streams) on TensorFold native CUDA sm_120 (RTX 5090). Engine: TensorFold native, CUDA sm_120 (qwen3_5 BF16 + runtime PEFT LoRA + MTP + vision). Weights: BF16 + PEFT LoRA (Official), 9B params, 18.2 GiB weights, 18.4 GiB disk (18.06 GiB BF16 base+vision+MTP + 0.16 GiB packed BF16 ajax-adapter (0.32 GiB F32 on disk)). Rendered from `stats/ajax-9b-bf16-rtx5090.json` (9 runs); aggregate tok/s, total (a stream).

## 2027-01-01 15:26: run `20270101-152628-voxel-demo94`

Plan voxel-demo94, done; served as `Ajax-9B`.

Serving: engine_commit `c8fd9f93fd`; served_model `{"object": "list", "data": [{"id": "Ajax-9B", "object": "model", "created": 1798817188, "o`; suite_commit `9d39dccadad6`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Second Voxelity '94 (90s Voxel Demoscene) | both | FAIL | 5/6 | 0 | 0 | 0 | 0.0 | 366.8 |

![Second Voxelity '94 (90s Voxel Demoscene)](voxel/ajax-9b-bf16-rtx5090/second-voxelity-94.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/ajax-9b-bf16-rtx5090/second-voxelity-94.scene.html) · [local scene html](voxel/ajax-9b-bf16-rtx5090/second-voxelity-94.scene.html) · [turntable / storyboard](voxel/ajax-9b-bf16-rtx5090/second-voxelity-94.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene second-voxelity-94 --open`

### checks

| check | result |
|---|---|
| voxel-second-voxelity-94 | FAIL: 0/2 voxel 'second-voxelity-94' clean, 1/2 rendered (366.8 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: TypeError: Failed to execute 'shaderSource' on 'WebGL2RenderingContext': parameter 1 is not of type 'WebGLShader'.; at compile (voxel-second-voxelity-94.direct.scene.html:335:8); at voxel-second-voxelity-94.direct.scene.html:342:23); thinking: JS exception: ReferenceError: usLoc is not defined; at render (voxel-second-voxelity-94.thinking.scene.html:506:25); at voxel-second-voxelity-94.thinking.scene.html:591:5, demo timeline did not animate (min_orbit_delta=0.0), repaired on attempt 2/3 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: ReferenceError: normalize is not defined; at Object.lookAt (voxel-sec) |

## 2027-01-01 15:22: run `20270101-152245-voxel-coral`

Plan voxel-coral, done; served as `Ajax-9B`.

Serving: engine_commit `c8fd9f93fd`; served_model `{"object": "list", "data": [{"id": "Ajax-9B", "object": "model", "created": 1798816965, "o`; suite_commit `9d39dccadad6`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Sunken Coral Metro Station | both | FAIL | 6/6 | 0 | 0 | 0 | 0.0 | 84.0 |

![The Sunken Coral Metro Station](voxel/ajax-9b-bf16-rtx5090/sunken-coral-metro.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/ajax-9b-bf16-rtx5090/sunken-coral-metro.scene.html) · [local scene html](voxel/ajax-9b-bf16-rtx5090/sunken-coral-metro.scene.html) · [turntable / storyboard](voxel/ajax-9b-bf16-rtx5090/sunken-coral-metro.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene sunken-coral-metro --open`

### checks

| check | result |
|---|---|
| voxel-sunken-coral-metro | FAIL: 0/2 voxel 'sunken-coral-metro' clean, 1/2 rendered (84.0 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: camera did not orbit in 3D (min_orbit_delta=0.0); thinking: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: ReferenceError: THREE is not defined; at voxel-sunken-coral-metro.thinking.scene.html:89:15) |

## 2027-01-01 15:19: run `20270101-151924-voxel`

Plan voxel, done; served as `Ajax-9B`.

Serving: engine_commit `c8fd9f93fd`; served_model `{"object": "list", "data": [{"id": "Ajax-9B", "object": "model", "created": 1798816764, "o`; suite_commit `9d39dccadad6`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Terraced Aqueduct & Botanical Glasshouse | both | FAIL | 6/6 | 0 | 0 | 0 | - | 91.1 |

![The Terraced Aqueduct & Botanical Glasshouse](voxel/ajax-9b-bf16-rtx5090/terraced-aqueduct-glasshouse.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/ajax-9b-bf16-rtx5090/terraced-aqueduct-glasshouse.scene.html) · [local scene html](voxel/ajax-9b-bf16-rtx5090/terraced-aqueduct-glasshouse.scene.html).

Run yourself: `python3 -m harness voxel <target-or-url> --scene terraced-aqueduct-glasshouse --open`

### checks

| check | result |
|---|---|
| voxel-terraced-aqueduct | FAIL: 0/2 voxel 'terraced-aqueduct-glasshouse' clean, 0/2 rendered (91.1 tok/s); failed: direct: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: SyntaxError: Unexpected strict mode reserved word); thinking: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: ReferenceError: THREE is not defined; at createTexture (voxel-terraced-aqueduct.thinking.scene.html:94:17); at voxel-terraced-aqueduct.thinking.scene.html:104:13) |

## 2027-01-01 15:12: run `20270101-151213-torchlight-depths`

Plan torchlight-depths, done; served as `Ajax-9B`.

Serving: engine_commit `c8fd9f93fd`; served_model `{"object": "list", "data": [{"id": "Ajax-9B", "object": "model", "created": 1798816333, "o`; suite_commit `9d39dccadad6`

### 3d game benchmarks

| game | category | mode | status | themes | live fps | hero dist | handover | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---|---:|---:|
| Torchlight Depths: Self-Playing 3D Isometric Dungeon | 3D Isometric Action Game (Three.js) | both | FAIL | 8/8 | 0.2 | 0.0 | - | 0.0 | 556.6 |

![Torchlight Depths: Self-Playing 3D Isometric Dungeon](demos/ajax-9b-bf16-rtx5090/torchlight-depths.hero.png)

Artifacts: [play live game](https://recipes.c21r.com/demos/ajax-9b-bf16-rtx5090/torchlight-depths.scene.html) · [local game html](demos/ajax-9b-bf16-rtx5090/torchlight-depths.scene.html) · [8-frame gameplay storyboard](demos/ajax-9b-bf16-rtx5090/torchlight-depths.turntable.png).

Prompt credit: [@loktar00](https://x.com/loktar00/status/2135188103421657434)

Run yourself: `python3 -m harness run <target> --plan torchlight-depths --no-restart`

### checks

| check | result |
|---|---|
| demo-torchlight-depths | FAIL: 0/2 gpu-demo 'torchlight-depths' clean, 0/2 rendered (556.6 tok/s); game live fps=60.3, hero_dist=0.00, motion=0.0; failed: direct: JS exception: TypeError: THREE.EffectComposer is not a constructor; at demo-torchlight-depths.direct.scene.html:652:24, missing window.__game with state() and act(name, args), game loop stalled (raf_frames=3), game frames did not animate (max_motion_delta=0.0), repaired on attempt 2/3 (attempt 1: game did not render a WebGL canvas within 30s (exceptions: ReferenceError: THREE is not defined; at demo-torchlight-depths.direct.scene.h); thinking: missing window.__game with state() and act(name, args), game frames did not animate (max_motion_delta=0.02) |

## 2027-01-01 14:53: run `20270101-145341-demo-suite`

Plan demo-suite, done; served as `Ajax-9B`.

Serving: engine_commit `c8fd9f93fd`; served_model `{"object": "list", "data": [{"id": "Ajax-9B", "object": "model", "created": 1798815222, "o`; suite_commit `9d39dccadad6`

### gpu demos

| demo | category | mode | status | themes | shader errors | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---:|
| Event Horizon: Relativistic Black Hole | Relativistic Raytracing | both | FAIL | 6/6 | 0 | 0.0 | 438.3 |
| Aurelia: Infinite Fractal Cathedral | SDF Fractal Raymarching | both | FAIL | 6/6 | 0 | 0.0 | 83.4 |
| Aether Drift: 100K GPU Curl-Noise Particles | GPGPU Particle Simulation | both | FAIL | 6/6 | 0 | 0.0 | 542.2 |
| Mercuria '94: Liquid Chrome & Prismatic Glass | PBR Raytraced Reflections & Dispersion | both | FAIL | 6/6 | 0 | 0.0 | 84.5 |
| Chroma Fluid: GPU Navier-Stokes & Cymatics | GPU PDE Fluid Dynamics | both | FAIL | 6/6 | 0 | - | 92.8 |

![Event Horizon: Relativistic Black Hole](demos/ajax-9b-bf16-rtx5090/black-hole-lensing.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/ajax-9b-bf16-rtx5090/black-hole-lensing.scene.html) · [local demo html](demos/ajax-9b-bf16-rtx5090/black-hole-lensing.scene.html) · [8-frame storyboard](demos/ajax-9b-bf16-rtx5090/black-hole-lensing.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene black-hole-lensing --open`

![Aurelia: Infinite Fractal Cathedral](demos/ajax-9b-bf16-rtx5090/fractal-golden-cathedral.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/ajax-9b-bf16-rtx5090/fractal-golden-cathedral.scene.html) · [local demo html](demos/ajax-9b-bf16-rtx5090/fractal-golden-cathedral.scene.html) · [8-frame storyboard](demos/ajax-9b-bf16-rtx5090/fractal-golden-cathedral.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene fractal-golden-cathedral --open`

![Aether Drift: 100K GPU Curl-Noise Particles](demos/ajax-9b-bf16-rtx5090/gpu-curl-particles.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/ajax-9b-bf16-rtx5090/gpu-curl-particles.scene.html) · [local demo html](demos/ajax-9b-bf16-rtx5090/gpu-curl-particles.scene.html) · [8-frame storyboard](demos/ajax-9b-bf16-rtx5090/gpu-curl-particles.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene gpu-curl-particles --open`

![Mercuria '94: Liquid Chrome & Prismatic Glass](demos/ajax-9b-bf16-rtx5090/chrome-glass-kinetics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/ajax-9b-bf16-rtx5090/chrome-glass-kinetics.scene.html) · [local demo html](demos/ajax-9b-bf16-rtx5090/chrome-glass-kinetics.scene.html) · [8-frame storyboard](demos/ajax-9b-bf16-rtx5090/chrome-glass-kinetics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene chrome-glass-kinetics --open`

![Chroma Fluid: GPU Navier-Stokes & Cymatics](demos/ajax-9b-bf16-rtx5090/navier-stokes-cymatics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/ajax-9b-bf16-rtx5090/navier-stokes-cymatics.scene.html) · [local demo html](demos/ajax-9b-bf16-rtx5090/navier-stokes-cymatics.scene.html).

Run yourself: `python3 -m harness demo <target-or-url> --scene navier-stokes-cymatics --open`

### checks

| check | result |
|---|---|
| demo-black-hole-lensing | FAIL: 0/2 gpu-demo 'black-hole-lensing' clean, 1/2 rendered (438.3 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Error: Shader compile failed; at compileShader (demo-black-hole-lensing.direct.scene.html:274:15); at demo-black-hole-lensing.direct.scene.html:291:28); thinking: demo timeline did not animate (min_orbit_delta=0.0), repaired on attempt 3/3 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: TypeError: Failed to execute 'shaderSource' on 'WebGL2RenderingContext':) |
| demo-fractal-golden-cathedral | FAIL: 0/2 gpu-demo 'fractal-golden-cathedral' clean, 1/2 rendered (83.4 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: console error: ERROR: 0:14: 'return' : function return is not matching type:; ERROR: 0:45: '*' : wrong operand types - no operation '*' exists that takes a left-hand operand of type 'mediump int' and a right operand of type 'const float' (or there is no ac, demo timeline did not animate (min_orbit_delta=0.0); thinking: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: ReferenceError: Cannot access 'fbo' before initialization; at resize (demo-fractal-golden-cathedral.thinking.scene.html:351:5); at demo-fractal-golden-cathedral.thinking.scene.html:380:1) |
| demo-gpu-curl-particles | FAIL: 0/2 gpu-demo 'gpu-curl-particles' clean, 1/2 rendered (542.2 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: JS exception: TypeError: gl.dispatchCompute is not a function; at render (demo-gpu-curl-particles.direct.scene.html:316:12), demo timeline did not animate (min_orbit_delta=0.0), repaired on attempt 3/3 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: SyntaxError: Identifier 'fbos' has already been declared)); thinking: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: TypeError: Failed to execute 'attachShader' on 'WebGL2RenderingContext': parameter 2 is not of type 'WebGLShader'.; at createProgram (demo-gpu-curl-particles.thinking.scene.html:102:8); at demo-gpu-curl-particles.thinking.scene.html:4) |
| demo-chrome-glass-kinetics | FAIL: 0/2 gpu-demo 'chrome-glass-kinetics' clean, 2/2 rendered (84.5 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: console error: ERROR: 0:2: '; ' : #version directive must occur on the first line of the shader; ERROR: 0:3: 'layout' : syntax error, demo timeline did not animate (min_orbit_delta=0.0); thinking: console error: ERROR: 0:2: '; ' : #version directive must occur on the first line of the shader; ERROR: 0:3: 'in' : storage qualifier supported in GLSL ES 3.00 and above only; ERROR: 0:4: 'in' : storage qualifier supported in GLSL ES 3.00 and above only; ERRO, blank or flat render (colors=1, luma_std=0.0), demo timeline did not animate (min_orbit_delta=0.0) |
| demo-navier-stokes-cymatics | FAIL: 0/2 gpu-demo 'navier-stokes-cymatics' clean, 0/2 rendered (92.8 tok/s); failed: direct: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: TypeError: Failed to execute 'attachShader' on 'WebGL2RenderingContext': parameter 2 is not of type 'WebGLShader'.; at demo-navier-stokes-cymatics.direct.scene.html:243:4); thinking: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: TypeError: Failed to execute 'attachShader' on 'WebGL2RenderingContext': parameter 2 is not of type 'WebGLShader'.; at createProgram (demo-navier-stokes-cymatics.thinking.scene.html:42:8); at demo-navier-stokes-cymatics.thinking.scene) |

## 2027-01-01 14:50: run `20270101-145053-speed`

Plan speed, done; served as `Ajax-9B`.

Serving: engine_commit `c8fd9f93fd`; served_model `{"object": "list", "data": [{"id": "Ajax-9B", "object": "model", "created": 1798815053, "o`; suite_commit `9d39dccadad6`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 71.6 (71.6) | 85.2 (85.2) | 83.3 (83.3) | 90.6 (90.6) | 0.04-0.05 s |
| 2 | 137.5 (68.7) | 170.9 (85.5) | 159.9 (80.0) | 198.5 (99.2) | 0.06-0.07 s |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 71.5 (71.5) | 84.6 (84.6) | 83.8 (83.8) | 90.4 (90.4) | 0.04-0.05 s |

### checks

| check | result |
|---|---|
| memory-idle | measured: gpu: 25208 MiB, 32607 MiB |
| turns | pass: resumed == again: True; cold (padded): True; cached 4096 of 5567; ttft resumed 0.488s, cold 0.486s |
| memory-busy | measured: gpu: 25222 MiB, 32607 MiB |

## 2027-01-01 11:21: run `20270101-112129-tools`

Plan tools, done; served as `Ajax-9B`.

Serving: engine_commit `826e33c1ab`; served_model `{"object": "list", "data": [{"id": "Ajax-9B", "object": "model", "created": 1798802489, "o`

### checks

| check | result |
|---|---|
| tools | pass: 5/5 tool cases right |

## 2027-01-01 11:19: run `20270101-111943-structured`

Plan structured, done; served as `Ajax-9B`.

Serving: engine_commit `826e33c1ab`; served_model `{"object": "list", "data": [{"id": "Ajax-9B", "object": "model", "created": 1798802383, "o`

### checks

| check | result |
|---|---|
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |

## 2027-01-01 11:02: run `20270101-110240-logic`

Plan logic, done; served as `Ajax-9B`.

Serving: engine_commit `826e33c1ab`; served_model `{"object": "list", "data": [{"id": "Ajax-9B", "object": "model", "created": 1798801360, "o`

### suite

| check | passed |
|---|---:|
| mmlu | 45/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 85.9 | 16384 | 1256.0 | 0.0 | 14.63 | river-capacity |
| thinking on | 7/10 (70.0%) | 205.3 | 50176 | 17994.9 | 45811.3 | 87.67 | river-capacity, adversarial-pigeonhole, modular-crt |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 4/6 (66.7%) | 74.5 | 79.5 | 1.07 | ocr-code, multi-image-compare |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 81.5 | 34.2 | 2.38x | 4/4 |  |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: river-capacity); 0 errors, 0 cut at 16384 tok |
| logic-thinking | FAIL: logic (thinking on): 7/10 right (missed: river-capacity, adversarial-pigeonhole, modular-crt); 0 errors, 3 cut at 50176 tok, 10/10 reasoned (avg 45811 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 45/57 (78.9%, 57 subj x 1); 0 errors, 5 cut, 70.5 tok/s (137s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 86.5 tok/s (111s) |
| prefill | pass: 4420 tokens 2950.6 tok/s (1.498 s), 17537 tokens 2991.1 tok/s (5.863 s), 34961 tokens 3012.8 tok/s (11.604 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 23721 tokens; turn1 13157 tok @ 3004.6 tok/s (4.379s), warm cache 79.7% (avg ttft 1.3s), 13.4 s |
| structured | FAIL: 0/18 obey, drafted == plain 12/12; a bad regex -> 400; failed json_object/greedy, json_object/sampled, json_object/thinking, json_schema/greedy, json_schema/sampled, json_schema/thinking, guided_json/greedy, guided_json/sampled, guided_json/thinking, regex/greedy, regex/sampled, regex/thinking, choice/greedy, choice/sampled, choice/thinking, grammar/greedy, grammar/sampled, grammar/thinking |
| tools | FAIL: 1/5 tool cases right; failed required (400 {"error": {"message": "tool_choice \"required\" or a named function on backend 'cuda': libtfgrammar.so is required for structured output and required tool calls (HTTP 400 when missing); restore the ma); named (400 {"error": {"message": "tool_choice \"required\" or a named function on backend 'cuda': libtfgrammar.so is required for structured output and required tool calls (HTTP 400 when missing); restore the ma); named/thinking (400 {"error": {"message": "tool_choice \"required\" or a named function on backend 'cuda': libtfgrammar.so is required for structured output and required tool calls (HTTP 400 when missing); restore the ma); named/stream (400 {"error": {"message": "tool_choice \"required\" or a named function on backend 'cuda': libtfgrammar.so is required for structured output and required tool calls (HTTP 400 when missing); restore the ma) |
| vision | FAIL: vision: 4/6 right (missed: ocr-code, multi-image-compare); 0 errors, 0 cut, 74.5 tok/s |
| speculative | pass: drafted 81.5 vs plain 34.2 tok/s (2.38x); greedy parity 4/4 exact |

