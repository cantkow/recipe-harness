# MOSS-Image-SFT on 1x Apple M5 Ultra (256 GB), macOS

Target `moss-image-sft-m5`: MOSS-Image-SFT BF16 (5B DiT + Qwen3.5 encoder + FLUX.2 Winograd VAE), TensorFold native Metal on one M5 Ultra. Engine: TensorFold native, Metal. Recipe: [github.com/BobClawblaw/moss-image-base-bf16-m5-ultra](https://github.com/BobClawblaw/moss-image-base-bf16-m5-ultra). Rendered from `stats/moss-image-sft-m5.json` (1 runs); aggregate tok/s, total (a stream).

## 2026-12-09 15:13: run `20261209-091302-images`

Plan images, done; served as `moss-image-sft`.

Serving: engine_commit `5e4b1fcffa`; binary_sha256 `9ba0199012293bdcb4af4aee0f29542c245851644d1bd921a2e4f351531152e0`; served_model `{"object": "list", "data": [{"id": "moss-image-sft", "object": "model", "created": 1796829`; chip `Apple M5 Ultra; 274877906944; 27.2.1`

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 93%; total = 5120.00M  us; engine: {"schema_version": 1, "context_fitted": false, "process": {" |
| images | pass: 6/6 images generated; 1024x1024 50-step Euler 46.18 s (0.924 s/step); dpm2m-28 25.09 s (1.84x 33.6 dB), dpm2m-28-cfg075 21.99 s (2.10x 32.1 dB), teacache-50 14.69 s (3.14x 22.6 dB), fast-combo 8.95 s (5.16x 22.6 dB); repeat identical 1/1; stream+previews identical 1/1; refusals 5/5 |
| memory-after | measured: mac: System-wide memory free percentage: 87%; total = 5120.00M  us; engine: {"schema_version": 1, "context_fitted": false, "process": {" |

