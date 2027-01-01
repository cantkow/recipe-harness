# Qwen3.8-Flash-Next Official (EXL3 4.0 bpw v3) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `qwen38-flashnext-exl3-4bpw-v3-m5-ultra-512`: BobClawblaw/Qwen3.8-Flash-Next-EXL3-4bpw (rev 7dc4d30c96e1, EXL3 4.00 bpw v3 mul1 routed experts + verbatim BF16 backbone/MTP/vision + disk-mapped FP8 PLE) + incoai/Qwen3.8-Flash-Next-DFlash2, TensorFold native Metal 4 NAX (origin/main 7089c04f9d + feat/qwen38-exl3-metal4-main f6564d4f70, Q8 backbone, fused m8 EXL3, vision, PDF, 1M context, 64 GiB prompt cache, 1 stream) on one 512 GB Apple M5 Ultra. Engine: TensorFold native, Metal 4 NAX (main 7089c04f9d + Qwen3.8 Flash-Next Metal 4 NAX + Q8 backbone + DFlash2). Weights: EXL3 4.0bpw. Recipe: [github.com/cantkow/qwen38-flashnext-vision-m5-ultra](https://github.com/cantkow/qwen38-flashnext-vision-m5-ultra). Rendered from `stats/qwen38-flashnext-exl3-4bpw-v3-m5-ultra-512.json` (1 runs); aggregate tok/s, total (a stream).

## 2027-01-01 05:02: run `20270101-050249-logic`

Plan logic, done; served as `Qwen3.8-Flash-Next-EXL3-4bpw-v3`.

Serving: engine_commit `f6564d4f70`; binary_sha256 `84acafa8aa86006d22973c53af96420e7a67727c9dbaaaee3c0a3f5a414221d0`; served_model `{"object": "list", "data": [{"id": "Qwen3.8-Flash-Next-EXL3-4bpw-v3", "object": "model", "`; checkpoint `BobClawblaw/Qwen3.8-Flash-Next-EXL3-4bpw@7dc4d30c96e1 (EXL3 4.0 bpw v3 mul1 + BF16 backbon`; chip `Apple M5 Ultra; 549755813888; 471040`

### suite

| check | passed |
|---|---:|
| mmlu | 51/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 145.6 | 16384 | 910.1 | 0.0 | 6.25 | - |
| thinking on | 10/10 (100.0%) | 123.7 | 50176 | 501.7 | 1314.5 | 4.05 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 60.7 | 40.7 | 0.67 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 142.1 | 74.4 | 1.91x | 4/4 | 3.41 tok/rnd (57%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1314 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 51/57 (89.5%, 57 subj x 1); 0 errors, 2 cut, 117.7 tok/s (214s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 143.8 tok/s (123s) |
| prefill | pass: 4395 tokens 2714.6 tok/s (1.619 s), 17549 tokens 2895.4 tok/s (6.061 s), 34961 tokens 2865.2 tok/s (12.202 s) |
| agentic-hermes | pass: right; 7 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 23736 tokens; turn1 13173 tok @ 2438.5 tok/s (5.402s), warm cache 90.2% (avg ttft 1.03s), 12.9 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 60.7 tok/s |
| speculative | pass: drafted 142.1 vs plain 74.4 tok/s (1.91x); greedy parity 4/4 exact; engine 3.41 tok/rnd, 57% accept, 24.0 ms/rnd |

