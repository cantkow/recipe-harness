# Ling-3.3-flash (FITQ2 2.5bpw fq2p5 + DSpark) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `ling-33-flash-fitq2-2p5bpw-dspark-m5-ultra-512`: inclusionAI/Ling-3.3-flash FITQ 2.0 2.5 bpw (fq2p5 routed MoE, lossless BF16 backbone/CSA/vision via TF_LING_BACKBONE=bf16, 191.66 GiB) + official inclusionAI/Ling-3.3-flash-dspark BF16 drafter (clean weights rev 5f452e1905d3, config rev 209b980dcb8f), TensorFold native Metal (--context 1048576 --parallel 1 --vision --drafter) on 1x Apple M5 Ultra (512 GB unified, macOS). Engine: TensorFold native, Metal (Ling-3.3 FITQ2 2.5bpw fq2p5 + BF16 backbone + Metal 4 NAX + BailingCSAIndexer + DSpark + vision). Recipe: [github.com/cantkow/ling-33-flash-fitq2-2p5bpw-m5-ultra](https://github.com/cantkow/ling-33-flash-fitq2-2p5bpw-m5-ultra). Rendered from `stats/ling-33-flash-fitq2-2p5bpw-dspark-m5-ultra-512.json` (1 runs); aggregate tok/s, total (a stream).

## 2026-12-26 11:14: run `20261226-111450-logic`

Plan logic, done; served as `Ling-3.3-flash-FITQ2-2.5bpw`.

Serving: engine_commit `7ce16ac88c`; binary_sha256 `1ab79406035c3a7fef6be8a062e01ab2a63ffc263d4fbb52fbd45d06b8d98733`; served_model `{"object": "list", "data": [{"id": "Ling-3.3-flash-FITQ2-2.5bpw", "object": "model", "crea`; checkpoint `Ling-3.3-flash-FITQ2-2.5bpw (fq2p5, 191.66 GiB, from inclusionAI/Ling-3.3-flash@dc830a57e4`; chip `Apple M5 Ultra; 549755813888; 491520`

### suite

| check | passed |
|---|---:|
| mmlu | 50/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 47.5 | 16384 | 905.3 | 0.0 | 19.07 | - |
| thinking on | 10/10 (100.0%) | 41.8 | 50176 | 1141.7 | 3076.4 | 27.29 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 35.5 | 63.5 | 1.79 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 48.6 | 14.0 | 3.47x | 4/4 | 3.42 tok/rnd (48%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 3076 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 50/57 (87.7%, 57 subj x 1); 0 errors, 2 cut, 41.4 tok/s (404s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 51.8 tok/s (220s) |
| prefill | pass: 4144 tokens 739.9 tok/s (5.601 s), 16431 tokens 742.9 tok/s (22.116 s), 32813 tokens 722.2 tok/s (45.432 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 24009 tokens; turn1 13160 tok @ 766.2 tok/s (17.175s), warm cache 88.4% (avg ttft 3.69s), 37.3 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 35.5 tok/s |
| speculative | pass: drafted 48.6 vs plain 14.0 tok/s (3.47x); greedy parity 4/4 exact; engine 3.42 tok/rnd, 48% accept, 70.5 ms/rnd |

