# GLM-5.4 FITQ 2.0 (2.0bpw MoE + 3bpw Dense + DFlash2) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `glm54-fitq2-2p0bpw-dense3bpw-dflash2-m5-ultra`: BobClawblaw/GLM-5.4-FITQ2-2.0bpw-dense3bpw (rev c01575decf15, FITQ 2.0 fq2 2.00 bpw uniform routed MoE + fq3 3.0 bpw dense/attention/shared + fq6 6.0 bpw lm_head + load-time OCP MXFP8 kv_b + verbatim BF16 vision/kv_a/indexer, 184.04 GiB on disk / 184.63 GiB wired, from zai-org/GLM-5.4-BF16@a546af7b525a) + Inferact/GLM-5.4-DFlash2 Q8 SK=4 calibrated block-8 speculative drafter (rev 395bae955efe), K-contiguous Metal 4 NAX Split-K dense (SK=2/4/8) + direct-to-register NAX MoE SK=4/SK=2 + fused v_up+rot + 8-split NAX Flash-MLA BF16 decode + NAX Flash-MLA BF16 prefill, BF16 KV, TensorFold native Metal 4 NAX (--context 131072 --parallel 1 --vision --drafter) on one Apple M5 Ultra (512 GB). Engine: TensorFold native, Metal 4 NAX (glm_loop FITQ 2.0 fq2/fq3 + Split-K NAX dense/MoE SK=4/SK=2 + MXFP8 kv_b + fused v_up+rot + 8-split Flash-MLA + DFlash2 Q8 + BF16 KV + vision). Recipe: [github.com/cantkow/glm54-fitq2-2p0bpw-m5-ultra](https://github.com/cantkow/glm54-fitq2-2p0bpw-m5-ultra). Rendered from `stats/glm54-fitq2-2p0bpw-dense3bpw-dflash2-m5-ultra.json` (1 runs); aggregate tok/s, total (a stream).

## 2026-12-31 07:38: run `20261231-073830-logic`

Plan logic, done; served as `GLM-5.4`.

Serving: engine_commit `5b5e1d1763`; binary_sha256 `e2275150586db5607e4426e9e888b508ff1ce947c1c8bbafa76119f12f28adeb`; served_model `{"object": "list", "data": [{"id": "GLM-5.4", "object": "model", "created": 1798702711, "o`; checkpoint `BobClawblaw/GLM-5.4-FITQ2-2.0bpw-dense3bpw (FITQ 2.0 fq2 2.00 bpw uniform routed MoE + fq3`; chip `Apple M5 Ultra; 549755813888; 491520`

### suite

| check | passed |
|---|---:|
| mmlu | 50/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 52.3 | 16384 | 299.9 | 0.0 | 5.73 | - |
| thinking on | 10/10 (100.0%) | 58.2 | 50176 | 661.1 | 1354.3 | 11.35 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 13.1 | 22.0 | 1.68 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 57.2 | 24.8 | 2.31x | 4/4 | 3.67 tok/rnd (69%) |

### checks

| check | result |
|---|---|
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 1354 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 50/57 (87.7%, 57 subj x 1); 0 errors, 0 cut, 41.4 tok/s (214s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 54.7 tok/s (146s) |
| prefill | pass: 4396 tokens 394.9 tok/s (11.133 s), 17517 tokens 340.9 tok/s (51.388 s), 34963 tokens 297.7 tok/s (117.436 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21562 tokens; turn1 12060 tok @ 341.7 tok/s (35.297s), warm cache 0.0% (avg ttft 51.68s), 300.6 s |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 13.1 tok/s |
| speculative | pass: drafted 57.2 vs plain 24.8 tok/s (2.31x); greedy parity 4/4 exact; engine 3.67 tok/rnd, 69% accept, 64.2 ms/rnd |

