# DeepSeek-V4.1-Flash-1214 (EXL3 2.5bpw mcg + 6bpw dense + DSpark) on 1x Apple M5 Ultra (256 GB unified), macOS

Target `dsv41-1214-exl3-2p5bpw-mcg-m5`: DeepSeek-V4.1-Flash-1214 EXL3 2.5bpw mcg + 6bpw dense + 8bpw head + hybrid DSpark + vision (1M shared KV pool, Metal 4 NAX) on one 256 GB Apple M5 Ultra. Engine: TensorFold native, Metal 4 NAX (dsv41_metal EXL3 NAX + hybrid DSpark). Weights: EXL3 2.5bpw mcg + 6bpw dense, 763B params, 175.3 GiB weights, 364.2 GiB disk (175.35 GiB EXL3 2.5bpw + 188.83 GiB packed Engram). Recipe: [github.com/cantkow/deepseek-v41-flash-1214-exl3-m5-ultra](https://github.com/cantkow/deepseek-v41-flash-1214-exl3-m5-ultra). Rendered from `stats/dsv41-1214-exl3-2p5bpw-mcg-m5.json` (9 runs); aggregate tok/s, total (a stream).

## 2026-12-15 02:34: run `20261215-023439-quick`

Plan quick, done; served as `DeepSeek-V4.1-Flash-1214-EXL3-2.5bpw-mcg`.

Serving: engine_commit `e76b7e0f99`; binary_sha256 `387352c057c3cfcf1ffef88560f1cf7476c7221ae1a9113e76ef1459f42c3eaa`; served_model `{"object": "list", "data": [{"id": "DeepSeek-V4.1-Flash-1214-EXL3-2.5bpw-mcg", "object": "`; chip `Apple M5 Ultra; 274877906944; 235520`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 87.4 (87.4) | 172.0 (172.0) | 137.2 (137.2) | 143.3 (143.3) | 0.00-0.01 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 6.25 | 6.25 | 84% | 46.31 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 87.0 (87.0) | 168.2 (168.2) | 137.0 (137.0) | 144.2 (144.2) | 0.00-0.01 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 6.25 | 6.25 | 84% | 46.61 | 1 |

### suite

| check | passed |
|---|---:|
| mmlu | 48/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 80.7 | 16384 | 555.7 | 0.0 | 6.88 | - |
| thinking on | 10/10 (100.0%) | 60.0 | 50176 | 306.9 | 785.4 | 5.12 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 35.5 | 32.0 | 0.9 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 120.2 | 57.5 | 2.09x | 3/4 | 6.25 tok/rnd (84%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 21%; total = 5120.00M  us |
| ttft-hello | pass: cold-direct: 464ms (cached=0/15) [OK]; hello-direct: 6ms (cached=6/6) [OK]; warm-direct: 4ms (cached=6/6) [OK]; hello-thinking: 41ms (content 408ms) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 785 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 48/57 (84.2%, 57 subj x 1); 0 errors, 0 cut, 56.1 tok/s (25s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 76.3 tok/s (29s) |
| prefill | pass: 4119 tokens 2984.8 tok/s (1.38 s), 8217 tokens 3637.5 tok/s (2.259 s), 16408 tokens 3985.4 tok/s (4.117 s), 32790 tokens 4168.6 tok/s (7.866 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 22039 tokens; turn1 12172 tok @ 3424.9 tok/s (3.554s), warm cache 88.8% (avg ttft 0.97s), 9.6 s |
| story | pass: direct: 72.1 tok/s, 475w, ttft=0.01s [OK]; thinking: 97.3 tok/s, 421w, rt=986, ttft=12.34s [OK] |
| asm | FAIL: 3/4 ASM checks right (129.3 tok/s); failed: apple-silicon-asm(direct): missing macOS Apple Silicon syscall (x16 + svc #0x80) or Mach-O libc call (bl _printf/_puts/_write) |
| chain | pass: 4/4 chained turns; hello: ttft=4ms, cached=32/32 [OK]; gay-frogs-story: 500w @ 121.3 tok/s, ttft=133ms [OK]; linux-x86-asm: ttft=531ms, cached=56/760 [OK]; baker-fisherman-breakup: ttft=313ms, cached=759/1024 [OK] |
| tools | pass: 1/1 tool cases right; not tested (features.structured = false): required, named, named/thinking, named/stream |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 35.5 tok/s |
| speculative | FAIL: drafted 120.2 vs plain 57.5 tok/s (2.09x); greedy parity 3/4 (diff: structured); engine 6.25 tok/rnd, 84% accept, 52.0 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 4585 prompt tokens (cached 4508) against 4584; cached 4577 of 4584; ttft resumed 0.069s, cold 0.211s |
| urls | pass: public 200; loopback 400; http 400 |

## 2026-12-15 02:16: run `20261215-021639-prefill`

Plan prefill, done; served as `DeepSeek-V4.1-Flash-1214-EXL3-2.5bpw-mcg`.

Serving: engine_commit `e76b7e0f99`; binary_sha256 `387352c057c3cfcf1ffef88560f1cf7476c7221ae1a9113e76ef1459f42c3eaa`; served_model `{"object": "list", "data": [{"id": "DeepSeek-V4.1-Flash-1214-EXL3-2.5bpw-mcg", "object": "`; chip `Apple M5 Ultra; 274877906944; 235520`; suite_commit `b3b0ef38b8bc`

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 25%; total = 5120.00M  us |
| prefill-off | pass: 2069 tokens 1933.6 tok/s (1.07 s), 8219 tokens 3302.1 tok/s (2.489 s), 32790 tokens 4163.8 tok/s (7.875 s), 131093 tokens 4215.2 tok/s (31.1 s) |
| prefill-thinking | pass: 2097 tokens 2306.9 tok/s (0.909 s), 8241 tokens 3584.6 tok/s (2.299 s), 32816 tokens 4161.3 tok/s (7.886 s), 131119 tokens 4163.0 tok/s (31.496 s) |
| memory-busy | measured: mac: System-wide memory free percentage: 19%; total = 5120.00M  us |

## 2026-12-15 00:47: run `20261215-004734-prefill`

Plan prefill, done; served as `DeepSeek-V4.1-Flash-1214-EXL3-2.5bpw-mcg`.

Serving: engine_commit `dcb25b2d67`; binary_sha256 `5a090011b59d8f8196821d8164f40e1836c750b63b6f0916ad4c758a07568ff3`; served_model `{"object": "list", "data": [{"id": "DeepSeek-V4.1-Flash-1214-EXL3-2.5bpw-mcg", "object": "`; chip `Apple M5 Ultra; 274877906944; 235520`; suite_commit `b3b0ef38b8bc`

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 17%; total = 6144.00M  us |
| prefill-off | pass: 2073 tokens 2179.8 tok/s (0.951 s), 8215 tokens 3130.7 tok/s (2.624 s), 32790 tokens 3533.4 tok/s (9.28 s), 131096 tokens 3515.1 tok/s (37.295 s) |
| prefill-thinking | pass: 2098 tokens 2091.7 tok/s (1.003 s), 8243 tokens 3088.4 tok/s (2.669 s), 32819 tokens 3507.1 tok/s (9.358 s), 131120 tokens 3496.3 tok/s (37.502 s) |
| memory-busy | measured: mac: System-wide memory free percentage: 17%; total = 6144.00M  us |

## 2026-12-15 00:41: run `20261215-004137-quick`

Plan quick, done; served as `DeepSeek-V4.1-Flash-1214-EXL3-2.5bpw-mcg`.

Serving: engine_commit `dcb25b2d67`; binary_sha256 `5a090011b59d8f8196821d8164f40e1836c750b63b6f0916ad4c758a07568ff3`; served_model `{"object": "list", "data": [{"id": "DeepSeek-V4.1-Flash-1214-EXL3-2.5bpw-mcg", "object": "`; chip `Apple M5 Ultra; 274877906944; 235520`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 98.1 (98.1) | 177.2 (177.2) | 120.7 (120.7) | 135.7 (135.7) | 0.00-0.01 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 6.25 | 6.25 | 84% | 47.01 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 100.0 (100.0) | 179.0 (179.0) | 121.5 (121.5) | 138.0 (138.0) | 0.00-0.00 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 6.25 | 6.25 | 84% | 46.43 | 1 |

### suite

| check | passed |
|---|---:|
| mmlu | 49/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 64.6 | 16384 | 486.0 | 0.0 | 7.52 | - |
| thinking on | 10/10 (100.0%) | 55.6 | 50176 | 357.8 | 1011.8 | 6.43 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 36.5 | 32.3 | 0.89 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 122.2 | 57.3 | 2.13x | 3/4 | 6.25 tok/rnd (84%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 24%; total = 7168.00M  us |
| ttft-hello | pass: cold-direct: 251ms (cached=0/15) [OK]; hello-direct: 47ms (cached=0/6) [OK]; warm-direct: 4ms (cached=6/6) [OK]; hello-thinking: 125ms (content 333ms) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1011 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 49/57 (86.0%, 57 subj x 1); 0 errors, 0 cut, 38.8 tok/s (34s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 59.4 tok/s (37s) |
| prefill | pass: 4120 tokens 2363.7 tok/s (1.743 s), 8218 tokens 2954.0 tok/s (2.782 s), 16409 tokens 3269.4 tok/s (5.019 s), 32791 tokens 3384.7 tok/s (9.688 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 22117 tokens; turn1 12250 tok @ 2879.6 tok/s (4.254s), warm cache 88.8% (avg ttft 1.07s), 10.7 s |
| story | pass: direct: 75.2 tok/s, 425w, ttft=0.10s [OK]; thinking: 78.7 tok/s, 446w, rt=332, ttft=4.17s [OK] |
| asm | FAIL: 3/4 ASM checks right (128.2 tok/s); failed: apple-silicon-asm(direct): missing macOS Apple Silicon syscall (x16 + svc #0x80) or Mach-O libc call (bl _printf/_puts/_write) |
| chain | pass: 4/4 chained turns; hello: ttft=40ms, cached=31/32 [OK]; gay-frogs-story: 501w @ 116.2 tok/s, ttft=117ms [OK]; linux-x86-asm: ttft=501ms, cached=54/729 [OK]; baker-fisherman-breakup: ttft=277ms, cached=728/961 [OK] |
| tools | pass: 1/1 tool cases right; not tested (features.structured = false): required, named, named/thinking, named/stream |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 36.5 tok/s |
| speculative | FAIL: drafted 122.2 vs plain 57.3 tok/s (2.13x); greedy parity 3/4 (diff: structured); engine 6.25 tok/rnd, 84% accept, 51.1 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 4585 prompt tokens (cached 4508) against 4584; cached 4577 of 4584; ttft resumed 0.062s, cold 0.178s |
| urls | pass: public 200; loopback 400; http 400 |

## 2026-12-14 20:41: run `20261214-204136-voxel-coral`

Plan voxel-coral, done; served as `DeepSeek-V4.1-Flash-1214-EXL3-2.5bpw-mcg`.

Serving: engine_commit `748fc72a6e`; binary_sha256 `73e22840f62742704db19be29629193daaf3efa903a75c30546745c8fb06b4ea`; served_model `{"object": "list", "data": [{"id": "DeepSeek-V4.1-Flash-1214-EXL3-2.5bpw-mcg", "object": "`; chip `Apple M5 Ultra; 274877906944; 235520`; suite_commit `b3b0ef38b8bc`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Sunken Coral Metro Station | both | FAIL | 6/6 | 1024 | 1024 | 32 | 43.8 | 98.7 |

![The Sunken Coral Metro Station](voxel/dsv41-1214-exl3-2p5bpw-mcg-m5/sunken-coral-metro.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/dsv41-1214-exl3-2p5bpw-mcg-m5/sunken-coral-metro.scene.html) · [local scene html](voxel/dsv41-1214-exl3-2p5bpw-mcg-m5/sunken-coral-metro.scene.html) · [turntable / storyboard](voxel/dsv41-1214-exl3-2p5bpw-mcg-m5/sunken-coral-metro.turntable.png) · [z-fighting heatmap](voxel/dsv41-1214-exl3-2p5bpw-mcg-m5/sunken-coral-metro.zfight-heatmap.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene sunken-coral-metro --open`

### checks

| check | result |
|---|---|
| voxel-sunken-coral-metro | FAIL: 0/2 voxel 'sunken-coral-metro' clean (98.7 tok/s); z-fighting worst=32px, coplanar=1024, dup_voxels=1024; failed: direct: duplicate/overlapping voxels (1024 > 0), coplanar z-fighting face pairs (1024 = 1024 same-normal + 0 doubleside-opposing > 0); thinking: visual z-fighting detected during 3D rotation (worst angle 32 px across 3 patches, threshold 32 px) |

## 2026-12-14 20:12: run `20261214-201247-voxel`

Plan voxel, done; served as `DeepSeek-V4.1-Flash-1214-EXL3-2.5bpw-mcg`.

Serving: engine_commit `748fc72a6e`; binary_sha256 `73e22840f62742704db19be29629193daaf3efa903a75c30546745c8fb06b4ea`; served_model `{"object": "list", "data": [{"id": "DeepSeek-V4.1-Flash-1214-EXL3-2.5bpw-mcg", "object": "`; chip `Apple M5 Ultra; 274877906944; 235520`; suite_commit `b3b0ef38b8bc`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Terraced Aqueduct & Botanical Glasshouse | both | FAIL | 6/6 | 1 | 1 | 48 | 31.0 | 97.2 |

![The Terraced Aqueduct & Botanical Glasshouse](voxel/dsv41-1214-exl3-2p5bpw-mcg-m5/terraced-aqueduct-glasshouse.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/dsv41-1214-exl3-2p5bpw-mcg-m5/terraced-aqueduct-glasshouse.scene.html) · [local scene html](voxel/dsv41-1214-exl3-2p5bpw-mcg-m5/terraced-aqueduct-glasshouse.scene.html) · [turntable / storyboard](voxel/dsv41-1214-exl3-2p5bpw-mcg-m5/terraced-aqueduct-glasshouse.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene terraced-aqueduct-glasshouse --open`

### checks

| check | result |
|---|---|
| voxel-terraced-aqueduct | FAIL: 0/2 voxel 'terraced-aqueduct-glasshouse' clean (97.2 tok/s); z-fighting worst=48px, coplanar=1, dup_voxels=1; failed: direct: duplicate/overlapping voxels (1 > 0), coplanar z-fighting face pairs (1 = 1 same-normal + 0 doubleside-opposing > 0); thinking: visual z-fighting detected during 3D rotation (worst angle 48 px across 3 patches, threshold 32 px) |

## 2026-12-14 19:35: run `20261214-193551-voxel-coral`

Plan voxel-coral, done; served as `DeepSeek-V4.1-Flash-1214-EXL3-2.5bpw-mcg`.

Serving: engine_commit `748fc72a6e`; binary_sha256 `73e22840f62742704db19be29629193daaf3efa903a75c30546745c8fb06b4ea`; served_model `{"object": "list", "data": [{"id": "DeepSeek-V4.1-Flash-1214-EXL3-2.5bpw-mcg", "object": "`; chip `Apple M5 Ultra; 274877906944; 235520`; suite_commit `b3b0ef38b8bc`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Sunken Coral Metro Station | both | FAIL | 6/6 | 538 | 3228 | 5652 | 26.2 | 90.3 |

![The Sunken Coral Metro Station](voxel/dsv41-1214-exl3-2p5bpw-mcg-m5/sunken-coral-metro.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/dsv41-1214-exl3-2p5bpw-mcg-m5/sunken-coral-metro.scene.html) · [local scene html](voxel/dsv41-1214-exl3-2p5bpw-mcg-m5/sunken-coral-metro.scene.html) · [turntable / storyboard](voxel/dsv41-1214-exl3-2p5bpw-mcg-m5/sunken-coral-metro.turntable.png) · [z-fighting heatmap](voxel/dsv41-1214-exl3-2p5bpw-mcg-m5/sunken-coral-metro.zfight-heatmap.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene sunken-coral-metro --open`

### checks

| check | result |
|---|---|
| voxel-sunken-coral-metro | FAIL: 0/2 voxel 'sunken-coral-metro' clean (90.3 tok/s); z-fighting worst=5652px, coplanar=3228, dup_voxels=538; failed: direct: duplicate/overlapping voxels (538 > 0), coplanar z-fighting face pairs (3228 = 3228 same-normal + 0 doubleside-opposing > 0), visual z-fighting detected during 3D rotation (worst angle 5652 px across 35 patches, threshold 32 px); thinking: finish=length, scene did not expose window.__VOXEL_HARNESS within 18s |

## 2026-12-14 19:23: run `20261214-192345-voxel`

Plan voxel, done; served as `DeepSeek-V4.1-Flash-1214-EXL3-2.5bpw-mcg`.

Serving: engine_commit `748fc72a6e`; binary_sha256 `73e22840f62742704db19be29629193daaf3efa903a75c30546745c8fb06b4ea`; served_model `{"object": "list", "data": [{"id": "DeepSeek-V4.1-Flash-1214-EXL3-2.5bpw-mcg", "object": "`; chip `Apple M5 Ultra; 274877906944; 235520`; suite_commit `b3b0ef38b8bc`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Terraced Aqueduct & Botanical Glasshouse | both | FAIL | 6/6 | 10 | 82 | 14 | 11.2 | 90.8 |

![The Terraced Aqueduct & Botanical Glasshouse](voxel/dsv41-1214-exl3-2p5bpw-mcg-m5/terraced-aqueduct-glasshouse.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/dsv41-1214-exl3-2p5bpw-mcg-m5/terraced-aqueduct-glasshouse.scene.html) · [local scene html](voxel/dsv41-1214-exl3-2p5bpw-mcg-m5/terraced-aqueduct-glasshouse.scene.html) · [turntable / storyboard](voxel/dsv41-1214-exl3-2p5bpw-mcg-m5/terraced-aqueduct-glasshouse.turntable.png) · [z-fighting heatmap](voxel/dsv41-1214-exl3-2p5bpw-mcg-m5/terraced-aqueduct-glasshouse.zfight-heatmap.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene terraced-aqueduct-glasshouse --open`

### checks

| check | result |
|---|---|
| voxel-terraced-aqueduct | FAIL: 0/2 voxel 'terraced-aqueduct-glasshouse' clean (90.8 tok/s); z-fighting worst=14px, coplanar=82, dup_voxels=10; failed: direct: duplicate/overlapping voxels (10 > 0), coplanar z-fighting face pairs (82 = 82 same-normal + 0 doubleside-opposing > 0); thinking: finish=length, missing runnable HTML scene |

## 2026-12-14 18:49: run `20261214-184942-quick`

Plan quick, done; served as `DeepSeek-V4.1-Flash-1214-EXL3-2.5bpw-mcg`.

Serving: engine_commit `748fc72a6e`; binary_sha256 `73e22840f62742704db19be29629193daaf3efa903a75c30546745c8fb06b4ea`; served_model `{"object": "list", "data": [{"id": "DeepSeek-V4.1-Flash-1214-EXL3-2.5bpw-mcg", "object": "`; chip `Apple M5 Ultra; 274877906944; 235520`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 93.3 (93.3) | 172.8 (172.8) | 117.5 (117.5) | 139.8 (139.8) | 0.00-0.01 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 3.979 | 3.958 | 75% | 30.41 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 93.5 (93.5) | 172.6 (172.6) | 117.5 (117.5) | 140.0 (140.0) | 0.00-0.01 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 3.979 | 3.958 | 75% | 30.4 | 1 |

### suite

| check | passed |
|---|---:|
| mmlu | 49/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 67.9 | 16384 | 615.2 | 0.0 | 9.06 | - |
| thinking on | 10/10 (100.0%) | 59.1 | 50176 | 372.7 | 1026.2 | 6.31 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 140.4 | 32.3 | 0.23 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 120.2 | 54.7 | 2.20x | 3/4 | 3.15 tok/rnd (65%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 23%; total = 6144.00M  us |
| ttft-hello | pass: cold-direct: 263ms (cached=0/15) [OK]; hello-direct: 5ms (cached=6/6) [OK]; warm-direct: 4ms (cached=6/6) [OK]; hello-thinking: 6ms (content 224ms) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1026 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 49/57 (86.0%, 57 subj x 1); 0 errors, 0 cut, 51.9 tok/s (27s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 70.6 tok/s (32s) |
| prefill | pass: 4119 tokens 2685.1 tok/s (1.534 s), 8213 tokens 3007.3 tok/s (2.731 s), 16409 tokens 3300.9 tok/s (4.971 s), 32790 tokens 3389.1 tok/s (9.675 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 22048 tokens; turn1 12181 tok @ 2913.4 tok/s (4.181s), warm cache 88.8% (avg ttft 1.08s), 10.7 s |
| story | pass: direct: 75.0 tok/s, 441w, ttft=0.01s [OK]; thinking: 78.9 tok/s, 483w, rt=261, ttft=3.38s [OK] |
| asm | FAIL: 2/4 ASM checks right (123.4 tok/s); failed: apple-silicon-asm(direct): missing macOS Apple Silicon syscall (x16 + svc #0x80) or Mach-O libc call (bl _printf/_puts/_write); apple-silicon-asm(thinking): missing macOS Apple Silicon syscall (x16 + svc #0x80) or Mach-O libc call (bl _printf/_puts/_write) |
| chain | pass: 4/4 chained turns; hello: ttft=5ms, cached=32/32 [OK]; gay-frogs-story: 521w @ 119.7 tok/s, ttft=42ms [OK]; linux-x86-asm: ttft=48ms, cached=798/799 [OK]; baker-fisherman-breakup: ttft=49ms, cached=966/967 [OK] |
| tools | pass: 1/1 tool cases right; not tested (features.structured = false): required, named, named/thinking, named/stream |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 140.4 tok/s |
| speculative | FAIL: drafted 120.2 vs plain 54.7 tok/s (2.20x); greedy parity 3/4 (diff: prose); engine 3.15 tok/rnd, 65% accept, 26.2 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 4585 prompt tokens (cached 4585) against 4584; cached 4584 of 4584; ttft resumed 0.014s, cold 0.013s |
| urls | pass: public 200; loopback 400; http 400 |

