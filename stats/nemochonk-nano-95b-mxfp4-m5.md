# Mistral 5 Nano Preview (NemoChonk-95B-A7B MXFP4) on 1x Apple M5 Ultra (256 GB unified), macOS

Target `nemochonk-nano-95b-mxfp4-m5`: Mistral 5 Nano Preview (NemoChonk-95B-A7B MXFP4/BF16 + Q8/Q4 decode, MTP-3 speculative decoding, Pixtral vision, xgrammar structured output, --no-thinking default, 131K context, 1 stream) on TensorFold native Metal 4 NAX (Apple M5 Ultra). Engine: TensorFold native, Metal 4 NAX (mistral5 MXFP4/BF16, TF_M5_Q8=1, MTP-3, Pixtral vision, Tekken v15). Recipe: [github.com/BobClawblaw/nemochonk-nano-95b-mxfp4-m5-ultra](https://github.com/BobClawblaw/nemochonk-nano-95b-mxfp4-m5-ultra). Rendered from `stats/nemochonk-nano-95b-mxfp4-m5.json` (5 runs); aggregate tok/s, total (a stream).

## 2026-12-18 00:59: run `20261218-005933-voxel-coral`

Plan voxel-coral, done; served as `NemoChonk.2026.Nano.95BA7B.MXFP4-MiSTRAL`.

Serving: engine_commit `c6937527ce`; binary_sha256 `ae9711a9b3b24958bb9aac724152580facd68a661b6cce1ba5a64ededfc5a361`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Nano.95BA7B.MXFP4-MiSTRAL", "object": "`; chip `Apple M5 Ultra; 274877906944`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Sunken Coral Metro Station | both | FAIL | - | 0 | 0 | 0 | - | 127.7 |

### checks

| check | result |
|---|---|
| voxel-sunken-coral-metro | FAIL: 0/2 voxel 'sunken-coral-metro' clean (127.7 tok/s); failed: direct: finish=length, missing runnable HTML scene; thinking: finish=length, missing runnable HTML scene |

## 2026-12-18 00:46: run `20261218-004619-voxel`

Plan voxel, done; served as `NemoChonk.2026.Nano.95BA7B.MXFP4-MiSTRAL`.

Serving: engine_commit `c6937527ce`; binary_sha256 `ae9711a9b3b24958bb9aac724152580facd68a661b6cce1ba5a64ededfc5a361`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Nano.95BA7B.MXFP4-MiSTRAL", "object": "`; chip `Apple M5 Ultra; 274877906944`

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Terraced Aqueduct & Botanical Glasshouse | both | FAIL | - | 0 | 0 | 0 | - | 127.7 |

### checks

| check | result |
|---|---|
| voxel-terraced-aqueduct | FAIL: 0/2 voxel 'terraced-aqueduct-glasshouse' clean (127.7 tok/s); failed: direct: finish=length, missing runnable HTML scene; thinking: finish=length, missing runnable HTML scene |

## 2026-12-18 00:00: run `20261218-000030-logic`

Plan logic, done; served as `NemoChonk.2026.Nano.95BA7B.MXFP4-MiSTRAL`.

Serving: engine_commit `92543f85dc`; binary_sha256 `ae9711a9b3b24958bb9aac724152580facd68a661b6cce1ba5a64ededfc5a361`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Nano.95BA7B.MXFP4-MiSTRAL", "object": "`; chip `Apple M5 Ultra; 274877906944`

### suite

| check | passed |
|---|---:|
| mmlu | 34/57 |
| gsm8k | 39/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 178.1 | 16384 | 870.2 | 2604.9 | 4.89 | - |
| thinking on | 10/10 (100.0%) | 170.9 | 50176 | 713.9 | 2303.4 | 4.18 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 124.9 | 35.7 | 0.29 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 177.5 | 115.6 | 1.54x | 4/4 | 2.17 tok/rnd (54%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2303 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 34/57 (59.6%, 57 subj x 1); 0 errors, 1 cut, 138.6 tok/s (20s) |
| gsm8k | measured: gsm8k (thinking off): 39/50 (78.0%); 0 errors, 1 cut, 188.0 tok/s (43s) |
| prefill | pass: 4389 tokens 6570.4 tok/s (0.668 s), 17522 tokens 6807.3 tok/s (2.574 s), 34962 tokens 6591.6 tok/s (5.304 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21433 tokens; turn1 11774 tok @ 6187.1 tok/s (1.903s), warm cache 0.0% (avg ttft 2.7s), 17.9 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | FAIL: 3/5 tool cases right; failed named (calls ['book_flight', 'book_flight']); named/stream (calls ['book_flight', 'book_flight']) |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 124.9 tok/s |
| speculative | pass: drafted 177.5 vs plain 115.6 tok/s (1.54x); greedy parity 4/4 exact; engine 2.17 tok/rnd, 54% accept, 12.2 ms/rnd |

## 2026-12-17 22:58: run `20261217-225815-logic`

Plan logic, done; served as `NemoChonk.2026.Nano.95BA7B.MXFP4-MiSTRAL`.

Serving: engine_commit `96e447ac05`; binary_sha256 `d353fc7ea2ece63ed4ece0ef593280fe2e49d3caef01b572aa11edb7b63fe565`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Nano.95BA7B.MXFP4-MiSTRAL", "object": "`; chip `Apple M5 Ultra; 274877906944`

### suite

| check | passed |
|---|---:|
| mmlu | 34/57 |
| gsm8k | 38/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 115.3 | 16384 | 779.4 | 2274.9 | 6.76 | - |
| thinking on | 10/10 (100.0%) | 115.5 | 50176 | 701.0 | 2205.5 | 6.07 | - |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2205 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 34/57 (59.6%, 57 subj x 1); 0 errors, 1 cut, 102.5 tok/s (27s) |
| gsm8k | measured: gsm8k (thinking off): 38/50 (76.0%); 0 errors, 1 cut, 113.0 tok/s (72s) |
| prefill | pass: 4395 tokens 6899.5 tok/s (0.637 s), 17461 tokens 7040.7 tok/s (2.48 s), 35000 tokens 6888.4 tok/s (5.081 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21425 tokens; turn1 11786 tok @ 6415.9 tok/s (1.837s), warm cache 0.0% (avg ttft 2.62s), 20.9 s |
| structured | pass: 18/18 obey; a bad regex -> 400 |
| tools | FAIL: 3/5 tool cases right; failed named (calls ['book_flight', 'book_flight']); named/stream (calls ['book_flight', 'book_flight']) |

## 2026-12-17 22:24: run `20261217-222419-logic`

Plan logic, done; served as `NemoChonk.2026.Nano.95BA7B.MXFP4-MiSTRAL`.

Serving: engine_commit `18d1e8e7d1`; binary_sha256 `a62514969679846a2d988928444923ec964627f2bbc5196e4e3860954dd53afc`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Nano.95BA7B.MXFP4-MiSTRAL", "object": "`; chip `Apple M5 Ultra; 274877906944`

### suite

| check | passed |
|---|---:|
| mmlu | 34/57 |
| gsm8k | 38/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 114.0 | 16384 | 790.3 | 2367.5 | 6.93 | - |
| thinking on | 10/10 (100.0%) | 115.4 | 50176 | 695.6 | 2189.1 | 6.03 | - |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2189 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 34/57 (59.6%, 57 subj x 1); 0 errors, 1 cut, 102.7 tok/s (27s) |
| gsm8k | measured: gsm8k (thinking off): 38/50 (76.0%); 0 errors, 1 cut, 112.7 tok/s (73s) |
| prefill | pass: 4405 tokens 6829.5 tok/s (0.645 s), 17493 tokens 7033.8 tok/s (2.487 s), 34979 tokens 6831.8 tok/s (5.12 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21346 tokens; turn1 11706 tok @ 6386.3 tok/s (1.833s), warm cache 0.0% (avg ttft 2.6s), 20.6 s |
| tools | pass: 1/1 tool cases right; not tested (features.structured = false): required, named, named/thinking, named/stream |

