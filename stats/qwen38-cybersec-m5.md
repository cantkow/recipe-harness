# Qwen3.8-27B-Cybersec, bf16, mixed-mode on 1x Apple M5 Ultra (256 GB unified), macOS

Target `qwen38-cybersec-m5`: Qwen3.8-27B cybersec mixed-mode (recall + grounded) bf16, TensorFold native Metal on one M5 Ultra. Engine: TensorFold native, Metal. Weights: BF16 (Official), 27.8B params, 51.8 GiB weights, 51.8 GiB disk. Rendered from `stats/qwen38-cybersec-m5.json` (3 runs); aggregate tok/s, total (a stream).

## 2026-11-16 12:14: run `20261116-121423-quick`

Plan quick, done; served as `Qwen3.8-27B-Cybersec`.

Serving: engine_commit `077998f7`; binary_sha256 `f8535ea3b7b6f192e4820c4a9ac2694ea031df7b2a660866e45a492654a4f4ea`; served_model `{"object": "list", "data": [{"id": "Qwen3.8-27B-Cybersec", "object": "model", "created": 1`; chip `Apple M5 Ultra; 274877906944`; suite_commit `206803ca7135`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 51.9 (51.9) | 51.8 (51.8) | 51.4 (51.4) | 51.7 (51.7) | 0.03-0.03 s |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 51.7 (51.7) | 51.8 (51.8) | 51.6 (51.6) | 51.6 (51.6) | 0.03-0.03 s |

### suite

| check | passed |
|---|---:|
| soak | 60/60 |
| drafts | 12/12 |
| concurrent | 12/12 |
| streaming | 4/4 |
| multiturn | 8/8 |
| stop | 3/3 |
| thinking | 10/10 |
| copy | 2/2 |
| max-tokens | 3/3 |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 82%; total = 17408.00M  u |
| structured | pass: 18/18 obey; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| sampling | pass: 9/9 seeded replies equal on repeat; 0 errors |
| turns | pass: resumed == again: True; cold (after a restart): True; cached 5567 of 5585; ttft resumed 0.053s, cold 3.191s |

## 2026-11-16 10:39: run `20261116-103948-quick`

Plan quick, done; served as `Qwen3.8-27B-Cybersec`.

Serving: engine_commit `3d5405b4`; binary_sha256 `e2ed3d178e407c8fd71c0b57634d659ba4ad3694353a69fe1b3053d94e78cc07`; served_model `{"object": "list", "data": [{"id": "Qwen3.8-27B-Cybersec", "object": "model", "created": 1`; chip `Apple M5 Ultra; 274877906944`; suite_commit `206803ca7135`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 48.0 (48.0) | 47.7 (47.7) | 47.7 (47.7) | 47.5 (47.5) | 0.08-0.09 s |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 48.0 (48.0) | 48.0 (48.0) | 48.1 (48.1) | 47.8 (47.8) | 0.08-0.09 s |

### suite

| check | passed |
|---|---:|
| soak | 60/60 |
| drafts | 12/12 |
| concurrent | 12/12 |
| streaming | 4/4 |
| multiturn | 8/8 |
| stop | 3/3 |
| thinking | 10/10 |
| copy | 2/2 |
| max-tokens | 3/3 |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 84%; total = 19456.00M  u |
| tools | pass: 1/1 tool cases right; not tested (features.structured = false): required, named, named/thinking, named/stream |
| sampling | pass: 9/9 seeded replies equal on repeat; 0 errors |
| turns | pass: resumed == again: True; cold (after a restart): True; cached 5567 of 5585; ttft resumed 0.103s, cold 4.889s |

## 2026-11-16 10:25: run `20261116-102534-quick`

Plan quick, done; served as `Qwen3.8-27B-Cybersec`.

Serving: engine_commit `3d5405b4`; binary_sha256 `e2ed3d178e407c8fd71c0b57634d659ba4ad3694353a69fe1b3053d94e78cc07`; served_model `{"object": "list", "data": [{"id": "Qwen3.8-27B-Cybersec", "object": "model", "created": 1`; chip `Apple M5 Ultra; 274877906944`; suite_commit `206803ca7135`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 47.6 (47.6) | 48.1 (48.1) | 47.9 (47.9) | 48.1 (48.1) | 0.08-0.09 s |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 48.3 (48.3) | 48.2 (48.2) | 47.9 (47.9) | 48.1 (48.1) | 0.08-0.09 s |

### suite

| check | passed |
|---|---:|
| soak | 60/60 |
| drafts | 12/12 |
| concurrent | 12/12 |
| streaming | 4/4 |
| multiturn | 8/8 |
| stop | 3/3 |
| thinking | 10/10 |
| copy | 2/2 |
| max-tokens | 3/3 |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 85%; total = 20480.00M  u |
| structured | FAIL: 0/18 obey; a bad regex -> 400; failed json_object/greedy, json_object/sampled, json_object/thinking, json_schema/greedy, json_schema/sampled, json_schema/thinking, guided_json/greedy, guided_json/sampled, guided_json/thinking, regex/greedy, regex/sampled, regex/thinking, choice/greedy, choice/sampled, choice/thinking, grammar/greedy, grammar/sampled, grammar/thinking |
| tools | FAIL: 1/5 tool cases right; failed required (400 {"error": {"message": "tool_choice \"required\" or a named function is not supported by this engine yet: send \"auto\"", "type": "invalid_request_error"}}); named (400 {"error": {"message": "tool_choice \"required\" or a named function is not supported by this engine yet: send \"auto\"", "type": "invalid_request_error"}}); named/thinking (400 {"error": {"message": "tool_choice \"required\" or a named function is not supported by this engine yet: send \"auto\"", "type": "invalid_request_error"}}); named/stream (400 {"error": {"message": "tool_choice \"required\" or a named function is not supported by this engine yet: send \"auto\"", "type": "invalid_request_error"}}) |
| sampling | pass: 9/9 seeded replies equal on repeat; 0 errors |
| turns | pass: resumed == again: True; cold (after a restart): True; cached 5567 of 5585; ttft resumed 0.104s, cold 4.899s |

