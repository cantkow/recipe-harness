# GLM-5.4 Official Weights (MXFP8 + DFlash2) on 2x Apple M5 Ultra (512 GB unified, TB5 RDMA), macOS

Target `glm54-mxfp8-dflash2-2x-m5-ultra-rdma`: zai-org/GLM-5.4 Official Weights (verbatim lossless MXFP8 UE8M0 1x32, revision e123c583d8ce, 754B total, 78 physical / 106 effective looped layers, Inferact/GLM-5.4-DFlash2 block-8 speculative drafter, 100% RAM-resident shard-aware EP=2 parallel MoE over 80 Gbps Thunderbolt 5 RDMA, Metal 4 NAX prefill + DFlash2 NAX, DSA sparse MLA + Cycle-1 SWA-128, 24L ViT vision), TensorFold native Metal (--context 65536 --parallel 1 --vision --speed-up --drafter) on 2x Apple M5 Ultra (512 GB unified each, macOS). Engine: TensorFold native, Metal (glm_loop MXFP8 + Metal 4 NAX + DFlash2 + 2-node TB5 RDMA EP=2 + vision). Weights: MXFP8 (Official), 754B params, 726.6 GiB weights, 730.3 GiB disk (726.69 GiB Official MXFP8 + 3.58 GiB DFlash2 drafter). Rendered from `stats/glm54-mxfp8-dflash2-2x-m5-ultra-rdma.json` (1 runs); aggregate tok/s, total (a stream).

## 2026-12-30 04:14: run `20261230-041400-logic`

Plan logic, done; served as `GLM-5.4`.

Serving: engine_commit `74caf3ee45`; binary_sha256 `9be663ff9d716af9d987fa015833a9f678eda977b37ea9c4ef5cbf6adb19b474`; served_model `{"object": "list", "data": [{"id": "GLM-5.4", "object": "model", "created": 1798604041, "o`; checkpoint `zai-org/GLM-5.4@e123c583d8cea643b7fec941d9b4b925a4ca4c2b (official lossless MXFP8) + Infer`; chip `Apple M5 Ultra; 549755813888; 491520`

### suite

| check | passed |
|---|---:|
| mmlu | 50/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 15.0 | 16384 | 458.1 | 0.0 | 30.48 | - |
| thinking on | 10/10 (100.0%) | 16.6 | 50176 | 598.4 | 1012.0 | 35.99 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 3.3 | 23.3 | 6.98 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 16.7 | 7.1 | 2.35x | 4/4 | 4.55 tok/rnd (61%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1012 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 50/57 (87.7%, 57 subj x 1); 0 errors, 0 cut, 10.4 tok/s (800s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 16.0 tok/s (555s) |
| prefill | pass: 4392 tokens 43.6 tok/s (100.745 s), 17503 tokens 41.8 tok/s (418.712 s), 34961 tokens 40.7 tok/s (859.419 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21474 tokens; turn1 12041 tok @ 38.9 tok/s (309.25s), warm cache 0.0% (avg ttft 437.07s), 2513.3 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 3.3 tok/s |
| speculative | pass: drafted 16.7 vs plain 7.1 tok/s (2.35x); greedy parity 4/4 exact; engine 4.55 tok/rnd, 61% accept, 272.5 ms/rnd |

