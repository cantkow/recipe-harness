# Qwen4-35B-A3B-Unfiltered EXL3 4bpw + DFlash2 on 1x NVIDIA RTX 5090 (32 GB)

Target `qwen4-unfiltered-exl3-4bpw-5090`: Qwen4-35B-A3B-Unfiltered EXL3 4.00 bpw (mul1 routed experts, 2D biprojected norm-preserving abliteration L11..L39 on tone-big policy kit, fresh 65K Hessians, 4-domain KL 0.06392, 100% retained CSAM veto off/high@512, 13/13 word probes & 0/6 crude refusals via bundled 5-profile CJK-safe decode router, verbatim BF16 backbone/vision/MTP, FP8 PLE) + RadixArk DFlash2 block-8 drafter + vision, TensorFold native CUDA on one RTX 5090 (bf16 KV, 262k, 1 stream, chunk=1024, vision). Engine: TensorFold native, CUDA. Recipe: [github.com/BobClawblaw/qwen4-35b-unfiltered-exl3-5090](https://github.com/BobClawblaw/qwen4-35b-unfiltered-exl3-5090). Rendered from `stats/qwen4-unfiltered-exl3-4bpw-5090.json` (1 runs); aggregate tok/s, total (a stream).

## 2026-12-12 00:12: run `20261212-001226-quick`

Plan quick, done; served as `Qwen4-35B-A3B-Unfiltered-EXL3-4bpw`.

Serving: recipe_commit `e0af5f9`; engine_commit `4b8aae643`; served_model `{"object": "list", "data": [{"id": "Qwen4-35B-A3B-Unfiltered-EXL3-4bpw", "object": "model"`

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 186.8 | 4096 | 456.9 | 0.0 | 2.45 | river-capacity |
| thinking on | 10/10 (100.0%) | 453.0 | 50176 | 534.1 | 669.9 | 1.18 | - |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 6/6 (100.0%) | 253.0 | 46.3 | 0.18 | - |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 377.1 | 176.2 | 2.14x | 4/4 | 3.12 tok/rnd (35%) |

### checks

| check | result |
|---|---|
| memory-idle | measured: gpu: 24748 MiB, 32607 MiB |
| ttft-hello | pass: cold-direct: 190ms (cached=0/46) [OK]; hello-direct: 15ms (cached=0/25) [OK]; warm-direct: 14ms (cached=0/25) [OK]; hello-thinking: 33ms (content 458ms) [OK] |
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: river-capacity); 0 errors, 0 cut at 4096 tok |
| logic-thinking | pass: logic (thinking on): 10/10 right; 0 errors, 0 cut at 50176 tok, 10/10 reasoned (avg 669 chars), 0 leaks |
| prefill | pass: 4409 tokens 11218.8 tok/s (0.393 s), 8770 tokens 12334.7 tok/s (0.711 s), 17513 tokens 12563.1 tok/s (1.394 s), 34963 tokens 12402.6 tok/s (2.819 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 23490 tokens; turn1 13038 tok @ 10372.3 tok/s (1.257s), warm cache 0.0% (avg ttft 1.56s), 9.8 s |
| story | pass: direct: 192.2 tok/s, 494w, ttft=0.02s [OK]; thinking: 238.2 tok/s, 570w, rt=826, ttft=3.35s [OK] |
| asm | pass: 4/4 ASM checks right (354.4 tok/s) |
| chain | pass: 4/4 chained turns; hello: ttft=15ms, cached=0/24 [OK]; gay-frogs-story: 512w @ 233.9 tok/s, ttft=27ms [OK]; linux-x86-asm: ttft=71ms, cached=0/792 [OK]; baker-fisherman-breakup: ttft=142ms, cached=0/1636 [OK] |
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |
| vision | pass: vision: 6/6 right; 0 errors, 0 cut, 253.0 tok/s |
| speculative | pass: drafted 377.1 vs plain 176.2 tok/s (2.14x); greedy parity 4/4 exact; engine 3.12 tok/rnd, 35% accept, 8.3 ms/rnd |
| sampling | pass: 9/9 seeded replies equal on repeat and undrafted; 0 errors |

