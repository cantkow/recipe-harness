# Ideogram-4.6-Dev on 1x Apple M5 Ultra (256 GB), macOS

Target `ideogram-4.6-dev-bf16-m5`: Ideogram 4.6 Dev BF16 (Qwen3-VL-8B DeepStack TE + 34-layer DiT + Flux.2 2D VAE), TensorFold native Metal 4 NAX on one M5 Ultra. Engine: TensorFold native, Metal. Rendered from `stats/ideogram-4.6-dev-bf16-m5.json` (1 runs); aggregate tok/s, total (a stream).

## 2026-12-22 14:19: run `20261222-141925-images-ideogram46`

Plan images-ideogram46, done; served as `ideogram-4.6-dev`.

Serving: engine_commit `193723adaa`; binary_sha256 `6f2e64a186a6213cfd23193b51bfd2d049b6e4bccb4e2b988a44322c38f89d0f`; served_model `{"object": "list", "data": [{"id": "ideogram-4.6-dev", "object": "model", "created": 17979`; chip `Apple M5 Ultra; 274877906944; 27.2.1`

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 59%; total = 8192.00M  us; engine: {"schema_version": 1, "context_fitted": false, "process": {" |
| images | pass: 3/3 images generated; 1024x1024 12-step Euler 18.23 s (1.519 s/step); repeat identical 2/2; refusals 5/5 |
| memory-after | measured: mac: System-wide memory free percentage: 46%; total = 8192.00M  us; engine: {"schema_version": 1, "context_fitted": false, "process": {" |

