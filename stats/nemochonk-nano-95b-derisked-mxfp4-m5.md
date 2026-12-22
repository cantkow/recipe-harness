# Blackfrost NemoChonk-Nano-95B-A7B-Preview-Derisked (MXFP4/LBF11) on 1x Apple M5 Ultra (256 GB unified), macOS

Target `nemochonk-nano-95b-derisked-mxfp4-m5`: Blackfrost NemoChonk-Nano-95B-A7B-Preview-Derisked (MXFP4 + lossless LBF11 BF16, MTP-3 + copies speculative decoding, Pixtral vision, xgrammar structured output, prompt caching, --thinking default, 1M native context, 2 streams) on TensorFold native Metal 4 NAX (Apple M5 Ultra). Engine: TensorFold native, Metal 4 NAX (nemochonk MXFP4 + lossless LBF11 BF16, MTP-3 + copies, Pixtral vision, Tekken v15, origin/main 6e6305b384). Rendered from `stats/nemochonk-nano-95b-derisked-mxfp4-m5.json` (1 runs); aggregate tok/s, total (a stream).

## 2026-12-22 11:59: run `20261222-115920-logic`

Plan logic, done; served as `NemoChonk-Nano-95B-A7B-Preview-Derisked`.

Serving: engine_commit `6e6305b384`; binary_sha256 `c1fb3b3b151e23138612c9bb102b99b7b7da11a83216a7bb7f410f0517233824`; served_model `{"object": "list", "data": [{"id": "NemoChonk-Nano-95B-A7B-Preview-Derisked", "object": "m`; chip `Apple M5 Ultra; 274877906944`

### suite

| check | passed |
|---|---:|
| mmlu | 44/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 123.8 | 16384 | 455.0 | 0.0 | 3.67 | scheduling-csp |
| thinking on | 10/10 (100.0%) | 109.5 | 50176 | 738.6 | 2370.7 | 6.74 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 47.4 | 10.3 | 0.22 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 153.7 | 107.2 | 1.43x | 4/4 | 2.56 tok/rnd (25%) |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: scheduling-csp); 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 2370 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 44/57 (77.2%, 57 subj x 1); 0 errors, 0 cut, 102.6 tok/s (21s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 126.7 tok/s (51s) |
| prefill | pass: 4408 tokens 5235.2 tok/s (0.842 s), 17472 tokens 6447.2 tok/s (2.71 s), 34982 tokens 6622.9 tok/s (5.282 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21159 tokens; turn1 11723 tok @ 4973.7 tok/s (2.357s), warm cache 88.3% (avg ttft 0.51s), 6.2 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 47.4 tok/s |
| speculative | pass: drafted 153.7 vs plain 107.2 tok/s (1.43x); greedy parity 4/4 exact; engine 2.56 tok/rnd, 25% accept, 16.7 ms/rnd |

