# DeepSeek-V4.1-Flash-1214 (EXL3 3.0bpw mcg + 6bpw dense + DSpark) on 1x Apple M5 Ultra (256 GB unified), macOS

Target `dsv41-1214-exl3-3bpw-mcg-m5`: DeepSeek-V4.1-Flash-1214 EXL3 3.0bpw mcg + 6bpw dense + 8bpw head + hybrid DSpark + vision (1M shared KV pool, Metal 4 NAX) on one 256 GB Apple M5 Ultra. Engine: TensorFold native, Metal 4 NAX (dsv41_metal EXL3 NAX + hybrid DSpark). Weights: EXL3 3.0bpw mcg + 6bpw dense, 763B params, 207.0 GiB weights, 395.8 GiB disk (206.99 GiB EXL3 3.0bpw + 188.83 GiB packed Engram). Recipe: [github.com/cantkow/deepseek-v41-flash-1214-exl3-m5-ultra](https://github.com/cantkow/deepseek-v41-flash-1214-exl3-m5-ultra). Rendered from `stats/dsv41-1214-exl3-3bpw-mcg-m5.json` (4 runs); aggregate tok/s, total (a stream).

## 2026-12-15 06:17: run `20261215-061704-voxel-coral`

Plan voxel-coral, done; served as `DeepSeek-V4.1-Flash-1214-EXL3-3.0bpw-mcg`.

Serving: engine_commit `8cf1d914ad`; binary_sha256 `369262b87771df2ad89be9c0d87d3c7ca5698b938d5788357e1c86feda0e641c`; served_model `{"object": "list", "data": [{"id": "DeepSeek-V4.1-Flash-1214-EXL3-3.0bpw-mcg", "object": "`; chip `Apple M5 Ultra; 274877906944; 235520`; suite_commit `b3b0ef38b8bc`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Sunken Coral Metro Station | both | FAIL | 6/6 | 6 | 16 | 103 | 48.1 | 77.2 |

![The Sunken Coral Metro Station](voxel/dsv41-1214-exl3-3bpw-mcg-m5/sunken-coral-metro.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/dsv41-1214-exl3-3bpw-mcg-m5/sunken-coral-metro.scene.html) · [local scene html](voxel/dsv41-1214-exl3-3bpw-mcg-m5/sunken-coral-metro.scene.html) · [turntable / storyboard](voxel/dsv41-1214-exl3-3bpw-mcg-m5/sunken-coral-metro.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene sunken-coral-metro --open`

### checks

| check | result |
|---|---|
| voxel-sunken-coral-metro | FAIL: 0/2 voxel 'sunken-coral-metro' clean (77.2 tok/s); z-fighting worst=103px, coplanar=16, dup_voxels=6; failed: direct: duplicate/overlapping voxels (4 > 0), coplanar z-fighting face pairs (16 = 16 same-normal + 0 doubleside-opposing > 0); thinking: duplicate/overlapping voxels (6 > 0), coplanar z-fighting face pairs (12 = 12 same-normal + 0 doubleside-opposing > 0), visual z-fighting detected during 3D rotation (worst angle 103 px across 6 patches, threshold 32 px) |

## 2026-12-15 06:03: run `20261215-060328-voxel`

Plan voxel, done; served as `DeepSeek-V4.1-Flash-1214-EXL3-3.0bpw-mcg`.

Serving: engine_commit `8cf1d914ad`; binary_sha256 `369262b87771df2ad89be9c0d87d3c7ca5698b938d5788357e1c86feda0e641c`; served_model `{"object": "list", "data": [{"id": "DeepSeek-V4.1-Flash-1214-EXL3-3.0bpw-mcg", "object": "`; chip `Apple M5 Ultra; 274877906944; 235520`; suite_commit `b3b0ef38b8bc`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Terraced Aqueduct & Botanical Glasshouse | both | FAIL | 6/6 | 26 | 88 | 41 | 28.3 | 85.8 |

![The Terraced Aqueduct & Botanical Glasshouse](voxel/dsv41-1214-exl3-3bpw-mcg-m5/terraced-aqueduct-glasshouse.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/dsv41-1214-exl3-3bpw-mcg-m5/terraced-aqueduct-glasshouse.scene.html) · [local scene html](voxel/dsv41-1214-exl3-3bpw-mcg-m5/terraced-aqueduct-glasshouse.scene.html) · [turntable / storyboard](voxel/dsv41-1214-exl3-3bpw-mcg-m5/terraced-aqueduct-glasshouse.turntable.png) · [z-fighting heatmap](voxel/dsv41-1214-exl3-3bpw-mcg-m5/terraced-aqueduct-glasshouse.zfight-heatmap.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene terraced-aqueduct-glasshouse --open`

### checks

| check | result |
|---|---|
| voxel-terraced-aqueduct | FAIL: 0/2 voxel 'terraced-aqueduct-glasshouse' clean (85.8 tok/s); z-fighting worst=41px, coplanar=88, dup_voxels=26; failed: direct: duplicate/overlapping voxels (26 > 0), coplanar z-fighting face pairs (78 = 78 same-normal + 0 doubleside-opposing > 0); thinking: duplicate/overlapping voxels (4 > 0), coplanar z-fighting face pairs (88 = 88 same-normal + 0 doubleside-opposing > 0), visual z-fighting detected during 3D rotation (worst angle 41 px across 5 patches, threshold 32 px) |

## 2026-12-15 03:23: run `20261215-032352-quick`

Plan quick, done; served as `DeepSeek-V4.1-Flash-1214-EXL3-3.0bpw-mcg`.

Serving: engine_commit `8cf1d914ad`; binary_sha256 `369262b87771df2ad89be9c0d87d3c7ca5698b938d5788357e1c86feda0e641c`; served_model `{"object": "list", "data": [{"id": "DeepSeek-V4.1-Flash-1214-EXL3-3.0bpw-mcg", "object": "`; chip `Apple M5 Ultra; 274877906944; 235520`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 91.3 (91.3) | 151.5 (151.5) | 142.5 (142.5) | 146.9 (146.9) | 0.00-0.01 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 4.085 | 4.043 | 76% | 30.7 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 92.3 (92.3) | 152.4 (152.4) | 140.3 (140.3) | 148.7 (148.7) | 0.00-0.00 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 4.085 | 4.043 | 76% | 30.62 | 1 |

### suite

| check | passed |
|---|---:|
| mmlu | 50/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 64.2 | 16384 | 491.1 | 0.0 | 7.65 | - |
| thinking on | 10/10 (100.0%) | 58.6 | 50176 | 409.8 | 1123.5 | 6.99 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 33.4 | 29.7 | 0.89 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 119.0 | 57.6 | 2.07x | 4/4 | 2.89 tok/rnd (63%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 5%; total = 5120.00M  use |
| ttft-hello | pass: cold-direct: 74ms (cached=0/15) [OK]; hello-direct: 52ms (cached=0/6) [OK]; warm-direct: 5ms (cached=6/6) [OK]; hello-thinking: 213ms (content 475ms) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1123 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 50/57 (87.7%, 57 subj x 1); 0 errors, 0 cut, 37.8 tok/s (36s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 58.3 tok/s (40s) |
| prefill | pass: 4120 tokens 3104.7 tok/s (1.327 s), 8216 tokens 3676.1 tok/s (2.235 s), 16408 tokens 4027.5 tok/s (4.074 s), 32793 tokens 4222.1 tok/s (7.767 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 22056 tokens; turn1 12181 tok @ 3337.3 tok/s (3.65s), warm cache 88.8% (avg ttft 0.96s), 10.2 s |
| story | pass: direct: 72.2 tok/s, 520w, ttft=0.12s [OK]; thinking: 78.9 tok/s, 475w, rt=281, ttft=3.65s [OK] |
| asm | FAIL: 3/4 ASM checks right (125.1 tok/s); failed: apple-silicon-asm(direct): missing macOS Apple Silicon syscall (x16 + svc #0x80) or Mach-O libc call (bl _printf/_puts/_write) |
| chain | pass: 4/4 chained turns; hello: ttft=137ms, cached=0/32 [OK]; gay-frogs-story: 499w @ 125.0 tok/s, ttft=134ms [OK]; linux-x86-asm: ttft=537ms, cached=54/774 [OK]; baker-fisherman-breakup: ttft=503ms, cached=773/1343 [OK] |
| tools | pass: 1/1 tool cases right; not tested (features.structured = false): required, named, named/thinking, named/stream |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 33.4 tok/s |
| speculative | pass: drafted 119.0 vs plain 57.6 tok/s (2.07x); greedy parity 4/4 exact; engine 2.89 tok/rnd, 63% accept, 24.3 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 4587 prompt tokens (cached 4508) against 4586; cached 4579 of 4586; ttft resumed 0.066s, cold 0.205s |
| urls | pass: public 200; loopback 400; http 400 |

## 2026-12-15 03:22: run `20261215-032227-prefill`

Plan prefill, done; served as `DeepSeek-V4.1-Flash-1214-EXL3-3.0bpw-mcg`.

Serving: engine_commit `8cf1d914ad`; binary_sha256 `369262b87771df2ad89be9c0d87d3c7ca5698b938d5788357e1c86feda0e641c`; served_model `{"object": "list", "data": [{"id": "DeepSeek-V4.1-Flash-1214-EXL3-3.0bpw-mcg", "object": "`; chip `Apple M5 Ultra; 274877906944; 235520`; suite_commit `b3b0ef38b8bc`

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 11%; total = 5120.00M  us |
| prefill-off | pass: 2071 tokens 1961.2 tok/s (1.056 s), 8214 tokens 3528.4 tok/s (2.328 s), 32792 tokens 4216.5 tok/s (7.777 s), 131094 tokens 4234.4 tok/s (30.959 s) |
| prefill-thinking | pass: 2097 tokens 2294.3 tok/s (0.914 s), 8240 tokens 3603.0 tok/s (2.287 s), 32816 tokens 4199.6 tok/s (7.814 s), 131120 tokens 4223.8 tok/s (31.043 s) |
| memory-busy | measured: mac: System-wide memory free percentage: 5%; total = 5120.00M  use |

