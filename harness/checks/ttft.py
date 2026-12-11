"""Short-prompt interactive TTFT check ("Hello there") — cold, warm, and thinking modes.

Measures true streaming time-to-first-token on a minimal interactive greeting ("Hello there") to catch
short-prompt prefill stalls, prompt-cache snapshot overhead, and queue latency:
1. ``cold-direct``: unique-nonce system message + "Hello there" (``enable_thinking: false``) so every run
   measures genuine uncached short-prompt TTFT even on a warm server.
2. ``hello-direct`` + ``warm-direct``: bare "Hello there" run twice (``enable_thinking: false``) to measure
   default greeting TTFT and warm-cache repeat TTFT.
3. ``hello-thinking`` (when ``features.thinking`` is enabled): bare "Hello there" (``enable_thinking: true``),
   recording both ``ttft_any`` (first reasoning or content token) and ``ttft_content`` (first visible reply token).
"""

from __future__ import annotations

import json
import time
from pathlib import Path

from .. import api
from ..config import Target
from ..log import log

PROMPT = "Hello there"


def _run_case(
    target: Target,
    case: str,
    msgs: list[dict],
    *,
    thinking: bool,
    max_tokens: int,
    timeout: float,
) -> dict:
    extra: dict = {
        "max_tokens": max_tokens,
        "temperature": 0,
        "chat_template_kwargs": {"enable_thinking": thinking},
    }
    if not target.feature("thinking", True):
        extra.pop("chat_template_kwargs", None)

    r = api.stream(target.url, target.model, msgs, timeout=timeout, **extra)
    status = r.get("status")
    text = (r.get("text") or "").strip()
    reasoning = (r.get("reasoning") or "").strip()
    usage = r.get("usage") or {}
    prompt_tok = usage.get("prompt_tokens")
    cached_tok = (usage.get("prompt_tokens_details") or {}).get("cached_tokens")
    comp_tok = usage.get("completion_tokens") or 0
    ttft_any = r.get("ttft_any") if r.get("ttft_any") is not None else r.get("ttft")
    ttft_content = r.get("ttft")
    elapsed = r.get("s")

    reasons: list[str] = []
    if status != 200:
        reasons.append(f"HTTP {status}: {str(r.get('error', ''))[:160]}")
    if not text and not (thinking and reasoning):
        reasons.append("empty reply")
    if ttft_any is None:
        reasons.append("no streamed token")

    return {
        "case": case,
        "thinking": thinking,
        "ok": not reasons,
        "reasons": reasons,
        "status": status,
        "finish": r.get("finish"),
        "prompt_tokens": prompt_tok,
        "cached_tokens": cached_tok,
        "completion_tokens": comp_tok,
        "ttft_any_s": round(ttft_any, 4) if ttft_any is not None else None,
        "ttft_any_ms": round(ttft_any * 1000.0, 1) if ttft_any is not None else None,
        "ttft_content_s": round(ttft_content, 4) if ttft_content is not None else None,
        "ttft_content_ms": round(ttft_content * 1000.0, 1) if ttft_content is not None else None,
        "elapsed_s": round(elapsed, 4) if elapsed is not None else None,
        "reply_preview": text[:160],
        "reasoning_preview": reasoning[:160],
        "error": r.get("error"),
    }


def run(target: Target, spec: dict, run_dir: Path, name: str) -> dict:
    timeout = float(spec.get("timeout", 60))
    max_ttft_s = float(spec.get("max_ttft_s", 5.0))
    direct_max_tokens = int(spec.get("direct_max_tokens", 32))
    thinking_max_tokens = int(spec.get("thinking_max_tokens", 512))
    allow_thinking = bool(spec.get("thinking", target.feature("thinking", True)))
    nonce = f"{int(time.time() * 1000)}"

    cases: list[dict] = []

    log(f"[{name}] running short-prompt TTFT check ('{PROMPT}', cold/warm/thinking)")
    cases.append(
        _run_case(
            target,
            "cold-direct",
            [{"role": "system", "content": f"Session {nonce}."}, {"role": "user", "content": PROMPT}],
            thinking=False,
            max_tokens=direct_max_tokens,
            timeout=timeout,
        )
    )
    cases.append(
        _run_case(
            target,
            "hello-direct",
            [{"role": "user", "content": PROMPT}],
            thinking=False,
            max_tokens=direct_max_tokens,
            timeout=timeout,
        )
    )
    cases.append(
        _run_case(
            target,
            "warm-direct",
            [{"role": "user", "content": PROMPT}],
            thinking=False,
            max_tokens=direct_max_tokens,
            timeout=timeout,
        )
    )
    if allow_thinking:
        cases.append(
            _run_case(
                target,
                "hello-thinking",
                [{"role": "user", "content": PROMPT}],
                thinking=True,
                max_tokens=thinking_max_tokens,
                timeout=timeout,
            )
        )

    for c in cases:
        if c["case"] in ("cold-direct", "hello-direct", "warm-direct") and c["ttft_any_s"] is not None:
            if c["ttft_any_s"] > max_ttft_s:
                c["ok"] = False
                c["reasons"].append(f"ttft {c['ttft_any_ms']}ms > {max_ttft_s * 1000:.0f}ms")

    passed = sum(1 for c in cases if c["ok"])
    all_ok = passed == len(cases)

    parts = []
    for c in cases:
        tag = "OK" if c["ok"] else f"FAIL ({'; '.join(c['reasons'])})"
        t_any = f"{c['ttft_any_ms']:.0f}ms" if c["ttft_any_ms"] is not None else "n/a"
        if c["thinking"] and c["ttft_content_ms"] is not None:
            parts.append(f"{c['case']}: {t_any} (content {c['ttft_content_ms']:.0f}ms) [{tag}]")
        else:
            parts.append(f"{c['case']}: {t_any} (cached={c['cached_tokens']}/{c['prompt_tokens']}) [{tag}]")
    summary = "; ".join(parts)

    metrics: dict = {"cases": len(cases), "passed": passed}
    for c in cases:
        k = c["case"].replace("-", "_")
        metrics[f"{k}_ok"] = c["ok"]
        metrics[f"{k}_ttft_ms"] = c["ttft_any_ms"]
        metrics[f"{k}_ttft_content_ms"] = c["ttft_content_ms"]
        metrics[f"{k}_prompt_tokens"] = c["prompt_tokens"]
        metrics[f"{k}_cached_tokens"] = c["cached_tokens"]

    (run_dir / f"{name}.json").write_text(
        json.dumps({"ok": all_ok, "summary": summary, "prompt": PROMPT, "cases": cases}, indent=2) + "\n"
    )
    log(f"[{name}] {summary}")
    return {"ok": all_ok, "summary": summary, "metrics": metrics}
