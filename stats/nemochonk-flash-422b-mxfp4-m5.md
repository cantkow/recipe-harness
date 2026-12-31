# Mistral 5 Flash (NemoChonk-422B-A24B MXFP4) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `nemochonk-flash-422b-mxfp4-m5`: Mistral 5 Flash (NemoChonk-422B-A24B native MXFP4 + lossless LBF11 BF16, bit-exact Tree-MTP speculative decoding, Pixtral vision, xgrammar structured output, prompt caching, thinking_budget, --no-thinking default, 1M native context, 1 stream) on TensorFold native Metal 4 NAX (Apple M5 Ultra). Engine: TensorFold native, Metal 4 NAX (nemochonk MXFP4 + lossless LBF11 BF16, Tree-MTP, Pixtral vision, Tekken v15). Weights: MXFP4 (Official), 422B-A24B params, 241.0 GiB weights, 241.0 GiB disk (Official MXFP4 routed experts + lossless LBF11 BF16 dense). Rendered from `stats/nemochonk-flash-422b-mxfp4-m5.json` (15 runs); aggregate tok/s, total (a stream).

## 2026-12-21 00:24: run `20261221-002425-prefill`

Plan prefill, running; served as `NemoChonk.2026.Flash.422BA24B.MXFP4-MiSTRAL`.

Serving: engine_commit `b376866c54`; binary_sha256 `8ffe5bfbc90dacc711eb6947e3d9e83c4a630a0959f18b36bae28cbe4cba17a0`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.MXFP4-MiSTRAL", "object"`; chip `Apple M5 Ultra; 549755813888`

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 91%; total = 3072.00M  us |
| prefill-off | pass: 2224 tokens 363.9 tok/s (6.111 s), 8748 tokens 1079.3 tok/s (8.105 s), 35050 tokens 1221.3 tok/s (28.698 s), 139849 tokens 1242.7 tok/s (112.536 s) |

## 2026-12-21 00:21: run `20261221-002154-sampling`

Plan sampling, done; served as `NemoChonk.2026.Flash.422BA24B.MXFP4-MiSTRAL`.

Serving: engine_commit `b376866c54`; binary_sha256 `8ffe5bfbc90dacc711eb6947e3d9e83c4a630a0959f18b36bae28cbe4cba17a0`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.MXFP4-MiSTRAL", "object"`; chip `Apple M5 Ultra; 549755813888`

### checks

| check | result |
|---|---|
| sampling | FAIL: 2/9 seeded replies equal on repeat and undrafted; 0 errors |

## 2026-12-19 12:57: run `20261219-125752-quick`

Plan quick, done; served as `NemoChonk.2026.Flash.422BA24B.MXFP4-MiSTRAL`.

Serving: engine_commit `8241989f0`; binary_sha256 `7cd51b5e7ca26fc51d6c1a2cbc14c9b22f802122ca65db0393fd0e8a48d1829b`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.MXFP4-MiSTRAL", "object"`; chip `Apple M5 Ultra; 549755813888`

### suite

| check | passed |
|---|---:|
| mmlu | 51/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 55.6 | 16384 | 733.8 | 0.0 | 13.2 | - |
| thinking on | 10/10 (100.0%) | 57.4 | 50176 | 483.8 | 1254.5 | 8.43 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 17.5 | 14.7 | 0.84 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 66.3 | 31.5 | 2.10x | 4/4 | 3.72 tok/rnd (47%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 95%; total = 1024.00M  us |
| ttft-hello | pass: cold-direct: 2605ms (cached=0/17) [OK]; hello-direct: 197ms (cached=0/7) [OK]; warm-direct: 119ms (cached=6/7) [OK]; hello-thinking: 282ms (content 895ms) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1254 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 51/57 (89.5%, 57 subj x 1); 0 errors, 0 cut, 42.3 tok/s (86s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 60.5 tok/s (178s) |
| prefill | pass: 4411 tokens 1574.2 tok/s (2.802 s), 8722 tokens 1145.8 tok/s (7.612 s), 17509 tokens 1416.1 tok/s (12.364 s), 34987 tokens 1372.2 tok/s (25.497 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21098 tokens; turn1 11662 tok @ 379.7 tok/s (30.713s), warm cache 88.6% (avg ttft 3.37s), 48.5 s |
| story | pass: direct: 39.8 tok/s, 388w, ttft=0.36s [OK]; thinking: 55.0 tok/s, 500w, rt=3825, ttft=77.37s [OK] |
| chain | pass: 4/4 chained turns; hello: ttft=666ms, cached=13/16 [OK]; gay-frogs-story: 499w @ 60.2 tok/s, ttft=216ms [OK]; linux-x86-asm: ttft=748ms, cached=731/777 [OK]; baker-fisherman-breakup: ttft=503ms, cached=922/963 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 17.5 tok/s |
| speculative | pass: drafted 66.3 vs plain 31.5 tok/s (2.10x); greedy parity 4/4 exact; engine 3.72 tok/rnd, 47% accept, 56.2 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 4876 prompt tokens (cached 0) against 4875; cached 4868 of 4875; ttft resumed 0.234s, cold 3.278s |
| urls | pass: public 200; loopback 400; http 400 |

## 2026-12-19 12:56: run `20261219-125636-vision-check`

Plan vision-check, done; served as `NemoChonk.2026.Flash.422BA24B.MXFP4-MiSTRAL`.

Serving: engine_commit `c3ff1ae28`; binary_sha256 `7cd51b5e7ca26fc51d6c1a2cbc14c9b22f802122ca65db0393fd0e8a48d1829b`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.MXFP4-MiSTRAL", "object"`; chip `Apple M5 Ultra; 549755813888`

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 21.0 | 29.0 | 1.38 | - |

### checks

| check | result |
|---|---|
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 21.0 tok/s |

## 2026-12-19 12:38: run `20261219-123847-speculative`

Plan speculative, done; served as `NemoChonk.2026.Flash.422BA24B.MXFP4-MiSTRAL`.

Serving: engine_commit `bc5412ffe`; binary_sha256 `5cf8ed3ceb7cd51e9dcb7726e2345dda223c16ee34ffbed437202fa037f983f8`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.MXFP4-MiSTRAL", "object"`; chip `Apple M5 Ultra; 549755813888`

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 66.4 | 31.6 | 2.10x | 4/4 | 3.72 tok/rnd (47%) |

### checks

| check | result |
|---|---|
| speculative | pass: drafted 66.4 vs plain 31.6 tok/s (2.10x); greedy parity 4/4 exact; engine 3.72 tok/rnd, 47% accept, 56.1 ms/rnd |

## 2026-12-19 12:37: run `20261219-123745-structured`

Plan structured, done; served as `NemoChonk.2026.Flash.422BA24B.MXFP4-MiSTRAL`.

Serving: engine_commit `bc5412ffe`; binary_sha256 `5cf8ed3ceb7cd51e9dcb7726e2345dda223c16ee34ffbed437202fa037f983f8`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.MXFP4-MiSTRAL", "object"`; chip `Apple M5 Ultra; 549755813888`

### checks

| check | result |
|---|---|
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |

## 2026-12-19 12:37: run `20261219-123701-sampling`

Plan sampling, done; served as `NemoChonk.2026.Flash.422BA24B.MXFP4-MiSTRAL`.

Serving: engine_commit `bc5412ffe`; binary_sha256 `5cf8ed3ceb7cd51e9dcb7726e2345dda223c16ee34ffbed437202fa037f983f8`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.MXFP4-MiSTRAL", "object"`; chip `Apple M5 Ultra; 549755813888`

### checks

| check | result |
|---|---|
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |

## 2026-12-19 12:29: run `20261219-122902-sampling`

Plan sampling, done; served as `NemoChonk.2026.Flash.422BA24B.MXFP4-MiSTRAL`.

Serving: engine_commit `bc5412ffe`; binary_sha256 `7181d7cbae922d82113d4125f814c253ee99914200b7a9e2452ca8304019d3ed`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.MXFP4-MiSTRAL", "object"`; chip `Apple M5 Ultra; 549755813888`

### checks

| check | result |
|---|---|
| sampling | FAIL: 0/9 seeded replies equal on repeat and undrafted; 0 errors |

## 2026-12-19 12:28: run `20261219-122810-speculative`

Plan speculative, done; served as `NemoChonk.2026.Flash.422BA24B.MXFP4-MiSTRAL`.

Serving: engine_commit `bc5412ffe`; binary_sha256 `7181d7cbae922d82113d4125f814c253ee99914200b7a9e2452ca8304019d3ed`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.MXFP4-MiSTRAL", "object"`; chip `Apple M5 Ultra; 549755813888`

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 66.4 | 31.6 | 2.10x | 4/4 | 3.72 tok/rnd (47%) |

### checks

| check | result |
|---|---|
| speculative | pass: drafted 66.4 vs plain 31.6 tok/s (2.10x); greedy parity 4/4 exact; engine 3.72 tok/rnd, 47% accept, 56.1 ms/rnd |

## 2026-12-19 12:28: run `20261219-122801-tools`

Plan tools, done; served as `NemoChonk.2026.Flash.422BA24B.MXFP4-MiSTRAL`.

Serving: engine_commit `bc5412ffe`; binary_sha256 `7181d7cbae922d82113d4125f814c253ee99914200b7a9e2452ca8304019d3ed`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.MXFP4-MiSTRAL", "object"`; chip `Apple M5 Ultra; 549755813888`

### checks

| check | result |
|---|---|
| tools | pass: 5/5 tool cases right |

## 2026-12-19 12:26: run `20261219-122657-structured`

Plan structured, done; served as `NemoChonk.2026.Flash.422BA24B.MXFP4-MiSTRAL`.

Serving: engine_commit `bc5412ffe`; binary_sha256 `7181d7cbae922d82113d4125f814c253ee99914200b7a9e2452ca8304019d3ed`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.MXFP4-MiSTRAL", "object"`; chip `Apple M5 Ultra; 549755813888`

### checks

| check | result |
|---|---|
| structured | FAIL: 18/18 obey, drafted == plain 11/12; a bad regex -> 400; failed guided_json/sampled drafted != plain |
| tools | pass: 5/5 tool cases right |

## 2026-12-19 11:59: run `20261219-115924-quick`

Plan quick, done; served as `NemoChonk.2026.Flash.422BA24B.MXFP4-MiSTRAL`.

Serving: engine_commit `bc5412ffe`; binary_sha256 `aa738a86632d81d207d38bc5ed643c34ddadccda377e7795af01520e22a67e81`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.MXFP4-MiSTRAL", "object"`; chip `Apple M5 Ultra; 549755813888`

### suite

| check | passed |
|---|---:|
| mmlu | 51/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 54.2 | 16384 | 825.1 | 0.0 | 15.22 | - |
| thinking on | 10/10 (100.0%) | 55.7 | 50176 | 534.0 | 1483.5 | 9.58 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 66.1 | 32.0 | 2.07x | 2/4 | 3.62 tok/rnd (46%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 95%; total = 1024.00M  us |
| ttft-hello | pass: cold-direct: 2340ms (cached=0/17) [OK]; hello-direct: 192ms (cached=0/7) [OK]; warm-direct: 115ms (cached=6/7) [OK]; hello-thinking: 280ms (content 834ms) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1483 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 51/57 (89.5%, 57 subj x 1); 0 errors, 0 cut, 42.4 tok/s (83s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 61.4 tok/s (175s) |
| prefill | pass: 4389 tokens 1567.5 tok/s (2.8 s), 8744 tokens 1145.4 tok/s (7.634 s), 17525 tokens 1411.8 tok/s (12.413 s), 34876 tokens 1367.0 tok/s (25.512 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21114 tokens; turn1 11677 tok @ 381.1 tok/s (30.643s), warm cache 88.6% (avg ttft 3.41s), 48.7 s |
| story | pass: direct: 41.0 tok/s, 500w, ttft=0.39s [OK]; thinking: 57.0 tok/s, 500w, rt=4685, ttft=89.28s [OK] |
| chain | pass: 4/4 chained turns; hello: ttft=664ms, cached=13/16 [OK]; gay-frogs-story: 500w @ 64.6 tok/s, ttft=232ms [OK]; linux-x86-asm: ttft=741ms, cached=713/759 [OK]; baker-fisherman-breakup: ttft=506ms, cached=933/974 [OK] |
| structured | FAIL: 0/18 obey, drafted == plain 12/12; a bad regex -> 400; failed json_object/greedy, json_object/sampled, json_object/thinking, json_schema/greedy, json_schema/sampled, json_schema/thinking, guided_json/greedy, guided_json/sampled, guided_json/thinking, regex/greedy, regex/sampled, regex/thinking, choice/greedy, choice/sampled, choice/thinking, grammar/greedy, grammar/sampled, grammar/thinking |
| tools | FAIL: 1/5 tool cases right; failed required (400 {"error": {"message": "tool_choice \"required\" or a named function on backend 'mistral_large5': the checkpoint has no tokenizer.json", "type": "invalid_request_error"}}); named (400 {"error": {"message": "tool_choice \"required\" or a named function on backend 'mistral_large5': the checkpoint has no tokenizer.json", "type": "invalid_request_error"}}); named/thinking (400 {"error": {"message": "tool_choice \"required\" or a named function on backend 'mistral_large5': the checkpoint has no tokenizer.json", "type": "invalid_request_error"}}); named/stream (400 {"error": {"message": "tool_choice \"required\" or a named function on backend 'mistral_large5': the checkpoint has no tokenizer.json", "type": "invalid_request_error"}}) |
| vision | measured: vision skipped: model advertises capabilities.vision = false (text-only) |
| speculative | FAIL: drafted 66.1 vs plain 32.0 tok/s (2.07x); greedy parity 2/4 (diff: prose, list); engine 3.62 tok/rnd, 46% accept, 54.7 ms/rnd |
| sampling | FAIL: 7/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 4876 prompt tokens (cached 0) against 4875; cached 4868 of 4875; ttft resumed 0.228s, cold 3.286s |
| urls | FAIL: public 400; loopback 400; http 400; unexpected: ['public'] |

## 2026-12-18 13:04: run `20261218-130440-voxel`

Plan voxel, done; served as `NemoChonk.2026.Flash.422BA24B.MXFP4-MiSTRAL`.

Serving: engine_commit `09e726937`; binary_sha256 `a356f6a09cdfa025cd17cf0eed5cbf8189f65f8dcfe5ab43c88aa817046eb571`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.MXFP4-MiSTRAL", "object"`; chip `Apple M5 Ultra; 549755813888`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Terraced Aqueduct & Botanical Glasshouse | both | FAIL | 6/6 | 66 | 104 | 139 | 36.9 | 86.7 |

![The Terraced Aqueduct & Botanical Glasshouse](voxel/nemochonk-flash-422b-mxfp4-m5/terraced-aqueduct-glasshouse.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/nemochonk-flash-422b-mxfp4-m5/terraced-aqueduct-glasshouse.scene.html) · [local scene html](voxel/nemochonk-flash-422b-mxfp4-m5/terraced-aqueduct-glasshouse.scene.html) · [turntable / storyboard](voxel/nemochonk-flash-422b-mxfp4-m5/terraced-aqueduct-glasshouse.turntable.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene terraced-aqueduct-glasshouse --open`

### checks

| check | result |
|---|---|
| voxel-terraced-aqueduct | FAIL: 0/2 voxel 'terraced-aqueduct-glasshouse' clean, 2/2 rendered (86.7 tok/s); z-fighting worst=139px, coplanar=104, dup_voxels=66; failed: direct: duplicate/overlapping voxels (66 > 0), coplanar z-fighting face pairs (104 = 104 same-normal + 0 doubleside-opposing > 0), repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: ReferenceError: Cannot access 'waterBoxes' before initialization; at ); thinking: coplanar z-fighting face pairs (52 = 52 same-normal + 0 doubleside-opposing > 0), visual z-fighting detected during 3D rotation (worst angle 139 px across 2 patches, threshold 32 px), repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: ReferenceError: Cannot access 'decorBoxes' before initialization; at ) |

## 2026-12-18 12:49: run `20261218-124917-voxel-coral`

Plan voxel-coral, done; served as `NemoChonk.2026.Flash.422BA24B.MXFP4-MiSTRAL`.

Serving: engine_commit `09e726937`; binary_sha256 `a356f6a09cdfa025cd17cf0eed5cbf8189f65f8dcfe5ab43c88aa817046eb571`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.MXFP4-MiSTRAL", "object"`; chip `Apple M5 Ultra; 549755813888`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Sunken Coral Metro Station | both | FAIL | 6/6 | 4 | 4 | 6416 | 22.7 | 70.8 |

![The Sunken Coral Metro Station](voxel/nemochonk-flash-422b-mxfp4-m5/sunken-coral-metro.hero.png)

Artifacts: [run live demo](https://recipes.c21r.com/voxel/nemochonk-flash-422b-mxfp4-m5/sunken-coral-metro.scene.html) · [local scene html](voxel/nemochonk-flash-422b-mxfp4-m5/sunken-coral-metro.scene.html) · [turntable / storyboard](voxel/nemochonk-flash-422b-mxfp4-m5/sunken-coral-metro.turntable.png) · [z-fighting heatmap](voxel/nemochonk-flash-422b-mxfp4-m5/sunken-coral-metro.zfight-heatmap.png).

Run yourself: `python3 -m harness voxel <target-or-url> --scene sunken-coral-metro --open`

### checks

| check | result |
|---|---|
| voxel-sunken-coral-metro | FAIL: 0/2 voxel 'sunken-coral-metro' clean, 2/2 rendered (70.8 tok/s); z-fighting worst=6416px, coplanar=4, dup_voxels=4; failed: direct: duplicate/overlapping voxels (4 > 0), coplanar z-fighting face pairs (4 = 4 same-normal + 0 doubleside-opposing > 0), visual z-fighting detected during 3D rotation (worst angle 6416 px across 108 patches, threshold 32 px); thinking: visual z-fighting detected during 3D rotation (worst angle 41 px across 3 patches, threshold 32 px) |

## 2026-12-18 08:45: run `20261218-084512-logic`

Plan logic, done; served as `NemoChonk.2026.Flash.422BA24B.MXFP4-MiSTRAL`.

Serving: engine_commit `38930b63a`; binary_sha256 `987a7d97be889129443f4a628b9ce0bcc087ef4f7942cbe510bdeb240433d8ca`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.MXFP4-MiSTRAL", "object"`; chip `Apple M5 Ultra; 549755813888`

### suite

| check | passed |
|---|---:|
| mmlu | 48/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 66.5 | 16384 | 286.9 | 728.1 | 4.31 | - |
| thinking on | 10/10 (100.0%) | 73.0 | 50176 | 521.4 | 1465.7 | 7.14 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 63.2 | 64.3 | 1.02 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 75.8 | 50.5 | 1.50x | 4/4 | 2.21 tok/rnd (62%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1465 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 48/57 (84.2%, 57 subj x 1); 0 errors, 2 cut, 65.3 tok/s (148s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 76.9 tok/s (123s) |
| prefill | pass: 4416 tokens 1637.4 tok/s (2.697 s), 17518 tokens 1887.7 tok/s (9.28 s), 34981 tokens 1867.9 tok/s (18.727 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21241 tokens; turn1 11732 tok @ 1573.3 tok/s (7.457s), warm cache 88.6% (avg ttft 1.52s), 18.2 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | FAIL: 4/5 tool cases right; failed auto (finish stop) |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 63.2 tok/s |
| speculative | pass: drafted 75.8 vs plain 50.5 tok/s (1.50x); greedy parity 4/4 exact; engine 2.21 tok/rnd, 62% accept, 29.1 ms/rnd |

