# GLM-5.3-DERISKED-Cyber, EXL3 4bpw + DFlash2, 1M context on 1x Apple M5 Ultra (512 GB unified), macOS

Target `glm53-derisked-exl3-m5`: GLM-5.3-DERISKED-Cyber EXL3 4bpw + DFlash2, TensorFold native Metal on 1x M5 Ultra 512 GB (1M context, 2 streams). Engine: TensorFold native, Metal (glm_dsa EXL3 + NAX FlashMLA + DFlash2). Weights: EXL3 4.0bpw, 744B params, 391.6 GiB weights, 396.2 GiB disk (391.63 GiB EXL3 4bpw + 4.58 GiB DFlash2 drafter). Recipe: [github.com/cantkow/glm53-derisked-exl3-m5-ultra](https://github.com/cantkow/glm53-derisked-exl3-m5-ultra). Rendered from `stats/glm53-derisked-exl3-m5.json` (2 runs); aggregate tok/s, total (a stream).

## 2026-12-04 10:27: run `20261204-102713-dsv41-speed`

Plan dsv41-speed, done; served as `glm-5.3-derisked-cyber`.

Serving: engine_commit `6400206fd`; binary_sha256 `7434dc898df5a08370ad206a16ad1f157efeeb3cee4117d8f38aa0153ce42bab`; served_model `{"object": "list", "data": [{"id": "glm-5.3-derisked-cyber", "object": "model", "created":`; chip `Apple M5 Ultra; 549755813888; 491520`; suite_commit `b3b0ef38b8bc`

### ruler-streams

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 29.8 (29.8) | 43.0 (43.0) | 40.2 (40.2) | 49.1 (49.1) | 0.07-0.07 s |
| 2 | 34.7 (17.4) | 41.7 (20.8) | 36.5 (18.2) | 69.2 (34.6) | 0.10-0.10 s |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 5%; total = 1024.00M  use |

## 2026-12-04 03:56: run `20261204-035636-dsv41-quality`

Plan dsv41-quality, done; served as `glm-5.3-derisked-cyber`.

Serving: engine_commit `fabe4c2fb`; binary_sha256 `7434dc898df5a08370ad206a16ad1f157efeeb3cee4117d8f38aa0153ce42bab`; served_model `{"object": "list", "data": [{"id": "glm-5.3-derisked-cyber", "object": "model", "created":`; chip `Apple M5 Ultra; 549755813888; 491520`; suite_commit `b3b0ef38b8bc`

### suite

| check | passed |
|---|---:|
| drafts | 9/12 |
| streaming | 4/4 |
| multiturn | 0/8 |
| stop | 3/3 |
| thinking | 10/10 |
| copy | 2/2 |
| max-tokens | 3/3 |
| tools | 58/60 |
| json | 30/30 |
| ifeval | 104/150 |
| gsm8k | 243/250 |
| mgsm | 227/240 |
| mmlu | 295/342 |

### suite-thinking

| check | passed |
|---|---:|
| gsm8k | 245/250 |
| ifeval | 106/150 |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 5%; total = 1024.00M  use |
| thinking | pass: thinking on: 10/10 right, 10/10 with reasoning_content, 0 leaks, 0 errors, 0 cut at 8192 tokens |

