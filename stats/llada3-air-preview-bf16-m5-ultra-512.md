# LLaDA3.0-Air-Preview Official Weights (BF16) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `llada3-air-preview-bf16-m5-ultra-512`: inclusionAI/LLaDA3.0-Air-Preview Official Weights (verbatim lossless BF16, revision 153b62502953, 232.63 GiB, 42L hybrid 35 KDA + 7 MLA + 512E top-8 MoE + 27L Qwen3-VL vision tower), TensorFold native Metal 4 NAX + native Self-Spec Block Diffusion (--context 262144 --parallel 1 --vision) on one Apple M5 Ultra (512 GB unified, macOS). Engine: TensorFold native, Metal 4 NAX (llada3_moe_vl lossless BF16 + Self-Spec BiKDA/TVCE + vision). Weights: BF16 (Official), 124.9B params, 232.6 GiB weights, 232.6 GiB disk. Rendered from `stats/llada3-air-preview-bf16-m5-ultra-512.json` (2 runs); aggregate tok/s, total (a stream).

## 2026-12-31 10:31: run `20261231-103144-logic`

Plan logic, done; served as `LLaDA3.0-Air-Preview`.

Serving: engine_commit `e75f82c9f4`; binary_sha256 `51e614e978a699b634209cd8ec580d2e4ef437353184f4dd00dcd7a6551436a5`; served_model `{"object": "list", "data": [{"id": "LLaDA3.0-Air-Preview", "object": "model", "created": 1`; checkpoint `inclusionAI/LLaDA3.0-Air-Preview@153b6250295304060e8cd0087d092165ed7e0101 (official lossle`; chip `Apple M5 Ultra; 549755813888; 491520`

### suite

| check | passed |
|---|---:|
| mmlu | 49/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 69.0 | 16384 | 1270.5 | 0.0 | 18.43 | adversarial-pigeonhole |
| thinking on | 10/10 (100.0%) | 62.7 | 50176 | 906.2 | 1594.0 | 14.45 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 33.7 | 32.2 | 0.95 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 56.3 | 38.5 | 1.46x | 4/4 | 4.72 tok/rnd (53%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: adversarial-pigeonhole); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1594 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 49/57 (86.0%, 57 subj x 1); 0 errors, 1 cut, 47.6 tok/s (302s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 62.8 tok/s (186s) |
| prefill | pass: 4142 tokens 2621.5 tok/s (1.58 s), 16428 tokens 1728.9 tok/s (9.502 s), 32812 tokens 1078.1 tok/s (30.436 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 24066 tokens; turn1 13206 tok @ 1742.7 tok/s (7.578s), warm cache 88.4% (avg ttft 3.12s), 27.5 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 33.7 tok/s |
| speculative | pass: drafted 56.3 vs plain 38.5 tok/s (1.46x); greedy parity 4/4 exact; engine 4.72 tok/rnd, 53% accept, 83.8 ms/rnd |

## 2026-12-31 09:03: run `20261231-090312-logic`

Plan logic, done; served as `LLaDA3.0-Air-Preview`.

Serving: engine_commit `cda4eba066`; binary_sha256 `da9fbd73d544a1c534200d7326c46605f3ff5108fbaa93403a83165ac316f421`; served_model `{"object": "list", "data": [{"id": "LLaDA3.0-Air-Preview", "object": "model", "created": 1`; checkpoint `inclusionAI/LLaDA3.0-Air-Preview@153b6250295304060e8cd0087d092165ed7e0101 (official lossle`; chip `Apple M5 Ultra; 549755813888; 491520`

### suite

| check | passed |
|---|---:|
| mmlu | 47/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 32.6 | 16384 | 320.0 | 0.0 | 9.82 | knights-knaves |
| thinking on | 10/10 (100.0%) | 34.9 | 50176 | 898.5 | 1602.3 | 25.73 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 18.3 | 32.0 | 1.75 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 36.0 | 35.8 | 1.01x | 4/4 | 1.04 tok/rnd (14%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: knights-knaves); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1602 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 47/57 (82.5%, 57 subj x 1); 0 errors, 1 cut, 28.0 tok/s (513s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 26.6 tok/s (441s) |
| prefill | pass: 4141 tokens 723.1 tok/s (5.727 s), 16428 tokens 629.3 tok/s (26.106 s), 32813 tokens 516.0 tok/s (63.595 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 24033 tokens; turn1 13173 tok @ 573.5 tok/s (22.971s), warm cache 88.4% (avg ttft 5.77s), 59.3 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 18.3 tok/s |
| speculative | pass: drafted 36.0 vs plain 35.8 tok/s (1.01x); greedy parity 4/4 exact; engine 1.04 tok/rnd, 14% accept, 28.8 ms/rnd |

