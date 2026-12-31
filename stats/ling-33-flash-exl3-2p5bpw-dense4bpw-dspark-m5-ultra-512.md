# Ling-3.3-flash (EXL3 2.5bpw + 4bpw dense + DSpark) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `ling-33-flash-exl3-2p5bpw-dense4bpw-dspark-m5-ultra-512`: BobClawblaw/Ling-3.3-flash-EXL3-2.5bpw-dense4bpw (rev d312456a8629, EXL3 2.5 bpw routed MoE + 4.0 bpw mul1 backbone, lossless BF16 router/CSA/vision, 171.26 GiB, from inclusionAI/Ling-3.3-flash@dc830a57e4d0) + official inclusionAI/Ling-3.3-flash-dspark BF16 drafter (clean weights rev 5f452e1905d3, config rev 209b980dcb8f), TensorFold native Metal (--context 1048576 --parallel 1 --vision --drafter) on 1x Apple M5 Ultra (512 GB unified, macOS). Engine: TensorFold native, Metal (Ling-3.3 EXL3 2.5bpw routed + 4.0bpw mul1 backbone + Metal 4 NAX + BailingCSAIndexer + DSpark + vision). Weights: EXL3 2.5bpw + 4bpw dense, 564.5B params, 171.2 GiB weights, 183.2 GiB disk (171.26 GiB EXL3 checkpoint + 11.97 GiB BF16 DSpark drafter). Recipe: [github.com/cantkow/ling-33-flash-exl3-2p5bpw-m5-ultra](https://github.com/cantkow/ling-33-flash-exl3-2p5bpw-m5-ultra). Rendered from `stats/ling-33-flash-exl3-2p5bpw-dense4bpw-dspark-m5-ultra-512.json` (1 runs); aggregate tok/s, total (a stream).

## 2026-12-30 13:35: run `20261230-133516-logic`

Plan logic, done; served as `Ling-3.3-flash-EXL3-2.5bpw-dense4bpw`.

Serving: engine_commit `3023014afb`; binary_sha256 `625715a7f2aa20e3531dcccae39b70c5159fea97bdb047894227823ffa7848bf`; served_model `{"object": "list", "data": [{"id": "Ling-3.3-flash-EXL3-2.5bpw-dense4bpw", "object": "mode`; checkpoint `BobClawblaw/Ling-3.3-flash-EXL3-2.5bpw-dense4bpw@d312456a8629 (mul1 2.5bpw routed + 4.0bpw`; chip `Apple M5 Ultra; 549755813888; 471040`

### suite

| check | passed |
|---|---:|
| mmlu | 50/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 54.7 | 16384 | 884.0 | 0.0 | 16.16 | - |
| thinking on | 10/10 (100.0%) | 45.6 | 50176 | 1063.9 | 2931.9 | 23.35 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 30.5 | 44.8 | 1.47 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 53.2 | 23.1 | 2.30x | 4/4 | 3.30 tok/rnd (64%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2931 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 50/57 (87.7%, 57 subj x 1); 0 errors, 3 cut, 44.9 tok/s (382s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 55.1 tok/s (202s) |
| prefill | pass: 4143 tokens 1020.2 tok/s (4.061 s), 16429 tokens 1054.4 tok/s (15.581 s), 32813 tokens 1019.0 tok/s (32.202 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 24028 tokens; turn1 13179 tok @ 937.7 tok/s (14.054s), warm cache 88.4% (avg ttft 3.16s), 29.9 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 30.5 tok/s |
| speculative | pass: drafted 53.2 vs plain 23.1 tok/s (2.30x); greedy parity 4/4 exact; engine 3.30 tok/rnd, 64% accept, 62.1 ms/rnd |

