# GLM-5.4 EXL3 (4.00 bpw, 1M Q8 KV) on 1x Apple M5 Ultra (512 GB unified), macOS

Target `glm54-exl3-4p00bpw-m5-ultra`: zai-org/GLM-5.4 EXL3 4.00 bpw (from official BF16, mul1 codebook, 356.97 GiB on disk, 156 shards, 4.0 bpw routed experts + 4.0 bpw dense + 6.0 bpw lm_head + 4.0 bpw MTP Layer 78 + verbatim BF16 vision/kv_a/kv_b, WHT-32 Q8 1M MLA KV + Q8 indexer KV, 362.2 GiB wired, ~426 GiB total footprint on 1x 512 GB Mac), TensorFold native Metal 4 NAX (--context 1048576 --parallel 1 --vision, TF_GLM_LOOP_KV_MODE=q8) on one Apple M5 Ultra. Engine: TensorFold native, Metal 4 NAX (glm_loop EXL3 mul1 + MTP Layer 78 + Q8 1M KV + vision/video). Weights: EXL3 4.00bpw, 754B params, 357.0 GiB weights, 357.0 GiB disk (356.97 GiB weights (362.2 GiB wired at idle)). Rendered from `stats/glm54-exl3-4p00bpw-m5-ultra.json` (1 runs); aggregate tok/s, total (a stream).

## 2026-12-25 14:43: run `20261225-144355-quick`

Plan quick, done; served as `GLM-5.4`.

Serving: engine_commit `f62bc7fe5f`; binary_sha256 `3d4e001bfc26df368abcfea46a5ccf9b890ebe3fcc42d0d641c41c5aa9bbcb0c`; served_model `{"object": "list", "data": [{"id": "GLM-5.4", "object": "model", "created": 1798209836, "o`; checkpoint `GLM-5.4-EXL3-4.00bpw-mixed (mul1, 4.0 bpw routed/dense/MTP, 6.0 bpw lm_head, from zai-org/`; chip `Apple M5 Ultra; 549755813888; 471040`

### suite

| check | passed |
|---|---:|
| mmlu | 49/57 |
| gsm8k | 50/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 22.2 | 16384 | 717.0 | 0.0 | 32.29 | - |
| thinking on | 9/10 (90.0%) | 29.5 | 50176 | 5589.4 | 9271.1 | 189.43 | scheduling-csp |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 8.9 | 25.5 | 2.85 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 22.6 | 13.0 | 1.74x | 4/4 | 3.11 tok/rnd (68%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: mac: System-wide memory free percentage: 24%; total = 0.00M  used |
| ttft-hello | FAIL: cold-direct: 6455ms (cached=0/27) [FAIL (ttft 6455.0ms > 5000ms)]; hello-direct: 514ms (cached=8/15) [OK]; warm-direct: 317ms (cached=14/15) [OK]; hello-thinking: 313ms (content 8834ms) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | FAIL: logic (thinking on): 9/10 right (missed: scheduling-csp); 0 errors, 1 cut at 50176 tok, 10/10 reasoned (avg 9271 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 49/57 (86.0%, 57 subj x 1); 0 errors, 0 cut, 17.4 tok/s (425s) |
| gsm8k | measured: gsm8k (thinking off): 50/50 (100.0%); 0 errors, 0 cut, 22.1 tok/s (407s) |
| prefill | pass: 4365 tokens 163.3 tok/s (26.73 s), 8797 tokens 151.0 tok/s (58.257 s), 17535 tokens 142.5 tok/s (123.042 s), 35074 tokens 133.2 tok/s (263.319 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 21353 tokens; turn1 11920 tok @ 139.9 tok/s (85.222s), warm cache 88.8% (avg ttft 15.57s), 173.6 s |
| story | pass: direct: 15.6 tok/s, 547w, ttft=0.91s [OK]; thinking: 18.4 tok/s, 514w, rt=3433, ttft=198.38s [OK] |
| chain | pass: 4/4 chained turns; hello: ttft=501ms, cached=9/14 [OK]; gay-frogs-story: 518w @ 18.7 tok/s, ttft=1003ms [OK]; linux-x86-asm: ttft=3795ms, cached=92/836 [OK]; baker-fisherman-breakup: ttft=2034ms, cached=835/1094 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 8.9 tok/s |
| speculative | pass: drafted 22.6 vs plain 13.0 tok/s (1.74x); greedy parity 4/4 exact; engine 3.11 tok/rnd, 68% accept, 137.7 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 4746 prompt tokens (cached 4651) against 4745; cached 4735 of 4745; ttft resumed 0.763s, cold 1.542s |

