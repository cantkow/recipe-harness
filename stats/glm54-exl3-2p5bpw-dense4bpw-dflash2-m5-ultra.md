# GLM-5.4 EXL3 (2.5bpw MoE + 4bpw Dense + DFlash2) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `glm54-exl3-2p5bpw-dense4bpw-dflash2-m5-ultra`: zai-org/GLM-5.4 EXL3 2.50 bpw MoE + 4.0 bpw dense (from official BF16, mul1 codebook, loop-weighted 2.0/2.5/3.0 bpw routed MoE + 4.0 bpw dense/attention/shared + 6.0 bpw lm_head + verbatim BF16 vision/kv_a/kv_b, Inferact/GLM-5.4-DFlash2 Q8 SK=4 block-8 speculative drafter, K-repacked Metal 4 NAX EXL3 dense + K-contiguous mixed-BPW NAX MoE + NAX Flash-MLA BF16 prefill, BF16 KV), TensorFold native Metal 4 NAX (--context 131072 --parallel 1 --vision --drafter) on one Apple M5 Ultra (512 GB). Engine: TensorFold native, Metal 4 NAX (glm_loop EXL3 mul1 + NAX dense/MoE + Flash-MLA + DFlash2 Q8 + BF16 KV + vision). Weights: EXL3 2.5bpw + 4bpw dense (mul1), 754B params (Loop-weighted 2.0/2.5/3.0bpw MoE + 4bpw dense + 3.58 GiB DFlash2). Rendered from `stats/glm54-exl3-2p5bpw-dense4bpw-dflash2-m5-ultra.json` (1 runs); aggregate tok/s, total (a stream).

## 2026-12-30 13:03: run `20261230-130313-logic`

Plan logic, done; served as `GLM-5.4`.

Serving: engine_commit `0cb3619721`; binary_sha256 `d6466ae303cd3188db34c934b7a1fa724a0490ed9fbd72517a551766584bd2fc`; served_model `{"object": "list", "data": [{"id": "GLM-5.4", "object": "model", "created": 1798635794, "o`; checkpoint `GLM-5.4-EXL3-2.5bpw-dense4bpw (mul1, 2.50 bpw routed MoE + 4.0 bpw dense + 6.0 bpw lm_head`; chip `Apple M5 Ultra; 549755813888; 491520`

### suite

| check | passed |
|---|---:|
| mmlu | 48/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 37.0 | 16384 | 347.0 | 0.0 | 9.38 | - |
| thinking on | 10/10 (100.0%) | 40.0 | 50176 | 636.5 | 994.7 | 15.93 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 12.9 | 27.3 | 2.12 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 35.9 | 16.1 | 2.23x | 4/4 | 4.03 tok/rnd (57%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 994 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 48/57 (84.2%, 57 subj x 1); 0 errors, 0 cut, 26.7 tok/s (265s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 38.9 tok/s (213s) |
| prefill | pass: 4409 tokens 300.1 tok/s (14.692 s), 17486 tokens 263.7 tok/s (66.309 s), 35055 tokens 237.2 tok/s (147.762 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21512 tokens; turn1 12038 tok @ 262.2 tok/s (45.907s), warm cache 0.0% (avg ttft 66.55s), 388.9 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 12.9 tok/s |
| speculative | pass: drafted 35.9 vs plain 16.1 tok/s (2.23x); greedy parity 4/4 exact; engine 4.03 tok/rnd, 57% accept, 112.3 ms/rnd |

