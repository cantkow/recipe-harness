# GLM-5.4 Official Weights (MXFP8) on 2x Apple M5 Ultra (512 GB unified, TB5 RDMA), macOS

Target `glm54-mxfp8-2x-m5-ultra-rdma`: zai-org/GLM-5.4 Official Weights (verbatim lossless MXFP8 UE8M0 1x32, revision e123c583d8ce, 754B total, 78 physical / 106 effective looped layers, built-in MTP Layer 78 speculative decoding, 100% RAM-resident shard-aware EP=2 parallel MoE over 80 Gbps Thunderbolt 5 RDMA, Metal 4 NAX prefill, DSA sparse MLA + Cycle-1 SWA-128, 24L ViT vision), TensorFold native Metal (--context 65536 --parallel 1 --vision --speed-up) on 2x Apple M5 Ultra (512 GB unified each, macOS). Engine: TensorFold native, Metal (glm_loop MXFP8 + Metal 4 NAX + MTP Layer 78 + 2-node TB5 RDMA EP=2 + vision). Weights: MXFP8 (Official), 754B params, 726.6 GiB weights, 726.7 GiB disk (Official lossless MXFP8 UE8M0 1x32 (EP=2 across 2x 512 GB)). Rendered from `stats/glm54-mxfp8-2x-m5-ultra-rdma.json` (1 runs); aggregate tok/s, total (a stream).

## 2026-12-23 22:11: run `20261223-221106-logic`

Plan logic, done; served as `GLM-5.4`.

Serving: engine_commit `54746fa24f`; binary_sha256 `7f57ead618f1c989215b751768f62f691f3cfd3c92677cecdc099fe51261bf3f`; served_model `{"object": "list", "data": [{"id": "GLM-5.4", "object": "model", "created": 1798063867, "o`; checkpoint `zai-org/GLM-5.4@e123c583d8cea643b7fec941d9b4b925a4ca4c2b (official lossless MXFP8)`; chip `Apple M5 Ultra; 549755813888; 491520`

### suite

| check | passed |
|---|---:|
| mmlu | 49/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 13.0 | 16384 | 361.8 | 0.0 | 27.76 | - |
| thinking on | 10/10 (100.0%) | 13.7 | 50176 | 571.3 | 1000.4 | 41.77 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 4.7 | 23.2 | 4.98 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 13.6 | 7.2 | 1.89x | 4/4 | 3.06 tok/rnd (65%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1000 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 49/57 (86.0%, 57 subj x 1); 0 errors, 0 cut, 10.2 tok/s (751s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 13.1 tok/s (664s) |
| prefill | pass: 4404 tokens 69.8 tok/s (63.091 s), 17459 tokens 66.3 tok/s (263.428 s), 34932 tokens 64.2 tok/s (543.981 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21526 tokens; turn1 12051 tok @ 66.2 tok/s (182.143s), warm cache 0.0% (avg ttft 257.75s), 1494.3 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 4.7 tok/s |
| speculative | pass: drafted 13.6 vs plain 7.2 tok/s (1.89x); greedy parity 4/4 exact; engine 3.06 tok/rnd, 65% accept, 224.8 ms/rnd |

