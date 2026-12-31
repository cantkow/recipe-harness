# GLM-5.4 EXL3 (2.08 bpw mixed, 1M Q4 KV) on 1x Apple M5 Ultra (512 GB unified; 225 GiB footprint fits 256 GB), macOS

Target `glm54-exl3-2p08bpw-m5-ultra`: zai-org/GLM-5.4 EXL3 2.08 bpw mixed (from official BF16, mul1 codebook, 192.72 GiB on disk, 197.9 GiB wired, Hessian-allocated 2.0/2.5 bpw routed experts + 4.0 bpw dense + 6.0 bpw lm_head + 2.0 bpw MTP Layer 78 + verbatim BF16 vision/kv_a/kv_b, WHT-32 Q4 1M MLA KV + Q8 indexer KV, ~225 GiB total footprint fits 1x 256 GB Mac), TensorFold native Metal 4 NAX (--context 1048576 --parallel 1 --vision, TF_GLM_LOOP_KV_MODE=q4) on one Apple M5 Ultra. Engine: TensorFold native, Metal 4 NAX (glm_loop EXL3 mul1 + MTP Layer 78 + Q4 1M KV + vision/video). Weights: EXL3 2.08bpw mixed, 754B params, 192.7 GiB weights, 192.7 GiB disk (192.72 GiB weights (197.9 GiB wired at idle)). Rendered from `stats/glm54-exl3-2p08bpw-m5-ultra.json` (3 runs); aggregate tok/s, total (a stream).

## 2026-12-25 05:17: run `20261225-051704-quick`

Plan quick, done; served as `GLM-5.4`.

Serving: engine_commit `d5538c3881`; binary_sha256 `0cd02f17a13ff90c0fb7786342513c09701de8396f864de9ddec517098fe80df`; served_model `{"object": "list", "data": [{"id": "GLM-5.4", "object": "model", "created": 1798175825, "o`; checkpoint `GLM-5.4-EXL3-2.08bpw-mixed (mul1, 192.72 GiB, 80 shards, from zai-org/GLM-5.4-BF16@a546af7`; chip `Apple M5 Ultra; 549755813888; 471040`

### suite

| check | passed |
|---|---:|
| mmlu | 49/57 |
| gsm8k | 48/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 21.8 | 16384 | 355.6 | 0.0 | 16.32 | - |
| thinking on | 10/10 (100.0%) | 20.8 | 50176 | 658.6 | 1567.8 | 31.64 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 10.3 | 29.5 | 2.86 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 21.9 | 13.5 | 1.62x | 4/4 | 2.60 tok/rnd (65%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 49%; total = 0.00M  used |
| ttft-hello | pass: cold-direct: 807ms (cached=0/26) [OK]; hello-direct: 523ms (cached=8/15) [OK]; warm-direct: 327ms (cached=14/15) [OK]; hello-thinking: 290ms (content 12997ms) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1567 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 49/57 (86.0%, 57 subj x 1); 0 errors, 0 cut, 18.6 tok/s (608s) |
| gsm8k | measured: gsm8k (thinking off): 48/50 (96.0%); 0 errors, 0 cut, 22.2 tok/s (392s) |
| prefill | pass: 4414 tokens 155.0 tok/s (28.481 s), 8758 tokens 142.5 tok/s (61.467 s), 17542 tokens 134.4 tok/s (130.48 s), 35016 tokens 125.9 tok/s (278.141 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21522 tokens; turn1 12060 tok @ 132.6 tok/s (90.937s), warm cache 88.9% (avg ttft 16.27s), 184.1 s |
| story | FAIL: direct: 16.8 tok/s, 923w, ttft=0.92s [FAIL(finish=length, repetition loop detected)]; thinking: 19.2 tok/s, 503w, rt=7456, ttft=399.74s [OK] |
| chain | FAIL: 3/4 chained turns; hello: ttft=774ms, cached=0/14 [OK]; gay-frogs-story: 563w @ 18.4 tok/s, ttft=981ms [OK]; linux-x86-asm: ttft=4050ms, cached=91/901 [OK]; baker-fisherman-breakup: ttft=2466ms, cached=900/1229 [FAIL(finish=length,empty content,expected 4 sentences, got 0,baking puns in only 0/0 sentences,fishing puns in only 0/0 sentences)] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 10.3 tok/s |
| speculative | pass: drafted 21.9 vs plain 13.5 tok/s (1.62x); greedy parity 4/4 exact; engine 2.60 tok/rnd, 65% accept, 118.7 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 4746 prompt tokens (cached 4651) against 4745; cached 4735 of 4745; ttft resumed 0.769s, cold 1.598s |

## 2026-12-25 05:14: run `20261225-051429-speculative`

Plan speculative, done; served as `GLM-5.4`.

Serving: engine_commit `d5538c3881`; binary_sha256 `0cd02f17a13ff90c0fb7786342513c09701de8396f864de9ddec517098fe80df`; served_model `{"object": "list", "data": [{"id": "GLM-5.4", "object": "model", "created": 1798175670, "o`; checkpoint `GLM-5.4-EXL3-2.08bpw-mixed (mul1, 192.72 GiB, 80 shards, from zai-org/GLM-5.4-BF16@a546af7`; chip `Apple M5 Ultra; 549755813888; 471040`

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 21.9 | 13.5 | 1.62x | 4/4 | 2.58 tok/rnd (66%) |

### checks

| check | result |
|---|---|
| speculative | pass: drafted 21.9 vs plain 13.5 tok/s (1.62x); greedy parity 4/4 exact; engine 2.58 tok/rnd, 66% accept, 117.8 ms/rnd |

## 2026-12-25 03:56: run `20261225-035629-quick`

Plan quick, done; served as `GLM-5.4`.

Serving: engine_commit `dcd0575e05`; binary_sha256 `93995cef13dc7c59a7961559941e8a09ae4091ab410bf33850da554007e07cb7`; served_model `{"object": "list", "data": [{"id": "GLM-5.4", "object": "model", "created": 1798170990, "o`; checkpoint `GLM-5.4-EXL3-2.08bpw-mixed (mul1, 192.72 GiB, 80 shards, from zai-org/GLM-5.4-BF16@a546af7`; chip `Apple M5 Ultra; 549755813888; 471040`

### suite

| check | passed |
|---|---:|
| mmlu | 48/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 22.0 | 16384 | 421.0 | 0.0 | 19.11 | - |
| thinking on | 10/10 (100.0%) | 21.4 | 50176 | 562.2 | 1130.6 | 26.22 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 10.2 | 28.8 | 2.83 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 21.9 | 13.5 | 1.62x | 0/4 | 2.67 tok/rnd (65%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 56%; total = 0.00M  used |
| ttft-hello | pass: cold-direct: 1441ms (cached=0/26) [OK]; hello-direct: 493ms (cached=8/15) [OK]; warm-direct: 349ms (cached=14/15) [OK]; hello-thinking: 363ms (content 11662ms) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1130 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 48/57 (84.2%, 57 subj x 1); 0 errors, 0 cut, 18.8 tok/s (598s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 22.8 tok/s (425s) |
| prefill | pass: 4385 tokens 155.1 tok/s (28.274 s), 8802 tokens 142.5 tok/s (61.769 s), 17536 tokens 134.5 tok/s (130.372 s), 34998 tokens 125.9 tok/s (277.924 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21449 tokens; turn1 12005 tok @ 132.6 tok/s (90.513s), warm cache 88.9% (avg ttft 16.19s), 183.9 s |
| story | pass: direct: 15.3 tok/s, 469w, ttft=0.83s [OK]; thinking: 20.6 tok/s, 490w, rt=9789, ttft=484.42s [OK] |
| chain | FAIL: 3/4 chained turns; hello: ttft=697ms, cached=0/14 [OK]; gay-frogs-story: 559w @ 19.4 tok/s, ttft=878ms [OK]; linux-x86-asm: ttft=3823ms, cached=78/849 [OK]; baker-fisherman-breakup: ttft=2408ms, cached=848/1195 [FAIL(finish=length,expected 4 sentences, got 1,baking puns in only 0/1 sentences,fishing puns in only 0/1 sentences)] |
| structured | FAIL: 18/18 obey, drafted == plain 5/12; a bad regex -> 400; failed json_object/greedy drafted != plain, json_object/sampled drafted != plain, json_schema/greedy drafted != plain, json_schema/sampled drafted != plain, guided_json/greedy drafted != plain, guided_json/sampled drafted != plain, regex/greedy drafted != plain |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 10.2 tok/s |
| speculative | FAIL: drafted 21.9 vs plain 13.5 tok/s (1.62x); greedy parity 0/4 (diff: prose, code, structured, list); engine 2.67 tok/rnd, 65% accept, 122.1 ms/rnd |
| sampling | FAIL: 0/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 4708 prompt tokens (cached 4651) against 4707; cached 4699 of 4707; ttft resumed 0.521s, cold 1.199s |

