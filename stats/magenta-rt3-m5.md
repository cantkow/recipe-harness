# Magenta RealTime 3 (mrt3_base) on 1x Apple M5 Ultra (512 GB), macOS

Target `magenta-rt3-m5`: Magenta RealTime 3 (mrt3_base), BF16 Depthformer + FP32 SpectroStream + MusicCoCa flow mapper, TensorFold native Metal on one M5 Ultra (25 Hz 48 kHz stereo music + full-duplex A2A). Engine: TensorFold native, Metal. Weights: BF16 + FP32 Audio (Official), 2.4B params, 9.14 GiB weights, 12.7 GiB disk (BF16 Depthformer + FP32 SpectroStream + MusicCoCa). Recipe: [github.com/cantkow/magenta-rt3-m5-ultra](https://github.com/cantkow/magenta-rt3-m5-ultra). Rendered from `stats/magenta-rt3-m5.json` (2 runs); aggregate tok/s, total (a stream).

## 2026-12-10 08:44: run `20261210-084454-music`

Plan music, done; served as `mrt3_base`.

Serving: engine_commit `7cae8b66`; binary_sha256 `292436fffaf3b8f67284ac3e108f150507ed8115e4f97db117d58a8173797e51`; served_info `{"model":"mrt3_base","depthformer_mb":4613.1,"codec":true,"musiccoca":true,"mapper":true,"`; chip `Apple M5 Ultra; 549755813888; 27.2.1`

### music

| case | audio (s) | wall (s) | steady ms/frame | x RT | rms L/R | repeat |
|---|---:|---:|---:|---:|---|---|
| text-piano | 4.0 | 2.602 | 22.36 | 1.79x | 0.083/0.122 | identical |
| prompt-blend | 4.0 | 2.763 | 22.29 | 1.79x | 0.235/0.240 | - |
| no-mapper | 2.0 | 1.345 | 21.76 | 1.84x | 0.008/0.010 | - |
| a2a-bass-drums | 2.0 | 1.464 | 24.66 | 1.62x | 0.099/0.088 | - |
| ws_stream (50f) | 2.0 | 2.259 | 21.99 | 1.82x | 0.109/0.134 | morphed |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 27%; total = 1024.00M  us; engine: {"depthformer_mb":4613.1,"spectrostream_mb":246.9,"gpu_peak_ |
| music | pass: 4/4 cases, peak 1.84x RT, best 21.8 ms/frame, WS 50f (1.82x RT), 2/2 refusals |
| memory-after | measured: mac: System-wide memory free percentage: 26%; total = 1024.00M  us; engine: {"depthformer_mb":4613.1,"spectrostream_mb":246.9,"gpu_peak_ |

## 2026-12-10 08:42: run `20261210-084218-music`

Plan music, done; served as `mrt3_base`.

Serving: engine_commit `74ff94a3`; binary_sha256 `df6d52e5a7de591ef2fbad0afa9838003c2acb262ebb14eb5fbb5100536e64fc`; served_info `{"model":"mrt3_base","depthformer_mb":4613.1,"codec":true,"musiccoca":true,"mapper":true,"`; chip `Apple M5 Ultra; 549755813888; 27.2.1`

### music

| case | audio (s) | wall (s) | steady ms/frame | x RT | rms L/R | repeat |
|---|---:|---:|---:|---:|---|---|
| text-piano | 4.0 | 14.127 | 137.67 | 0.29x | 0.083/0.122 | DIFF |
| prompt-blend | 4.0 | 13.736 | 131.33 | 0.30x | 0.229/0.234 | - |
| no-mapper | 2.0 | 7.757 | 149.97 | 0.27x | 0.011/0.015 | - |
| a2a-bass-drums |  | 0.001 |  |  |  | - |
| ws_stream (50f) | 2.0 | 8.483 | 164.68 | 0.24x | 0.075/0.093 | morphed |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 27%; total = 1024.00M  us; engine: {"depthformer_mb":4613.1,"spectrostream_mb":246.9,"gpu_peak_ |
| music | FAIL: 3/4 cases, peak 0.30x RT, best 131.3 ms/frame, WS 50f (0.24x RT), 2/2 refusals; text-piano: repeated request with same seed was not byte-identical; a2a-bass-drums: status 404 {"error":"not found"} |
| memory-after | measured: mac: System-wide memory free percentage: 26%; total = 1024.00M  us; engine: {"depthformer_mb":4613.1,"spectrostream_mb":246.9,"gpu_peak_ |

