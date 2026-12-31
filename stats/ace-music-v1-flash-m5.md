# ACE-Music-V1-Flash on 1x Apple M5 Ultra (256 GB), macOS

Target `ace-music-v1-flash-m5`: ACE-Music-V1-Flash BF16 (LM + DSpark drafter + 24L DiT + EAR-VAE2 48 kHz stereo + Music Studio UI), TensorFold native Metal on one M5 Ultra. Engine: TensorFold native, Metal. Weights: BF16 + FP32 VAE (Official), 12.7 GiB weights, 12.7 GiB disk, BF16 LM + DSpark + 24L DiT + FP32 EAR-VAE2. Recipe: [github.com/cantkow/ace-music-v1-flash-bf16-m5-ultra](https://github.com/cantkow/ace-music-v1-flash-bf16-m5-ultra). Rendered from `stats/ace-music-v1-flash-m5.json` (2 runs); aggregate tok/s, total (a stream).

## 2026-12-12 01:12: run `20261212-011213-ace-music`

Plan ace-music, done; served as `ACE-Music-V1-Flash`.

Serving: engine_commit `9c91e42dfe`; binary_sha256 `bf030fdf804af95f709eaa49c413468d3bedfdcfcf6a51fb6596177d18a955c4`; served_model `{"object": "list", "data": [{"id": "ACE-Music-V1-Flash", "object": "model", "created": 179`; chip `Apple M5 Ultra; 274877906944; 27.2.1`

### music

| case | audio (s) | wall (s) | steady ms/frame | x RT | rms L/R | repeat |
|---|---:|---:|---:|---:|---|---|
| lofi-15s | 15.0 | 13.22 |  | 1.13x | 0.149/0.150 | identical |
| vocal-30s | 29.76 | 22.536 |  | 1.32x | 0.133/0.136 | - |
| abc-stream-40s | 40.0 | 42.351 |  | 0.94x | 0.113/0.120 | - |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 94%; total = 4096.00M  us; engine: {"schema_version": 1, "context_fitted": false, "process": {" |
| music | pass: 3/3 cases, peak 1.32x RT, UI ok, 4/4 refusals |
| memory-after | measured: mac: System-wide memory free percentage: 93%; total = 4096.00M  us; engine: {"schema_version": 1, "context_fitted": false, "process": {" |

## 2026-12-12 01:00: run `20261212-010021-ace-music`

Plan ace-music, done; served as `ACE-Music-V1-Flash`.

Serving: engine_commit `36db71c90e`; binary_sha256 `14c4dc757be40ec4cdedc5eabb6c2f799462389e1b38d9011655c236a3ad4705`; served_model `{"object": "list", "data": [{"id": "ACE-Music-V1-Flash", "object": "model", "created": 179`; chip `Apple M5 Ultra; 274877906944; 27.2.1`

### music

| case | audio (s) | wall (s) | steady ms/frame | x RT | rms L/R | repeat |
|---|---:|---:|---:|---:|---|---|
| lofi-15s | 15.0 | 13.3 |  | 1.13x | 0.148/0.149 | DIFF |
| vocal-30s | 29.76 | 22.514 |  | 1.32x | 0.133/0.136 | - |
| abc-stream-40s | 40.0 | 42.321 |  | 0.95x | 0.113/0.120 | - |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 94%; total = 4096.00M  us; engine: {"schema_version": 1, "context_fitted": false, "process": {" |
| music | FAIL: 3/3 cases, peak 1.32x RT, UI ok, 4/4 refusals; lofi-15s: repeated request with same seed was not byte-identical |
| memory-after | measured: mac: System-wide memory free percentage: 93%; total = 4096.00M  us; engine: {"schema_version": 1, "context_fitted": false, "process": {" |

