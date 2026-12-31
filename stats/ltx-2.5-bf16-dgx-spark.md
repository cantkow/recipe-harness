# LTX-2.5 on 1x NVIDIA DGX Spark GB10 (128 GB), Linux

Target `ltx-2.5-bf16-dgx-spark`: LTX-2.5 Official BF16 (22B dual-stream audio-video DiT full-resident + Gemma 4 12B + Diffusion Video VAE + 48 kHz stereo vocoder), TensorFold native CUDA sm_121 on 1x DGX Spark GB10. Engine: TensorFold native, CUDA. Weights: BF16 (Official), 22B DiT + 12B Gemma 4 params, 66.2 GiB weights, 67.6 GiB disk (39.13 GiB 22B DiT + 24.46 GiB Gemma 4 + 2.64 GiB VAEs (unified resident)). Recipe: [github.com/cantkow/ltx-2.5-bf16-tensorfold](https://github.com/cantkow/ltx-2.5-bf16-tensorfold). Rendered from `stats/ltx-2.5-bf16-dgx-spark.json` (1 runs); aggregate tok/s, total (a stream).

## 2026-12-31 20:45: run `20261231-204501-videos-ltx25`

Plan videos-ltx25, done; served as `LTX-2.5`.

Serving: engine_commit `56002c27e0`; served_model `{"object": "list", "data": [{"id": "ltx-2.5", "object": "model", "created": 1798749901, "o`

### videos

| case | kind | size | frames | wall (s) | codecs | audio | determinism | sha256 |
|---|---|---|---:|---:|---|---|---|---|
| bench-golden-beach | qual | 512x320 | 25 | 104.28 | h264+aac | 48k/2ch -16.3 dB | repeat exact | `1127e839ec7eb920` |
| bench-neon-rain | qual | 512x320 | 25 | 39.24 | h264+aac | 48k/2ch -17.3 dB | - | `927d15c0df09f07c` |
| bench-alpine-steam | qual | 512x320 | 25 | 36.47 | h264+aac | 48k/2ch -19.8 dB | - | `bbb1f7d411eebaa9` |
| demo-campfire-dusk | demo | 768x512 | 49 | 55.35 | h264+aac | 48k/2ch -14.5 dB | - | `0c9bcc539fc6c4d1` |

### reference videos

**Golden Retriever on Sunny Beach** (`bench-golden-beach`, 512x320, 25f @ 24fps, 104.28 s). Prompt: `A golden retriever running on a sunny beach with waves crashing`

- Video MP4: [bench-golden-beach.mp4](videos/ltx-2.5-bf16-dgx-spark/bench-golden-beach.mp4)

![Golden Retriever on Sunny Beach](videos/ltx-2.5-bf16-dgx-spark/bench-golden-beach.poster.png)

**Rainy Neon Tokyo Street** (`bench-neon-rain`, 512x320, 25f @ 24fps, 39.24 s). Prompt: `Cinematic wide shot of a neon-lit Tokyo street at night in steady rain, glowing red and cyan reflections on wet asphalt, steady rainfall and distant city ambiance`

- Video MP4: [bench-neon-rain.mp4](videos/ltx-2.5-bf16-dgx-spark/bench-neon-rain.mp4)

![Rainy Neon Tokyo Street](videos/ltx-2.5-bf16-dgx-spark/bench-neon-rain.poster.png)

**Alpine Steam Viaduct** (`bench-alpine-steam`, 512x320, 25f @ 24fps, 36.47 s). Prompt: `A vintage black steam locomotive crossing a stone viaduct in snowy alpine mountains, billowing white steam rising into crisp air, rhythmic chugging and echoing mountain wind`

- Video MP4: [bench-alpine-steam.mp4](videos/ltx-2.5-bf16-dgx-spark/bench-alpine-steam.mp4)

![Alpine Steam Viaduct](videos/ltx-2.5-bf16-dgx-spark/bench-alpine-steam.poster.png)

**Twilight Campfire & Acoustic Guitar** (`demo-campfire-dusk`, 768x512, 49f @ 24fps, 55.35 s). Prompt: `Close-up of a crackling campfire at dusk beside a calm pine forest lake, warm orange embers drifting into the twilight sky, gentle fire crackle and soft acoustic guitar chords`

- Video MP4: [demo-campfire-dusk.mp4](videos/ltx-2.5-bf16-dgx-spark/demo-campfire-dusk.mp4)

![Twilight Campfire & Acoustic Guitar](videos/ltx-2.5-bf16-dgx-spark/demo-campfire-dusk.poster.png)

### checks

| check | result |
|---|---|
| memory-idle | measured: engine: {"schema_version": 1, "context_fitted": false, "device": {"a |
| videos | pass: 4/4 videos generated; 512x320 25f 104.28 s; demo 768x512 49f 55.35 s; repeat exact 1/1; refusals 4/4 |
| memory-after | measured: engine: {"schema_version": 1, "context_fitted": false, "device": {"a |

