# Mistral 5 Flash (NemoChonk-422B-A24B EXL3 4bpw Pruned) on 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), 200 GbE RoCE RDMA, Ubuntu Linux

Target `nemochonk-flash-422b-exl3-4bpw-pruned-2xspark`: Mistral 5 Flash (NemoChonk-422B-A24B 4.0 bpw EXL3 dead-neuron-pruned 180.5 GiB, TP=2+EP=2 over 200 GbE RoCE RDMA, upstream-native MXFP8 KV cache, bit-exact MTP speculative decoding, Pixtral vision, xgrammar structured output, prompt caching, thinking_budget, --no-thinking default, 1M native context, 1 stream) on TensorFold native CUDA SM12.1 (2x NVIDIA DGX Spark). Engine: TensorFold native, CUDA SM12.1 (nemochonk EXL3 4bpw + dead-neuron-pruned EP=2 MoE + TP=2 RoCE RDMA + MXFP8 KV + lossless LBF11 BF16, MTP, Pixtral vision, Tekken v15). Weights: EXL3 4.0bpw (Pruned), 422B-A24B params, 180.5 GiB weights, 180.6 GiB disk. Recipe: [github.com/cantkow/nemochonk-flash-422b-exl3-2x-dgx-sparks](https://github.com/cantkow/nemochonk-flash-422b-exl3-2x-dgx-sparks). Rendered from `stats/nemochonk-flash-422b-exl3-4bpw-pruned-2xspark.json` (11 runs); aggregate tok/s, total (a stream).

## 2026-12-22 01:03: run `20261222-010341-quick`

Plan quick, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-Pruned`.

Serving: engine_commit `2b304387f1`; binary_sha256 `a6e1d14b76c230a762c1ac9ab2649c1061f7d89fe280f460396f79022e62517f`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-Pruned", "obje`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 51/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 37.8 | 16384 | 526.1 | 0.0 | 13.91 | river-capacity |
| thinking on | 10/10 (100.0%) | 32.8 | 50176 | 503.0 | 1414.1 | 15.35 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 15.3 | 15.8 | 1.04 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 37.7 | 22.4 | 1.68x | 4/4 | 2.53 tok/rnd (59%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: rank0: Mem:           121Gi       113Gi       6.4Gi       1.9Gi    ; rank1: Mem:           121Gi       110Gi       5.4Gi       1.8Gi |
| ttft-hello | pass: cold-direct: 221ms (cached=0/17) [OK]; hello-direct: 193ms (cached=0/7) [OK]; warm-direct: 78ms (cached=6/7) [OK]; hello-thinking: 275ms (content 1535ms) [OK] |
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: river-capacity); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1414 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 51/57 (89.5%, 57 subj x 1); 0 errors, 0 cut, 31.1 tok/s (196s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 36.1 tok/s (302s) |
| prefill | pass: 4377 tokens 992.3 tok/s (4.411 s), 8748 tokens 1037.0 tok/s (8.436 s), 17507 tokens 1016.3 tok/s (17.226 s), 34958 tokens 1022.4 tok/s (34.193 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21141 tokens; turn1 11704 tok @ 793.2 tok/s (14.756s), warm cache 86.0% (avg ttft 3.46s), 34.3 s |
| story | pass: direct: 25.2 tok/s, 416w, ttft=0.37s [OK]; thinking: 35.0 tok/s, 500w, rt=3314, ttft=97.81s [OK] |
| chain | pass: 4/4 chained turns; hello: ttft=258ms, cached=0/16 [OK]; gay-frogs-story: 500w @ 36.8 tok/s, ttft=304ms [OK]; linux-x86-asm: ttft=1115ms, cached=15/764 [OK]; baker-fisherman-breakup: ttft=634ms, cached=763/969 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 15.3 tok/s |
| speculative | pass: drafted 37.7 vs plain 22.4 tok/s (1.68x); greedy parity 4/4 exact; engine 2.53 tok/rnd, 59% accept, 67.1 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 4876 prompt tokens (cached 4298) against 4875; cached 4836 of 4875; ttft resumed 0.296s, cold 1.379s |
| urls | pass: public 200; loopback 400; http 400 |

## 2026-12-22 01:00: run `20261222-010001-speculative`

Plan speculative, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-Pruned`.

Serving: engine_commit `731450b762`; binary_sha256 `a6e1d14b76c230a762c1ac9ab2649c1061f7d89fe280f460396f79022e62517f`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-Pruned", "obje`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 41.3 | 24.5 | 1.69x | 4/4 | 2.55 tok/rnd (62%) |

### checks

| check | result |
|---|---|
| speculative | pass: drafted 41.3 vs plain 24.5 tok/s (1.69x); greedy parity 4/4 exact; engine 2.55 tok/rnd, 62% accept, 61.8 ms/rnd |

## 2026-12-22 00:45: run `20261222-004551-speculative`

Plan speculative, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-Pruned`.

Serving: engine_commit `731450b762`; binary_sha256 `0898c8950edc220b1f8286634fbb7df3d02d464228b53e1d0a1ac7cfb0ce4a26`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-Pruned", "obje`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 44.3 | 24.6 | 1.80x | 4/4 | 2.63 tok/rnd (61%) |

### checks

| check | result |
|---|---|
| speculative | pass: drafted 44.3 vs plain 24.6 tok/s (1.80x); greedy parity 4/4 exact; engine 2.63 tok/rnd, 61% accept, 59.3 ms/rnd |

## 2026-12-22 00:27: run `20261222-002713-speculative`

Plan speculative, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-Pruned`.

Serving: engine_commit `731450b762`; binary_sha256 `5c47e72a2b3b68a7ae72ae9621962f614f432d6a01773c64742e08f111be0812`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-Pruned", "obje`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 40.8 | 24.4 | 1.67x | 4/4 | 2.39 tok/rnd (60%) |

### checks

| check | result |
|---|---|
| speculative | pass: drafted 40.8 vs plain 24.4 tok/s (1.67x); greedy parity 4/4 exact; engine 2.39 tok/rnd, 60% accept, 58.6 ms/rnd |

## 2026-12-21 23:52: run `20261221-235239-speculative`

Plan speculative, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-Pruned`.

Serving: engine_commit `731450b762`; binary_sha256 `2bc927ca77c43e0540139e5fca24ae7a79b7430970c14115029f12ec23f4e5d2`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-Pruned", "obje`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 41.2 | 24.8 | 1.66x | 4/4 | 2.41 tok/rnd (60%) |

### checks

| check | result |
|---|---|
| speculative | pass: drafted 41.2 vs plain 24.8 tok/s (1.66x); greedy parity 4/4 exact; engine 2.41 tok/rnd, 60% accept, 58.5 ms/rnd |

## 2026-12-21 23:28: run `20261221-232836-quick`

Plan quick, running; served as `NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-Pruned`.

Serving: engine_commit `36b81e0865`; binary_sha256 `c6e9240719a0dea3547684fb196b7ebed594012183e2914413baad4ada0b5f4e`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-Pruned", "obje`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 49/57 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 36.8 | 16384 | 472.6 | 0.0 | 12.84 | river-capacity |
| thinking on | 10/10 (100.0%) | 31.3 | 50176 | 518.5 | 1458.9 | 16.58 | - |

### checks

| check | result |
|---|---|
| memory-idle | measured: rank0: Mem:           121Gi       110Gi       9.1Gi       1.9Gi    ; rank1: Mem:           121Gi       112Gi       3.4Gi       1.8Gi |
| ttft-hello | pass: cold-direct: 237ms (cached=0/17) [OK]; hello-direct: 107ms (cached=2/7) [OK]; warm-direct: 100ms (cached=2/7) [OK]; hello-thinking: 288ms (content 1525ms) [OK] |
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: river-capacity); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1458 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 49/57 (86.0%, 57 subj x 1); 0 errors, 2 cut, 30.5 tok/s (249s) |

## 2026-12-21 23:26: run `20261221-232657-speculative`

Plan speculative, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-Pruned`.

Serving: engine_commit `d60a87cd65`; binary_sha256 `c6e9240719a0dea3547684fb196b7ebed594012183e2914413baad4ada0b5f4e`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-Pruned", "obje`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 41.1 | 23.6 | 1.74x | 4/4 | 2.47 tok/rnd (62%) |

### checks

| check | result |
|---|---|
| speculative | pass: drafted 41.1 vs plain 23.6 tok/s (1.74x); greedy parity 4/4 exact; engine 2.47 tok/rnd, 62% accept, 60.2 ms/rnd |

## 2026-12-21 22:17: run `20261221-221714-quick`

Plan quick, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-Pruned`.

Serving: engine_commit `113a81ee52`; binary_sha256 `294dff891d99248bb08c03fbe3ef8b2cf4afa5851980d27841bed963fa54c267`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-Pruned", "obje`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 50/57 |
| gsm8k | 48/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 34.2 | 16384 | 399.5 | 0.0 | 11.68 | river-capacity |
| thinking on | 10/10 (100.0%) | 29.9 | 50176 | 448.4 | 1224.6 | 14.97 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 14.7 | 15.8 | 1.08 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 35.5 | 20.5 | 1.73x | 4/4 | 2.57 tok/rnd (56%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: rank0: Mem:           121Gi       110Gi        10Gi       1.9Gi    ; rank1: Mem:           121Gi       111Gi       4.1Gi       1.8Gi |
| ttft-hello | pass: cold-direct: 226ms (cached=0/17) [OK]; hello-direct: 208ms (cached=0/7) [OK]; warm-direct: 77ms (cached=6/7) [OK]; hello-thinking: 278ms (content 1501ms) [OK] |
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: river-capacity); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1224 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 50/57 (87.7%, 57 subj x 1); 0 errors, 0 cut, 28.9 tok/s (225s) |
| gsm8k | measured: gsm8k (thinking off): 48/50 (96.0%); 0 errors, 1 cut, 33.6 tok/s (366s) |
| prefill | pass: 4385 tokens 876.6 tok/s (5.002 s), 8771 tokens 900.6 tok/s (9.739 s), 17541 tokens 842.0 tok/s (20.832 s), 35056 tokens 916.8 tok/s (38.237 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21141 tokens; turn1 11705 tok @ 626.2 tok/s (18.692s), warm cache 86.0% (avg ttft 3.18s), 36.7 s |
| story | pass: direct: 24.4 tok/s, 397w, ttft=0.59s [OK]; thinking: 30.9 tok/s, 498w, rt=5961, ttft=206.19s [OK] |
| chain | pass: 4/4 chained turns; hello: ttft=215ms, cached=13/16 [OK]; gay-frogs-story: 500w @ 31.4 tok/s, ttft=335ms [OK]; linux-x86-asm: ttft=1031ms, cached=38/766 [OK]; baker-fisherman-breakup: ttft=693ms, cached=765/985 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 14.7 tok/s |
| speculative | pass: drafted 35.5 vs plain 20.5 tok/s (1.73x); greedy parity 4/4 exact; engine 2.57 tok/rnd, 56% accept, 72.3 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 4876 prompt tokens (cached 0) against 4875; cached 0 of 4875; ttft resumed 5.835s, cold 5.539s |
| urls | pass: public 200; loopback 400; http 400 |

## 2026-12-21 18:14: run `20261221-181403-quick`

Plan quick, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-Pruned`.

Serving: engine_commit `7c79aea5cc`; binary_sha256 `66e74d3f76a87d004bd66bd8efcbf506386116e72d4b2e49232aed34fd184dea`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-Pruned", "obje`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 49/57 |
| gsm8k | 48/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 32.8 | 16384 | 520.8 | 0.0 | 15.89 | river-capacity |
| thinking on | 10/10 (100.0%) | 31.6 | 50176 | 461.8 | 1279.1 | 14.63 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 6.5 | 14.0 | 2.16 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 37.8 | 21.6 | 1.75x | 4/4 | 2.43 tok/rnd (57%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: rank0: Mem:           121Gi       117Gi       3.6Gi       1.8Gi    ; rank1: Mem:           121Gi       119Gi       1.1Gi       1.8Gi |
| ttft-hello | pass: cold-direct: 2373ms (cached=0/17) [OK]; hello-direct: 230ms (cached=0/7) [OK]; warm-direct: 82ms (cached=6/7) [OK]; hello-thinking: 313ms (content 1775ms) [OK] |
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: river-capacity); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1279 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 49/57 (86.0%, 57 subj x 1); 0 errors, 1 cut, 30.9 tok/s (210s) |
| gsm8k | measured: gsm8k (thinking off): 48/50 (96.0%); 0 errors, 1 cut, 35.7 tok/s (364s) |
| prefill | pass: 4407 tokens 941.7 tok/s (4.68 s), 8841 tokens 888.5 tok/s (9.951 s), 17556 tokens 878.3 tok/s (19.989 s), 34853 tokens 830.9 tok/s (41.944 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21107 tokens; turn1 11670 tok @ 629.0 tok/s (18.552s), warm cache 88.4% (avg ttft 3.17s), 36.5 s |
| story | pass: direct: 23.3 tok/s, 354w, ttft=0.31s [OK]; thinking: 28.6 tok/s, 500w, rt=4959, ttft=177.40s [OK] |
| chain | pass: 4/4 chained turns; hello: ttft=205ms, cached=13/16 [OK]; gay-frogs-story: 500w @ 33.7 tok/s, ttft=337ms [OK]; linux-x86-asm: ttft=976ms, cached=39/755 [OK]; baker-fisherman-breakup: ttft=685ms, cached=754/962 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 6.5 tok/s |
| speculative | pass: drafted 37.8 vs plain 21.6 tok/s (1.75x); greedy parity 4/4 exact; engine 2.43 tok/rnd, 57% accept, 64.2 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 4876 prompt tokens (cached 0) against 4875; cached 0 of 4875; ttft resumed 7.287s, cold 6.64s |
| urls | pass: public 200; loopback 400; http 400 |

## 2026-12-21 17:29: run `20261221-172935-quick`

Plan quick, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-Pruned`.

Serving: engine_commit `94aeae0aa8`; binary_sha256 `285f1cd42df19a0e3952f5ded97035e23bf3eff0be22715027861ab4436aaa39`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-Pruned", "obje`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 50/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 33.3 | 16384 | 498.3 | 0.0 | 14.95 | river-capacity |
| thinking on | 10/10 (100.0%) | 30.5 | 50176 | 450.7 | 1230.3 | 14.75 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 5.2 | 14.0 | 2.71 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 37.0 | 20.7 | 1.79x | 4/4 | 2.67 tok/rnd (58%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: rank0: Mem:           121Gi       116Gi       4.3Gi       1.8Gi    ; rank1: Mem:           121Gi       118Gi       1.2Gi       1.8Gi |
| ttft-hello | pass: cold-direct: 231ms (cached=0/17) [OK]; hello-direct: 315ms (cached=0/7) [OK]; warm-direct: 191ms (cached=6/7) [OK]; hello-thinking: 389ms (content 1615ms) [OK] |
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: river-capacity); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1230 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 50/57 (87.7%, 57 subj x 1); 0 errors, 1 cut, 25.8 tok/s (268s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 30.8 tok/s (373s) |
| prefill | pass: 4405 tokens 752.5 tok/s (5.854 s), 8779 tokens 558.9 tok/s (15.708 s), 17474 tokens 580.8 tok/s (30.084 s), 34889 tokens 566.7 tok/s (61.565 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21061 tokens; turn1 11624 tok @ 611.9 tok/s (18.998s), warm cache 88.6% (avg ttft 3.24s), 37.3 s |
| story | pass: direct: 26.8 tok/s, 354w, ttft=0.83s [OK]; thinking: 27.4 tok/s, 499w, rt=2999, ttft=116.97s [OK] |
| chain | pass: 4/4 chained turns; hello: ttft=1096ms, cached=13/16 [OK]; gay-frogs-story: 500w @ 34.2 tok/s, ttft=393ms [OK]; linux-x86-asm: ttft=1142ms, cached=708/754 [OK]; baker-fisherman-breakup: ttft=809ms, cached=931/972 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 5.2 tok/s |
| speculative | pass: drafted 37.0 vs plain 20.7 tok/s (1.79x); greedy parity 4/4 exact; engine 2.67 tok/rnd, 58% accept, 72.1 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 4876 prompt tokens (cached 0) against 4875; cached 4868 of 4875; ttft resumed 0.404s, cold 5.093s |
| urls | pass: public 200; loopback 400; http 400 |

## 2026-12-21 14:29: run `20261221-142925-quick`

Plan quick, done; served as `NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-Pruned`.

Serving: engine_commit `5a739c9e4e`; binary_sha256 `137525f89265fb4e3b25ffac0f39d41cfd97346545eace7a01fa9bce5d235632`; served_model `{"object": "list", "data": [{"id": "NemoChonk.2026.Flash.422BA24B.EXL3-4bpw-Pruned", "obje`; gpu_rank0 `NVIDIA GB10, 580.196.07`; gpu_rank1 `NVIDIA GB10, 580.196.07`

### suite

| check | passed |
|---|---:|
| mmlu | 50/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 32.7 | 16384 | 515.6 | 0.0 | 15.78 | river-capacity |
| thinking on | 10/10 (100.0%) | 31.1 | 50176 | 551.9 | 1578.6 | 17.76 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 9.4 | 14.0 | 1.48 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 33.6 | 20.7 | 1.62x | 4/4 | 2.21 tok/rnd (59%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: rank0: Mem:           121Gi       120Gi       1.4Gi       1.7Gi    ; rank1: Mem:           121Gi       116Gi       1.4Gi       1.8Gi |
| ttft-hello | pass: cold-direct: 243ms (cached=0/17) [OK]; hello-direct: 216ms (cached=2/7) [OK]; warm-direct: 210ms (cached=2/7) [OK]; hello-thinking: 458ms (content 1766ms) [OK] |
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: river-capacity); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1578 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 50/57 (87.7%, 57 subj x 1); 0 errors, 1 cut, 26.2 tok/s (260s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 32.3 tok/s (342s) |
| prefill | pass: 4414 tokens 937.2 tok/s (4.71 s), 8732 tokens 658.9 tok/s (13.253 s), 17490 tokens 699.3 tok/s (25.01 s), 34931 tokens 556.7 tok/s (62.751 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21078 tokens; turn1 11642 tok @ 179.4 tok/s (64.877s), warm cache 88.6% (avg ttft 4.08s), 89.2 s |
| story | pass: direct: 26.3 tok/s, 385w, ttft=0.73s [OK]; thinking: 32.1 tok/s, 500w, rt=6038, ttft=202.34s [OK] |
| chain | pass: 4/4 chained turns; hello: ttft=1026ms, cached=13/16 [OK]; gay-frogs-story: 500w @ 34.6 tok/s, ttft=390ms [OK]; linux-x86-asm: ttft=1292ms, cached=728/774 [OK]; baker-fisherman-breakup: ttft=921ms, cached=954/995 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 9.4 tok/s |
| speculative | pass: drafted 33.6 vs plain 20.7 tok/s (1.62x); greedy parity 4/4 exact; engine 2.21 tok/rnd, 59% accept, 65.7 ms/rnd |
| sampling | FAIL: 8/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 4876 prompt tokens (cached 0) against 4875; cached 4868 of 4875; ttft resumed 0.98s, cold 8.143s |
| urls | pass: public 200; loopback 400; http 400 |

