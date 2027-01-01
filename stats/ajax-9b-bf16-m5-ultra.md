# Ajax-9B (Official Weights BF16 + PEFT LoRA + MTP) on 1x Apple M5 Ultra (256 GB unified), macOS

Target `ajax-9b-bf16-m5-ultra`: pewdsiepie/Ajax-9B (Official Weights BF16 rev 9a1334a670f8 + runtime PEFT LoRA ajax-adapter r=32 scale=2.0 + MTP + vision, 131,072 context, 2 streams) on TensorFold native Metal 4 (Apple M5 Ultra). Engine: TensorFold native, Metal 4 (qwen27 BF16 + runtime PEFT LoRA + MTP + vision). Weights: BF16 + PEFT LoRA (Official), 9B params, 18.2 GiB weights, 18.4 GiB disk (18.06 GiB BF16 base+vision+MTP + 0.16 GiB packed BF16 ajax-adapter (0.32 GiB F32 on disk)). Rendered from `stats/ajax-9b-bf16-m5-ultra.json` (9 runs); aggregate tok/s, total (a stream).

## 2027-01-01 14:50: run `20270101-145043-speed`

Plan speed, done; served as `Ajax-9B`.

Serving: engine_commit `c8fd9f93fd`; binary_sha256 `08354e992fe2070525227fa62f683e73767fcbefc1ff4f7421d86e8aca2d6036`; served_model `{"object": "list", "data": [{"id": "Ajax-9B", "object": "model", "created": 1798815043, "o`; chip `Apple M5 Ultra; 274877906944`; suite_commit `9d39dccadad6`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 54.5 (54.5) | 62.9 (62.9) | 63.5 (63.5) | 65.0 (65.0) | 0.10-0.10 s |
| 2 | 73.3 (36.6) | 203.7 (101.9) | 202.1 (101.0) | 240.9 (120.4) | 0.14-0.27 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 3.027 | 3.0 | 67% | 49.26 | 1 |
| 2 | 3.027 | 3.0 | 67% | 33.63 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 90.6 (90.6) | 68.1 (68.1) | 69.5 (69.5) | 68.9 (68.9) | 0.08-0.35 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 3.027 | 3.0 | 67% | 40.74 | 1 |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 26%; total = 2048.00M  us |
| turns | pass: resumed == again: True; cold (padded): True; cached 5502 of 5567; ttft resumed 0.209s, cold 0.13s |
| memory-busy | measured: mac: System-wide memory free percentage: 23%; total = 2048.00M  us |

## 2027-01-01 12:57: run `20270101-125707-voxel-demo94`

Plan voxel-demo94, done; served as `Ajax-9B`.

Serving: engine_commit `f5f4afcf5f`; binary_sha256 `635182cb6fae64f4a168fbc4e1b6d9924df0d1307ca096146dc33505d421f06d`; served_model `{"object": "list", "data": [{"id": "Ajax-9B", "object": "model", "created": 1798808227, "o`; chip `Apple M5 Ultra; 274877906944`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Second Voxelity '94 (90s Voxel Demoscene) | both | FAIL | 3/6 | 0 | 0 | 0 | - | 67.6 |

![Second Voxelity '94 (90s Voxel Demoscene)](voxel/ajax-9b-bf16-m5-ultra/second-voxelity-94.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/ajax-9b-bf16-m5-ultra/second-voxelity-94.scene.html) · [local scene html](voxel/ajax-9b-bf16-m5-ultra/second-voxelity-94.scene.html).

Run yourself: `python3 -m harness voxel <target-or-url> --scene second-voxelity-94 --open`

### checks

| check | result |
|---|---|
| voxel-second-voxelity-94 | FAIL: 0/2 voxel 'second-voxelity-94' clean, 0/2 rendered (67.6 tok/s); failed: direct: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: Uncaught (in promise)), repaired on attempt 2/3 (attempt 1: finish=length); thinking: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: TypeError: Cannot read properties of undefined (reading 'addEventListener'); at voxel-second-voxelity-94.thinking.scene.html:570:8) |

## 2027-01-01 12:48: run `20270101-124827-voxel-coral`

Plan voxel-coral, done; served as `Ajax-9B`.

Serving: engine_commit `f5f4afcf5f`; binary_sha256 `635182cb6fae64f4a168fbc4e1b6d9924df0d1307ca096146dc33505d421f06d`; served_model `{"object": "list", "data": [{"id": "Ajax-9B", "object": "model", "created": 1798807707, "o`; chip `Apple M5 Ultra; 274877906944`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Sunken Coral Metro Station | both | FAIL | 6/6 | 0 | 0 | 0 | - | 69.4 |

![The Sunken Coral Metro Station](voxel/ajax-9b-bf16-m5-ultra/sunken-coral-metro.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/ajax-9b-bf16-m5-ultra/sunken-coral-metro.scene.html) · [local scene html](voxel/ajax-9b-bf16-m5-ultra/sunken-coral-metro.scene.html).

Run yourself: `python3 -m harness voxel <target-or-url> --scene sunken-coral-metro --open`

### checks

| check | result |
|---|---|
| voxel-sunken-coral-metro | FAIL: 0/2 voxel 'sunken-coral-metro' clean, 0/2 rendered (69.4 tok/s); failed: direct: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: TypeError: Cannot read properties of undefined (reading 'color'); at getMat (voxel-sunken-coral-metro.direct.scene.html:108:43); at voxel-sunken-coral-metro.direct.scene.html:180:29); thinking: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: SyntaxError: Cannot use import statement outside a module) |

## 2027-01-01 12:38: run `20270101-123810-voxel`

Plan voxel, done; served as `Ajax-9B`.

Serving: engine_commit `f5f4afcf5f`; binary_sha256 `635182cb6fae64f4a168fbc4e1b6d9924df0d1307ca096146dc33505d421f06d`; served_model `{"object": "list", "data": [{"id": "Ajax-9B", "object": "model", "created": 1798807090, "o`; chip `Apple M5 Ultra; 274877906944`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Terraced Aqueduct & Botanical Glasshouse | both | FAIL | 6/6 | 0 | 0 | 0 | - | 70.2 |

![The Terraced Aqueduct & Botanical Glasshouse](voxel/ajax-9b-bf16-m5-ultra/terraced-aqueduct-glasshouse.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/ajax-9b-bf16-m5-ultra/terraced-aqueduct-glasshouse.scene.html) · [local scene html](voxel/ajax-9b-bf16-m5-ultra/terraced-aqueduct-glasshouse.scene.html).

Run yourself: `python3 -m harness voxel <target-or-url> --scene terraced-aqueduct-glasshouse --open`

### checks

| check | result |
|---|---|
| voxel-terraced-aqueduct | FAIL: 0/2 voxel 'terraced-aqueduct-glasshouse' clean, 0/2 rendered (70.2 tok/s); failed: direct: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: ReferenceError: Cannot access 'scene' before initialization; at voxel-terraced-aqueduct.direct.scene.html:262:9; at Array.forEach (<anonymous>); at voxel-terraced-aqueduct.direct.scene.html:253:11); thinking: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: TypeError: Cannot read properties of undefined (reading 'color'); at voxel-terraced-aqueduct.thinking.scene.html:99:33; at Array.map (<anonymous>); at voxel-terraced-aqueduct.thinking.scene.html:97:31) |

## 2027-01-01 12:13: run `20270101-121337-torchlight-depths`

Plan torchlight-depths, done; served as `Ajax-9B`.

Serving: engine_commit `f5f4afcf5f`; binary_sha256 `635182cb6fae64f4a168fbc4e1b6d9924df0d1307ca096146dc33505d421f06d`; served_model `{"object": "list", "data": [{"id": "Ajax-9B", "object": "model", "created": 1798805617, "o`; chip `Apple M5 Ultra; 274877906944`

### 3d game benchmarks

| game | category | mode | status | themes | live fps | hero dist | handover | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---|---:|---:|
| Torchlight Depths: Self-Playing 3D Isometric Dungeon | 3D Isometric Action Game (Three.js) | both | FAIL | 7/8 | - | - | - | - | 70.5 |

![Torchlight Depths: Self-Playing 3D Isometric Dungeon](demos/ajax-9b-bf16-m5-ultra/torchlight-depths.hero.png)

Artifacts: [play live game](https://recipes.c21r.com/demos/ajax-9b-bf16-m5-ultra/torchlight-depths.scene.html) · [local game html](demos/ajax-9b-bf16-m5-ultra/torchlight-depths.scene.html).

Prompt credit: [@loktar00](https://x.com/loktar00/status/2135188103421657434)

Run yourself: `python3 -m harness run <target> --plan torchlight-depths --no-restart`

### checks

| check | result |
|---|---|
| demo-torchlight-depths | FAIL: 0/2 gpu-demo 'torchlight-depths' clean, 0/2 rendered (70.5 tok/s); game live fps=60.2, hero_dist=0.00, motion=0.0; failed: direct: game did not render a WebGL canvas within 30s (exceptions: ReferenceError: Cannot access 'renderer' before initialization; at resize (demo-torchlight-depths.direct.scene.html:194:5); at demo-torchlight-depths.direct.scene.html:198:1); thinking: JS exception: Uncaught TypeError: Cannot read properties of undefined (reading 'x'), missing window.__game with state() and act(name, args), game frames did not animate (max_motion_delta=0.0), repaired on attempt 2/3 (attempt 1: finish=length) |

## 2027-01-01 11:20: run `20270101-112033-demo-suite`

Plan demo-suite, done; served as `Ajax-9B`.

Serving: engine_commit `826e33c1ab`; binary_sha256 `635182cb6fae64f4a168fbc4e1b6d9924df0d1307ca096146dc33505d421f06d`; served_model `{"object": "list", "data": [{"id": "Ajax-9B", "object": "model", "created": 1798802433, "o`; chip `Apple M5 Ultra; 274877906944`

### gpu demos

| demo | category | mode | status | themes | shader errors | motion delta | tok/s |
|---|---|---|---|---:|---:|---:|---:|
| Event Horizon: Relativistic Black Hole | Relativistic Raytracing | both | FAIL | 6/6 | 0 | - | 63.6 |
| Aurelia: Infinite Fractal Cathedral | SDF Fractal Raymarching | both | FAIL | 6/6 | 0 | 0.0 | 74.5 |
| Aether Drift: 100K GPU Curl-Noise Particles | GPGPU Particle Simulation | both | FAIL | 6/6 | 0 | 0.0 | 64.8 |
| Mercuria '94: Liquid Chrome & Prismatic Glass | PBR Raytraced Reflections & Dispersion | both | FAIL | 6/6 | 0 | 0.0 | 66.5 |
| Chroma Fluid: GPU Navier-Stokes & Cymatics | GPU PDE Fluid Dynamics | both | FAIL | 6/6 | 0 | 0.0 | 73.8 |

![Event Horizon: Relativistic Black Hole](demos/ajax-9b-bf16-m5-ultra/black-hole-lensing.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/ajax-9b-bf16-m5-ultra/black-hole-lensing.scene.html) · [local demo html](demos/ajax-9b-bf16-m5-ultra/black-hole-lensing.scene.html).

Run yourself: `python3 -m harness demo <target-or-url> --scene black-hole-lensing --open`

![Aurelia: Infinite Fractal Cathedral](demos/ajax-9b-bf16-m5-ultra/fractal-golden-cathedral.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/ajax-9b-bf16-m5-ultra/fractal-golden-cathedral.scene.html) · [local demo html](demos/ajax-9b-bf16-m5-ultra/fractal-golden-cathedral.scene.html) · [8-frame storyboard](demos/ajax-9b-bf16-m5-ultra/fractal-golden-cathedral.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene fractal-golden-cathedral --open`

![Aether Drift: 100K GPU Curl-Noise Particles](demos/ajax-9b-bf16-m5-ultra/gpu-curl-particles.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/ajax-9b-bf16-m5-ultra/gpu-curl-particles.scene.html) · [local demo html](demos/ajax-9b-bf16-m5-ultra/gpu-curl-particles.scene.html) · [8-frame storyboard](demos/ajax-9b-bf16-m5-ultra/gpu-curl-particles.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene gpu-curl-particles --open`

![Mercuria '94: Liquid Chrome & Prismatic Glass](demos/ajax-9b-bf16-m5-ultra/chrome-glass-kinetics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/ajax-9b-bf16-m5-ultra/chrome-glass-kinetics.scene.html) · [local demo html](demos/ajax-9b-bf16-m5-ultra/chrome-glass-kinetics.scene.html) · [8-frame storyboard](demos/ajax-9b-bf16-m5-ultra/chrome-glass-kinetics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene chrome-glass-kinetics --open`

![Chroma Fluid: GPU Navier-Stokes & Cymatics](demos/ajax-9b-bf16-m5-ultra/navier-stokes-cymatics.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/demos/ajax-9b-bf16-m5-ultra/navier-stokes-cymatics.scene.html) · [local demo html](demos/ajax-9b-bf16-m5-ultra/navier-stokes-cymatics.scene.html) · [8-frame storyboard](demos/ajax-9b-bf16-m5-ultra/navier-stokes-cymatics.turntable.png).

Run yourself: `python3 -m harness demo <target-or-url> --scene navier-stokes-cymatics --open`

### checks

| check | result |
|---|---|
| demo-black-hole-lensing | FAIL: 0/2 gpu-demo 'black-hole-lensing' clean, 0/2 rendered (63.6 tok/s); failed: direct: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: TypeError: Failed to execute 'attachShader' on 'WebGL2RenderingContext': parameter 2 is not of type 'WebGLShader'.; at demo-black-hole-lensing.direct.scene.html:276:4); thinking: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: TypeError: Failed to execute 'bindFramebuffer' on 'WebGL2RenderingContext': parameter 2 is not of type 'WebGLFramebuffer'.; at renderScene (demo-black-hole-lensing.thinking.scene.html:294:8); at loop (demo-black-hole-lensing.thinking.) |
| demo-fractal-golden-cathedral | FAIL: 0/2 gpu-demo 'fractal-golden-cathedral' clean, 1/2 rendered (74.5 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: SyntaxError: Identifier 'f' has already been declared); thinking: demo timeline did not animate (min_orbit_delta=0.0) |
| demo-gpu-curl-particles | FAIL: 0/2 gpu-demo 'gpu-curl-particles' clean, 1/2 rendered (64.8 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: TypeError: Cannot read properties of undefined (reading 'slice'); at demo-gpu-curl-particles.direct.scene.html:288:49); thinking: JS exception: TypeError: Failed to execute 'shaderSource' on 'WebGL2RenderingContext': parameter 1 is not of type 'WebGLShader'.; at compileShader (demo-gpu-curl-particles.thinking.scene.html:118:8); at init (demo-gpu-curl-particles.thinking.scene., demo timeline did not animate (min_orbit_delta=0.0) |
| demo-chrome-glass-kinetics | FAIL: 0/2 gpu-demo 'chrome-glass-kinetics' clean, 1/2 rendered (66.5 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: demo timeline did not animate (min_orbit_delta=0.0); thinking: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: SyntaxError: Illegal return statement) |
| demo-navier-stokes-cymatics | FAIL: 0/2 gpu-demo 'navier-stokes-cymatics' clean, 1/2 rendered (73.8 tok/s); z-fighting worst=0px, coplanar=0, dup_voxels=0; failed: direct: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: SyntaxError: Missing initializer in const declaration); thinking: JS exception: TypeError: Failed to execute 'useProgram' on 'WebGL2RenderingContext': parameter 1 is not of type 'WebGLProgram'.; at solve (demo-navier-stokes-cymatics.thinking.scene.html:496:8); at loop (demo-navier-stokes-cymatics.thinking.scene.h, demo timeline did not animate (min_orbit_delta=0.0), repaired on attempt 2/3 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: SyntaxError: Identifier 'div' has already been declared)) |

## 2027-01-01 11:20: run `20270101-112012-tools`

Plan tools, done; served as `Ajax-9B`.

Serving: engine_commit `826e33c1ab`; binary_sha256 `635182cb6fae64f4a168fbc4e1b6d9924df0d1307ca096146dc33505d421f06d`; served_model `{"object": "list", "data": [{"id": "Ajax-9B", "object": "model", "created": 1798802412, "o`; chip `Apple M5 Ultra; 274877906944`

### checks

| check | result |
|---|---|
| tools | pass: 5/5 tool cases right |

## 2027-01-01 11:18: run `20270101-111828-structured`

Plan structured, done; served as `Ajax-9B`.

Serving: engine_commit `826e33c1ab`; binary_sha256 `635182cb6fae64f4a168fbc4e1b6d9924df0d1307ca096146dc33505d421f06d`; served_model `{"object": "list", "data": [{"id": "Ajax-9B", "object": "model", "created": 1798802308, "o`; chip `Apple M5 Ultra; 274877906944`

### checks

| check | result |
|---|---|
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |

## 2027-01-01 10:57: run `20270101-105754-logic`

Plan logic, done; served as `Ajax-9B`.

Serving: engine_commit `826e33c1ab`; binary_sha256 `635182cb6fae64f4a168fbc4e1b6d9924df0d1307ca096146dc33505d421f06d`; served_model `{"object": "list", "data": [{"id": "Ajax-9B", "object": "model", "created": 1798801074, "o`; chip `Apple M5 Ultra; 274877906944`

### suite

| check | passed |
|---|---:|
| mmlu | 44/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 106.7 | 16384 | 1881.8 | 0.0 | 17.63 | - |
| thinking on | 7/10 (70.0%) | 150.7 | 50176 | 19311.0 | 52766.8 | 128.15 | river-capacity, scheduling-csp, dedup-invariant |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 4/6 (66.7%) | 75.4 | 63.3 | 0.84 | ocr-code, multi-image-compare |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 102.9 | 46.8 | 2.20x | 4/4 | 2.72 tok/rnd (58%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | FAIL: logic (thinking on): 7/10 right (missed: river-capacity, scheduling-csp, dedup-invariant); 0 errors, 3 cut at 50176 tok, 10/10 reasoned (avg 52766 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 44/57 (77.2%, 57 subj x 1); 0 errors, 5 cut, 89.1 tok/s (106s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 110.4 tok/s (80s) |
| prefill | pass: 4386 tokens 1784.4 tok/s (2.458 s), 17572 tokens 1998.0 tok/s (8.795 s), 34992 tokens 1939.8 tok/s (18.039 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 23652 tokens; turn1 13110 tok @ 1892.9 tok/s (6.926s), warm cache 88.8% (avg ttft 1.28s), 15.4 s |
| structured | FAIL: 0/18 obey, drafted == plain 12/12; a bad regex -> 400; failed json_object/greedy, json_object/sampled, json_object/thinking, json_schema/greedy, json_schema/sampled, json_schema/thinking, guided_json/greedy, guided_json/sampled, guided_json/thinking, regex/greedy, regex/sampled, regex/thinking, choice/greedy, choice/sampled, choice/thinking, grammar/greedy, grammar/sampled, grammar/thinking |
| tools | FAIL: 1/5 tool cases right; failed required (400 {"error": {"message": "tool_choice \"required\" or a named function on backend 'qwen27': libtfgrammar.dylib is required for structured output and required tool calls (HTTP 400 when missing); restore t); named (400 {"error": {"message": "tool_choice \"required\" or a named function on backend 'qwen27': libtfgrammar.dylib is required for structured output and required tool calls (HTTP 400 when missing); restore t); named/thinking (400 {"error": {"message": "tool_choice \"required\" or a named function on backend 'qwen27': libtfgrammar.dylib is required for structured output and required tool calls (HTTP 400 when missing); restore t); named/stream (400 {"error": {"message": "tool_choice \"required\" or a named function on backend 'qwen27': libtfgrammar.dylib is required for structured output and required tool calls (HTTP 400 when missing); restore t) |
| vision | FAIL: vision: 4/6 right (missed: ocr-code, multi-image-compare); 0 errors, 0 cut, 75.4 tok/s |
| speculative | pass: drafted 102.9 vs plain 46.8 tok/s (2.20x); greedy parity 4/4 exact; engine 2.72 tok/rnd, 58% accept, 26.5 ms/rnd |

