"""Built-in speculative decoding measurement check (drafted vs undrafted speed + bit-for-bit greedy parity).

Runs four deterministic 256-token greedy prompts (prose, code, structured JSON, numbered list) via
streaming ``/v1/chat/completions`` twice each:
1. Default (drafted, using the server's active MTP / DFlash / assistant drafter), and
2. Undrafted (``"draft": false``).

Measures pure decode throughput (``(tokens - 1) / (s - ttft)``), wall tok/s, TTFT, exact speedup
multiplier (``drafted_tps / plain_tps``), and bit-for-bit greedy parity (SHA-256 text equality).
When ``commands.server_log`` is configured on the target, also parses TensorFold's native round
counters (``tokens_a_round``, ``drafts_a_round``, ``accept_rate``, ``ms_a_round``).
"""

from __future__ import annotations

import hashlib
import json
import time
from pathlib import Path

from .. import api
from ..config import Target
from ..log import log
from . import engine

DEFAULT_MAX_TOKENS = 256

SPEC_PROMPTS: list[tuple[str, str]] = [
    (
        "prose",
        "Write a clear, detailed essay explaining how deep-sea hydrothermal vents support ecosystems without sunlight.",
    ),
    (
        "code",
        "Write a complete, well-commented Python implementation of a Red-Black Tree with insert, search, and in-order traversal.",
    ),
    (
        "structured",
        "Generate a valid JSON array of 10 fictional spacecraft, each with fields id, name, propulsion, mass_tons, crew_capacity, and mission_status.",
    ),
    (
        "list",
        "List 25 important milestones in computing history from 1936 to 2025, numbered 1 to 25, with one concise sentence per milestone.",
    ),
]


def _decode_tps(r: dict) -> float | None:
    """Pure decode tok/s after first token, falling back to wall tok/s if ttft is unavailable."""
    n = (r.get("usage") or {}).get("completion_tokens") or 0
    s = r.get("s") or 0.0
    if r.get("status") != 200 or n <= 0 or s <= 0:
        return None
    ttft = r.get("ttft")
    if ttft is not None and n > 1 and (s - ttft) > 0:
        return round((n - 1) / (s - ttft), 1)
    return round(n / s, 1)


def _wall_tps(r: dict) -> float | None:
    n = (r.get("usage") or {}).get("completion_tokens") or 0
    s = r.get("s") or 0.0
    return round(n / s, 1) if r.get("status") == 200 and n > 0 and s > 0 else None


def _sha12(text: str) -> str:
    return hashlib.sha256((text or "").encode("utf-8")).hexdigest()[:12]


def _first_diff(a: str, b: str) -> int | None:
    for i, (ca, cb) in enumerate(zip(a, b)):
        if ca != cb:
            return i
    return None if len(a) == len(b) else min(len(a), len(b))


def _diff_snippet(drafted: str, plain: str, pos: int, before: int = 60, after: int = 80) -> dict[str, str]:
    """Extract bounded shared prefix and diverging drafted/plain continuations around `pos`."""
    lo = max(0, pos - before)
    return {
        "diff_context": drafted[lo:pos],
        "drafted_diff": drafted[pos : pos + after],
        "plain_diff": plain[pos : pos + after],
    }


def _probe_tie_margin(target: Target, msgs: list, kw: dict, diff_pos: int) -> dict | None:
    """Re-run a diverging prompt undrafted with logprobs=True to measure the top-2 logprob margin at `diff_pos`."""
    r = api.chat(target.url, target.model, msgs, draft=False, logprobs=True, top_logprobs=5, **kw)
    if r.get("status") != 200:
        return None
    lp = r.get("logprobs")
    content = lp.get("content") if isinstance(lp, dict) else None
    if not isinstance(content, list) or not content:
        return None

    cursor = 0
    picked_idx: int | None = None
    picked_item: dict | None = None
    for idx, item in enumerate(content):
        if not isinstance(item, dict):
            continue
        tok = item.get("token")
        if not isinstance(tok, str):
            continue
        nxt = cursor + len(tok)
        if nxt > diff_pos:
            picked_idx = idx
            picked_item = item
            break
        cursor = nxt
    if picked_item is None and content:
        picked_idx = len(content) - 1
        picked_item = content[-1] if isinstance(content[-1], dict) else None
    if picked_item is None or picked_idx is None:
        return None

    raw_top = picked_item.get("top_logprobs")
    cands: list[dict] = []
    if isinstance(raw_top, list):
        for cand in raw_top:
            if isinstance(cand, dict) and isinstance(cand.get("token"), str) and isinstance(cand.get("logprob"), (int, float)):
                cands.append({"token": cand["token"], "logprob": round(float(cand["logprob"]), 4)})
        cands.sort(key=lambda x: x["logprob"], reverse=True)
    if not cands and isinstance(picked_item.get("token"), str) and isinstance(picked_item.get("logprob"), (int, float)):
        cands.append({"token": picked_item["token"], "logprob": round(float(picked_item["logprob"]), 4)})
    if not cands:
        return None

    out: dict = {
        "diff_token_idx": picked_idx,
        "top_candidates": cands[:5],
    }
    if len(cands) >= 2:
        out["top2_margin"] = round(cands[0]["logprob"] - cands[1]["logprob"], 4)
    return out


def _esc_snippet(text: str) -> str:
    return text.replace("\\", "\\\\").replace("\r", "\\r").replace("\n", "\\n").replace("`", "'")


def _render_transcript(name: str, target: Target, cases: list[dict], summary_line: str, eng: dict | None) -> str:
    lines = [
        f"# Speculative Decoding Report: {target.name} ({name})",
        "",
        f"- Model: `{target.model}`",
        f"- Summary: {summary_line}",
    ]
    if eng and eng.get("requests"):
        acc = f"{eng['accept_rate'] * 100:.1f}%" if eng.get("accept_rate") is not None else "-"
        ms = f"{eng['ms_a_round']:.2f} ms/round" if eng.get("ms_a_round") else "-"
        lines.append(
            f"- Engine rounds: **{eng.get('tokens_a_round')} tok/round** | "
            f"drafts/round {eng.get('drafts_a_round')} | accepted {acc} | {ms}"
        )
    lines += [
        "",
        "| Domain | Drafted (tok/s) | Undrafted (tok/s) | Speedup | Drafted TTFT | Parity | SHA |",
        "|---|---:|---:|---:|---:|---|---|",
    ]
    for c in cases:
        dt = f"{c['drafted_tps']:.1f}" if c.get("drafted_tps") is not None else "-"
        pt = f"{c['plain_tps']:.1f}" if c.get("plain_tps") is not None else "-"
        sp = f"{c['speedup']:.2f}x" if c.get("speedup") is not None else "-"
        tt = f"{c['drafted_ttft']:.3f}s" if c.get("drafted_ttft") is not None else "-"
        if c.get("exact") is True:
            par = "EXACT"
        elif c.get("exact") is False:
            pos = c.get("diff_pos")
            margin = c.get("top2_margin")
            detail = f"@{pos}" if pos is not None else ""
            if margin is not None:
                detail = f"{detail}, margin {margin:.4f}" if detail else f"margin {margin:.4f}"
            par = f"DIFF ({detail})" if detail else "DIFF"
        else:
            par = "n/a"
        lines.append(f"| `{c['phase']}` | {dt} | {pt} | {sp} | {tt} | {par} | `{c.get('drafted_sha', '')}` |")

    diverged = [c for c in cases if c.get("exact") is False]
    if diverged:
        lines += ["", "## Parity Divergences", ""]
        for c in diverged:
            pos = c.get("diff_pos")
            hdr = f"### `{c['phase']}` (diff_pos={pos}"
            if c.get("diff_token_idx") is not None:
                hdr += f", token_idx={c['diff_token_idx']}"
            if c.get("top2_margin") is not None:
                hdr += f", top2_margin={c['top2_margin']:.4f}"
            hdr += ")"
            lines.append(hdr)
            lines.append(f"- Drafted SHA: `{c.get('drafted_sha', '')}` vs Plain SHA: `{c.get('plain_sha', '')}`")
            if c.get("top_candidates"):
                cstr = ", ".join(f"`{_esc_snippet(x['token'])}` ({x['logprob']:.4f})" for x in c["top_candidates"][:5])
                lines.append(f"- Plain top logprobs at divergence: {cstr}")
            if c.get("diff_context") is not None:
                lines.append(f"- Shared prefix: `...{_esc_snippet(c['diff_context'])}`")
            if c.get("drafted_diff") is not None:
                lines.append(f"- Drafted next: `{_esc_snippet(c['drafted_diff'])}`")
            if c.get("plain_diff") is not None:
                lines.append(f"- Plain next: `{_esc_snippet(c['plain_diff'])}`")
            lines.append("")
    lines.append("")
    return "\n".join(lines)


def run(target: Target, spec: dict, run_dir: Path, name: str) -> dict:
    """Measure drafted vs undrafted decode speed, speedup multiplier, greedy parity, and optional engine rounds."""
    max_tokens = int(spec.get("max_tokens", DEFAULT_MAX_TOKENS))
    timeout = float(spec.get("timeout", 300))
    phases = spec.get("phases")
    prompts = [(p, txt) for p, txt in SPEC_PROMPTS if not phases or p in phases]

    kw = {
        "max_tokens": max_tokens,
        "temperature": 0,
        "chat_template_kwargs": {"enable_thinking": False},
        "timeout": timeout,
    }
    has_log = "server_log" in target.section("commands")
    log(f"[{name}] starting {len(prompts)} speculative decoding checks (max_tokens={max_tokens}, model={target.model})")

    cases: list[dict] = []
    drafted_done: list[dict] = []
    errors = 0
    undrafted_unsupported = False

    for phase, prompt in prompts:
        msgs = [{"role": "user", "content": prompt}]
        since = int(time.time()) - 1
        rd = api.stream(target.url, target.model, msgs, **kw)
        if has_log and rd.get("status") == 200:
            from ..session import sh
            _, log_txt = sh(target, target["commands"]["server_log"], timeout=60, since=str(since))
            drafted_done.extend(engine.parse(log_txt, req_id=rd.get("id")))

        rp = None
        if not undrafted_unsupported:
            rp = api.stream(target.url, target.model, msgs, draft=False, **kw)
            if rp.get("status") in (400, 422) and "draft" in str(rp.get("error", "")).lower():
                undrafted_unsupported = True
                rp = None

        d_tps = _decode_tps(rd)
        p_tps = _decode_tps(rp) if rp else None
        speedup = round(d_tps / p_tps, 2) if (d_tps and p_tps and p_tps > 0) else None
        d_tok = (rd.get("usage") or {}).get("completion_tokens") or 0
        p_tok = (rp.get("usage") or {}).get("completion_tokens") or 0 if rp else None

        d_ok = rd.get("status") == 200 and d_tok > 0
        p_ok = (rp is None) or (rp.get("status") == 200 and (p_tok or 0) > 0)
        if not d_ok or not p_ok:
            errors += 1

        exact: bool | None = None
        diff_pos: int | None = None
        snippet: dict[str, str] = {}
        probe: dict | None = None
        if rp and d_ok and p_ok:
            d_txt = rd.get("text", "")
            p_txt = rp.get("text", "")
            exact = d_txt == p_txt
            if not exact:
                diff_pos = _first_diff(d_txt, p_txt)
                if diff_pos is not None:
                    snippet = _diff_snippet(d_txt, p_txt, diff_pos)
                    if spec.get("probe_logprobs", True):
                        probe = _probe_tie_margin(target, msgs, kw, diff_pos)

        rec = {
            "phase": phase,
            "drafted_id": rd.get("id"),
            "drafted_status": rd.get("status"),
            "drafted_tokens": d_tok,
            "drafted_s": rd.get("s"),
            "drafted_ttft": rd.get("ttft"),
            "drafted_tps": d_tps,
            "drafted_wall_tps": _wall_tps(rd),
            "drafted_sha": _sha12(rd.get("text", "")),
            "drafted_error": rd.get("error"),
            "plain_id": rp.get("id") if rp else None,
            "plain_status": rp.get("status") if rp else None,
            "plain_tokens": p_tok,
            "plain_s": rp.get("s") if rp else None,
            "plain_ttft": rp.get("ttft") if rp else None,
            "plain_tps": p_tps,
            "plain_wall_tps": _wall_tps(rp) if rp else None,
            "plain_sha": _sha12(rp.get("text", "")) if rp else None,
            "plain_error": rp.get("error") if rp else None,
            "speedup": speedup,
            "exact": exact,
            "diff_pos": diff_pos,
            **snippet,
            **(probe or {}),
        }
        cases.append(rec)
        sp_s = f" ({speedup:.2f}x)" if speedup else ""
        if exact is True:
            par_s = "EXACT"
        elif exact is False:
            mg = f" (margin {rec['top2_margin']:.4f})" if rec.get("top2_margin") is not None else ""
            par_s = f"DIFF@{diff_pos}{mg}"
        else:
            par_s = "no-plain"
        log(f"[{name}] {phase}: drafted={d_tps} tok/s vs plain={p_tps} tok/s{sp_s}, parity={par_s}")

    d_vals = [c["drafted_tps"] for c in cases if c.get("drafted_tps") is not None]
    p_vals = [c["plain_tps"] for c in cases if c.get("plain_tps") is not None]
    avg_drafted = round(sum(d_vals) / len(d_vals), 1) if d_vals else None
    avg_plain = round(sum(p_vals) / len(p_vals), 1) if p_vals else None
    overall_speedup = round(avg_drafted / avg_plain, 2) if (avg_drafted and avg_plain and avg_plain > 0) else None

    compared = [c for c in cases if c["exact"] is not None]
    parity_passed = sum(1 for c in compared if c["exact"] is True)
    parity_total = len(compared)
    parity_failed = [c["phase"] for c in compared if c["exact"] is False]

    eng_stats = engine.level(drafted_done, avg_drafted) if drafted_done else None
    if eng_stats and not eng_stats.get("requests"):
        eng_stats = None

    drafting_active = bool(
        (eng_stats and (eng_stats.get("proposed") or 0) > 0)
        or (overall_speedup is not None and overall_speedup >= 1.08)
    )

    if errors > 0 or parity_failed:
        ok: bool | None = False
    elif parity_total > 0:
        ok = True
    else:
        ok = None  # measured drafted throughput only (server rejected draft=false)

    bits: list[str] = []
    if avg_drafted is not None and avg_plain is not None and overall_speedup is not None:
        bits.append(f"drafted {avg_drafted:.1f} vs plain {avg_plain:.1f} tok/s ({overall_speedup:.2f}x)")
    elif avg_drafted is not None:
        bits.append(f"drafted {avg_drafted:.1f} tok/s (server does not support draft=false toggle)")
    if parity_total > 0:
        bits.append(f"greedy parity {parity_passed}/{parity_total}" + (f" (diff: {', '.join(parity_failed)})" if parity_failed else " exact"))
    if eng_stats:
        acc = f", {eng_stats['accept_rate'] * 100:.0f}% accept" if eng_stats.get("accept_rate") is not None else ""
        ms = f", {eng_stats['ms_a_round']:.1f} ms/rnd" if eng_stats.get("ms_a_round") else ""
        bits.append(f"engine {eng_stats['tokens_a_round']:.2f} tok/rnd{acc}{ms}")
    if errors:
        bits.append(f"{errors} errors")
    summary_line = "; ".join(bits) if bits else "no speculative replies"

    payload = {
        "drafted_tps": avg_drafted,
        "plain_tps": avg_plain,
        "speedup": overall_speedup,
        "drafting_active": drafting_active,
        "undrafted_supported": not undrafted_unsupported,
        "parity_passed": parity_passed,
        "parity_total": parity_total,
        "parity_failed": parity_failed,
        "errors": errors,
        "engine": eng_stats,
        "cases": cases,
    }
    (run_dir / f"{name}.json").write_text(json.dumps(payload, indent=1) + "\n")
    (run_dir / f"{name}.transcript.md").write_text(_render_transcript(name, target, cases, summary_line, eng_stats))

    return {
        "ok": ok,
        "summary": summary_line,
        "metrics": {
            "drafted_tps": avg_drafted,
            "plain_tps": avg_plain,
            "speedup": overall_speedup,
            "drafting_active": drafting_active,
            "undrafted_supported": not undrafted_unsupported,
            "parity_passed": parity_passed,
            "parity_total": parity_total,
            "parity_failed": parity_failed,
            "errors": errors,
            "engine": eng_stats,
            "by_phase": {
                c["phase"]: {
                    "drafted_tps": c["drafted_tps"],
                    "plain_tps": c["plain_tps"],
                    "speedup": c["speedup"],
                    "drafted_ttft": c["drafted_ttft"],
                    "exact": c["exact"],
                    "drafted_sha": c["drafted_sha"],
                    **({"diff_pos": c["diff_pos"]} if c.get("diff_pos") is not None else {}),
                    **({"top2_margin": c["top2_margin"]} if c.get("top2_margin") is not None else {}),
                }
                for c in cases
            },
        },
    }
