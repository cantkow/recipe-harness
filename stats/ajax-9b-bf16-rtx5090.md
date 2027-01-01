# Ajax-9B (Official Weights BF16 + PEFT LoRA + MTP) on 1x NVIDIA RTX 5090 (32 GB), Ubuntu 24.04

Target `ajax-9b-bf16-rtx5090`: pewdsiepie/Ajax-9B (Official Weights BF16 rev 9a1334a670f8 + runtime PEFT LoRA ajax-adapter r=32 scale=2.0 + MTP + vision, 65,536 context, 2 streams) on TensorFold native CUDA sm_120 (RTX 5090). Engine: TensorFold native, CUDA sm_120 (qwen3_5 BF16 + runtime PEFT LoRA + MTP + vision). Weights: BF16 + PEFT LoRA (Official), 9B params, 18.2 GiB weights, 18.4 GiB disk (18.06 GiB BF16 base+vision+MTP + 0.16 GiB packed BF16 ajax-adapter (0.32 GiB F32 on disk)). Rendered from `stats/ajax-9b-bf16-rtx5090.json` (4 runs); aggregate tok/s, total (a stream).

## 2027-01-01 14:50: run `20270101-145053-speed`

Plan speed, done; served as `Ajax-9B`.

Serving: engine_commit `c8fd9f93fd`; served_model `{"object": "list", "data": [{"id": "Ajax-9B", "object": "model", "created": 1798815053, "o`; suite_commit `9d39dccadad6`

### ruler-fresh

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 71.6 (71.6) | 85.2 (85.2) | 83.3 (83.3) | 90.6 (90.6) | 0.04-0.05 s |
| 2 | 137.5 (68.7) | 170.9 (85.5) | 159.9 (80.0) | 198.5 (99.2) | 0.06-0.07 s |

### ruler-after

| streams | prose total (a stream) | code total (a stream) | structured total (a stream) | list total (a stream) | first token |
|---:|---:|---:|---:|---:|---:|
| 1 | 71.5 (71.5) | 84.6 (84.6) | 83.8 (83.8) | 90.4 (90.4) | 0.04-0.05 s |

### checks

| check | result |
|---|---|
| memory-idle | measured: gpu: 25208 MiB, 32607 MiB |
| turns | pass: resumed == again: True; cold (padded): True; cached 4096 of 5567; ttft resumed 0.488s, cold 0.486s |
| memory-busy | measured: gpu: 25222 MiB, 32607 MiB |

## 2027-01-01 11:21: run `20270101-112129-tools`

Plan tools, done; served as `Ajax-9B`.

Serving: engine_commit `826e33c1ab`; served_model `{"object": "list", "data": [{"id": "Ajax-9B", "object": "model", "created": 1798802489, "o`

### checks

| check | result |
|---|---|
| tools | pass: 5/5 tool cases right |

## 2027-01-01 11:19: run `20270101-111943-structured`

Plan structured, done; served as `Ajax-9B`.

Serving: engine_commit `826e33c1ab`; served_model `{"object": "list", "data": [{"id": "Ajax-9B", "object": "model", "created": 1798802383, "o`

### checks

| check | result |
|---|---|
| structured | pass: 18/18 obey, drafted == plain 12/12; a bad regex -> 400 |
| tools | pass: 5/5 tool cases right |

## 2027-01-01 11:02: run `20270101-110240-logic`

Plan logic, done; served as `Ajax-9B`.

Serving: engine_commit `826e33c1ab`; served_model `{"object": "list", "data": [{"id": "Ajax-9B", "object": "model", "created": 1798801360, "o`

### suite

| check | passed |
|---|---:|
| mmlu | 45/57 |
| gsm8k | 49/50 |

### logic

| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |
|---|---:|---:|---:|---:|---:|---:|---|
| thinking off | 9/10 (90.0%) | 85.9 | 16384 | 1256.0 | 0.0 | 14.63 | river-capacity |
| thinking on | 7/10 (70.0%) | 205.3 | 50176 | 17994.9 | 45811.3 | 87.67 | river-capacity, adversarial-pigeonhole, modular-crt |

### vision

| score | tok/s | avg tok | avg s | missed |
|---:|---:|---:|---:|---|
| 4/6 (66.7%) | 74.5 | 79.5 | 1.07 | ocr-code, multi-image-compare |

### speculative

| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |
|---:|---:|---:|---|---|
| 81.5 | 34.2 | 2.38x | 4/4 |  |

### checks

| check | result |
|---|---|
| logic-off | FAIL: logic (thinking off): 9/10 right (missed: river-capacity); 0 errors, 0 cut at 16384 tok |
| logic-thinking | FAIL: logic (thinking on): 7/10 right (missed: river-capacity, adversarial-pigeonhole, modular-crt); 0 errors, 3 cut at 50176 tok, 10/10 reasoned (avg 45811 chars), 0 leaks |
| mmlu | measured: mmlu (thinking off): 45/57 (78.9%, 57 subj x 1); 0 errors, 5 cut, 70.5 tok/s (137s) |
| gsm8k | measured: gsm8k (thinking off): 49/50 (98.0%); 0 errors, 0 cut, 86.5 tok/s (111s) |
| prefill | pass: 4420 tokens 2950.6 tok/s (1.498 s), 17537 tokens 2991.1 tok/s (5.863 s), 34961 tokens 3012.8 tok/s (11.604 s) |
| agentic-hermes | pass: right; 6 replies, 4/4 trail modules read, 0 repeat reads, longest identical run 1, peak prompt 23721 tokens; turn1 13157 tok @ 3004.6 tok/s (4.379s), warm cache 79.7% (avg ttft 1.3s), 13.4 s |
| structured | FAIL: 0/18 obey, drafted == plain 12/12; a bad regex -> 400; failed json_object/greedy, json_object/sampled, json_object/thinking, json_schema/greedy, json_schema/sampled, json_schema/thinking, guided_json/greedy, guided_json/sampled, guided_json/thinking, regex/greedy, regex/sampled, regex/thinking, choice/greedy, choice/sampled, choice/thinking, grammar/greedy, grammar/sampled, grammar/thinking |
| tools | FAIL: 1/5 tool cases right; failed required (400 {"error": {"message": "tool_choice \"required\" or a named function on backend 'cuda': libtfgrammar.so is required for structured output and required tool calls (HTTP 400 when missing); restore the ma); named (400 {"error": {"message": "tool_choice \"required\" or a named function on backend 'cuda': libtfgrammar.so is required for structured output and required tool calls (HTTP 400 when missing); restore the ma); named/thinking (400 {"error": {"message": "tool_choice \"required\" or a named function on backend 'cuda': libtfgrammar.so is required for structured output and required tool calls (HTTP 400 when missing); restore the ma); named/stream (400 {"error": {"message": "tool_choice \"required\" or a named function on backend 'cuda': libtfgrammar.so is required for structured output and required tool calls (HTTP 400 when missing); restore the ma) |
| vision | FAIL: vision: 4/6 right (missed: ocr-code, multi-image-compare); 0 errors, 0 cut, 74.5 tok/s |
| speculative | pass: drafted 81.5 vs plain 34.2 tok/s (2.38x); greedy parity 4/4 exact |

