# NVIDIA Nemotron-Labs-Cascade-3-30B-A3B (MLX 8-bit g64) on 1x Apple M5 Ultra (256 GB unified), macOS

Target `nemotron-cascade-3-30b-a3b-mlx-8bit-m5`: NVIDIA Nemotron-Labs-Cascade-3-30B-A3B (MLX affine 8-bit g64 from canonical BF16, 1M context, 2 streams, thinking default, tools, xgrammar structured output) on TensorFold native Metal 4 (Apple M5 Ultra). Engine: TensorFold native, Metal 4 (nemotron_h MLX 8-bit g64, origin/main e3569f2440). Rendered from `stats/nemotron-cascade-3-30b-a3b-mlx-8bit-m5.json` (3 runs); aggregate tok/s, total (a stream).

## 2026-12-20 23:44: run `20261220-234451-voxel-coral`

Plan voxel-coral, done; served as `Nemotron-Labs-Cascade-3-30B-A3B`.

Serving: engine_commit `e3569f2440`; binary_sha256 `96f9288c2181ce5c4b1fd7779b9354d3155bc5827db6c67881963cb4f8aad56d`; served_model `{"object": "list", "data": [{"id": "Nemotron-Labs-Cascade-3-30B-A3B", "object": "model", "`; chip `Apple M5 Ultra; 274877906944`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Sunken Coral Metro Station | both | FAIL | 6/6 | 0 | 0 | 22 | 27.6 | 173.5 |

![The Sunken Coral Metro Station](voxel/nemotron-cascade-3-30b-a3b-mlx-8bit-m5/sunken-coral-metro.hero.png)

Artifacts: [interactive scene](voxel/nemotron-cascade-3-30b-a3b-mlx-8bit-m5/sunken-coral-metro.scene.html) · [turntable contact sheet](voxel/nemotron-cascade-3-30b-a3b-mlx-8bit-m5/sunken-coral-metro.turntable.png) · [z-fighting heatmap](voxel/nemotron-cascade-3-30b-a3b-mlx-8bit-m5/sunken-coral-metro.zfight-heatmap.png).

### checks

| check | result |
|---|---|
| voxel-sunken-coral-metro | FAIL: 1/2 voxel 'sunken-coral-metro' clean, 2/2 rendered (173.5 tok/s); z-fighting worst=22px, coplanar=0, dup_voxels=0; failed: direct: repaired on attempt 2/2 (attempt 1: scene did not expose window.__VOXEL_HARNESS within 30s (exceptions: ReferenceError: x is not defined; at voxel-sunken-coral-metro.direct.) |

## 2026-12-20 23:38: run `20261220-233838-voxel`

Plan voxel, done; served as `Nemotron-Labs-Cascade-3-30B-A3B`.

Serving: engine_commit `e3569f2440`; binary_sha256 `96f9288c2181ce5c4b1fd7779b9354d3155bc5827db6c67881963cb4f8aad56d`; served_model `{"object": "list", "data": [{"id": "Nemotron-Labs-Cascade-3-30B-A3B", "object": "model", "`; chip `Apple M5 Ultra; 274877906944`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Terraced Aqueduct & Botanical Glasshouse | both | FAIL | 6/6 | 125 | 378 | 61 | 22.5 | 176.8 |

![The Terraced Aqueduct & Botanical Glasshouse](voxel/nemotron-cascade-3-30b-a3b-mlx-8bit-m5/terraced-aqueduct-glasshouse.hero.png)

Artifacts: [interactive scene](voxel/nemotron-cascade-3-30b-a3b-mlx-8bit-m5/terraced-aqueduct-glasshouse.scene.html) · [turntable contact sheet](voxel/nemotron-cascade-3-30b-a3b-mlx-8bit-m5/terraced-aqueduct-glasshouse.turntable.png).

### checks

| check | result |
|---|---|
| voxel-terraced-aqueduct | FAIL: 0/2 voxel 'terraced-aqueduct-glasshouse' clean, 2/2 rendered (176.8 tok/s); z-fighting worst=61px, coplanar=378, dup_voxels=125; failed: direct: coplanar z-fighting face pairs (4 = 4 same-normal + 0 doubleside-opposing > 0); thinking: duplicate/overlapping voxels (125 > 0), coplanar z-fighting face pairs (378 = 378 same-normal + 0 doubleside-opposing > 0), visual z-fighting detected during 3D rotation (worst angle 61 px across 13 patches, threshold 32 px), repaired on attempt 2/2 (attempt 1: missing runnable HTML scene) |

## 2026-12-20 23:25: run `20261220-232551-logic`

Plan logic, done; served as `Nemotron-Labs-Cascade-3-30B-A3B`.

Serving: engine_commit `e3569f2440`; binary_sha256 `96f9288c2181ce5c4b1fd7779b9354d3155bc5827db6c67881963cb4f8aad56d`; served_model `{"object": "list", "data": [{"id": "Nemotron-Labs-Cascade-3-30B-A3B", "object": "model", "`; chip `Apple M5 Ultra; 274877906944`

### suite

| check | passed |
|---|---:|
| mmlu | 38/57 |
| gsm8k | 47/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 8/10 (80.0%) | 116.6 | 16384 | 446.2 | 0.0 | 3.83 | river-capacity, adversarial-pigeonhole |
| thinking on | 10/10 (100.0%) | 118.5 | 50176 | 2318.0 | 7472.3 | 19.56 | - |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 8/10 right (missed: river-capacity, adversarial-pigeonhole); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 7472 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 38/57 (66.7%, 57 subj x 1); 0 errors, 0 cut, 104.0 tok/s (49s) |
| gsm8k | measured: gsm8k (thinking off): 47/50 (94.0%); 0 errors, 0 cut, 105.2 tok/s (43s) |
| prefill | pass: 4134 tokens 4974.7 tok/s (0.831 s), 16423 tokens 4883.4 tok/s (3.363 s), 32811 tokens 4698.0 tok/s (6.984 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 23394 tokens; turn1 13256 tok @ 4741.1 tok/s (2.796s), warm cache 88.7% (avg ttft 0.49s), 6.7 s |
| structured | pass: 18/18 obey; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |

