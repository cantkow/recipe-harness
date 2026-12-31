# Ling-3.2-flash EXL3 3bpw-mcg-sw4 on 1x Apple M5 Ultra (512 GB unified), macOS

Target `ling-32-flash-exl3-3bpw-mcg-sw4-m5`: Ling-3.2-flash (inclusionAI/Ling-3.2-flash, 72L hybrid 7:1 KDA+MLA, 512E top-8 MoE + external Metal 4 DFlash2 + BF16 Qwen3-VL Vision, native 262K context) EXL3 3bpw-mcg-sw4 (3.18 eff. bpw: 3.0 bpw mcg L08..L63 + 4.0 bpw mcg L04..L07 & L64..L71, v3 exact TG-SRAM + per_group_g + block_actorder + intra_tile_weights, 65,536-token tool-calibrated streaming Hessian calibration, verbatim BF16 backbones, SwiGLU limit=10 on L64..L71), TensorFold native Metal 4 NAX (packed Q4_g64 ks4/ks8 + 4-SG BN=128 BF16 GEMM + BK=192/64-split MLA + NAX qlat/uv decode + GPU BlitEncoder snapshots + R=16384 prefill) on one Apple M5 Ultra (512 GB unified, macOS). Engine: TensorFold native, Metal 4 NAX. Weights: EXL3 3.0bpw (mcg-sw4), 573B params, 238.9 GiB weights, 241.1 GiB disk (238.90 GiB EXL3 3.0bpw + 2.18 GiB DFlash2 drafter). Recipe: [github.com/cantkow/ling-32-flash-exl3-m5-ultra](https://github.com/cantkow/ling-32-flash-exl3-m5-ultra). Rendered from `stats/ling-32-flash-exl3-3bpw-mcg-sw4-m5.json` (5 runs); aggregate tok/s, total (a stream).

## 2026-12-18 03:15: run `20261218-031544-quick`

Plan quick, done; served as `Ling-3.2-flash`.

Serving: engine_commit `0587ea66b`; binary_sha256 `413afe16b7f0f4bcaa486012805ff68f8c98ce79ec399c0efcff34e369f32aa9`; served_model `{"object": "list", "data": [{"id": "Ling-3.2-flash", "object": "model", "created": 1797563`; chip `Apple M5 Ultra; 549755813888`; suite_commit `b3b0ef38b8bc-dirty`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 63.4 (63.4) | 106.9 (106.9) | 79.7 (79.7) | 102.2 (102.2) | 0.69-0.75 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 4.267 | 5.483 | 59% | 48.45 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 63.4 (63.4) | 107.8 (107.8) | 80.0 (80.0) | 102.9 (102.9) | 0.10-0.56 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 4.267 | 5.483 | 59% | 48.21 | 1 |

### suite

| check | passed |
|---|---:|
| mmlu | 48/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 56.8 | 16384 | 763.3 | 0.0 | 13.43 | - |
| thinking on | 10/10 (100.0%) | 56.5 | 50176 | 685.4 | 1463.8 | 12.14 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 37.0 | 44.0 | 1.19 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 95.3 | 37.7 | 2.53x | 4/4 |  |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 43%; total = 2048.00M  us |
| ttft-hello | pass: cold-direct: 151ms (cached=0/40) [OK]; hello-direct: 54ms (cached=12/23) [OK]; warm-direct: 50ms (cached=12/23) [OK]; hello-thinking: 92ms (content 653ms) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1463 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 48/57 (84.2%, 57 subj x 1); 0 errors, 3 cut, 49.7 tok/s (166s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 60.0 tok/s (89s) |
| prefill | pass: 4143 tokens 1268.1 tok/s (3.267 s), 8237 tokens 1338.3 tok/s (6.155 s), 16431 tokens 1322.2 tok/s (12.427 s), 32815 tokens 1157.1 tok/s (28.359 s) |
| agentic-hermes | pass: right; 7 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 34846 tokens; turn1 13205 tok @ 1267.8 tok/s (10.416s), warm cache 83.2% (avg ttft 4.75s), 45.7 s |
| story | pass: direct: 57.4 tok/s, 730w, ttft=0.79s [OK]; thinking: 82.0 tok/s, 487w, rt=8225, ttft=106.19s [OK] |
| chain | pass: 4/4 chained turns; hello: ttft=413ms, cached=12/22 [OK]; gay-frogs-story: 566w @ 53.8 tok/s, ttft=746ms [OK]; linux-x86-asm: ttft=1484ms, cached=12/860 [OK]; baker-fisherman-breakup: ttft=1195ms, cached=853/1437 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 37.0 tok/s |
| speculative | pass: drafted 95.3 vs plain 37.7 tok/s (2.53x); greedy parity 4/4 exact |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 5579 prompt tokens (cached 0) against 5578; cached 5542 of 5578; ttft resumed 0.871s, cold 4.593s |

## 2026-12-17 05:41: run `20261217-054150-quick`

Plan quick, done; served as `Ling-3.2-flash`.

Serving: engine_commit `1789f1025`; binary_sha256 `af506bee242682ef27a3c4c269135c52355e9fca0a6eca1d49793987011adcc5`; served_model `{"object": "list", "data": [{"id": "Ling-3.2-flash", "object": "model", "created": 1797486`; chip `Apple M5 Ultra; 549755813888`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 63.9 (63.9) | 105.4 (105.4) | 80.1 (80.1) | 96.0 (96.0) | 0.15-0.56 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 4.0 | 5.75 | 52% | 46.33 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 63.8 (63.8) | 105.4 (105.4) | 80.1 (80.1) | 96.0 (96.0) | 0.15-0.56 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 4.0 | 5.75 | 52% | 46.34 | 1 |

### suite

| check | passed |
|---|---:|
| mmlu | 48/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 51.6 | 16384 | 625.9 | 0.0 | 12.14 | - |
| thinking on | 10/10 (100.0%) | 50.3 | 50176 | 709.4 | 1634.6 | 14.1 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 58.1 | 52.2 | 0.9 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 92.2 | 38.0 | 2.43x | 4/4 |  |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 43%; total = 2048.00M  us |
| ttft-hello | pass: cold-direct: 145ms (cached=0/40) [OK]; hello-direct: 91ms (cached=0/23) [OK]; warm-direct: 92ms (cached=0/23) [OK]; hello-thinking: 91ms (content 636ms) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1634 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 48/57 (84.2%, 57 subj x 1); 0 errors, 3 cut, 42.1 tok/s (196s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 48.9 tok/s (109s) |
| prefill | pass: 4141 tokens 1523.5 tok/s (2.718 s), 8239 tokens 1486.9 tok/s (5.541 s), 16431 tokens 1386.7 tok/s (11.849 s), 32815 tokens 1173.2 tok/s (27.97 s) |
| agentic-hermes | pass: right; 7 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 34823 tokens; turn1 13201 tok @ 1351.5 tok/s (9.768s), warm cache 83.2% (avg ttft 4.17s), 42.0 s |
| story | pass: direct: 53.6 tok/s, 730w, ttft=0.76s [OK]; thinking: 79.9 tok/s, 487w, rt=8225, ttft=109.67s [OK] |
| chain | pass: 4/4 chained turns; hello: ttft=768ms, cached=12/22 [OK]; gay-frogs-story: 566w @ 55.0 tok/s, ttft=140ms [OK]; linux-x86-asm: ttft=942ms, cached=807/860 [OK]; baker-fisherman-breakup: ttft=896ms, cached=1416/1461 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 58.1 tok/s |
| speculative | pass: drafted 92.2 vs plain 38.0 tok/s (2.43x); greedy parity 4/4 exact |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 5579 prompt tokens (cached 0) against 5578; cached 5565 of 5578; ttft resumed 0.225s, cold 3.826s |

## 2026-12-17 02:11: run `20261217-021153-voxel-coral`

Plan voxel-coral, done; served as `Ling-3.2-flash`.

Serving: engine_commit `b715135f3`; binary_sha256 `f87e8ebe2082fced34f7574ec597be4a0ee1b4b472632c81b86ff67d55ce57b1`; served_model `{"object": "list", "data": [{"id": "Ling-3.2-flash", "object": "model", "created": 1797473`; chip `Apple M5 Ultra; 549755813888`; suite_commit `b3b0ef38b8bc`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Sunken Coral Metro Station | both | FAIL | 6/6 | 0 | 0 | 0 | - | 67.6 |

![The Sunken Coral Metro Station](voxel/ling-32-flash-exl3-3bpw-mcg-sw4-m5/sunken-coral-metro.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/ling-32-flash-exl3-3bpw-mcg-sw4-m5/sunken-coral-metro.scene.html) · [local scene html](voxel/ling-32-flash-exl3-3bpw-mcg-sw4-m5/sunken-coral-metro.scene.html).

Run yourself: `python3 -m harness voxel <target-or-url> --scene sunken-coral-metro --open`

### checks

| check | result |
|---|---|
| voxel-sunken-coral-metro | FAIL: 0/2 voxel 'sunken-coral-metro' clean (67.6 tok/s); failed: direct: scene did not expose window.__VOXEL_HARNESS within 18s (exceptions: SyntaxError: Invalid or unexpected token); thinking: finish=length, scene did not expose window.__VOXEL_HARNESS within 18s |

## 2026-12-17 01:40: run `20261217-014019-voxel`

Plan voxel, done; served as `Ling-3.2-flash`.

Serving: engine_commit `b715135f3`; binary_sha256 `f87e8ebe2082fced34f7574ec597be4a0ee1b4b472632c81b86ff67d55ce57b1`; served_model `{"object": "list", "data": [{"id": "Ling-3.2-flash", "object": "model", "created": 1797471`; chip `Apple M5 Ultra; 549755813888`; suite_commit `b3b0ef38b8bc`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Terraced Aqueduct & Botanical Glasshouse | both | FAIL | 6/6 | 5 | 46 | 906 | 55.2 | 37.2 |

![The Terraced Aqueduct & Botanical Glasshouse](voxel/ling-32-flash-exl3-3bpw-mcg-sw4-m5/terraced-aqueduct-glasshouse.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/ling-32-flash-exl3-3bpw-mcg-sw4-m5/terraced-aqueduct-glasshouse.scene.html) · [local scene html](voxel/ling-32-flash-exl3-3bpw-mcg-sw4-m5/terraced-aqueduct-glasshouse.scene.html) · [turntable / storyboard](voxel/ling-32-flash-exl3-3bpw-mcg-sw4-m5/terraced-aqueduct-glasshouse.turntable.png) · [z-fighting heatmap](voxel/ling-32-flash-exl3-3bpw-mcg-sw4-m5/terraced-aqueduct-glasshouse.zfight-heatmap.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene terraced-aqueduct-glasshouse --open`

### checks

| check | result |
|---|---|
| voxel-terraced-aqueduct | FAIL: 0/2 voxel 'terraced-aqueduct-glasshouse' clean (37.2 tok/s); z-fighting worst=906px, coplanar=46, dup_voxels=5; failed: direct: duplicate/overlapping voxels (5 > 0), coplanar z-fighting face pairs (46 = 46 same-normal + 0 doubleside-opposing > 0), visual z-fighting detected during 3D rotation (worst angle 906 px across 38 patches, threshold 32 px); thinking: finish=length, missing runnable HTML scene |

## 2026-12-17 00:36: run `20261217-003650-quick`

Plan quick, done; served as `Ling-3.2-flash`.

Serving: engine_commit `b715135f3`; binary_sha256 `f87e8ebe2082fced34f7574ec597be4a0ee1b4b472632c81b86ff67d55ce57b1`; served_model `{"object": "list", "data": [{"id": "Ling-3.2-flash", "object": "model", "created": 1797467`; chip `Apple M5 Ultra; 549755813888`; suite_commit `b3b0ef38b8bc`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 64.2 (64.2) | 100.7 (100.7) | 76.5 (76.5) | 96.2 (96.2) | 0.15-0.49 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 4.129 | 5.855 | 53% | 48.92 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 64.2 (64.2) | 100.5 (100.5) | 76.5 (76.5) | 96.2 (96.2) | 0.15-0.49 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 4.129 | 5.855 | 53% | 48.94 | 1 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 51.7 | 4096 | 679.8 | 0.0 | 13.14 | - |
| thinking on | 10/10 (100.0%) | 50.3 | 50176 | 616.7 | 1427.5 | 12.25 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 62.1 | 54.0 | 0.87 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 85.0 | 36.5 | 2.33x | 4/4 | 3.37 tok/rnd (49%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 44%; total = 1024.00M  us |
| ttft-hello | pass: cold-direct: 135ms (cached=0/40) [OK]; hello-direct: 91ms (cached=0/23) [OK]; warm-direct: 92ms (cached=0/23) [OK]; hello-thinking: 92ms (content 653ms) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1427 chars), 0 leaks |
| prefill | pass: 4144 tokens 1265.7 tok/s (3.274 s), 8237 tokens 1399.4 tok/s (5.886 s), 16429 tokens 1315.3 tok/s (12.491 s), 32813 tokens 1114.8 tok/s (29.434 s) |
| agentic-hermes | pass: right; 7 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 34794 tokens; turn1 13168 tok @ 1255.5 tok/s (10.488s), warm cache 83.2% (avg ttft 4.47s), 44.1 s |
| story | pass: direct: 52.1 tok/s, 586w, ttft=0.72s [OK]; thinking: 50.7 tok/s, 519w, rt=433, ttft=8.62s [OK] |
| asm | pass: 4/4 ASM checks right (82.6 tok/s) |
| chain | pass: 4/4 chained turns; hello: ttft=431ms, cached=12/22 [OK]; gay-frogs-story: 517w @ 49.4 tok/s, ttft=139ms [OK]; linux-x86-asm: ttft=757ms, cached=714/767 [OK]; baker-fisherman-breakup: ttft=649ms, cached=1154/1199 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 62.1 tok/s |
| speculative | pass: drafted 85.0 vs plain 36.5 tok/s (2.33x); greedy parity 4/4 exact; engine 3.37 tok/rnd, 49% accept, 39.6 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 5579 prompt tokens (cached 3451) against 5578; cached 5565 of 5578; ttft resumed 0.224s, cold 1.741s |

