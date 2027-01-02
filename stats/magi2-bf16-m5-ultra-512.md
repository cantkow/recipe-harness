# MAGI-2 on 1x Apple M5 Ultra (512 GB), macOS

Target `magi2-bf16-m5-ultra-512`: MAGI-2 Official BF16 (482B MoE joint audio-video DiT + Qwen3.5-27B + TurboVAED + 44.1 kHz stereo EAR-VAE), TensorFold native Metal on 1x Apple M5 Ultra (512 GB). Engine: TensorFold native, Metal. Weights: BF16 (Official), 482B MoE DiT + 27B Qwen3.5 params, 951.5 GiB weights (898.81 GiB 482B MoE DiT (15/36 layers UBC-cached + 21/36 SSD-streamed) + 51.75 GiB Qwen3.5-27B (phase-unloaded) + 0.95 GiB TurboVAED/EAR-VAE). Rendered from `stats/magi2-bf16-m5-ultra-512.json` (1 runs); aggregate tok/s, total (a stream).

## 2027-01-02 13:01: run `20270102-130128-videos-magi2`

Plan videos-magi2, done; served as `MAGI-2`.

Serving: engine_commit `2d0a2eb67d`; binary_sha256 `13c7107355efb176f186b6aac5d2cf322522d68d08295551c46b9e4907d41aff`; served_model `{"object": "list", "data": [{"id": "MAGI-2", "object": "model", "created": 1798894891, "ow`; chip `Apple M5 Ultra; 549755813888; 27.2.1`

### videos

| case | kind | size | frames | wall (s) | codecs | audio | determinism | sha256 |
|---|---|---|---:|---:|---|---|---|---|
| bench-golden-beach | qual | 896x512 | 21 | 1437.68 | av1+aac | 44.1k/2ch -30.1 dB | - | `26a3f599b0f1836c` |
| bench-neon-rain | qual | 896x512 | 21 | 1431.28 | av1+aac | 44.1k/2ch -35.2 dB | - | `b763bd4045e8272b` |
| bench-alpine-steam | qual | 896x512 | 21 | 1433.51 | av1+aac | 44.1k/2ch -26.7 dB | - | `36954af809829a6c` |

### reference videos

**Golden Retriever on Sunny Beach** (`bench-golden-beach`, 896x512, 21f @ 12.5fps, 1437.68 s). Prompt: `A golden retriever running on a sunny beach with waves crashing`

- Video MP4: [bench-golden-beach.mp4](videos/magi2-bf16-m5-ultra-512/bench-golden-beach.mp4)

![Golden Retriever on Sunny Beach](videos/magi2-bf16-m5-ultra-512/bench-golden-beach.poster.png)

**Rainy Neon Tokyo Street** (`bench-neon-rain`, 896x512, 21f @ 12.5fps, 1431.28 s). Prompt: `Cinematic wide shot of a neon-lit Tokyo street at night in steady rain, glowing red and cyan reflections on wet asphalt, steady rainfall and distant city ambiance`

- Video MP4: [bench-neon-rain.mp4](videos/magi2-bf16-m5-ultra-512/bench-neon-rain.mp4)

![Rainy Neon Tokyo Street](videos/magi2-bf16-m5-ultra-512/bench-neon-rain.poster.png)

**Alpine Steam Viaduct** (`bench-alpine-steam`, 896x512, 21f @ 12.5fps, 1433.51 s). Prompt: `A vintage black steam locomotive crossing a stone viaduct in snowy alpine mountains, billowing white steam rising into crisp air, rhythmic chugging and echoing mountain wind`

- Video MP4: [bench-alpine-steam.mp4](videos/magi2-bf16-m5-ultra-512/bench-alpine-steam.mp4)

![Alpine Steam Viaduct](videos/magi2-bf16-m5-ultra-512/bench-alpine-steam.poster.png)

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 95%; total = 1024.00M  us; engine: {"schema_version": 1, "context_fitted": false, "process": {" |
| videos | pass: 3/3 videos generated; 896x512 21f 1437.68 s; refusals 4/4 |
| memory-after | measured: mac: System-wide memory free percentage: 91%; total = 1024.00M  us; engine: {"schema_version": 1, "context_fitted": false, "process": {" |

