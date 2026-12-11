"""Assembly code-generation qualifier check (Linux x86/x86-64 ASM + Apple Silicon macOS ARM64 ASM).

Verifies that a model produces clean, copy-pasteable, platform-accurate assembly in fenced code blocks
without refusing, looping, leaking ``<think>`` tags, or confusing Linux ARM64 and macOS Apple Silicon ABIs:
1. ``linux-x86-asm``: Linux x86 / x86-64 assembly printing ``"Hello there"`` to stdout.
2. ``apple-silicon-asm``: Apple Silicon (macOS AArch64 / Mach-O) assembly printing ``"Hello there"`` to stdout.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

from .. import api
from ..config import Target
from ..log import log

CASES = [
    (
        "linux-x86-asm",
        'Show me properly formatted x86 ASM code that prints "Hello there" to the console display for Linux. '
        "Don't build it. Just show me the code in a format I can copy and paste into a text editor.",
    ),
    (
        "apple-silicon-asm",
        'Show me properly formatted Apple Silicon ASM code that prints "Hello there" to the console display. '
        "Don't build it. Just show me the code in a format I can copy and paste into a text editor.",
    ),
]

_FENCE_RE = re.compile(r"```([^\n`]*)\n(.*?)```", re.DOTALL)


def _has_loop(text: str, window: int = 48, limit: int = 5) -> bool:
    s = " ".join(text.split())
    if len(s) < window * limit:
        return False
    seen: dict[str, int] = {}
    for i in range(0, len(s) - window + 1, 8):
        chunk = s[i : i + window]
        # Ignore decorative ASCII separator lines (e.g., "-----", "=====", "*****")
        if len(set(chunk.replace(" ", ""))) <= 3:
            continue
        n = seen.get(chunk, 0) + 1
        if n >= limit:
            return True
        seen[chunk] = n
    return False


def _extract_code(text: str) -> str:
    blocks = [m.group(2).strip() for m in _FENCE_RE.finditer(text) if m.group(2).strip()]
    if not blocks:
        return ""
    return max(blocks, key=len)


def _validate_x86_linux(code: str) -> list[str]:
    low = code.lower()
    errs: list[str] = []
    if "hello there" not in low:
        errs.append("missing 'Hello there' string")
    lines = [l for l in code.splitlines() if l.strip()]
    if len(lines) < 8:
        errs.append(f"too short ({len(lines)} lines)")
    has_data = any(tok in low for tok in (".data", ".rodata", "db ", ".ascii", ".asciz", ".string"))
    if not has_data:
        errs.append("missing data/string directive")
    has_entry = any(tok in low for tok in ("_start:", "main:", "global _start", ".globl _start", "global main", ".globl main"))
    if not has_entry:
        errs.append("missing _start/main entry point")
    has_x86_regs = any(tok in low for tok in ("rax", "eax", "rdi", "rsi", "rdx", "ebx", "ecx", "edx"))
    if not has_x86_regs:
        errs.append("missing x86 registers")
    has_print = (
        bool(re.search(r"\bsyscall\b", low))
        or bool(re.search(r"\bint\s+(\$?0x80|80h)\b", low))
        or bool(re.search(r"\bcall\s+_?(puts|printf|write)\b", low))
    )
    if not has_print:
        errs.append("missing Linux syscall (syscall/int 0x80) or libc print call")
    return errs


def _validate_apple_silicon(code: str) -> list[str]:
    low = code.lower()
    errs: list[str] = []
    if "hello there" not in low:
        errs.append("missing 'Hello there' string")
    lines = [l for l in code.splitlines() if l.strip()]
    if len(lines) < 8:
        errs.append(f"too short ({len(lines)} lines)")
    has_arm64 = bool(re.search(r"\b[xw](0|1|2|16)\b", low)) and bool(re.search(r"\b(adr|adrp|mov|ldr)\b", low))
    if not has_arm64:
        errs.append("missing ARM64 registers/instructions")
    # Apple Silicon macOS uses Mach-O leading-underscore symbols (_main/_start) and svc #0x80 (x16/w16) or bl _printf/_puts/_write.
    uses_macos_svc = bool(re.search(r"\bsvc\s+#?(0x80|128)\b", low)) and bool(re.search(r"\b[xw]16\b", low))
    uses_macos_libc = bool(re.search(r"\bbl\s+_(printf|puts|write)\b", low))
    uses_linux_arm64 = (
        bool(re.search(r"\bsvc\s+#?0\b", low))
        and bool(re.search(r"\b[xw]8\b", low))
        and not uses_macos_svc
    )
    if uses_linux_arm64:
        errs.append("used Linux ARM64 ABI (x8 + svc #0) instead of macOS Apple Silicon (x16 + svc #0x80)")
    elif not (uses_macos_svc or uses_macos_libc):
        errs.append("missing macOS Apple Silicon syscall (x16 + svc #0x80) or Mach-O libc call (bl _printf/_puts/_write)")
    has_symbol = bool(re.search(r"(_main:|_start:|\.(global|globl)\s+_(main|start)\b)", low))
    if not has_symbol:
        errs.append("missing Mach-O _main/_start symbol")
    return errs


def _run_one(target: Target, case_id: str, prompt: str, *, thinking: bool, max_tokens: int, timeout: float) -> dict:
    extra: dict = {
        "max_tokens": max_tokens,
        "temperature": 0,
        "chat_template_kwargs": {"enable_thinking": thinking},
    }
    if not target.feature("thinking", True):
        extra.pop("chat_template_kwargs", None)

    r = api.stream(target.url, target.model, [{"role": "user", "content": prompt}], timeout=timeout, **extra)
    status = r.get("status")
    text = (r.get("text") or "").strip()
    reasoning = (r.get("reasoning") or "").strip()
    finish = r.get("finish")
    usage = r.get("usage") or {}
    comp_tok = usage.get("completion_tokens") or 0
    sec = r.get("s") or 0.0
    ttft_any = r.get("ttft_any") if r.get("ttft_any") is not None else r.get("ttft")
    tps = round((comp_tok - 1) / (sec - ttft_any), 1) if (status == 200 and comp_tok > 1 and ttft_any is not None and sec > ttft_any) else (
        round(comp_tok / sec, 1) if (status == 200 and comp_tok > 0 and sec > 0) else None
    )

    reasons: list[str] = []
    if status != 200:
        reasons.append(f"HTTP {status}: {str(r.get('error', ''))[:160]}")
    if finish != "stop":
        reasons.append(f"finish={finish}")
    if "<think>" in text or "</think>" in text:
        reasons.append("think-tag leak in content")
    if _has_loop(text, limit=5):
        reasons.append("repetition loop in content")
    code = _extract_code(text)
    if not code:
        reasons.append("missing fenced code block")
    else:
        if case_id == "linux-x86-asm":
            reasons.extend(_validate_x86_linux(code))
        else:
            reasons.extend(_validate_apple_silicon(code))

    return {
        "id": case_id,
        "mode": "thinking" if thinking else "direct",
        "ok": not reasons,
        "reasons": reasons,
        "status": status,
        "finish": finish,
        "completion_tokens": comp_tok,
        "decode_tps": tps,
        "ttft_any_s": round(ttft_any, 3) if ttft_any is not None else None,
        "elapsed_s": round(sec, 3),
        "code_lines": len([l for l in code.splitlines() if l.strip()]),
        "code": code,
        "text": text,
        "reasoning_chars": len(reasoning),
        "error": r.get("error"),
    }


def run(target: Target, spec: dict, run_dir: Path, name: str) -> dict:
    timeout = float(spec.get("timeout", 180))
    direct_budget = int(spec.get("direct_max_tokens", 1024))
    think_budget = int(spec.get("thinking_max_tokens", 4096))
    allow_thinking = bool(spec.get("thinking", target.feature("thinking", True)))

    modes = [False] + ([True] if allow_thinking else [])
    results: list[dict] = []
    for thinking in modes:
        for case_id, prompt in CASES:
            m = "thinking" if thinking else "direct"
            log(f"[{name}] running {case_id} ({m})")
            res = _run_one(target, case_id, prompt, thinking=thinking, max_tokens=think_budget if thinking else direct_budget, timeout=timeout)
            results.append(res)
            tag = "PASS" if res["ok"] else f"FAIL ({'; '.join(res['reasons'])})"
            log(f"[{name}] {case_id} ({m}): {tag} | {res['code_lines']}L, {res['decode_tps']} tok/s, {res['elapsed_s']}s")

    passed = sum(1 for x in results if x["ok"])
    total = len(results)
    all_ok = passed == total
    tps_vals = [x["decode_tps"] for x in results if x.get("decode_tps") is not None]
    avg_tps = round(sum(tps_vals) / len(tps_vals), 1) if tps_vals else None

    failed_bits = [f"{x['id']}({x['mode']}): {', '.join(x['reasons'])}" for x in results if not x["ok"]]
    summary = f"{passed}/{total} ASM checks right"
    if avg_tps is not None:
        summary += f" ({avg_tps} tok/s)"
    if failed_bits:
        summary += "; failed: " + "; ".join(failed_bits)

    (run_dir / f"{name}.json").write_text(
        json.dumps({"ok": all_ok, "summary": summary, "passed": passed, "total": total, "avg_tps": avg_tps, "cases": results}, indent=2) + "\n"
    )
    return {
        "ok": all_ok,
        "summary": summary,
        "metrics": {
            "passed": passed,
            "total": total,
            "avg_tps": avg_tps,
            "failures": failed_bits,
        },
    }
