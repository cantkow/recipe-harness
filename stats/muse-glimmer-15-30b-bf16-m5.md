# Muse-Glimmer-1.5-30B BF16 + DFlash-2 on 1x Apple M5 Ultra (512 GB unified), macOS

Target `muse-glimmer-15-30b-bf16-m5`: meta-models/Muse-Glimmer-1.5-30B (verbatim BF16, 52L hybrid 3:1 sliding RoPE / full NoPE, native 1M context 1,048,576, 50L ViT image + video tower) + official DFlash-2 drafter (meta-models/Muse-Glimmer-1.5-30B-assistant, BF16), TensorFold native Metal 4 NAX (--context 1048576 --parallel 2 --vision --drafter) on one Apple M5 Ultra (512 GB unified, macOS). Engine: TensorFold native, Metal 4 NAX. Weights: BF16 (Official), 30B params, 55.5 GiB weights, 60.6 GiB disk (55.49 GiB BF16 model + 5.16 GiB assistant/drafter). Recipe: [github.com/cantkow/muse-glimmer-15-30b-bf16-m5-ultra](https://github.com/cantkow/muse-glimmer-15-30b-bf16-m5-ultra). Rendered from `stats/muse-glimmer-15-30b-bf16-m5.json` (6 runs); aggregate tok/s, total (a stream).

## 2026-12-19 08:44: run `20261219-084406-quick`

Plan quick, done; served as `Muse-Glimmer-1.5-30B`.

Serving: engine_commit `58e4f37ff`; binary_sha256 `9a4248cad60739158cc5ef03ce107adea18ca9ac22ea7d2ccd379089d4474e59`; served_model `{"object": "list", "data": [{"id": "Muse-Glimmer-1.5-30B", "object": "model", "created": 1`; chip `Apple M5 Ultra; 549755813888`; suite_commit `b3b0ef38b8bc-dirty`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | - | 132.3 (132.3) | 39.1 (39.1) | 42.3 (42.3) | 0.89-5.38 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.57 | 13.118 | 12% | 36.08 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | - | 132.2 (132.2) | 39.2 (39.2) | 42.3 (42.3) | 0.93-5.39 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.57 | 13.118 | 12% | 36.08 | 1 |

### suite

| check | passed |
|---|---:|
| mmlu | 48/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 42.2 | 16384 | 354.7 | 0.0 | 8.4 | - |
| thinking on | 10/10 (100.0%) | 39.5 | 50176 | 1218.5 | 4131.5 | 30.82 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 43.7 | 83.8 | 1.92 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 54.1 | 21.9 | 2.47x | 4/4 |  |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 96%; total = 0.00M  used |
| ttft-hello | pass: cold-direct: 1151ms (cached=0/162) [OK]; hello-direct: 645ms (cached=152/154) [OK]; warm-direct: 640ms (cached=152/154) [OK]; hello-thinking: 451ms (cached=0/154) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 4131 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 48/57 (84.2%, 57 subj x 1); 0 errors, 0 cut, 32.1 tok/s (149s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 50.5 tok/s (106s) |
| prefill | FAIL: ; failed/slow: ['4096', '8192', '16384', '32768'] |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21603 tokens; turn1 11945 tok @ 1335.7 tok/s (8.943s), warm cache 88.4% (avg ttft 2.32s), 21.4 s |
| story | FAIL: direct: 39.3 tok/s, 0w, ttft=n/a [FAIL(finish=length, too short (0w < 250w))]; thinking: 53.7 tok/s, 500w, ttft=94.45s [OK] |
| chain | FAIL: 3/4 chained turns; hello: ttft=429ms, cached=152/154 [FAIL(finish=length,empty content)]; gay-frogs-story: 500w @ 52.3 tok/s, ttft=394ms [OK]; linux-x86-asm: ttft=934ms, cached=152/860 [OK]; baker-fisherman-breakup: ttft=459ms, cached=858/1017 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | FAIL: 2/5 tool cases right; failed required (book_flight: not the prompt's booking {'from': 'Oslo', 'to': 'Rome', 'cabin': 'business', 'passengers': [{'name': 'Ana', 'age': 31}, {'name': 'Ana', 'age': 31}, {'name': 'Leo', 'age': 6}, {'name': 'Leo', 'age': 6}]}); named (book_flight: not the prompt's booking {'from': 'Oslo', 'to': 'Rome', 'cabin': 'business', 'passengers': [{'name': 'Ana', 'age': 31}, {'name': 'Ana', 'age': 31}, {'name': 'Leo', 'age': 6}, {'name': 'Leo', 'age': 6}]}); named/stream (book_flight: not the prompt's booking {'from': 'Oslo', 'to': 'Rome', 'cabin': 'business', 'passengers': [{'name': 'Ana', 'age': 31}, {'name': 'Ana', 'age': 31}, {'name': 'Leo', 'age': 6}, {'name': 'Leo', 'age': 6}]}) |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 43.7 tok/s |
| speculative | pass: drafted 54.1 vs plain 21.9 tok/s (2.47x); greedy parity 4/4 exact |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 5007 prompt tokens (cached 4443) against 5006; cached 4962 of 5006; ttft resumed Nones, cold Nones |

## 2026-12-19 07:14: run `20261219-071425-quick`

Plan quick, running; served as `Muse-Glimmer-1.5-30B`.

Serving: engine_commit `28ec0dba6`; binary_sha256 `8cba2f6d74ce8cc018ff045dbd08e9795327e0cf86dcdbd855f262d2c4efc7d5`; served_model `{"object": "list", "data": [{"id": "Muse-Glimmer-1.5-30B", "object": "model", "created": 1`; chip `Apple M5 Ultra; 549755813888`; suite_commit `b3b0ef38b8bc-dirty`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | - | - | - | - | 10.49-13.29 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.51 | 8.735 | 17% |  | 1 |

### suite

| check | passed |
|---|---:|
| mmlu | 31/57 |
| gsm8k | 46/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 44.6 | 16384 | 549.4 | 0.0 | 12.32 | - |
| thinking on | 10/10 (100.0%) | 45.1 | 50176 | 657.8 | 2013.0 | 14.59 | - |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 96%; total = 0.00M  used |
| ttft-hello | FAIL: cold-direct: n/a (cached=0/162) [FAIL (empty reply; no streamed token)]; hello-direct: n/a (cached=0/154) [FAIL (empty reply; no streamed token)]; warm-direct: n/a (cached=152/154) [FAIL (empty reply; no streamed token)]; hello-thinking: 463ms (content 8214ms) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2013 chars), 0 leaks |
| mmlu | FAIL: mmlu (thinking off): 31/57 (54.4%, 57 subj x 1); 0 errors, 17 cut, 43.0 tok/s (328s) |
| gsm8k | measured: gsm8k (thinking off): 46/50 (92.0%); 0 errors, 3 cut, 46.7 tok/s (234s) |
| prefill | FAIL: ; failed/slow: ['4096', '8192', '16384', '32768'] |
| agentic-hermes | pass: right; 25 replies, 4/4 trail modules read, 1 repeat reads, longest identical run 1, peak prompt 36238 tokens; turn1 11972 tok @ 1034.1 tok/s (11.577s), warm cache 92.6% (avg ttft 10.94s), 314.6 s |
| story | FAIL: direct: 17.7 tok/s, 0w, ttft=n/a [FAIL(finish=length, too short (0w < 250w))]; thinking: 30.9 tok/s, 503w, ttft=130.09s [OK] |
| chain | FAIL: 2/4 chained turns; hello: ttft=620ms, cached=152/154 [FAIL(finish=length,empty content)]; gay-frogs-story: 500w @ 26.1 tok/s, ttft=410ms [OK]; linux-x86-asm: ttft=1705ms, cached=152/865 [OK]; baker-fisherman-breakup: ttft=779ms, cached=863/1072 [FAIL(fishing puns in only 2/4 sentences)] |
| structured | FAIL: 18/18 obey, drafted == plain 11/12; a bad regex -> 400; failed guided_json/greedy drafted != plain |

## 2026-12-19 01:57: run `20261219-015723-quick`

Plan quick, done; served as `Muse-Glimmer-1.5-30B`.

Serving: engine_commit `72987d22e`; binary_sha256 `ad5409a3d09c8769455bbe2dd7750e69903075b90a59a9ff6977e003c8d14b25`; served_model `{"object": "list", "data": [{"id": "Muse-Glimmer-1.5-30B", "object": "model", "created": 1`; chip `Apple M5 Ultra; 549755813888`; suite_commit `b3b0ef38b8bc-dirty`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | - | 133.3 (133.3) | 35.3 (35.3) | 39.0 (39.0) | 1.04-6.68 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.548 | 14.118 | 11% | 36.81 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | - | 133.2 (133.2) | 35.3 (35.3) | 39.0 (39.0) | 0.91-6.57 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.548 | 15.0 | 10% | 36.83 | 1 |

### suite

| check | passed |
|---|---:|
| mmlu | 48/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 38.8 | 16384 | 358.7 | 0.0 | 9.26 | - |
| thinking on | 10/10 (100.0%) | 36.5 | 50176 | 1129.0 | 3846.3 | 30.9 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 40.6 | 83.8 | 2.07 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 47.6 | 19.1 | 2.49x | 4/4 |  |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 96%; total = 0.00M  used |
| ttft-hello | pass: cold-direct: 1320ms (cached=0/162) [OK]; hello-direct: 887ms (cached=0/154) [OK]; warm-direct: 605ms (cached=152/154) [OK]; hello-thinking: 472ms (content 10951ms) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 3846 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 48/57 (84.2%, 57 subj x 1); 0 errors, 0 cut, 29.4 tok/s (164s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 45.9 tok/s (116s) |
| prefill | FAIL: ; failed/slow: ['4096', '8192', '16384', '32768'] |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21626 tokens; turn1 11968 tok @ 993.4 tok/s (12.048s), warm cache 88.4% (avg ttft 3.0s), 28.0 s |
| story | pass: direct: 31.4 tok/s, 622w, ttft=15.26s [OK]; thinking: 55.5 tok/s, 500w, ttft=108.54s [OK] |
| chain | pass: 4/4 chained turns; hello: ttft=346ms, cached=152/154 [OK]; gay-frogs-story: 499w @ 41.8 tok/s, ttft=378ms [OK]; linux-x86-asm: ttft=1016ms, cached=152/900 [OK]; baker-fisherman-breakup: ttft=546ms, cached=898/1058 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 40.6 tok/s |
| speculative | pass: drafted 47.6 vs plain 19.1 tok/s (2.49x); greedy parity 4/4 exact |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 5007 prompt tokens (cached 4443) against 5006; cached 4962 of 5006; ttft resumed Nones, cold Nones |

## 2026-12-19 01:15: run `20261219-011515-structured`

Plan structured, done; served as `Muse-Glimmer-1.5-30B`.

Serving: engine_commit `237f9cb18`; binary_sha256 `2a3a3fc68f0ebc29505314d4a785fa596bcf566bd76b139aa4b49e762d2a4d01`; served_model `{"object": "list", "data": [{"id": "Muse-Glimmer-1.5-30B", "object": "model", "created": 1`; chip `Apple M5 Ultra; 549755813888`; suite_commit `b3b0ef38b8bc-dirty`

### checks

| check | result |
|---|---|
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |

## 2026-12-19 01:13: run `20261219-011306-speculative`

Plan speculative, done; served as `Muse-Glimmer-1.5-30B`.

Serving: engine_commit `237f9cb18`; binary_sha256 `2a3a3fc68f0ebc29505314d4a785fa596bcf566bd76b139aa4b49e762d2a4d01`; served_model `{"object": "list", "data": [{"id": "Muse-Glimmer-1.5-30B", "object": "model", "created": 1`; chip `Apple M5 Ultra; 549755813888`; suite_commit `b3b0ef38b8bc-dirty`

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 43.0 | 17.6 | 2.44x | 4/4 |  |

### checks

| check | result |
|---|---|
| speculative | pass: drafted 43.0 vs plain 17.6 tok/s (2.44x); greedy parity 4/4 exact |

## 2026-12-19 00:22: run `20261219-002244-quick`

Plan quick, done; served as `Muse-Glimmer-1.5-30B`.

Serving: engine_commit `d0da40186`; binary_sha256 `d7043874f7cdb2b2868ccf3ad17d159bc732313aa9014212b63cef62dbbbfe0f`; served_model `{"object": "list", "data": [{"id": "Muse-Glimmer-1.5-30B", "object": "model", "created": 1`; chip `Apple M5 Ultra; 549755813888`; suite_commit `b3b0ef38b8bc-dirty`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | - | 75.8 (75.8) | 35.3 (35.3) | 38.1 (38.1) | 1.30-7.20 s |

Engine rounds (ruler-fresh):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.39 | 4.23 | 33% | 48.04 | 1 |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | - | 76.0 (76.0) | 35.6 (35.6) | 38.2 (38.2) | 1.23-7.29 s |

Engine rounds (ruler-after):

| streams | tokens a round | drafts a round | accepted | ms a round | requests |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.39 | 4.23 | 33% | 47.85 | 1 |

### suite

| check | passed |
|---|---:|
| mmlu | 48/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 18.1 | 16384 | 364.8 | 0.0 | 20.18 | - |
| thinking on | 10/10 (100.0%) | 15.7 | 50176 | 1331.7 | 4393.7 | 84.6 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 36.7 | 83.8 | 2.29 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 46.9 | 9.0 | 5.21x | 1/4 |  |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 96%; total = 0.00M  used |
| ttft-hello | pass: cold-direct: 2270ms (cached=0/162) [OK]; hello-direct: 3402ms (cached=0/154) [OK]; warm-direct: 2797ms (cached=152/154) [OK]; hello-thinking: 1776ms (content 18328ms) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 4393 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 48/57 (84.2%, 57 subj x 1); 0 errors, 0 cut, 14.3 tok/s (334s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 19.6 tok/s (274s) |
| prefill | FAIL: ; failed/slow: ['4096', '8192', '16384', '32768'] |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21636 tokens; turn1 11978 tok @ 442.3 tok/s (27.083s), warm cache 88.4% (avg ttft 6.81s), 64.2 s |
| story | pass: direct: 37.4 tok/s, 475w, ttft=15.74s [OK]; thinking: 43.9 tok/s, 500w, ttft=117.22s [OK] |
| chain | FAIL: 3/4 chained turns; hello: ttft=346ms, cached=152/154 [FAIL(finish=length)]; gay-frogs-story: 500w @ 43.6 tok/s, ttft=484ms [OK]; linux-x86-asm: ttft=987ms, cached=152/841 [OK]; baker-fisherman-breakup: ttft=512ms, cached=839/1021 [OK] |
| structured | FAIL: 18/18 obey, drafted == plain 11/12; a bad regex -> 400; failed json_object/sampled drafted != plain |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 36.7 tok/s |
| speculative | FAIL: drafted 46.9 vs plain 9.0 tok/s (5.21x); greedy parity 1/4 (diff: prose, code, structured) |
| sampling | FAIL: 8/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 5007 prompt tokens (cached 4443) against 5006; cached 4962 of 5006; ttft resumed Nones, cold Nones |

