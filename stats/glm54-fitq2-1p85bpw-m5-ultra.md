# GLM-5.4 FITQ 2.0 (1.85 bpw mixed, 1M Q4 KV) on 1x Apple M5 Ultra (512 GB unified; 216 GiB footprint fits 256 GB), macOS

Target `glm54-fitq2-1p85bpw-m5-ultra`: zai-org/GLM-5.4 FITQ 2.0 1.85 bpw mixed (from official BF16, 176.35 GiB on disk, Hessian-allocated fq1p75/fq2/fq3 routed experts + fq6 dense/lm_head + fq4 MTP Layer 78 + verbatim BF16 vision/kv_a/kv_b, WHT-32 Q4 1M MLA KV + Q8 indexer KV, ~216 GiB process footprint fits 1x 256 GB Mac), TensorFold native Metal 4 NAX (--context 1048576 --parallel 1 --vision, TF_GLM_LOOP_KV_MODE=q4) on one Apple M5 Ultra. Engine: TensorFold native, Metal 4 NAX (glm_loop FITQ 2.0 + MTP Layer 78 + Q4 1M KV + vision/video). Weights: FITQ 2.0 1.85bpw mixed, 754B params, 176.3 GiB weights, 176.3 GiB disk (176.35 GiB FITQ 2.0 weights (~216 GiB wired with 1M Q4 KV)). Rendered from `stats/glm54-fitq2-1p85bpw-m5-ultra.json` (2 runs); aggregate tok/s, total (a stream).

## 2026-12-25 06:21: run `20261225-062112-quick`

Plan quick, done; served as `GLM-5.4`.

Serving: engine_commit `d5538c3881`; binary_sha256 `0cd02f17a13ff90c0fb7786342513c09701de8396f864de9ddec517098fe80df`; served_model `{"object": "list", "data": [{"id": "GLM-5.4", "object": "model", "created": 1798179673, "o`; checkpoint `GLM-5.4-FITQ2-1.85bpw-mixed (weights_sha256 7b8d2a56337fa187c65330f0065ab4ca87a901917ddc3c`; chip `Apple M5 Ultra; 549755813888; 471040`

### suite

| check | passed |
|---|---:|
| mmlu | 48/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 17.6 | 16384 | 1251.0 | 0.0 | 71.06 | state-tracking |
| thinking on | 10/10 (100.0%) | 18.9 | 50176 | 749.3 | 1520.7 | 39.56 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 7.0 | 19.7 | 2.81 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 18.4 | 13.5 | 1.36x | 4/4 | 1.98 tok/rnd (46%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 60%; total = 0.00M  used |
| ttft-hello | pass: cold-direct: 1571ms (cached=0/27) [OK]; hello-direct: 503ms (cached=8/15) [OK]; warm-direct: 324ms (cached=14/15) [OK]; hello-thinking: 327ms (content 9108ms) [OK] |
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: state-tracking); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1520 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 48/57 (84.2%, 57 subj x 1); 0 errors, 0 cut, 15.9 tok/s (491s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 18.0 tok/s (441s) |
| prefill | pass: 4416 tokens 151.3 tok/s (29.181 s), 8788 tokens 139.3 tok/s (63.065 s), 17492 tokens 131.7 tok/s (132.809 s), 34916 tokens 123.6 tok/s (282.591 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21490 tokens; turn1 12002 tok @ 134.7 tok/s (89.094s), warm cache 88.9% (avg ttft 15.96s), 183.7 s |
| story | FAIL: direct: 11.1 tok/s, 514w, ttft=0.89s [FAIL(finish=length)]; thinking: 16.7 tok/s, 496w, rt=2987, ttft=187.33s [OK] |
| chain | FAIL: 1/4 chained turns; hello: ttft=489ms, cached=9/14 [FAIL(finish=length,empty content)]; gay-frogs-story: 0w @ 18.2 tok/s, ttft=632ms [FAIL(finish=length,empty content,too short (0w < 250w))]; linux-x86-asm: ttft=933ms, cached=0/70 [OK]; baker-fisherman-breakup: ttft=1719ms, cached=69/383 [FAIL(finish=length,empty content,expected 4 sentences, got 0,baking puns in only 0/0 sentences,fishing puns in only 0/0 sentences)] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 7.0 tok/s |
| speculative | pass: drafted 18.4 vs plain 13.5 tok/s (1.36x); greedy parity 4/4 exact; engine 1.98 tok/rnd, 46% accept, 107.4 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 4708 prompt tokens (cached 4651) against 4707; cached 4698 of 4707; ttft resumed 0.64s, cold 1.321s |

## 2026-12-24 21:40: run `20261224-214024-quick`

Plan quick, done; served as `GLM-5.4`.

Serving: engine_commit `64c48a68e3`; binary_sha256 `9d620a6ed0ca39b6dbd5137eff4bcbe91d8d128ff0819fc71a4cf39d22776121`; served_model `{"object": "list", "data": [{"id": "GLM-5.4", "object": "model", "created": 1798148425, "o`; checkpoint `GLM-5.4-FITQ2-1.85bpw-mixed (weights_sha256 7b8d2a56337fa187c65330f0065ab4ca87a901917ddc3c`; chip `Apple M5 Ultra; 549755813888; 471040`

### suite

| check | passed |
|---|---:|
| mmlu | 51/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 8/10 (80.0%) | 16.1 | 16384 | 356.7 | 0.0 | 22.16 | river-capacity, dedup-invariant |
| thinking on | 10/10 (100.0%) | 16.8 | 50176 | 765.6 | 1580.6 | 45.56 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 7.0 | 22.2 | 3.17 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 16.2 | 12.4 | 1.31x | 4/4 | 1.84 tok/rnd (53%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 53%; total = 0.00M  used |
| ttft-hello | pass: cold-direct: 776ms (cached=0/27) [OK]; hello-direct: 668ms (cached=0/15) [OK]; warm-direct: 630ms (cached=0/15) [OK]; hello-thinking: 616ms (content 10599ms) [OK] |
| logic-off | FAIL: logic (thinking off): 8/10 right (missed: river-capacity, dedup-invariant); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1580 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 51/57 (89.5%, 57 subj x 1); 0 errors, 0 cut, 14.0 tok/s (610s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 15.8 tok/s (480s) |
| prefill | pass: 4413 tokens 141.8 tok/s (31.128 s), 8775 tokens 131.3 tok/s (66.846 s), 17541 tokens 124.7 tok/s (140.672 s), 34994 tokens 117.5 tok/s (297.927 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21565 tokens; turn1 12029 tok @ 127.0 tok/s (94.748s), warm cache 0.0% (avg ttft 136.53s), 797.1 s |
| story | FAIL: direct: 10.7 tok/s, 764w, ttft=0.96s [FAIL(finish=length)]; thinking: 16.2 tok/s, 220w, rt=16101, ttft=998.41s [FAIL(finish=length, too short (220w < 250w))] |
| chain | FAIL: 3/4 chained turns; hello: ttft=635ms, cached=0/14 [OK]; gay-frogs-story: 516w @ 16.4 tok/s, ttft=1041ms [OK]; linux-x86-asm: ttft=4185ms, cached=0/803 [OK]; baker-fisherman-breakup: ttft=6363ms, cached=0/1149 [FAIL(finish=length,empty content,expected 4 sentences, got 0,baking puns in only 0/0 sentences,fishing puns in only 0/0 sentences)] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 7.0 tok/s |
| speculative | pass: drafted 16.2 vs plain 12.4 tok/s (1.31x); greedy parity 4/4 exact; engine 1.84 tok/rnd, 53% accept, 113.5 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |

