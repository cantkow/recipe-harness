# Ideogram-4.6-Dev on 1x Apple M5 Ultra (256 GB), macOS

Target `ideogram-4.6-dev-bf16-m5`: Ideogram 4.6 Dev BF16 (Qwen3-VL-8B DeepStack TE + 34-layer DiT + Flux.2 2D VAE), TensorFold native Metal 4 NAX on one M5 Ultra. Engine: TensorFold native, Metal. Weights: BF16 (Official), 9.3B + 8B TE params, 35.3 GiB weights, 35.4 GiB disk (Qwen3-VL-8B TE + 34L DiT + Flux.2 2D VAE). Recipe: [github.com/cantkow/ideogram-4.6-dev-bf16-m5-ultra](https://github.com/cantkow/ideogram-4.6-dev-bf16-m5-ultra). Rendered from `stats/ideogram-4.6-dev-bf16-m5.json` (2 runs); aggregate tok/s, total (a stream).

## 2026-12-22 15:10: run `20261222-151015-images-ideogram46`

Plan images-ideogram46, done; served as `ideogram-4.6-dev`.

Serving: engine_commit `193723adaa`; binary_sha256 `6f2e64a186a6213cfd23193b51bfd2d049b6e4bccb4e2b988a44322c38f89d0f`; served_model `{"object": "list", "data": [{"id": "ideogram-4.6-dev", "object": "model", "created": 17979`; chip `Apple M5 Ultra; 274877906944; 27.2.1`

### images

| case | mode | size | steps | wall (s) | s/step | quality / determinism | sha256 |
|---|---|---|---:|---:|---:|---|---|
| bench-fox-sign | generate | 1024x1024 | 12 | 71.59 | 5.966 | repeat exact | `d9d40347352795d2` |
| bench-poster-type | generate | 1024x1024 | 12 | 40.43 | 3.369 | - | `ad2aaff6f47612e1` |
| bench-neon-ramen | generate | 1024x1024 | 12 | 38.47 | 3.206 | - | `ad4f1b1df78dbcbe` |
| bench-watch-macro | generate | 1024x1024 | 12 | 38.00 | 3.167 | - | `f7ca63a238235341` |
| bench-botanical-ink | generate | 1024x1024 | 12 | 43.81 | 3.651 | - | `793470aa027715e9` |
| bench-cathedral-light | generate | 1024x1024 | 12 | 40.92 | 3.410 | - | `ed9277c52de23a26` |
| bench-fox-edit | edit | 1024x1024 | 12 | 53.18 | 4.432 | edit of bench-fox-sign | `fe81656a0d50072f` |
| detail-20 | generate | 1024x1024 | 20 | 67.88 | 3.394 | - | `a06f9f8f65ca3e67` |
| fast-512 | generate | 512x512 | 12 | 9.61 | 0.801 | repeat exact | `dc2fb4784cc862c3` |

### reference images

**Dawn Fox & Painted Sign** (`bench-fox-sign`, 1024x1024, 12 steps, 71.59 s). Prompt: `A red fox sitting in fresh snow at dawn, soft golden light, a rustic wooden sign beside it clearly painted with the words "TENSORFOLD BENCHMARK".`

![Dawn Fox & Painted Sign](images/ideogram-4.6-dev-bf16-m5/bench-fox-sign.png)

**Swiss Graphic Poster** (`bench-poster-type`, 1024x1024, 12 steps, 40.43 s). Prompt: `Minimalist Swiss graphic design exhibition poster on matte off-white paper with bold black geometric typography reading "LOCAL METAL 4", red accent circle, crisp Swiss grid layout, subtitle "APPLE SILICON 2026".`

![Swiss Graphic Poster](images/ideogram-4.6-dev-bf16-m5/bench-poster-type.png)

**Rainy Tokyo Ramen Alley** (`bench-neon-ramen`, 1024x1024, 12 steps, 38.47 s). Prompt: `Rainy Tokyo alleyway at night, warm glowing neon sign reading "RAMEN 24H" reflected in wet cobblestone puddles, steam rising from a small wooden counter, cinematic 35mm photography.`

![Rainy Tokyo Ramen Alley](images/ideogram-4.6-dev-bf16-m5/bench-neon-ramen.png)

**Chronograph Watch Macro** (`bench-watch-macro`, 1024x1024, 12 steps, 38.00 s). Prompt: `Studio macro product photograph of a mechanical chronograph wristwatch resting on dark slate stone, brushed titanium case, sapphire crystal catching soft key light, visible blued steel hands and crisp dial numerals, shallow depth of field.`

![Chronograph Watch Macro](images/ideogram-4.6-dev-bf16-m5/bench-watch-macro.png)

**Monarch Botanical Plate** (`bench-botanical-ink`, 1024x1024, 12 steps, 43.81 s). Prompt: `Detailed vintage botanical field-guide illustration of a monarch butterfly resting on a blooming orange milkweed branch, fine ink linework and delicate watercolor washes on aged cream parchment, small handwritten Latin label "Danaus plexippus".`

![Monarch Botanical Plate](images/ideogram-4.6-dev-bf16-m5/bench-botanical-ink.png)

**Brutalist Library Atrium** (`bench-cathedral-light`, 1024x1024, 12 steps, 40.92 s). Prompt: `Wide-angle architectural photograph inside a sunlit brutalist concrete library atrium, dramatic diagonal sunbeams cutting through tall clerestory windows onto warm oak reading tables and tiered bookshelves, ultra-sharp architectural lines.`

![Brutalist Library Atrium](images/ideogram-4.6-dev-bf16-m5/bench-cathedral-light.png)

**Fox + Scarf & Sign Edit** (`bench-fox-edit`, 1024x1024, 12 steps, 53.18 s). Prompt: `Add a cozy knitted crimson wool scarf around the fox's neck and repaint the wooden sign to read "M5 ULTRA", keeping the fox's pose, snow, and dawn lighting unchanged.`

![Fox + Scarf & Sign Edit](images/ideogram-4.6-dev-bf16-m5/bench-fox-edit.png)

**20-Step High Detail (Fox)** (`detail-20`, 1024x1024, 20 steps, 67.88 s). Prompt: `A red fox sitting in fresh snow at dawn, soft golden light, a rustic wooden sign beside it clearly painted with the words "TENSORFOLD BENCHMARK".`

![20-Step High Detail (Fox)](images/ideogram-4.6-dev-bf16-m5/detail-20.png)

**512x512 Fast Poster** (`fast-512`, 512x512, 12 steps, 9.61 s). Prompt: `Minimalist studio poster with bold geometric typography reading "TENSORFOLD METAL 4" on matte off-white paper.`

![512x512 Fast Poster](images/ideogram-4.6-dev-bf16-m5/fast-512.png)

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 50%; total = 17408.00M  u; engine: {"schema_version": 1, "context_fitted": false, "process": {" |
| images | pass: 9/9 images generated; 1024x1024 12-step Euler 71.59 s (5.966 s/step); edits 1/1; repeat identical 2/2; refusals 5/5 |
| memory-after | measured: mac: System-wide memory free percentage: 45%; total = 8192.00M  us; engine: {"schema_version": 1, "context_fitted": false, "process": {" |

## 2026-12-22 14:19: run `20261222-141925-images-ideogram46`

Plan images-ideogram46, done; served as `ideogram-4.6-dev`.

Serving: engine_commit `193723adaa`; binary_sha256 `6f2e64a186a6213cfd23193b51bfd2d049b6e4bccb4e2b988a44322c38f89d0f`; served_model `{"object": "list", "data": [{"id": "ideogram-4.6-dev", "object": "model", "created": 17979`; chip `Apple M5 Ultra; 274877906944; 27.2.1`

### images

| case | mode | size | steps | wall (s) | s/step | quality / determinism | sha256 |
|---|---|---|---:|---:|---:|---|---|
| default-12 | generate | 1024x1024 | 12 | 18.23 | 1.519 | repeat exact | `b022ff6b6293e8d1` |
| detail-20 | generate | 1024x1024 | 20 | 29.35 | 1.468 | - | `6adbe1bf2ef224fc` |
| fast-512 | generate | 512x512 | 12 | 2.95 | 0.246 | repeat exact | `dc2fb4784cc862c3` |

### reference images

**default-12** (`default-12`, 1024x1024, 12 steps, 18.23 s).

![default-12](images/ideogram-4.6-dev-bf16-m5/default-12.png)

**detail-20** (`detail-20`, 1024x1024, 20 steps, 29.35 s).

![detail-20](images/ideogram-4.6-dev-bf16-m5/detail-20.png)

**fast-512** (`fast-512`, 512x512, 12 steps, 2.95 s).

![fast-512](images/ideogram-4.6-dev-bf16-m5/fast-512.png)

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 59%; total = 8192.00M  us; engine: {"schema_version": 1, "context_fitted": false, "process": {" |
| images | pass: 3/3 images generated; 1024x1024 12-step Euler 18.23 s (1.519 s/step); repeat identical 2/2; refusals 5/5 |
| memory-after | measured: mac: System-wide memory free percentage: 46%; total = 8192.00M  us; engine: {"schema_version": 1, "context_fitted": false, "process": {" |

