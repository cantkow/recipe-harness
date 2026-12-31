# Mistral 5 Flash (NemoChonk-422B-A24B EXL3 4bpw Pruned) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `nemochonk-flash-422b-exl3-4bpw-pruned-m5`: Mistral 5 Flash (NemoChonk-422B-A24B 4.0 bpw EXL3 dead-neuron-pruned 180.5 GiB, bit-exact Tree-MTP speculative decoding, Pixtral vision, xgrammar structured output, prompt caching, thinking_budget, --no-thinking default, 1M native context, 1 stream) on TensorFold native Metal 4 NAX (Apple M5 Ultra). Engine: TensorFold native, Metal 4 NAX (nemochonk EXL3 4bpw + dead-neuron-pruned MoE + lossless LBF11 BF16, Tree-MTP, Pixtral vision, Tekken v15). Weights: EXL3 4.0bpw (Pruned), 422B-A24B params, 180.5 GiB weights, 180.6 GiB disk. Recipe: [github.com/cantkow/nemochonk-flash-422b-exl3-m5-ultra](https://github.com/cantkow/nemochonk-flash-422b-exl3-m5-ultra). Rendered from `stats/nemochonk-flash-422b-exl3-4bpw-pruned-m5.json` (17 runs); aggregate tok/s, total (a stream).

## 2026-12-21 23:13: run `20261221-231317-quick`

Plan quick, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-Pruned`.

Serving: engine_commit `d60a87cd65`; binary_sha256 `e749643d552e345b4a955bed6209776ced4921bf1cf87a03435219abb4af9f6f`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-Pruned", "obje`; chip `Apple M5 Ultra; 549755813888`

### suite

| check | passed |
|---|---:|
| mmlu | 45/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 91.9 | 16384 | 534.4 | 0.0 | 5.81 | river-capacity |
| thinking on | 10/10 (100.0%) | 79.1 | 50176 | 540.9 | 1399.7 | 6.83 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 11.5 | 9.2 | 0.8 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 120.5 | 51.1 | 2.36x | 4/4 |  |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 56%; total = 0.00M  used |
| ttft-hello | pass: cold-direct: 117ms (cached=0/17) [OK]; hello-direct: 85ms (cached=0/7) [OK]; warm-direct: 33ms (cached=6/7) [OK]; hello-thinking: 132ms (content 714ms) [OK] |
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: river-capacity); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1399 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 45/57 (78.9%, 57 subj x 1); 0 errors, 2 cut, 74.6 tok/s (137s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 91.5 tok/s (133s) |
| prefill | pass: 4391 tokens 1610.2 tok/s (2.727 s), 8756 tokens 1795.7 tok/s (4.876 s), 17530 tokens 1907.1 tok/s (9.192 s), 34996 tokens 1912.3 tok/s (18.3 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21160 tokens; turn1 11698 tok @ 1542.5 tok/s (7.584s), warm cache 88.3% (avg ttft 1.47s), 17.0 s |
| story | pass: direct: 65.3 tok/s, 630w, ttft=0.21s [OK]; thinking: 91.5 tok/s, 500w, rt=2542, ttft=32.26s [OK] |
| chain | pass: 4/4 chained turns; hello: ttft=441ms, cached=15/16 [OK]; gay-frogs-story: 500w @ 93.4 tok/s, ttft=93ms [OK]; linux-x86-asm: ttft=1128ms, cached=283/750 [OK]; baker-fisherman-breakup: ttft=434ms, cached=749/949 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 11.5 tok/s |
| speculative | pass: drafted 120.5 vs plain 51.1 tok/s (2.36x); greedy parity 4/4 exact |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 4932 prompt tokens (cached 4298) against 4931; cached 4810 of 4931; ttft resumed 0.297s, cold 0.9s |
| urls | pass: public 200; loopback 400; http 400 |

## 2026-12-21 23:05: run `20261221-230537-speculative`

Plan speculative, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-Pruned`.

Serving: engine_commit `113a81ee52`; binary_sha256 `d8550cb00cf2223b6657704464b10e557d8bf88d13e2fdd8e5be419e53b8cf36`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-Pruned", "obje`; chip `Apple M5 Ultra; 549755813888`

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 99.5 | 51.0 | 1.95x | 4/4 |  |

### checks

| check | result |
|---|---|
| speculative | pass: drafted 99.5 vs plain 51.0 tok/s (1.95x); greedy parity 4/4 exact |

## 2026-12-21 22:56: run `20261221-225645-speculative`

Plan speculative, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-Pruned`.

Serving: engine_commit `113a81ee52`; binary_sha256 `2dcde759e7e528f69c496b98b8d759d1d234494ac6c4336648d3954d25cf3eb3`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-Pruned", "obje`; chip `Apple M5 Ultra; 549755813888`

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 79.5 | 50.3 | 1.58x | 4/4 |  |

### checks

| check | result |
|---|---|
| speculative | pass: drafted 79.5 vs plain 50.3 tok/s (1.58x); greedy parity 4/4 exact |

## 2026-12-21 22:46: run `20261221-224657-speculative`

Plan speculative, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-Pruned`.

Serving: engine_commit `113a81ee52`; binary_sha256 `e87b13bbb503d77e4415732a6072ec7e6e7cc2eb97c95ff7d3e56d119b15457d`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-Pruned", "obje`; chip `Apple M5 Ultra; 549755813888`

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 120.0 | 51.1 | 2.35x | 4/4 |  |

### checks

| check | result |
|---|---|
| speculative | pass: drafted 120.0 vs plain 51.1 tok/s (2.35x); greedy parity 4/4 exact |

## 2026-12-21 22:37: run `20261221-223754-speculative`

Plan speculative, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-Pruned`.

Serving: engine_commit `113a81ee52`; binary_sha256 `335cf397a488663f7dfd3eb2197d57b5f1a6e85577c696ab9227a8c1a1f60a97`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-Pruned", "obje`; chip `Apple M5 Ultra; 549755813888`

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 110.3 | 49.3 | 2.24x | 4/4 |  |

### checks

| check | result |
|---|---|
| speculative | pass: drafted 110.3 vs plain 49.3 tok/s (2.24x); greedy parity 4/4 exact |

## 2026-12-21 22:24: run `20261221-222418-speculative`

Plan speculative, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-Pruned`.

Serving: engine_commit `113a81ee52`; binary_sha256 `8c0ab1bbc88bbe5c43f262ba0f9070f34b5c08bbda9466a9bb1e2827233875f2`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-Pruned", "obje`; chip `Apple M5 Ultra; 549755813888`

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 110.2 | 49.3 | 2.24x | 4/4 | 3.09 tok/rnd (30%) |

### checks

| check | result |
|---|---|
| speculative | pass: drafted 110.2 vs plain 49.3 tok/s (2.24x); greedy parity 4/4 exact; engine 3.09 tok/rnd, 30% accept, 28.0 ms/rnd |

## 2026-12-21 22:16: run `20261221-221614-speculative`

Plan speculative, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-Pruned`.

Serving: engine_commit `113a81ee52`; binary_sha256 `4420ff94ba64aadc569156f56e0eea6a6e4f8fb8c81d0c36d1cddc994a9fa861`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-Pruned", "obje`; chip `Apple M5 Ultra; 549755813888`

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 101.6 | 49.2 | 2.07x | 4/4 | 3.10 tok/rnd (30%) |

### checks

| check | result |
|---|---|
| speculative | pass: drafted 101.6 vs plain 49.2 tok/s (2.07x); greedy parity 4/4 exact; engine 3.10 tok/rnd, 30% accept, 30.5 ms/rnd |

## 2026-12-21 22:07: run `20261221-220724-speculative`

Plan speculative, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-Pruned`.

Serving: engine_commit `6b2c0bf4a6`; binary_sha256 `b0b84c40f1d7912c3215df3ebd7cd8021ccef61959935814e23eba7ee27facf9`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-Pruned", "obje`; chip `Apple M5 Ultra; 549755813888`

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 103.0 | 49.4 | 2.09x | 4/4 | 3.15 tok/rnd (30%) |

### checks

| check | result |
|---|---|
| speculative | pass: drafted 103.0 vs plain 49.4 tok/s (2.09x); greedy parity 4/4 exact; engine 3.15 tok/rnd, 30% accept, 30.6 ms/rnd |

## 2026-12-21 21:59: run `20261221-215946-speculative`

Plan speculative, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-Pruned`.

Serving: engine_commit `6b2c0bf4a6`; binary_sha256 `5f12cd6ec7492a4c54020d2d445444a8b15e4eb2d38f09a1dcdb62ba3137398d`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-Pruned", "obje`; chip `Apple M5 Ultra; 549755813888`

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 102.5 | 49.4 | 2.07x | 4/4 | 3.17 tok/rnd (29%) |

### checks

| check | result |
|---|---|
| speculative | pass: drafted 102.5 vs plain 49.4 tok/s (2.07x); greedy parity 4/4 exact; engine 3.17 tok/rnd, 29% accept, 30.9 ms/rnd |

## 2026-12-21 21:39: run `20261221-213928-quick`

Plan quick, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-Pruned`.

Serving: engine_commit `6b2c0bf4a6`; binary_sha256 `7c67cee918c86d6992253f035a0d7426678295fe67b80d8d9ea1ec537d5020b3`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-Pruned", "obje`; chip `Apple M5 Ultra; 549755813888`

### suite

| check | passed |
|---|---:|
| mmlu | 45/57 |
| gsm8k | 48/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 81.1 | 16384 | 535.5 | 0.0 | 6.6 | river-capacity |
| thinking on | 10/10 (100.0%) | 72.2 | 50176 | 466.1 | 1241.5 | 6.46 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 11.4 | 9.2 | 0.8 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 103.0 | 49.3 | 2.09x | 4/4 | 3.26 tok/rnd (28%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 56%; total = 0.00M  used |
| ttft-hello | pass: cold-direct: 112ms (cached=0/17) [OK]; hello-direct: 79ms (cached=0/7) [OK]; warm-direct: 28ms (cached=6/7) [OK]; hello-thinking: 134ms (content 803ms) [OK] |
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: river-capacity); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1241 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 45/57 (78.9%, 57 subj x 1); 0 errors, 3 cut, 75.2 tok/s (132s) |
| gsm8k | measured: gsm8k (thinking off): 48/50 (96.0%); 0 errors, 0 cut, 85.3 tok/s (144s) |
| prefill | pass: 4371 tokens 1627.3 tok/s (2.686 s), 8743 tokens 1799.7 tok/s (4.858 s), 17554 tokens 1917.8 tok/s (9.153 s), 34962 tokens 1922.8 tok/s (18.183 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21274 tokens; turn1 11708 tok @ 1546.0 tok/s (7.573s), warm cache 88.2% (avg ttft 1.46s), 19.8 s |
| story | pass: direct: 60.3 tok/s, 491w, ttft=0.22s [OK]; thinking: 86.5 tok/s, 500w, rt=6940, ttft=85.62s [OK] |
| chain | pass: 4/4 chained turns; hello: ttft=446ms, cached=15/16 [OK]; gay-frogs-story: 498w @ 86.2 tok/s, ttft=92ms [OK]; linux-x86-asm: ttft=1131ms, cached=283/724 [OK]; baker-fisherman-breakup: ttft=441ms, cached=723/926 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 11.4 tok/s |
| speculative | pass: drafted 103.0 vs plain 49.3 tok/s (2.09x); greedy parity 4/4 exact; engine 3.26 tok/rnd, 28% accept, 31.6 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | FAIL: resumed == again: False; cold (padded) not compared: 4932 prompt tokens (cached 4298) against 4931; cached 4810 of 4931; ttft resumed 0.297s, cold 0.889s |
| urls | pass: public 200; loopback 400; http 400 |

## 2026-12-21 17:52: run `20261221-175226-quick`

Plan quick, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-Pruned`.

Serving: engine_commit `20eb5ac1ee`; binary_sha256 `0f6be494537791dd13334b86bb93dc9dbc0132e0d761a0575fdc1efe6dae454a`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-Pruned", "obje`; chip `Apple M5 Ultra; 549755813888`

### suite

| check | passed |
|---|---:|
| mmlu | 45/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 83.3 | 16384 | 534.4 | 0.0 | 6.41 | river-capacity |
| thinking on | 10/10 (100.0%) | 77.6 | 50176 | 540.9 | 1399.7 | 6.97 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 11.4 | 9.2 | 0.81 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 117.3 | 49.5 | 2.37x | 4/4 | 3.33 tok/rnd (34%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 56%; total = 0.00M  used |
| ttft-hello | pass: cold-direct: 124ms (cached=0/17) [OK]; hello-direct: 128ms (cached=0/7) [OK]; warm-direct: 205ms (cached=6/7) [OK]; hello-thinking: 299ms (content 887ms) [OK] |
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: river-capacity); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1399 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 45/57 (78.9%, 57 subj x 1); 0 errors, 2 cut, 63.1 tok/s (162s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 77.9 tok/s (156s) |
| prefill | pass: 4421 tokens 1558.9 tok/s (2.836 s), 8754 tokens 1198.5 tok/s (7.304 s), 17523 tokens 1592.4 tok/s (11.004 s), 35044 tokens 1711.0 tok/s (20.481 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21219 tokens; turn1 11701 tok @ 1286.5 tok/s (9.095s), warm cache 88.7% (avg ttft 1.72s), 21.8 s |
| story | pass: direct: 64.5 tok/s, 630w, ttft=0.61s [OK]; thinking: 88.1 tok/s, 500w, rt=3298, ttft=42.83s [OK] |
| chain | pass: 4/4 chained turns; hello: ttft=703ms, cached=15/16 [OK]; gay-frogs-story: 498w @ 87.6 tok/s, ttft=128ms [OK]; linux-x86-asm: ttft=873ms, cached=694/740 [OK]; baker-fisherman-breakup: ttft=651ms, cached=920/961 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 11.4 tok/s |
| speculative | pass: drafted 117.3 vs plain 49.5 tok/s (2.37x); greedy parity 4/4 exact; engine 3.33 tok/rnd, 34% accept, 28.4 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | FAIL: resumed == again: False; cold (padded) not compared: 4932 prompt tokens (cached 4298) against 4931; cached 4924 of 4931; ttft resumed 0.298s, cold 1.148s |
| urls | pass: public 200; loopback 400; http 400 |

## 2026-12-21 17:27: run `20261221-172717-quick`

Plan quick, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-Pruned`.

Serving: engine_commit `94aeae0aa8`; binary_sha256 `2337119425494f30bdc01048c40b65857403511b3c331db6ee74e54f7a7c58fb`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-Pruned", "obje`; chip `Apple M5 Ultra; 549755813888`

### suite

| check | passed |
|---|---:|
| mmlu | 45/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 83.7 | 16384 | 534.4 | 0.0 | 6.38 | river-capacity |
| thinking on | 10/10 (100.0%) | 78.2 | 50176 | 540.9 | 1399.7 | 6.92 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 12.1 | 9.2 | 0.76 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 116.7 | 49.6 | 2.35x | 4/4 | 3.33 tok/rnd (34%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 56%; total = 0.00M  used |
| ttft-hello | pass: cold-direct: 116ms (cached=0/17) [OK]; hello-direct: 125ms (cached=0/7) [OK]; warm-direct: 165ms (cached=6/7) [OK]; hello-thinking: 261ms (content 849ms) [OK] |
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: river-capacity); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1399 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 45/57 (78.9%, 57 subj x 1); 0 errors, 2 cut, 64.2 tok/s (159s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 79.0 tok/s (154s) |
| prefill | pass: 4394 tokens 1549.4 tok/s (2.836 s), 8734 tokens 1176.6 tok/s (7.423 s), 17481 tokens 1558.0 tok/s (11.22 s), 34990 tokens 1666.4 tok/s (20.997 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21164 tokens; turn1 11702 tok @ 1272.0 tok/s (9.2s), warm cache 88.6% (avg ttft 1.69s), 19.7 s |
| story | pass: direct: 64.4 tok/s, 630w, ttft=0.49s [OK]; thinking: 95.3 tok/s, 500w, rt=8638, ttft=94.77s [OK] |
| chain | pass: 4/4 chained turns; hello: ttft=680ms, cached=15/16 [OK]; gay-frogs-story: 500w @ 94.2 tok/s, ttft=124ms [OK]; linux-x86-asm: ttft=849ms, cached=716/762 [OK]; baker-fisherman-breakup: ttft=576ms, cached=901/942 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 12.1 tok/s |
| speculative | pass: drafted 116.7 vs plain 49.6 tok/s (2.35x); greedy parity 4/4 exact; engine 3.33 tok/rnd, 34% accept, 28.5 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | FAIL: resumed == again: False; cold (padded) not compared: 4932 prompt tokens (cached 4298) against 4931; cached 4924 of 4931; ttft resumed 0.275s, cold 1.101s |
| urls | pass: public 200; loopback 400; http 400 |

## 2026-12-21 17:11: run `20261221-171115-quick`

Plan quick, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-Pruned`.

Serving: engine_commit `b65e6a20c9`; binary_sha256 `2337119425494f30bdc01048c40b65857403511b3c331db6ee74e54f7a7c58fb`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-Pruned", "obje`; chip `Apple M5 Ultra; 549755813888`

### suite

| check | passed |
|---|---:|
| mmlu | 45/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 83.7 | 16384 | 534.4 | 0.0 | 6.38 | river-capacity |
| thinking on | 10/10 (100.0%) | 77.6 | 50176 | 540.9 | 1399.7 | 6.97 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 11.8 | 9.2 | 0.78 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 117.2 | 49.6 | 2.36x | 4/4 | 3.33 tok/rnd (34%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 96%; total = 0.00M  used |
| ttft-hello | pass: cold-direct: 1609ms (cached=0/17) [OK]; hello-direct: 80ms (cached=2/7) [OK]; warm-direct: 173ms (cached=2/7) [OK]; hello-thinking: 262ms (content 850ms) [OK] |
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: river-capacity); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1399 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 45/57 (78.9%, 57 subj x 1); 0 errors, 2 cut, 64.2 tok/s (159s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 79.0 tok/s (154s) |
| prefill | pass: 4419 tokens 1535.4 tok/s (2.878 s), 8737 tokens 1191.8 tok/s (7.331 s), 17528 tokens 1224.2 tok/s (14.318 s), 34989 tokens 1228.5 tok/s (28.482 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21227 tokens; turn1 11662 tok @ 444.1 tok/s (26.261s), warm cache 88.7% (avg ttft 1.99s), 40.8 s |
| story | pass: direct: 64.4 tok/s, 630w, ttft=0.57s [OK]; thinking: 85.9 tok/s, 500w, rt=2876, ttft=39.19s [OK] |
| chain | pass: 4/4 chained turns; hello: ttft=689ms, cached=13/16 [OK]; gay-frogs-story: 498w @ 88.4 tok/s, ttft=126ms [OK]; linux-x86-asm: ttft=840ms, cached=709/755 [OK]; baker-fisherman-breakup: ttft=591ms, cached=913/954 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 11.8 tok/s |
| speculative | pass: drafted 117.2 vs plain 49.6 tok/s (2.36x); greedy parity 4/4 exact; engine 3.33 tok/rnd, 34% accept, 28.4 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | FAIL: resumed == again: False; cold (padded) not compared: 4932 prompt tokens (cached 0) against 4931; cached 4924 of 4931; ttft resumed 0.276s, cold 3.482s |
| urls | pass: public 200; loopback 400; http 400 |

## 2026-12-21 15:32: run `20261221-153254-quick`

Plan quick, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-Pruned`.

Serving: engine_commit `b65e6a20c9`; binary_sha256 `afa1d3890d0040624a764e5f42bfe49b27a7c8935b44cef91b9c3231b98d615d`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-Pruned", "obje`; chip `Apple M5 Ultra; 549755813888`

### suite

| check | passed |
|---|---:|
| mmlu | 45/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 75.6 | 16384 | 469.9 | 0.0 | 6.22 | river-capacity |
| thinking on | 10/10 (100.0%) | 73.8 | 50176 | 540.5 | 1561.5 | 7.33 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 14.1 | 9.2 | 0.65 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 111.2 | 47.0 | 2.37x | 4/4 |  |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 55%; total = 0.00M  used |
| ttft-hello | pass: cold-direct: 110ms (cached=0/17) [OK]; hello-direct: 123ms (cached=0/7) [OK]; warm-direct: 72ms (cached=6/7) [OK]; hello-thinking: 175ms (content 929ms) [OK] |
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: river-capacity); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1561 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 45/57 (78.9%, 57 subj x 1); 0 errors, 4 cut, 68.5 tok/s (162s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 79.2 tok/s (152s) |
| prefill | pass: 4404 tokens 1666.3 tok/s (2.643 s), 8792 tokens 1223.8 tok/s (7.184 s), 17549 tokens 1613.3 tok/s (10.878 s), 34982 tokens 1728.1 tok/s (20.243 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21228 tokens; turn1 11663 tok @ 470.4 tok/s (24.792s), warm cache 88.7% (avg ttft 2.76s), 42.9 s |
| story | pass: direct: 60.7 tok/s, 413w, ttft=0.46s [OK]; thinking: 87.7 tok/s, 500w, rt=6303, ttft=76.58s [OK] |
| chain | pass: 4/4 chained turns; hello: ttft=603ms, cached=13/16 [OK]; gay-frogs-story: 500w @ 86.3 tok/s, ttft=128ms [OK]; linux-x86-asm: ttft=715ms, cached=699/745 [OK]; baker-fisherman-breakup: ttft=466ms, cached=899/940 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 14.1 tok/s |
| speculative | pass: drafted 111.2 vs plain 47.0 tok/s (2.37x); greedy parity 4/4 exact |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | FAIL: resumed == again: False; cold (padded) not compared: 4932 prompt tokens (cached 0) against 4931; cached 4924 of 4931; ttft resumed 0.231s, cold 3.136s |
| urls | pass: public 200; loopback 400; http 400 |

## 2026-12-21 15:14: run `20261221-151451-quick`

Plan quick, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-Pruned`.

Serving: engine_commit `5a739c9e4e`; binary_sha256 `043b7ca1fe2e375e71a2add7eb49344903d7853ff7021c28deed4b9794fcc21c`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-Pruned", "obje`; chip `Apple M5 Ultra; 549755813888`

### suite

| check | passed |
|---|---:|
| mmlu | 45/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 75.3 | 16384 | 469.9 | 0.0 | 6.24 | river-capacity |
| thinking on | 10/10 (100.0%) | 73.6 | 50176 | 540.5 | 1561.5 | 7.35 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 14.2 | 9.2 | 0.65 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 112.0 | 47.2 | 2.37x | 4/4 | 3.07 tok/rnd (39%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 56%; total = 0.00M  used |
| ttft-hello | pass: cold-direct: 109ms (cached=0/17) [OK]; hello-direct: 126ms (cached=0/7) [OK]; warm-direct: 75ms (cached=6/7) [OK]; hello-thinking: 176ms (content 937ms) [OK] |
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: river-capacity); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1561 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 45/57 (78.9%, 57 subj x 1); 0 errors, 4 cut, 68.3 tok/s (163s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 79.2 tok/s (152s) |
| prefill | pass: 4366 tokens 1665.8 tok/s (2.621 s), 8771 tokens 1230.3 tok/s (7.129 s), 17487 tokens 1616.9 tok/s (10.815 s), 34998 tokens 1743.8 tok/s (20.07 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21241 tokens; turn1 11676 tok @ 475.1 tok/s (24.578s), warm cache 88.7% (avg ttft 2.74s), 42.4 s |
| story | pass: direct: 61.1 tok/s, 413w, ttft=0.45s [OK]; thinking: 73.3 tok/s, 502w, rt=2806, ttft=41.39s [OK] |
| chain | pass: 4/4 chained turns; hello: ttft=574ms, cached=13/16 [OK]; gay-frogs-story: 500w @ 93.0 tok/s, ttft=132ms [OK]; linux-x86-asm: ttft=716ms, cached=715/761 [OK]; baker-fisherman-breakup: ttft=469ms, cached=929/970 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 14.2 tok/s |
| speculative | pass: drafted 112.0 vs plain 47.2 tok/s (2.37x); greedy parity 4/4 exact; engine 3.07 tok/rnd, 39% accept, 27.4 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | FAIL: resumed == again: False; cold (padded) not compared: 4932 prompt tokens (cached 0) against 4931; cached 4924 of 4931; ttft resumed 0.246s, cold 3.081s |
| urls | pass: public 200; loopback 400; http 400 |

## 2026-12-21 06:02: run `20261221-060202-quick`

Plan quick, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-Pruned`.

Serving: engine_commit `6c5e846c5b`; binary_sha256 `dc6268c420494cff44ae969fca99438b4a27f20ddd6d864c43d830c8f3525224`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-Pruned", "obje`; chip `Apple M5 Ultra; 549755813888`

### suite

| check | passed |
|---|---:|
| mmlu | 45/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 54.9 | 16384 | 469.9 | 0.0 | 8.55 | river-capacity |
| thinking on | 10/10 (100.0%) | 53.7 | 50176 | 540.5 | 1561.5 | 10.06 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 10.8 | 9.2 | 0.85 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 81.2 | 32.4 | 2.51x | 4/4 | 3.07 tok/rnd (39%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 91%; total = 2048.00M  us |
| ttft-hello | pass: cold-direct: 2765ms (cached=0/17) [OK]; hello-direct: 172ms (cached=0/7) [OK]; warm-direct: 108ms (cached=6/7) [OK]; hello-thinking: 256ms (content 1317ms) [OK] |
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: river-capacity); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1561 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 45/57 (78.9%, 57 subj x 1); 0 errors, 4 cut, 50.6 tok/s (220s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 58.0 tok/s (207s) |
| prefill | pass: 4387 tokens 1337.1 tok/s (3.281 s), 8812 tokens 985.7 tok/s (8.94 s), 17431 tokens 1292.9 tok/s (13.482 s), 34999 tokens 1408.6 tok/s (24.847 s) |
| agentic-hermes | FAIL: FAILED: read app/main.py 4 times; 7 replies, 4/4 trail modules read, 5 repeat reads, longest identical run 1, peak prompt 35322 tokens; turn1 11685 tok @ 384.4 tok/s (30.4s), warm cache 78.6% (avg ttft 4.81s), 61.3 s |
| story | pass: direct: 43.5 tok/s, 413w, ttft=0.41s [OK]; thinking: 58.2 tok/s, 500w, rt=6520, ttft=115.83s [OK] |
| chain | pass: 4/4 chained turns; hello: ttft=756ms, cached=13/16 [OK]; gay-frogs-story: 500w @ 69.2 tok/s, ttft=176ms [OK]; linux-x86-asm: ttft=923ms, cached=710/756 [OK]; baker-fisherman-breakup: ttft=617ms, cached=918/959 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 10.8 tok/s |
| speculative | pass: drafted 81.2 vs plain 32.4 tok/s (2.51x); greedy parity 4/4 exact; engine 3.07 tok/rnd, 39% accept, 37.8 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 4867 prompt tokens (cached 0) against 4866; cached 4859 of 4866; ttft resumed 0.3s, cold 3.669s |
| urls | pass: public 200; loopback 400; http 400 |

## 2026-12-21 06:01: run `20261221-060140-vision-check`

Plan vision-check, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-Pruned`.

Serving: engine_commit `6c5e846c5b`; binary_sha256 `dc6268c420494cff44ae969fca99438b4a27f20ddd6d864c43d830c8f3525224`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-Pruned", "obje`; chip `Apple M5 Ultra; 549755813888`

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 6.8 | 8.8 | 1.29 | - |

### checks

| check | result |
|---|---|
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 6.8 tok/s |

