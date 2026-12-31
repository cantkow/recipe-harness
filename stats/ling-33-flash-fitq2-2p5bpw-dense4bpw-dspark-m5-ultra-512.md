# Ling-3.3-flash (FITQ2 2.5bpw + 4bpw dense + DSpark) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `ling-33-flash-fitq2-2p5bpw-dense4bpw-dspark-m5-ultra-512`: BobClawblaw/Ling-3.3-flash-FITQ2-2.5bpw-dense4bpw (rev de9b009509b8, FITQ 2.0 2.5 bpw fq2p5 routed MoE + 4.0 bpw fq4 + plain8 backbone, lossless BF16 router/CSA/vision, 171.82 GiB, from inclusionAI/Ling-3.3-flash@dc830a57e4d0) + official inclusionAI/Ling-3.3-flash-dspark BF16 drafter (clean weights rev 5f452e1905d3, config rev 209b980dcb8f), TensorFold native Metal (--context 1048576 --parallel 1 --vision --drafter) on 1x Apple M5 Ultra (512 GB unified, macOS). Engine: TensorFold native, Metal (Ling-3.3 FITQ2 2.5bpw fq2p5 routed + 4.0bpw fq4 backbone + Metal 4 NAX + BailingCSAIndexer + DSpark + vision). Weights: FITQ 2.0 2.5bpw + 4bpw dense, 564.5B params, 171.7 GiB weights, 183.8 GiB disk (171.82 GiB FITQ 2.0 checkpoint + 11.97 GiB BF16 DSpark drafter). Recipe: [github.com/cantkow/ling-33-flash-fitq2-2p5bpw-m5-ultra](https://github.com/cantkow/ling-33-flash-fitq2-2p5bpw-m5-ultra). Rendered from `stats/ling-33-flash-fitq2-2p5bpw-dense4bpw-dspark-m5-ultra-512.json` (1 runs); aggregate tok/s, total (a stream).

## 2026-12-30 13:50: run `20261230-135047-logic`

Plan logic, done; served as `Ling-3.3-flash-FITQ2-2.5bpw-dense4bpw`.

Serving: engine_commit `5a3a6d9488`; binary_sha256 `357971c074340a164bfe030b3aba447c74abc21791d7268964b11e056ef3dc25`; served_model `{"object": "list", "data": [{"id": "Ling-3.3-flash-FITQ2-2.5bpw-dense4bpw", "object": "mod`; checkpoint `BobClawblaw/Ling-3.3-flash-FITQ2-2.5bpw-dense4bpw@de9b009509b8 (fq2p5 2.5bpw routed + fq4 `; chip `Apple M5 Ultra; 549755813888; 491520`

### suite

| check | passed |
|---|---:|
| mmlu | 50/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 49.3 | 16384 | 559.7 | 0.0 | 11.36 | - |
| thinking on | 10/10 (100.0%) | 41.5 | 50176 | 1265.5 | 3303.4 | 30.5 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 30.5 | 56.3 | 1.85 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 45.1 | 20.3 | 2.22x | 4/4 | 3.19 tok/rnd (62%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 3303 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 50/57 (87.7%, 57 subj x 1); 0 errors, 2 cut, 40.0 tok/s (441s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 48.4 tok/s (231s) |
| prefill | pass: 4142 tokens 670.7 tok/s (6.176 s), 16432 tokens 680.9 tok/s (24.133 s), 32814 tokens 667.2 tok/s (49.182 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 24076 tokens; turn1 13227 tok @ 701.1 tok/s (18.866s), warm cache 88.4% (avg ttft 3.85s), 41.4 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 30.5 tok/s |
| speculative | pass: drafted 45.1 vs plain 20.3 tok/s (2.22x); greedy parity 4/4 exact; engine 3.19 tok/rnd, 62% accept, 70.7 ms/rnd |

