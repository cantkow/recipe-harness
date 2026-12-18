# Mistral 5 Flash (NemoChonk-422B-A24B MXFP4) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `nemochonk-flash-422b-mxfp4-m5`: Mistral 5 Flash (NemoChonk-422B-A24B MXFP4/BF16 + Q4/Q8 decode, MTP-3 speculative decoding, Pixtral vision, xgrammar structured output, prompt caching, thinking_budget, --no-thinking default, 1M native context, 1 stream) on TensorFold native Metal 4 NAX (Apple M5 Ultra). Engine: TensorFold native, Metal 4 NAX (mistral5 MXFP4/BF16, TF_M5_Q8=5, MTP-3, Pixtral vision, Tekken v15). Rendered from `stats/nemochonk-flash-422b-mxfp4-m5.json` (3 runs); aggregate tok/s, total (a stream).

## 2026-12-18 13:04: run `20261218-130440-voxel`

Plan voxel, done; served as `NemoChonk.2026.Flash.422BA24B.MXFP4-MiSTRAL`.

Serving: engine_commit `09e726937`; binary_sha256 `a356f6a09cdfa025cd17cf0eed5cbf8189f65f8dcfe5ab43c88aa817046eb571`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.MXFP4-MiSTRAL", "object"`; chip `Apple M5 Ultra; 549755813888`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Terraced Aqueduct & Botanical Glasshouse | both | FAIL | 6/6 | 66 | 104 | 139 | 36.9 | 86.7 |

![The Terraced Aqueduct & Botanical Glasshouse](voxel/nemochonk-flash-422b-mxfp4-m5/terraced-aqueduct-glasshouse.hero.png)

Artifacts: [interactive scene](voxel/nemochonk-flash-422b-mxfp4-m5/terraced-aqueduct-glasshouse.scene.html) · [turntable contact sheet](voxel/nemochonk-flash-422b-mxfp4-m5/terraced-aqueduct-glasshouse.turntable.png).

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

Artifacts: [interactive scene](voxel/nemochonk-flash-422b-mxfp4-m5/sunken-coral-metro.scene.html) · [turntable contact sheet](voxel/nemochonk-flash-422b-mxfp4-m5/sunken-coral-metro.turntable.png) · [z-fighting heatmap](voxel/nemochonk-flash-422b-mxfp4-m5/sunken-coral-metro.zfight-heatmap.png).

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

