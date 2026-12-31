# Ling-3.3-flash Official Weights (FP8 + DSpark) on 2x Apple M5 Ultra (512 GB unified, TB5 RDMA), macOS

Target `ling-33-flash-fp8-dspark-2x-m5-ultra-rdma`: inclusionAI/Ling-3.3-flash Official Weights (verbatim lossless FP8 E4M3 128x128 block, revision dc830a57e4d0) + official inclusionAI/Ling-3.3-flash-dspark BF16 drafter (clean weights rev 5f452e1905d3, config rev 209b980dcb8f, 3L MLA SWA-2048 + 128E top-4 MoE + vanilla Markov head, block_size=5), TensorFold native Metal (--context 1048576 --parallel 1 --vision --speed-up --drafter) on 2x Apple M5 Ultra (512 GB unified each, TB5 RDMA, macOS). Engine: TensorFold native, Metal (Ling-3.3 FP8 + Metal 4 NAX + BailingCSAIndexer + 2-node TB5 RDMA EP=2 + DSpark + vision). Weights: FP8 (Official), 564.5B params, 527.8 GiB weights, 539.8 GiB disk (527.79 GiB Official FP8 + 11.97 GiB BF16 DSpark drafter). Rendered from `stats/ling-33-flash-fp8-dspark-2x-m5-ultra-rdma.json` (1 runs); aggregate tok/s, total (a stream).

## 2026-12-25 22:15: run `20261225-221526-logic`

Plan logic, done; served as `Ling-3.3-flash`.

Serving: engine_commit `d3841afb26`; binary_sha256 `1db7b49f41862a02e55459adfa075773dd5873a45728de847e60a3854436f582`; served_model `{"object": "list", "data": [{"id": "Ling-3.3-flash", "object": "model", "created": 1798236`; checkpoint `inclusionAI/Ling-3.3-flash@dc830a57e4d00d675978946b7a48f33115a6af6c + inclusionAI/Ling-3.3`; chip `Apple M5 Ultra; 549755813888; 471040`

### suite

| check | passed |
|---|---:|
| mmlu | 51/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 32.8 | 16384 | 1360.8 | 0.0 | 41.52 | - |
| thinking on | 10/10 (100.0%) | 33.6 | 50176 | 1312.1 | 3250.5 | 39.04 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 20.9 | 60.0 | 2.88 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 35.1 | 9.9 | 3.55x | 4/4 | 3.39 tok/rnd (47%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 3250 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 51/57 (89.5%, 57 subj x 1); 0 errors, 2 cut, 27.4 tok/s (598s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 33.6 tok/s (365s) |
| prefill | pass: 4139 tokens 193.8 tok/s (21.359 s), 16429 tokens 191.9 tok/s (85.597 s), 32814 tokens 191.3 tok/s (171.511 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 24036 tokens; turn1 13177 tok @ 186.1 tok/s (70.806s), warm cache 88.4% (avg ttft 12.81s), 139.9 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 20.9 tok/s |
| speculative | pass: drafted 35.1 vs plain 9.9 tok/s (3.55x); greedy parity 4/4 exact; engine 3.39 tok/rnd, 47% accept, 96.6 ms/rnd |

