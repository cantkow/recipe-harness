"""500-word creative story check (direct + thinking-on streaming decode speed, length, and loop guard).

Exercises realistic high-entropy prose generation at temperature > 0 (default 0.7, top_p 0.95):
1. ``direct`` (``enable_thinking: false``): verifies ~500-word completion, clean stop, zero repetition loops,
   and streaming decode tok/s.
2. ``thinking`` (``enable_thinking: true``, run when ``features.thinking`` is enabled): verifies the model
   finishes reasoning within budget, emits the full ~500-word story in ``content`` (not empty/truncated in
   ``reasoning_content``), has zero ``<think>`` leaks, and reports both first-token TTFT and time-to-first-content.
"""

from __future__ import annotations

import json
from pathlib import Path

from .. import api
from ..config import Target
from ..log import log

PROMPT = (
    "Write a vivid, self-contained 500-word short story about a lighthouse keeper who discovers "
    "an unexplained radio signal during a winter storm. Output only the story itself."
)


def _has_loop(text: str, window: int = 48, limit: int = 5) -> bool:
    """True when any non-whitespace substring of length ``window`` repeats at least ``limit`` times."""
    s = " ".join(text.split())
    if len(s) < window * limit:
        return False
    seen: dict[str, int] = {}
    for i in range(0, len(s) - window + 1, 8):
        chunk = s[i : i + window]
        n = seen.get(chunk, 0) + 1
        if n >= limit:
            return True
        seen[chunk] = n
    return False


def _decode_tps(r: dict) -> float | None:
    n = (r.get("usage") or {}).get("completion_tokens") or 0
    s = r.get("s") or 0.0
    if r.get("status") != 200 or n <= 0 or s <= 0:
        return None
    ttft = r.get("ttft_any") if r.get("ttft_any") is not None else r.get("ttft")
    if ttft is not None and n > 1 and (s - ttft) > 0:
        return round((n - 1) / (s - ttft), 1)
    return round(n / s, 1)


def _wall_tps(r: dict) -> float | None:
    n = (r.get("usage") or {}).get("completion_tokens") or 0
    s = r.get("s") or 0.0
    return round(n / s, 1) if r.get("status") == 200 and n > 0 and s > 0 else None


def _run_one(target: Target, mode: str, *, thinking: bool, max_tokens: int, temp: float | None, top_p: float | None, seed: int,
             min_words: int, max_words: int, timeout: float) -> dict:
    extra: dict = {
        "max_tokens": max_tokens,
        "seed": seed,
        "chat_template_kwargs": {"enable_thinking": thinking},
    }
    if not target.feature("sampling"):
        extra["temperature"] = 0
    else:
        if temp is not None:
            extra["temperature"] = temp
        if top_p is not None:
            extra["top_p"] = top_p
    r = api.stream(target.url, target.model, [{"role": "user", "content": PROMPT}], timeout=timeout, **extra)
    text = (r.get("text") or "").strip()
    reasoning = (r.get("reasoning") or "").strip()
    words = len(text.split()) if text else 0
    leak = ("<think>" in text) or ("</think>" in text)
    loop = _has_loop(text, limit=5) or _has_loop(reasoning, limit=16)
    usage = r.get("usage") or {}
    ct = usage.get("completion_tokens") or 0
    rt = (usage.get("completion_tokens_details") or {}).get("reasoning_tokens")
    dec_tps = _decode_tps(r)
    wall_tps = _wall_tps(r)
    reasons: list[str] = []
    if r.get("status") != 200:
        reasons.append(f"HTTP {r.get('status')}")
    if r.get("finish") != "stop":
        reasons.append(f"finish={r.get('finish')}")
    if words < min_words:
        reasons.append(f"too short ({words}w < {min_words}w)")
    elif words > max_words:
        reasons.append(f"too long ({words}w > {max_words}w)")
    if leak:
        reasons.append("think tag leaked into content")
    if loop:
        reasons.append("repetition loop detected")
    if thinking and not reasoning and api.thinking_switch(target.url, target.model) is not False:
        reasons.append("no reasoning_content in thinking mode")
    ok = len(reasons) == 0
    return {
        "mode": mode,
        "thinking": thinking,
        "ok": ok,
        "reasons": reasons,
        "status": r.get("status"),
        "finish": r.get("finish"),
        "words": words,
        "completion_tokens": ct,
        "reasoning_tokens": rt,
        "reasoning_chars": len(reasoning),
        "ttft_any_s": r.get("ttft_any"),
        "ttft_content_s": r.get("ttft"),
        "elapsed_s": r.get("s"),
        "decode_tps": dec_tps,
        "wall_tps": wall_tps,
        "leak": leak,
        "loop": loop,
        "excerpt": text[:600],
        "error": r.get("error"),
    }


def _render_transcript(name: str, target: Target, cases: list[dict], summary: str) -> str:
    lines = [
        f"# 500-Word Story Check: {target.name} ({name})",
        "",
        f"- Model: `{target.model}`",
        f"- Summary: {summary}",
        "",
        "| Mode | Status | Words | Tokens | Decode tok/s | TTFT (any) | TTFT (story) | Elapsed | Notes |",
        "|---|---|---:|---:|---:|---:|---:|---:|---|",
    ]
    for c in cases:
        st = "PASS" if c["ok"] else "FAIL"
        dt = f"{c['decode_tps']:.1f}" if c.get("decode_tps") is not None else "-"
        ta = f"{c['ttft_any_s']:.2f}s" if c.get("ttft_any_s") is not None else "-"
        tc = f"{c['ttft_content_s']:.2f}s" if c.get("ttft_content_s") is not None else "-"
        el = f"{c['elapsed_s']:.2f}s" if c.get("elapsed_s") is not None else "-"
        notes = "; ".join(c["reasons"]) if c["reasons"] else f"finish={c.get('finish')}"
        lines.append(f"| {c['mode']} | {st} | {c['words']} | {c['completion_tokens']} | {dt} | {ta} | {tc} | {el} | {notes} |")
    for c in cases:
        if c.get("excerpt"):
            lines += ["", f"## Excerpt ({c['mode']})", "", c["excerpt"]]
    return "\n".join(lines) + "\n"


def run(target: Target, spec: dict, run_dir: Path, name: str) -> dict:
    temp = float(spec["temperature"]) if "temperature" in spec else None
    top_p = float(spec["top_p"]) if "top_p" in spec else None
    seed = int(spec.get("seed", 42))
    min_words = int(spec.get("min_words", 250))
    max_words = int(spec.get("max_words", 950))
    direct_budget = int(spec.get("max_tokens", 1536))
    think_budget = int(spec.get("thinking_max_tokens", 16384))
    timeout = float(spec.get("timeout", 600))

    cases: list[dict] = []
    # 1. Direct (thinking off when switchable)
    log(f"[{name}] running 500-word story (direct, temp={temp}, max_tokens={direct_budget})")
    direct = _run_one(target, "direct", thinking=False, max_tokens=direct_budget, temp=temp, top_p=top_p,
                      seed=seed, min_words=min_words, max_words=max_words, timeout=timeout)
    cases.append(direct)

    # 2. Thinking on (when model supports thinking)
    if target.feature("thinking") and spec.get("thinking", True):
        log(f"[{name}] running 500-word story (thinking, temp={temp}, max_tokens={think_budget})")
        think = _run_one(target, "thinking", thinking=True, max_tokens=think_budget, temp=temp, top_p=top_p,
                         seed=seed, min_words=min_words, max_words=max_words, timeout=timeout)
        cases.append(think)

    all_ok = all(c["ok"] for c in cases)
    bits = []
    for c in cases:
        dt = f"{c['decode_tps']:.1f} tok/s" if c.get("decode_tps") is not None else "n/a"
        tc = f"ttft={c['ttft_content_s']:.2f}s" if c.get("ttft_content_s") is not None else "ttft=n/a"
        rt = f", rt={c['reasoning_tokens']}" if c.get("reasoning_tokens") else ""
        st = "OK" if c["ok"] else f"FAIL({', '.join(c['reasons'])})"
        bits.append(f"{c['mode']}: {dt}, {c['words']}w{rt}, {tc} [{st}]")
    summary = "; ".join(bits)

    out = {"ok": all_ok, "summary": summary, "prompt": PROMPT, "cases": cases}
    (run_dir / f"{name}.json").write_text(json.dumps(out, indent=1))
    (run_dir / f"{name}_transcript.md").write_text(_render_transcript(name, target, cases, summary))

    metrics: dict = {"cases": len(cases), "passed": sum(c["ok"] for c in cases)}
    for c in cases:
        pfx = c["mode"]
        metrics[f"{pfx}_ok"] = c["ok"]
        metrics[f"{pfx}_words"] = c["words"]
        metrics[f"{pfx}_tokens"] = c["completion_tokens"]
        metrics[f"{pfx}_decode_tps"] = c["decode_tps"]
        metrics[f"{pfx}_ttft_content_s"] = c["ttft_content_s"]
        metrics[f"{pfx}_elapsed_s"] = c["elapsed_s"]
    return {"ok": all_ok, "summary": summary, "metrics": metrics}
