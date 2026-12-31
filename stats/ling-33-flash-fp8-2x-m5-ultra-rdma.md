# Ling-3.3-flash Official Weights (FP8) on 2x Apple M5 Ultra (512 GB unified, TB5 RDMA), macOS

Target `ling-33-flash-fp8-2x-m5-ultra-rdma`: inclusionAI/Ling-3.3-flash Official Weights (verbatim lossless FP8 E4M3 128x128 block, revision dc830a57e4d0, 564.5B total / 25B active, 72L hybrid 63 KDA + 9 MLA with BailingCSAIndexer and absorbed w_kc/w_vc, 512E top-8 MoE with SwiGLU limit=10 on L64..L71, 100% RAM-resident EP=2 parallel FP8 MoE over 80 Gbps Thunderbolt 5 RDMA, Metal 4 NAX prefill, lossless BF16 backbones, Qwen3-VL vision tower, native 1M context), TensorFold native Metal (--context 1048576 --parallel 1 --vision --speed-up) on 2x Apple M5 Ultra (512 GB unified each, macOS). Engine: TensorFold native, Metal (Ling-3.3 FP8 + Metal 4 NAX + BailingCSAIndexer + 2-node TB5 RDMA EP=2 + vision). Weights: FP8 (Official), 564.5B params, 527.8 GiB weights, 527.8 GiB disk. Rendered from `stats/ling-33-flash-fp8-2x-m5-ultra-rdma.json` (1 runs); aggregate tok/s, total (a stream).

## 2026-12-25 18:16: run `20261225-181615-quick`

Plan quick, done; served as `Ling-3.3-flash`.

Serving: engine_commit `ce06363c13`; binary_sha256 `83d2ef5698a387e89b5ecc21a191fbd50ad5bc44398d54192b4d60ec95222d69`; served_model `{"object": "list", "data": [{"id": "Ling-3.3-flash", "object": "model", "created": 1798222`; checkpoint `inclusionAI/Ling-3.3-flash@dc830a57e4d00d675978946b7a48f33115a6af6c (official lossless FP8`; chip `Apple M5 Ultra; 549755813888; 471040`

### suite

| check | passed |
|---|---:|
| mmlu | 51/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 10/10 (100.0%) | 9.0 | 16384 | 953.5 | 0.0 | 105.69 | - |
| thinking on | 10/10 (100.0%) | 9.5 | 50176 | 1312.1 | 3250.5 | 138.16 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 6.9 | 55.8 | 8.06 | - |

### checks

| check | result |
|---|---|
| memory-idle | measured: rank0: System-wide memory free percentage: 37%; total = 0.00M  used ; rank1: System-wide memory free percentage: 46%; total = 1024.00M  us |
| ttft-hello | pass: cold-direct: 780ms (cached=0/40) [OK]; hello-direct: 529ms (cached=0/23) [OK]; warm-direct: 671ms (cached=0/23) [OK]; hello-thinking: 572ms (content 4934ms) [OK] |
| logic-off | pass: logic (thinking off): 10/10 right; 0 errors, 0 cut at 16384 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 3250 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 51/57 (89.5%, 57 subj x 1); 0 errors, 1 cut, 8.7 tok/s (1923s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 8.4 tok/s (1421s) |
| prefill | pass: 4142 tokens 192.4 tok/s (21.525 s), 8237 tokens 192.2 tok/s (42.853 s), 16431 tokens 192.3 tok/s (85.446 s), 32814 tokens 191.0 tok/s (171.798 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 24047 tokens; turn1 13198 tok @ 182.1 tok/s (72.477s), warm cache 88.4% (avg ttft 13.2s), 148.9 s |
| story | pass: direct: 8.2 tok/s, 655w, ttft=1.07s [OK]; thinking: 9.3 tok/s, 563w, rt=189, ttft=24.08s [OK] |
| chain | FAIL: 3/4 chained turns; hello: ttft=4235ms, cached=0/22 [OK]; gay-frogs-story: 507w @ 14.1 tok/s, ttft=1139ms [OK]; linux-x86-asm: ttft=9044ms, cached=0/857 [OK]; baker-fisherman-breakup: ttft=4941ms, cached=850/1294 [FAIL(finish=length,empty content,expected 4 sentences, got 0,baking puns in only 0/0 sentences,fishing puns in only 0/0 sentences)] |
| structured | pass: 18/18 obey; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 6.9 tok/s |
| sampling | pass: 9/9 seeded replies equal on repeat; 0 errors |
| turns | measured: resumed == again: True; cold (padded) not compared: 5579 prompt tokens (cached 0) against 5578; cached 5565 of 5578; ttft resumed 0.531s, cold 29.775s |

