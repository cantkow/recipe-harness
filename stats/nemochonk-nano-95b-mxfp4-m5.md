# Mistral 5 Nano Preview (NemoChonk-95B-A7B MXFP4) on 1x Apple M5 Ultra (256 GB unified), macOS

Target `nemochonk-nano-95b-mxfp4-m5`: Mistral 5 Nano Preview (NemoChonk-95B-A7B MXFP4/BF16 + Metal 4.1 NAX Q4a/Q8 decode, GPU sampler, coupled MTP-3 + copy_drafts M=1..16, 1M DSA NAX + parallel top-k, double-buffered MoE NAX64, shared-KV Pixtral vision, xgrammar structured output, prompt caching, --no-thinking default, 1M native context, 1 stream) on TensorFold native Metal 4.1 NAX (Apple M5 Ultra). Engine: TensorFold native, Metal 4.1 NAX (mistral5 MXFP4/BF16, NAX Q4a/Q8 decode, GPU sampler, coupled MTP-3+copies, 1M DSA NAX, Pixtral vision, Tekken v15). Weights: MXFP4 (Official), 95B-A7B params, 58.9 GiB weights. Recipe: [github.com/cantkow/nemochonk-nano-95b-mxfp4-m5-ultra](https://github.com/cantkow/nemochonk-nano-95b-mxfp4-m5-ultra). Rendered from `stats/nemochonk-nano-95b-mxfp4-m5.json` (17 runs); aggregate tok/s, total (a stream).

## 2027-01-02 00:33: run `20270102-003306-logic`

Plan logic, done; served as `NemoChonk.2026.Nano.95BA7B.MXFP4-MiSTRAL`.

Serving: engine_commit `efae7cbff9`; binary_sha256 `2f25533afb2688b0f87acc659d84beff377fa02b96dae3ff642299d91846907d`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Nano.95BA7B.MXFP4-MiSTRAL", "object": "`; chip `Apple M5 Ultra; 274877906944`

### suite

| check | passed |
|---|---:|
| mmlu | 43/57 |
| gsm8k | 48/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 161.3 | 16384 | 706.5 | 0.0 | 4.38 | scheduling-csp |
| thinking on | 10/10 (100.0%) | 144.3 | 50176 | 618.4 | 1924.3 | 4.29 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 43.8 | 10.3 | 0.24 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 164.1 | 108.9 | 1.51x | 4/4 | 2.65 tok/rnd (27%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: scheduling-csp); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1924 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 43/57 (75.4%, 57 subj x 1); 0 errors, 0 cut, 140.5 tok/s (29s) |
| gsm8k | measured: gsm8k (thinking off): 48/50 (96.0%); 0 errors, 1 cut, 176.8 tok/s (77s) |
| prefill | pass: 4391 tokens 6391.6 tok/s (0.687 s), 17543 tokens 6207.7 tok/s (2.826 s), 34958 tokens 7108.2 tok/s (4.918 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21191 tokens; turn1 11760 tok @ 5201.2 tok/s (2.261s), warm cache 88.5% (avg ttft 0.47s), 5.8 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 43.8 tok/s |
| speculative | pass: drafted 164.1 vs plain 108.9 tok/s (1.51x); greedy parity 4/4 exact; engine 2.65 tok/rnd, 27% accept, 16.2 ms/rnd |

## 2026-12-19 18:15: run `20261219-181510-prefill-1m`

Plan prefill-1m, done; served as `NemoChonk.2026.Nano.95BA7B.MXFP4-MiSTRAL`.

Serving: engine_commit `778434d913`; binary_sha256 `248bef7c086ba0a4c4739e2eab205ef0c7bdf2a3860ff9492052ee878b752ccb`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Nano.95BA7B.MXFP4-MiSTRAL", "object": "`; chip `Apple M5 Ultra; 274877906944`

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 66%; total = 1024.00M  us |
| prefill-off | pass: 4414 tokens 4207.8 tok/s (1.049 s), 34987 tokens 7140.2 tok/s (4.9 s), 130976 tokens 6524.3 tok/s (20.075 s), 262260 tokens 5623.4 tok/s (46.637 s), 524398 tokens 4229.3 tok/s (123.991 s), 1024336 tokens 2878.8 tok/s (355.816 s) |
| memory-busy | measured: mac: System-wide memory free percentage: 33%; total = 1024.00M  us |

## 2026-12-19 18:12: run `20261219-181228-logic`

Plan logic, done; served as `NemoChonk.2026.Nano.95BA7B.MXFP4-MiSTRAL`.

Serving: engine_commit `778434d913`; binary_sha256 `248bef7c086ba0a4c4739e2eab205ef0c7bdf2a3860ff9492052ee878b752ccb`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Nano.95BA7B.MXFP4-MiSTRAL", "object": "`; chip `Apple M5 Ultra; 274877906944`

### suite

| check | passed |
|---|---:|
| mmlu | 37/57 |
| gsm8k | 40/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 215.0 | 16384 | 578.1 | 1640.8 | 2.69 | - |
| thinking on | 10/10 (100.0%) | 217.4 | 50176 | 520.6 | 1564.0 | 2.4 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 142.9 | 39.3 | 0.28 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 443.1 | 271.9 | 1.63x | 4/4 | 2.28 tok/rnd (50%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1564 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 37/57 (64.9%, 57 subj x 1); 0 errors, 1 cut, 164.8 tok/s (19s) |
| gsm8k | measured: gsm8k (thinking off): 40/50 (80.0%); 0 errors, 0 cut, 239.3 tok/s (32s) |
| prefill | pass: 4420 tokens 6500.0 tok/s (0.68 s), 17528 tokens 7261.0 tok/s (2.414 s), 34984 tokens 7096.1 tok/s (4.93 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21226 tokens; turn1 11593 tok @ 6092.0 tok/s (1.903s), warm cache 88.5% (avg ttft 0.42s), 6.4 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | FAIL: 3/5 tool cases right; failed named (calls ['book_flight', 'book_flight']); named/stream (calls ['book_flight', 'book_flight']) |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 142.9 tok/s |
| speculative | pass: drafted 443.1 vs plain 271.9 tok/s (1.63x); greedy parity 4/4 exact; engine 2.28 tok/rnd, 50% accept, 5.2 ms/rnd |

## 2026-12-19 07:33: run `20261219-073346-prefill-1m`

Plan prefill-1m, done; served as `NemoChonk.2026.Nano.95BA7B.MXFP4-MiSTRAL`.

Serving: engine_commit `425299932d`; binary_sha256 `32a9ac7ef483b8585034f9642bba37c06bee4ef6aba09c24a0c4c5fe6388c206`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Nano.95BA7B.MXFP4-MiSTRAL", "object": "`; chip `Apple M5 Ultra; 274877906944`

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 61%; total = 1024.00M  us |
| prefill-off | pass: 4394 tokens 6739.3 tok/s (0.652 s), 35026 tokens 6873.2 tok/s (5.096 s), 131068 tokens 6283.5 tok/s (20.859 s), 262175 tokens 5455.8 tok/s (48.054 s), 524369 tokens 4174.5 tok/s (125.611 s), 1023681 tokens 2913.9 tok/s (351.306 s) |
| memory-busy | measured: mac: System-wide memory free percentage: 61%; total = 1024.00M  us |

## 2026-12-19 07:30: run `20261219-073001-logic`

Plan logic, done; served as `NemoChonk.2026.Nano.95BA7B.MXFP4-MiSTRAL`.

Serving: engine_commit `425299932d`; binary_sha256 `32a9ac7ef483b8585034f9642bba37c06bee4ef6aba09c24a0c4c5fe6388c206`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Nano.95BA7B.MXFP4-MiSTRAL", "object": "`; chip `Apple M5 Ultra; 274877906944`

### suite

| check | passed |
|---|---:|
| mmlu | 37/57 |
| gsm8k | 40/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 200.4 | 16384 | 748.4 | 2174.9 | 3.73 | - |
| thinking on | 10/10 (100.0%) | 196.8 | 50176 | 520.7 | 1543.1 | 2.65 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 142.2 | 39.3 | 0.28 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 385.8 | 274.4 | 1.41x | 4/4 | 2.01 tok/rnd (56%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1543 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 37/57 (64.9%, 57 subj x 1); 0 errors, 1 cut, 146.1 tok/s (22s) |
| gsm8k | measured: gsm8k (thinking off): 40/50 (80.0%); 0 errors, 1 cut, 230.1 tok/s (40s) |
| prefill | pass: 4406 tokens 6303.3 tok/s (0.699 s), 17490 tokens 7024.1 tok/s (2.49 s), 34961 tokens 6856.4 tok/s (5.099 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21226 tokens; turn1 11641 tok @ 5855.6 tok/s (1.988s), warm cache 88.6% (avg ttft 0.43s), 6.5 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | FAIL: 3/5 tool cases right; failed named (calls ['book_flight', 'book_flight']); named/stream (calls ['book_flight', 'book_flight']) |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 142.2 tok/s |
| speculative | pass: drafted 385.8 vs plain 274.4 tok/s (1.41x); greedy parity 4/4 exact; engine 2.01 tok/rnd, 56% accept, 5.2 ms/rnd |

## 2026-12-18 04:29: run `20261218-042900-voxel-coral`

Plan voxel-coral, done; served as `NemoChonk.2026.Nano.95BA7B.MXFP4-MiSTRAL`.

Serving: engine_commit `6c49255154`; binary_sha256 `c7a27048844a420fdad0ad9349d17afac00f75c4d7866b68f2ca77e1fdb84b26`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Nano.95BA7B.MXFP4-MiSTRAL", "object": "`; chip `Apple M5 Ultra; 274877906944`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Sunken Coral Metro Station | both | FAIL | 6/6 | 93 | 98 | 343 | 34.5 | 136.9 |

![The Sunken Coral Metro Station](voxel/nemochonk-nano-95b-mxfp4-m5/sunken-coral-metro.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/nemochonk-nano-95b-mxfp4-m5/sunken-coral-metro.scene.html) · [local scene html](voxel/nemochonk-nano-95b-mxfp4-m5/sunken-coral-metro.scene.html) · [turntable / storyboard](voxel/nemochonk-nano-95b-mxfp4-m5/sunken-coral-metro.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene sunken-coral-metro --open`

### checks

| check | result |
|---|---|
| voxel-sunken-coral-metro | FAIL: 1/2 voxel 'sunken-coral-metro' clean, 2/2 rendered (136.9 tok/s); z-fighting worst=343px, coplanar=98, dup_voxels=93; failed: direct: duplicate/overlapping voxels (93 > 0), coplanar z-fighting face pairs (98 = 98 same-normal + 0 doubleside-opposing > 0), visual z-fighting detected during 3D rotation (worst angle 343 px across 6 patches, threshold 32 px) |

## 2026-12-18 04:21: run `20261218-042146-voxel`

Plan voxel, done; served as `NemoChonk.2026.Nano.95BA7B.MXFP4-MiSTRAL`.

Serving: engine_commit `6c49255154`; binary_sha256 `c7a27048844a420fdad0ad9349d17afac00f75c4d7866b68f2ca77e1fdb84b26`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Nano.95BA7B.MXFP4-MiSTRAL", "object": "`; chip `Apple M5 Ultra; 274877906944`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Terraced Aqueduct & Botanical Glasshouse | both | FAIL | 6/6 | 16 | 108 | 20 | 44.0 | 139.6 |

![The Terraced Aqueduct & Botanical Glasshouse](voxel/nemochonk-nano-95b-mxfp4-m5/terraced-aqueduct-glasshouse.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/nemochonk-nano-95b-mxfp4-m5/terraced-aqueduct-glasshouse.scene.html) · [local scene html](voxel/nemochonk-nano-95b-mxfp4-m5/terraced-aqueduct-glasshouse.scene.html) · [turntable / storyboard](voxel/nemochonk-nano-95b-mxfp4-m5/terraced-aqueduct-glasshouse.turntable.png) · [z-fighting heatmap](voxel/nemochonk-nano-95b-mxfp4-m5/terraced-aqueduct-glasshouse.zfight-heatmap.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene terraced-aqueduct-glasshouse --open`

### checks

| check | result |
|---|---|
| voxel-terraced-aqueduct | FAIL: 1/2 voxel 'terraced-aqueduct-glasshouse' clean, 2/2 rendered (139.6 tok/s); z-fighting worst=20px, coplanar=108, dup_voxels=16; failed: direct: duplicate/overlapping voxels (16 > 0), coplanar z-fighting face pairs (108 = 108 same-normal + 0 doubleside-opposing > 0) |

## 2026-12-18 03:18: run `20261218-031827-voxel-coral-high`

Plan voxel-coral-high, done; served as `NemoChonk.2026.Nano.95BA7B.MXFP4-MiSTRAL`.

Serving: engine_commit `6c49255154`; binary_sha256 `c7a27048844a420fdad0ad9349d17afac00f75c4d7866b68f2ca77e1fdb84b26`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Nano.95BA7B.MXFP4-MiSTRAL", "object": "`; chip `Apple M5 Ultra; 274877906944`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Sunken Coral Metro Station | thinking | FAIL | 6/6 | 1 | 1 | 0 | 51.5 | 123.7 |

![The Sunken Coral Metro Station](voxel/nemochonk-nano-95b-mxfp4-m5/sunken-coral-metro.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/nemochonk-nano-95b-mxfp4-m5/sunken-coral-metro.scene.html) · [local scene html](voxel/nemochonk-nano-95b-mxfp4-m5/sunken-coral-metro.scene.html) · [turntable / storyboard](voxel/nemochonk-nano-95b-mxfp4-m5/sunken-coral-metro.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene sunken-coral-metro --open`

### checks

| check | result |
|---|---|
| voxel-sunken-coral-metro | FAIL: 0/1 voxel 'sunken-coral-metro' clean (123.7 tok/s); z-fighting worst=0px, coplanar=1, dup_voxels=1; failed: thinking: duplicate/overlapping voxels (1 > 0), coplanar z-fighting face pairs (1 = 1 same-normal + 0 doubleside-opposing > 0) |

## 2026-12-18 03:09: run `20261218-030919-voxel-high`

Plan voxel-high, done; served as `NemoChonk.2026.Nano.95BA7B.MXFP4-MiSTRAL`.

Serving: engine_commit `6c49255154`; binary_sha256 `c7a27048844a420fdad0ad9349d17afac00f75c4d7866b68f2ca77e1fdb84b26`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Nano.95BA7B.MXFP4-MiSTRAL", "object": "`; chip `Apple M5 Ultra; 274877906944`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Terraced Aqueduct & Botanical Glasshouse | thinking | FAIL | 6/6 | 0 | 0 | 0 | - | 119.4 |

![The Terraced Aqueduct & Botanical Glasshouse](voxel/nemochonk-nano-95b-mxfp4-m5/terraced-aqueduct-glasshouse.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/nemochonk-nano-95b-mxfp4-m5/terraced-aqueduct-glasshouse.scene.html) · [local scene html](voxel/nemochonk-nano-95b-mxfp4-m5/terraced-aqueduct-glasshouse.scene.html).

Run yourself: `python3 -m harness voxel <target-or-url> --scene terraced-aqueduct-glasshouse --open`

### checks

| check | result |
|---|---|
| voxel-terraced-aqueduct | FAIL: 0/1 voxel 'terraced-aqueduct-glasshouse' clean (119.4 tok/s); failed: thinking: scene did not expose window.__VOXEL_HARNESS within 18s (exceptions: Error: Duplicate voxel rejected: -14,7,14; at setVoxel (voxel-terraced-aqueduct.thinking.scene.html:353:25); at addCitrus (voxel-terraced-aqueduct.thinking.scene.html:618:3); at voxel-terraced-aqueduct.thinking.scene.html:650:1) |

## 2026-12-18 02:58: run `20261218-025800-logic`

Plan logic, done; served as `NemoChonk.2026.Nano.95BA7B.MXFP4-MiSTRAL`.

Serving: engine_commit `6c49255154`; binary_sha256 `c7a27048844a420fdad0ad9349d17afac00f75c4d7866b68f2ca77e1fdb84b26`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Nano.95BA7B.MXFP4-MiSTRAL", "object": "`; chip `Apple M5 Ultra; 274877906944`

### suite

| check | passed |
|---|---:|
| mmlu | 33/57 |
| gsm8k | 37/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 175.3 | 16384 | 580.4 | 1717.3 | 3.31 | - |
| thinking on | 10/10 (100.0%) | 168.4 | 50176 | 597.0 | 1848.1 | 3.55 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 119.6 | 36.3 | 0.3 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 169.8 | 113.5 | 1.50x | 4/4 | 1.98 tok/rnd (54%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1848 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 33/57 (57.9%, 57 subj x 1); 0 errors, 1 cut, 115.5 tok/s (23s) |
| gsm8k | measured: gsm8k (thinking off): 37/50 (74.0%); 0 errors, 1 cut, 171.3 tok/s (44s) |
| prefill | pass: 4396 tokens 6005.5 tok/s (0.732 s), 17486 tokens 6606.0 tok/s (2.647 s), 35022 tokens 6365.3 tok/s (5.502 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21392 tokens; turn1 11752 tok @ 5281.8 tok/s (2.225s), warm cache 88.6% (avg ttft 0.49s), 7.5 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | FAIL: 3/5 tool cases right; failed named (calls ['book_flight', 'book_flight']); named/stream (calls ['book_flight', 'book_flight']) |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 119.6 tok/s |
| speculative | pass: drafted 169.8 vs plain 113.5 tok/s (1.50x); greedy parity 4/4 exact; engine 1.98 tok/rnd, 54% accept, 11.6 ms/rnd |

## 2026-12-18 01:20: run `20261218-012002-prefill-1m`

Plan prefill-1m, done; served as `NemoChonk.2026.Nano.95BA7B.MXFP4-MiSTRAL`.

Serving: engine_commit `c6937527ce`; binary_sha256 `ae9711a9b3b24958bb9aac724152580facd68a661b6cce1ba5a64ededfc5a361`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Nano.95BA7B.MXFP4-MiSTRAL", "object": "`; chip `Apple M5 Ultra; 274877906944`

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 65%; total = 10240.00M  u |
| prefill-off | pass: 4425 tokens 6624.3 tok/s (0.668 s), 34964 tokens 6685.3 tok/s (5.23 s), 131012 tokens 5553.5 tok/s (23.591 s), 262293 tokens 4418.3 tok/s (59.365 s), 524204 tokens 3089.6 tok/s (169.667 s), 1023766 tokens 1971.0 tok/s (519.426 s) |
| memory-busy | measured: mac: System-wide memory free percentage: 65%; total = 10240.00M  u |

## 2026-12-18 01:16: run `20261218-011629-logic`

Plan logic, done; served as `NemoChonk.2026.Nano.95BA7B.MXFP4-MiSTRAL`.

Serving: engine_commit `c6937527ce`; binary_sha256 `ae9711a9b3b24958bb9aac724152580facd68a661b6cce1ba5a64ededfc5a361`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Nano.95BA7B.MXFP4-MiSTRAL", "object": "`; chip `Apple M5 Ultra; 274877906944`

### suite

| check | passed |
|---|---:|
| mmlu | 34/57 |
| gsm8k | 39/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 180.3 | 16384 | 861.7 | 2548.5 | 4.78 | - |
| thinking on | 10/10 (100.0%) | 174.5 | 50176 | 753.7 | 2460.5 | 4.32 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 124.6 | 35.7 | 0.29 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 179.9 | 116.2 | 1.55x | 4/4 | 2.15 tok/rnd (55%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2460 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 34/57 (59.6%, 57 subj x 1); 0 errors, 1 cut, 140.3 tok/s (20s) |
| gsm8k | measured: gsm8k (thinking off): 39/50 (78.0%); 0 errors, 1 cut, 190.7 tok/s (43s) |
| prefill | pass: 4396 tokens 6620.5 tok/s (0.664 s), 17554 tokens 6833.0 tok/s (2.569 s), 35045 tokens 6694.4 tok/s (5.235 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21408 tokens; turn1 11754 tok @ 6288.9 tok/s (1.869s), warm cache 0.0% (avg ttft 2.68s), 18.1 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | FAIL: 3/5 tool cases right; failed named (calls ['book_flight', 'book_flight']); named/stream (calls ['book_flight', 'book_flight']) |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 124.6 tok/s |
| speculative | pass: drafted 179.9 vs plain 116.2 tok/s (1.55x); greedy parity 4/4 exact; engine 2.15 tok/rnd, 55% accept, 12.0 ms/rnd |

## 2026-12-18 00:59: run `20261218-005933-voxel-coral`

Plan voxel-coral, done; served as `NemoChonk.2026.Nano.95BA7B.MXFP4-MiSTRAL`.

Serving: engine_commit `c6937527ce`; binary_sha256 `ae9711a9b3b24958bb9aac724152580facd68a661b6cce1ba5a64ededfc5a361`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Nano.95BA7B.MXFP4-MiSTRAL", "object": "`; chip `Apple M5 Ultra; 274877906944`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Sunken Coral Metro Station | both | FAIL | - | 0 | 0 | 0 | - | 127.7 |

Run yourself: `python3 -m harness voxel <target-or-url> --scene sunken-coral-metro --open`

### checks

| check | result |
|---|---|
| voxel-sunken-coral-metro | FAIL: 0/2 voxel 'sunken-coral-metro' clean (127.7 tok/s); failed: direct: finish=length, missing runnable HTML scene; thinking: finish=length, missing runnable HTML scene |

## 2026-12-18 00:46: run `20261218-004619-voxel`

Plan voxel, done; served as `NemoChonk.2026.Nano.95BA7B.MXFP4-MiSTRAL`.

Serving: engine_commit `c6937527ce`; binary_sha256 `ae9711a9b3b24958bb9aac724152580facd68a661b6cce1ba5a64ededfc5a361`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Nano.95BA7B.MXFP4-MiSTRAL", "object": "`; chip `Apple M5 Ultra; 274877906944`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Terraced Aqueduct & Botanical Glasshouse | both | FAIL | - | 0 | 0 | 0 | - | 127.7 |

Run yourself: `python3 -m harness voxel <target-or-url> --scene terraced-aqueduct-glasshouse --open`

### checks

| check | result |
|---|---|
| voxel-terraced-aqueduct | FAIL: 0/2 voxel 'terraced-aqueduct-glasshouse' clean (127.7 tok/s); failed: direct: finish=length, missing runnable HTML scene; thinking: finish=length, missing runnable HTML scene |

## 2026-12-18 00:00: run `20261218-000030-logic`

Plan logic, done; served as `NemoChonk.2026.Nano.95BA7B.MXFP4-MiSTRAL`.

Serving: engine_commit `92543f85dc`; binary_sha256 `ae9711a9b3b24958bb9aac724152580facd68a661b6cce1ba5a64ededfc5a361`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Nano.95BA7B.MXFP4-MiSTRAL", "object": "`; chip `Apple M5 Ultra; 274877906944`

### suite

| check | passed |
|---|---:|
| mmlu | 34/57 |
| gsm8k | 39/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 178.1 | 16384 | 870.2 | 2604.9 | 4.89 | - |
| thinking on | 10/10 (100.0%) | 170.9 | 50176 | 713.9 | 2303.4 | 4.18 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 124.9 | 35.7 | 0.29 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 177.5 | 115.6 | 1.54x | 4/4 | 2.17 tok/rnd (54%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2303 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 34/57 (59.6%, 57 subj x 1); 0 errors, 1 cut, 138.6 tok/s (20s) |
| gsm8k | measured: gsm8k (thinking off): 39/50 (78.0%); 0 errors, 1 cut, 188.0 tok/s (43s) |
| prefill | pass: 4389 tokens 6570.4 tok/s (0.668 s), 17522 tokens 6807.3 tok/s (2.574 s), 34962 tokens 6591.6 tok/s (5.304 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21433 tokens; turn1 11774 tok @ 6187.1 tok/s (1.903s), warm cache 0.0% (avg ttft 2.7s), 17.9 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | FAIL: 3/5 tool cases right; failed named (calls ['book_flight', 'book_flight']); named/stream (calls ['book_flight', 'book_flight']) |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 124.9 tok/s |
| speculative | pass: drafted 177.5 vs plain 115.6 tok/s (1.54x); greedy parity 4/4 exact; engine 2.17 tok/rnd, 54% accept, 12.2 ms/rnd |

## 2026-12-17 22:58: run `20261217-225815-logic`

Plan logic, done; served as `NemoChonk.2026.Nano.95BA7B.MXFP4-MiSTRAL`.

Serving: engine_commit `96e447ac05`; binary_sha256 `d353fc7ea2ece63ed4ece0ef593280fe2e49d3caef01b572aa11edb7b63fe565`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Nano.95BA7B.MXFP4-MiSTRAL", "object": "`; chip `Apple M5 Ultra; 274877906944`

### suite

| check | passed |
|---|---:|
| mmlu | 34/57 |
| gsm8k | 38/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 115.3 | 16384 | 779.4 | 2274.9 | 6.76 | - |
| thinking on | 10/10 (100.0%) | 115.5 | 50176 | 701.0 | 2205.5 | 6.07 | - |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2205 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 34/57 (59.6%, 57 subj x 1); 0 errors, 1 cut, 102.5 tok/s (27s) |
| gsm8k | measured: gsm8k (thinking off): 38/50 (76.0%); 0 errors, 1 cut, 113.0 tok/s (72s) |
| prefill | pass: 4395 tokens 6899.5 tok/s (0.637 s), 17461 tokens 7040.7 tok/s (2.48 s), 35000 tokens 6888.4 tok/s (5.081 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21425 tokens; turn1 11786 tok @ 6415.9 tok/s (1.837s), warm cache 0.0% (avg ttft 2.62s), 20.9 s |
| structured | pass: 18/18 obey; a bad regex -> 400 |
| tools | FAIL: 3/5 tool cases right; failed named (calls ['book_flight', 'book_flight']); named/stream (calls ['book_flight', 'book_flight']) |

## 2026-12-17 22:24: run `20261217-222419-logic`

Plan logic, done; served as `NemoChonk.2026.Nano.95BA7B.MXFP4-MiSTRAL`.

Serving: engine_commit `18d1e8e7d1`; binary_sha256 `a62514969679846a2d988928444923ec964627f2bbc5196e4e3860954dd53afc`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Nano.95BA7B.MXFP4-MiSTRAL", "object": "`; chip `Apple M5 Ultra; 274877906944`

### suite

| check | passed |
|---|---:|
| mmlu | 34/57 |
| gsm8k | 38/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 114.0 | 16384 | 790.3 | 2367.5 | 6.93 | - |
| thinking on | 10/10 (100.0%) | 115.4 | 50176 | 695.6 | 2189.1 | 6.03 | - |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2189 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 34/57 (59.6%, 57 subj x 1); 0 errors, 1 cut, 102.7 tok/s (27s) |
| gsm8k | measured: gsm8k (thinking off): 38/50 (76.0%); 0 errors, 1 cut, 112.7 tok/s (73s) |
| prefill | pass: 4405 tokens 6829.5 tok/s (0.645 s), 17493 tokens 7033.8 tok/s (2.487 s), 34979 tokens 6831.8 tok/s (5.12 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21346 tokens; turn1 11706 tok @ 6386.3 tok/s (1.833s), warm cache 0.0% (avg ttft 2.6s), 20.6 s |
| tools | pass: 1/1 tool cases right; not tested (features.structured = false): required, named, named/thinking, named/stream |

