# MOSS-Image-SFT on 1x Apple M5 Ultra (256 GB), macOS

Target `moss-image-sft-m5`: MOSS-Image-SFT BF16 (5B DiT + Qwen3.5 encoder + FLUX.2 Winograd VAE), TensorFold native Metal on one M5 Ultra. Engine: TensorFold native, Metal. Weights: BF16 (Official), 5.1B + TE/VAE params, 25.3 GiB weights, 25.4 GiB disk. Recipe: [github.com/cantkow/moss-image-base-bf16-m5-ultra](https://github.com/cantkow/moss-image-base-bf16-m5-ultra). Rendered from `stats/moss-image-sft-m5.json` (2 runs); aggregate tok/s, total (a stream).

## 2026-12-22 15:17: run `20261222-151753-images`

Plan images, done; served as `moss-image-sft`.

Serving: engine_commit `5e4b1fcffa`; binary_sha256 `9ba0199012293bdcb4af4aee0f29542c245851644d1bd921a2e4f351531152e0`; served_model `{"object": "list", "data": [{"id": "moss-image-sft", "object": "model", "created": 1797952`; chip `Apple M5 Ultra; 274877906944; 27.2.1`

### images

| case | mode | size | steps | wall (s) | s/step | quality / determinism | sha256 |
|---|---|---|---:|---:|---:|---|---|
| euler-50 | generate | 1024x1024 | 50 | 148.74 | 2.975 | - | `14b50450a7f1f3ca` |
| dpm2m-28 | generate | 1024x1024 | 28 | 80.53 | 2.876 | 33.6 dB, 1.85x | `98338ebf8e749246` |
| dpm2m-28-cfg075 | generate | 1024x1024 | 28 | 76.12 | 2.718 | 32.1 dB, 1.95x | `65a567e3401fc662` |
| teacache-50 | generate | 1024x1024 | 50 | 46.65 | 0.933 | 22.6 dB, 3.19x | `8c493f336605eea3` |
| fast-combo | generate | 1024x1024 | 28 | 28.21 | 1.008 | 22.6 dB, 5.27x | `d831f3de3d62d6a7` |
| stream-repeat-512 | generate | 512x512 | 10 | 2.66 | 0.266 | repeat exact, stream exact | `18515ef50f17b161` |
| bench-fox-sign | generate | 1024x1024 | 28 | 76.49 | 2.732 | - | `48f844f2cc252f31` |
| bench-poster-type | generate | 1024x1024 | 28 | 74.90 | 2.675 | - | `7a56164fde7536b7` |
| bench-neon-ramen | generate | 1024x1024 | 28 | 79.11 | 2.825 | - | `370b768184f5a5bd` |
| bench-watch-macro | generate | 1024x1024 | 28 | 73.01 | 2.607 | - | `83348817408c4854` |
| bench-botanical-ink | generate | 1024x1024 | 28 | 77.49 | 2.768 | - | `6a331248c3d23af5` |
| bench-cathedral-light | generate | 1024x1024 | 28 | 74.81 | 2.672 | - | `0f167ddeae12b184` |

### reference images

**50-Step Euler Baseline** (`euler-50`, 1024x1024, 50 steps, 148.74 s). Prompt: `A red fox sitting in fresh snow at dawn, soft golden light, a wooden sign beside it reads "MOSS".`

![50-Step Euler Baseline](images/moss-image-sft-m5/euler-50.png)

**DPM++ 2M (28 steps)** (`dpm2m-28`, 1024x1024, 28 steps, 80.53 s). Prompt: `A red fox sitting in fresh snow at dawn, soft golden light, a wooden sign beside it reads "MOSS".`

![DPM++ 2M (28 steps)](images/moss-image-sft-m5/dpm2m-28.png)

**DPM++ 2M + CFG Stop 0.75** (`dpm2m-28-cfg075`, 1024x1024, 28 steps, 76.12 s). Prompt: `A red fox sitting in fresh snow at dawn, soft golden light, a wooden sign beside it reads "MOSS".`

![DPM++ 2M + CFG Stop 0.75](images/moss-image-sft-m5/dpm2m-28-cfg075.png)

**Euler + TeaCache 0.15** (`teacache-50`, 1024x1024, 50 steps, 46.65 s). Prompt: `A red fox sitting in fresh snow at dawn, soft golden light, a wooden sign beside it reads "MOSS".`

![Euler + TeaCache 0.15](images/moss-image-sft-m5/teacache-50.png)

**Turbo Combo (DPM++ 2M + TeaCache + CFG 0.75)** (`fast-combo`, 1024x1024, 28 steps, 28.21 s). Prompt: `A red fox sitting in fresh snow at dawn, soft golden light, a wooden sign beside it reads "MOSS".`

![Turbo Combo (DPM++ 2M + TeaCache + CFG 0.75)](images/moss-image-sft-m5/fast-combo.png)

**512x512 SSE Stream + Repeat** (`stream-repeat-512`, 512x512, 10 steps, 2.66 s). Prompt: `A red fox sitting in fresh snow at dawn, soft golden light, a wooden sign beside it reads "MOSS".`

![512x512 SSE Stream + Repeat](images/moss-image-sft-m5/stream-repeat-512.png)

**Dawn Fox & Painted Sign** (`bench-fox-sign`, 1024x1024, 28 steps, 76.49 s). Prompt: `A red fox sitting in fresh snow at dawn, soft golden light, a rustic wooden sign beside it clearly painted with the words "TENSORFOLD BENCHMARK".`

![Dawn Fox & Painted Sign](images/moss-image-sft-m5/bench-fox-sign.png)

**Swiss Graphic Poster** (`bench-poster-type`, 1024x1024, 28 steps, 74.90 s). Prompt: `Minimalist Swiss graphic design exhibition poster on matte off-white paper with bold black geometric typography reading "LOCAL METAL 4", red accent circle, crisp Swiss grid layout, subtitle "APPLE SILICON 2026".`

![Swiss Graphic Poster](images/moss-image-sft-m5/bench-poster-type.png)

**Rainy Tokyo Ramen Alley** (`bench-neon-ramen`, 1024x1024, 28 steps, 79.11 s). Prompt: `Rainy Tokyo alleyway at night, warm glowing neon sign reading "RAMEN 24H" reflected in wet cobblestone puddles, steam rising from a small wooden counter, cinematic 35mm photography.`

![Rainy Tokyo Ramen Alley](images/moss-image-sft-m5/bench-neon-ramen.png)

**Chronograph Watch Macro** (`bench-watch-macro`, 1024x1024, 28 steps, 73.01 s). Prompt: `Studio macro product photograph of a mechanical chronograph wristwatch resting on dark slate stone, brushed titanium case, sapphire crystal catching soft key light, visible blued steel hands and crisp dial numerals, shallow depth of field.`

![Chronograph Watch Macro](images/moss-image-sft-m5/bench-watch-macro.png)

**Monarch Botanical Plate** (`bench-botanical-ink`, 1024x1024, 28 steps, 77.49 s). Prompt: `Detailed vintage botanical field-guide illustration of a monarch butterfly resting on a blooming orange milkweed branch, fine ink linework and delicate watercolor washes on aged cream parchment, small handwritten Latin label "Danaus plexippus".`

![Monarch Botanical Plate](images/moss-image-sft-m5/bench-botanical-ink.png)

**Brutalist Library Atrium** (`bench-cathedral-light`, 1024x1024, 28 steps, 74.81 s). Prompt: `Wide-angle architectural photograph inside a sunlit brutalist concrete library atrium, dramatic diagonal sunbeams cutting through tall clerestory windows onto warm oak reading tables and tiered bookshelves, ultra-sharp architectural lines.`

![Brutalist Library Atrium](images/moss-image-sft-m5/bench-cathedral-light.png)

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 45%; total = 8192.00M  us; engine: {"schema_version": 1, "context_fitted": false, "process": {" |
| images | pass: 12/12 images generated; 1024x1024 50-step Euler 148.74 s (2.975 s/step); dpm2m-28 80.53 s (1.85x 33.6 dB), dpm2m-28-cfg075 76.12 s (1.95x 32.1 dB), teacache-50 46.65 s (3.19x 22.6 dB), fast-combo 28.21 s (5.27x 22.6 dB); repeat identical 1/1; stream+previews identical 1/1; refusals 5/5 |
| memory-after | measured: mac: System-wide memory free percentage: 58%; total = 8192.00M  us; engine: {"schema_version": 1, "context_fitted": false, "process": {" |

## 2026-12-09 15:13: run `20261209-091302-images`

Plan images, done; served as `moss-image-sft`.

Serving: engine_commit `5e4b1fcffa`; binary_sha256 `9ba0199012293bdcb4af4aee0f29542c245851644d1bd921a2e4f351531152e0`; served_model `{"object": "list", "data": [{"id": "moss-image-sft", "object": "model", "created": 1796829`; chip `Apple M5 Ultra; 274877906944; 27.2.1`

### images

| case | mode | size | steps | wall (s) | s/step | quality / determinism | sha256 |
|---|---|---|---:|---:|---:|---|---|
| euler-50 | generate | 1024x1024 | 50 | 46.18 | 0.924 | - | `14b50450a7f1f3ca` |
| dpm2m-28 | generate | 1024x1024 | 28 | 25.09 | 0.896 | 33.6 dB, 1.84x | `98338ebf8e749246` |
| dpm2m-28-cfg075 | generate | 1024x1024 | 28 | 21.99 | 0.785 | 32.1 dB, 2.10x | `65a567e3401fc662` |
| teacache-50 | generate | 1024x1024 | 50 | 14.69 | 0.294 | 22.6 dB, 3.14x | `8c493f336605eea3` |
| fast-combo | generate | 1024x1024 | 28 | 8.95 | 0.320 | 22.6 dB, 5.16x | `d831f3de3d62d6a7` |
| stream-repeat-512 | generate | 512x512 | 10 | 2.27 | 0.227 | repeat exact, stream exact | `18515ef50f17b161` |

### reference images

**euler-50** (`euler-50`, 1024x1024, 50 steps, 46.18 s).

![euler-50](images/moss-image-sft-m5/euler-50.png)

**dpm2m-28** (`dpm2m-28`, 1024x1024, 28 steps, 25.09 s).

![dpm2m-28](images/moss-image-sft-m5/dpm2m-28.png)

**dpm2m-28-cfg075** (`dpm2m-28-cfg075`, 1024x1024, 28 steps, 21.99 s).

![dpm2m-28-cfg075](images/moss-image-sft-m5/dpm2m-28-cfg075.png)

**teacache-50** (`teacache-50`, 1024x1024, 50 steps, 14.69 s).

![teacache-50](images/moss-image-sft-m5/teacache-50.png)

**fast-combo** (`fast-combo`, 1024x1024, 28 steps, 8.95 s).

![fast-combo](images/moss-image-sft-m5/fast-combo.png)

**stream-repeat-512** (`stream-repeat-512`, 512x512, 10 steps, 2.27 s).

![stream-repeat-512](images/moss-image-sft-m5/stream-repeat-512.png)

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 93%; total = 5120.00M  us; engine: {"schema_version": 1, "context_fitted": false, "process": {" |
| images | pass: 6/6 images generated; 1024x1024 50-step Euler 46.18 s (0.924 s/step); dpm2m-28 25.09 s (1.84x 33.6 dB), dpm2m-28-cfg075 21.99 s (2.10x 32.1 dB), teacache-50 14.69 s (3.14x 22.6 dB), fast-combo 8.95 s (5.16x 22.6 dB); repeat identical 1/1; stream+previews identical 1/1; refusals 5/5 |
| memory-after | measured: mac: System-wide memory free percentage: 87%; total = 5120.00M  us; engine: {"schema_version": 1, "context_fitted": false, "process": {" |

