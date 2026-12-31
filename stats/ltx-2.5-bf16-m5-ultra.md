# LTX-2.5 on 1x Apple M5 Ultra (256 GB), macOS

Target `ltx-2.5-bf16-m5-ultra`: LTX-2.5 Official BF16 (22B dual-stream audio-video DiT + Gemma 4 12B + Diffusion Video VAE + 48 kHz stereo vocoder), TensorFold native Metal on 1x Apple M5 Ultra. Engine: TensorFold native, Metal. Weights: BF16 (Official), 22B DiT + 12B Gemma 4 params, 66.2 GiB weights, 67.6 GiB disk (39.13 GiB 22B DiT + 24.46 GiB Gemma 4 + 2.64 GiB VAEs/Upsampler (phase-unloaded)). Recipe: [github.com/cantkow/ltx-2.5-bf16-tensorfold](https://github.com/cantkow/ltx-2.5-bf16-tensorfold). Rendered from `stats/ltx-2.5-bf16-m5-ultra.json` (1 runs); aggregate tok/s, total (a stream).

## 2026-12-31 20:22: run `20261231-202240-videos-ltx25`

Plan videos-ltx25, done; served as `LTX-2.5`.

Serving: engine_commit `56002c27e0`; binary_sha256 `7c18f964567f7eb5f189220431a26c6f68659c1d415e18e2fabedb86633689ab`; served_model `{"object": "list", "data": [{"id": "ltx-2.5", "object": "model", "created": 1798748560, "o`; chip `Apple M5 Ultra; 274877906944; 27.2.1`

### videos

| case | kind | size | frames | wall (s) | codecs | audio | determinism | sha256 |
|---|---|---|---:|---:|---|---|---|---|
| bench-golden-beach | qual | 512x320 | 25 | 11.58 | av1+aac | 48k/2ch -37.5 dB | repeat exact | `3d8f14b061588be7` |
| bench-neon-rain | qual | 512x320 | 25 | 12.10 | av1+aac | 48k/2ch -35.5 dB | - | `90cecefea2553036` |
| bench-alpine-steam | qual | 512x320 | 25 | 12.11 | av1+aac | 48k/2ch -35.5 dB | - | `292cdef369ddde68` |
| demo-campfire-dusk | demo | 768x512 | 49 | 19.66 | av1+aac | 48k/2ch -12.9 dB | - | `1e2c159b5448c78a` |

### reference videos

**Golden Retriever on Sunny Beach** (`bench-golden-beach`, 512x320, 25f @ 24fps, 11.58 s). Prompt: `A golden retriever running on a sunny beach with waves crashing`

- Video MP4: [bench-golden-beach.mp4](videos/ltx-2.5-bf16-m5-ultra/bench-golden-beach.mp4)

![Golden Retriever on Sunny Beach](videos/ltx-2.5-bf16-m5-ultra/bench-golden-beach.poster.png)

**Rainy Neon Tokyo Street** (`bench-neon-rain`, 512x320, 25f @ 24fps, 12.10 s). Prompt: `Cinematic wide shot of a neon-lit Tokyo street at night in steady rain, glowing red and cyan reflections on wet asphalt, steady rainfall and distant city ambiance`

- Video MP4: [bench-neon-rain.mp4](videos/ltx-2.5-bf16-m5-ultra/bench-neon-rain.mp4)

![Rainy Neon Tokyo Street](videos/ltx-2.5-bf16-m5-ultra/bench-neon-rain.poster.png)

**Alpine Steam Viaduct** (`bench-alpine-steam`, 512x320, 25f @ 24fps, 12.11 s). Prompt: `A vintage black steam locomotive crossing a stone viaduct in snowy alpine mountains, billowing white steam rising into crisp air, rhythmic chugging and echoing mountain wind`

- Video MP4: [bench-alpine-steam.mp4](videos/ltx-2.5-bf16-m5-ultra/bench-alpine-steam.mp4)

![Alpine Steam Viaduct](videos/ltx-2.5-bf16-m5-ultra/bench-alpine-steam.poster.png)

**Twilight Campfire & Acoustic Guitar** (`demo-campfire-dusk`, 768x512, 49f @ 24fps, 19.66 s). Prompt: `Close-up of a crackling campfire at dusk beside a calm pine forest lake, warm orange embers drifting into the twilight sky, gentle fire crackle and soft acoustic guitar chords`

- Video MP4: [demo-campfire-dusk.mp4](videos/ltx-2.5-bf16-m5-ultra/demo-campfire-dusk.mp4)

![Twilight Campfire & Acoustic Guitar](videos/ltx-2.5-bf16-m5-ultra/demo-campfire-dusk.poster.png)

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 94%; total = 2048.00M  us; engine: {"schema_version": 1, "context_fitted": false, "process": {" |
| videos | pass: 4/4 videos generated; 512x320 25f 11.58 s; demo 768x512 49f 19.66 s; repeat exact 1/1; refusals 4/4 |
| memory-after | measured: mac: System-wide memory free percentage: 94%; total = 2048.00M  us; engine: {"schema_version": 1, "context_fitted": false, "process": {" |

