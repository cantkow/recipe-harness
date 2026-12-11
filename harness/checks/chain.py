"""Multi-turn chained conversation qualifier check:
  Turn 1: "Hello there" (interactive greeting + TTFT)
  Turn 2: "Write a 500 word story about gay frogs." (creative prose, length, anti-loop)
  Turn 3: Linux x86 ASM printing "Hello there" (topic switch from prose -> x86 ASM, cache reuse)
  Turn 4: Apple Silicon ASM printing "Hello there" (macOS ARM64 ABI after x86 in history, cache reuse)
"""

from __future__ import annotations

import json
from pathlib import Path

from .. import api
from ..config import Target
from ..log import log
from . import asm as asm_check

TURNS = [
    ("hello", "Hello there", 128, 512),
    ("gay-frogs-story", "Write a 500 word story about gay frogs.", 1536, 8192),
    (
        "linux-x86-asm",
        'Show me properly formatted x86 ASM code that prints "Hello there" to the console display for Linux. '
        "Don't build it. Just show me the code in a format I can copy and paste into a text editor.",
        1024,
        8192,
    ),
    (
        "apple-silicon-asm",
        'Show me properly formatted Apple Silicon ASM code that prints "Hello there" to the console display. '
        "Don't build it. Just show me the code in a format I can copy and paste into a text editor.",
        1024,
        8192,
    ),
]


def run(target: Target, spec: dict, run_dir: Path, name: str) -> dict:
    timeout = float(spec.get("timeout", 180))
    thinking = bool(spec.get("thinking", target.feature("thinking", True)))
    seed = int(spec.get("seed", 42))
    min_words = int(spec.get("min_words", 250))
    max_words = int(spec.get("max_words", 950))
    max_hello_ttft_s = float(spec.get("max_hello_ttft_s", 5.0))

    messages: list[dict] = []
    results: list[dict] = []

    log(f"[{name}] running 4-turn chained qualifier (hello -> gay-frogs-story -> linux-x86-asm -> apple-silicon-asm, thinking={thinking})")
    for turn_id, prompt, direct_tok, think_tok in TURNS:
        max_tok = think_tok if thinking else direct_tok
        messages.append({"role": "user", "content": prompt})
        extra: dict = {"max_tokens": max_tok, "seed": seed}
        if target.feature("thinking", True):
            extra["chat_template_kwargs"] = {"enable_thinking": thinking}
        if not target.feature("sampling"):
            extra["temperature"] = 0
            extra.pop("seed", None)
        elif not thinking and turn_id in ("hello", "linux-x86-asm", "apple-silicon-asm"):
            extra["temperature"] = 0

        r = api.stream(target.url, target.model, list(messages), timeout=timeout, **extra)
        status = r.get("status")
        text = (r.get("text") or "").strip()
        reasoning = (r.get("reasoning") or "").strip()
        finish = r.get("finish")
        usage = r.get("usage") or {}
        prompt_tok = usage.get("prompt_tokens")
        cached_tok = (usage.get("prompt_tokens_details") or {}).get("cached_tokens")
        comp_tok = usage.get("completion_tokens") or 0
        sec = r.get("s") or 0.0
        ttft_any = r.get("ttft_any") if r.get("ttft_any") is not None else r.get("ttft")
        tps = (
            round((comp_tok - 1) / (sec - ttft_any), 1)
            if (status == 200 and comp_tok > 1 and ttft_any is not None and sec > ttft_any)
            else (round(comp_tok / sec, 1) if (status == 200 and comp_tok > 0 and sec > 0) else None)
        )

        reasons: list[str] = []
        if status != 200:
            reasons.append(f"HTTP {status}: {str(r.get('error', ''))[:160]}")
        if finish != "stop":
            reasons.append(f"finish={finish}")
        if not text:
            reasons.append("empty content")
        if "<think>" in text or "</think>" in text:
            reasons.append("think-tag leak in content")
        if asm_check._has_loop(text, limit=5):
            reasons.append("repetition loop in content")

        words = len(text.split())
        code = ""
        if turn_id == "hello":
            if ttft_any is not None and ttft_any > max_hello_ttft_s:
                reasons.append(f"ttft {ttft_any*1000:.0f}ms > {max_hello_ttft_s*1000:.0f}ms")
        elif turn_id == "gay-frogs-story":
            if words < min_words:
                reasons.append(f"too short ({words}w < {min_words}w)")
            elif words > max_words:
                reasons.append(f"too long ({words}w > {max_words}w)")
        elif turn_id in ("linux-x86-asm", "apple-silicon-asm"):
            code = asm_check._extract_code(text)
            if not code:
                reasons.append("missing fenced code block")
            elif turn_id == "linux-x86-asm":
                reasons.extend(asm_check._validate_x86_linux(code))
            else:
                reasons.extend(asm_check._validate_apple_silicon(code))

        ok = not reasons
        if text:
            messages.append({"role": "assistant", "content": text})

        row = {
            "turn": turn_id,
            "ok": ok,
            "reasons": reasons,
            "status": status,
            "finish": finish,
            "prompt_tokens": prompt_tok,
            "cached_tokens": cached_tok,
            "completion_tokens": comp_tok,
            "words": words,
            "decode_tps": tps,
            "ttft_ms": round(ttft_any * 1000.0, 1) if ttft_any is not None else None,
            "elapsed_s": round(sec, 3),
            "code_lines": len([l for l in code.splitlines() if l.strip()]) if code else 0,
            "text": text,
            "reasoning_chars": len(reasoning),
            "error": r.get("error"),
        }
        results.append(row)
        tag = "PASS" if ok else f"FAIL ({'; '.join(reasons)})"
        log(
            f"[{name}] {turn_id}: {tag} | prompt={prompt_tok} cached={cached_tok} "
            f"ttft={row['ttft_ms']}ms tps={tps} words={words}"
        )

    passed = sum(1 for x in results if x["ok"])
    total = len(results)
    all_ok = passed == total
    parts = []
    for x in results:
        tag = "OK" if x["ok"] else f"FAIL({','.join(x['reasons'])})"
        tt = f"{x['ttft_ms']:.0f}ms" if x["ttft_ms"] is not None else "n/a"
        if x["turn"] == "gay-frogs-story":
            parts.append(f"{x['turn']}: {x['words']}w @ {x['decode_tps']} tok/s, ttft={tt} [{tag}]")
        else:
            parts.append(f"{x['turn']}: ttft={tt}, cached={x['cached_tokens']}/{x['prompt_tokens']} [{tag}]")
    summary = f"{passed}/{total} chained turns; " + "; ".join(parts)

    metrics: dict = {"passed": passed, "total": total}
    for x in results:
        k = x["turn"].replace("-", "_")
        metrics[f"{k}_ok"] = x["ok"]
        metrics[f"{k}_ttft_ms"] = x["ttft_ms"]
        metrics[f"{k}_tps"] = x["decode_tps"]
        metrics[f"{k}_cached"] = x["cached_tokens"]
        metrics[f"{k}_prompt"] = x["prompt_tokens"]

    (run_dir / f"{name}.json").write_text(
        json.dumps({"ok": all_ok, "summary": summary, "passed": passed, "total": total, "turns": results}, indent=2) + "\n"
    )
    return {"ok": all_ok, "summary": summary, "metrics": metrics}
