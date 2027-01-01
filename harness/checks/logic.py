"""Initial 10-question logic and reasoning assessment for an LLM endpoint.

Ten concise, objectively gradable questions across ten orthogonal dimensions of reasoning:
1. Premise faithfulness / anti-memorization (modified river crossing)
2. Formal syllogistic and quantifier logic
3. Self-referential truth-table deduction (Knights and Knaves)
4. Multi-constraint satisfaction and ordering
5. Conditional probability and base-rate reasoning (Bayes)
6. Multi-step sequential state tracking and mutation
7. Exact code control-flow and loop execution tracing
8. Adversarial worst-case combinatorics (compound Pigeonhole)
9. Modular arithmetic / staggered periodic schedules (CRT)
10. Non-linear ratio conservation invariant

Every question is mathematically verified to have a single unambiguous ground-truth answer and
asks the model to finish with ``Answer: <value>``. Supports both thinking-off and thinking-on
modes with generous auto-capped token budgets (default 50,176 tokens for thinking on, matching
plans/thinking.toml's 48k reasoning + 1k answer headroom, and 16,384 tokens for thinking off).
Full thinking traces (``reasoning_content``) and replies are logged to ``run.log``, saved in
``<name>.json``, and rendered to ``<name>.transcript.md``.
"""

from __future__ import annotations

import concurrent.futures as cf
import json
import re
import threading
import time
from pathlib import Path

from .. import api, recipes
from ..config import Target
from ..log import log

_LOG_LOCK = threading.Lock()

DEFAULT_OFF_TOKENS = 16384
DEFAULT_THINKING_TOKENS = 50176  # 49,152 reasoning + 1,024 answer (matches plans/thinking.toml)
PROMPT_HEADROOM = 1024
MIN_OUTPUT_TOKENS = 1024

QUESTIONS: list[dict] = [
    {
        "id": "river-capacity",
        "category": "Premise faithfulness (anti-memorization)",
        "kind": "int",
        "prompt": (
            "A farmer must take a fox, a goose, and a sack of grain across a river. "
            "The boat can carry the farmer and up to TWO items at the same time. "
            "The fox cannot be left alone with the goose, and the goose cannot be left alone with the grain. "
            "What is the minimum number of one-way river crossings needed to get the farmer and all three items to the far bank?"
        ),
        "format_hint": "End with 'Answer: <integer>'.",
        "answer": 3,
        "reason": "Tests whether the model obeys modified constraints instead of reciting the memorized 7-crossing classic riddle.",
    },
    {
        "id": "syllogism",
        "category": "Formal quantifier and syllogistic logic",
        "kind": "choice",
        "choices": ("A", "B", "C", "D"),
        "prompt": (
            "Consider these three premises:\n"
            "1. Every server in Rack A runs Linux.\n"
            "2. Some servers running Linux use ECC memory.\n"
            "3. No server with ECC memory is offline.\n\n"
            "Which statement MUST be true?\n"
            "(A) Some servers in Rack A use ECC memory.\n"
            "(B) No server in Rack A is offline.\n"
            "(C) Some servers running Linux are not offline.\n"
            "(D) Every server that is not offline runs Linux."
        ),
        "format_hint": "End with 'Answer: <letter>' (A, B, C, or D).",
        "answer": "C",
        "reason": "Tests first-order quantifier validity (All, Some, No) and resistance to undistributed-middle and converse fallacies.",
    },
    {
        "id": "knights-knaves",
        "category": "Self-referential truth-table deduction",
        "kind": "word",
        "choices": ("Alice", "Bob", "Carol"),
        "prompt": (
            "On an island, every resident is either a Knight (always tells the truth) or a Knave (always lies). "
            "You meet three residents:\n"
            "- Alice says: \"Bob and Carol are of the same type.\"\n"
            "- Bob says: \"Carol is a Knave.\"\n"
            "- Carol says: \"At least two of us are Knights.\"\n\n"
            "Which single resident is a Knight?"
        ),
        "format_hint": "End with 'Answer: <name>' (Alice, Bob, or Carol).",
        "answer": "Bob",
        "reason": "Requires genuine case-splitting and proof by contradiction across three strictly necessary coupled statements.",
    },
    {
        "id": "scheduling-csp",
        "category": "Constraint satisfaction and ordering",
        "kind": "word",
        "choices": ("Alpha", "Beta", "Gamma", "Delta", "Epsilon"),
        "prompt": (
            "Five tasks (Alpha, Beta, Gamma, Delta, Epsilon) run one per slot in slots 1 through 5:\n"
            "1. Beta runs immediately after Alpha.\n"
            "2. Gamma runs after Beta, with at least one task between them.\n"
            "3. Epsilon runs somewhere before Delta.\n"
            "4. Alpha does not run in slot 1.\n\n"
            "Which task runs in slot 4?"
        ),
        "format_hint": "End with 'Answer: <task>' (Alpha, Beta, Gamma, Delta, or Epsilon).",
        "answer": "Delta",
        "reason": "Tests joint constraint propagation and elimination where removing any single rule leaves multiple valid orders.",
    },
    {
        "id": "bayes-base-rate",
        "category": "Conditional probability (base-rate Bayes)",
        "kind": "int",
        "prompt": (
            "In a factory, Machine X produces 10% of all chips and Machine Y produces the remaining 90%. "
            "Machine X has a 12% defect rate, while Machine Y has a 4% defect rate. "
            "You pick one chip at random from the factory's output and find that it is defective. "
            "What is the exact probability (as a whole percentage, e.g., 50 for 50%) that it came from Machine X?"
        ),
        "format_hint": "End with 'Answer: <integer>%' (or just the integer percentage).",
        "answer": 25,
        "reason": "Exposes base-rate neglect and prosecutor's fallacy while keeping an exact clean integer answer (25%).",
    },
    {
        "id": "state-tracking",
        "category": "Sequential state tracking and mutation",
        "kind": "int",
        "prompt": (
            "Three bins A, B, and C start with 24, 18, and 12 marbles respectively. "
            "Perform these five steps in exact order:\n"
            "1. Move half of A's marbles into B.\n"
            "2. Move one-third of B's current marbles into C.\n"
            "3. Swap all marbles between A and C.\n"
            "4. Move 5 marbles from A into B, then double the number of marbles in C using extra marbles from outside.\n"
            "5. Move one-quarter of C's current marbles into A.\n\n"
            "How many marbles are in bin A at the end?"
        ),
        "format_hint": "End with 'Answer: <integer>'.",
        "answer": 23,
        "reason": "Tests working-memory state fidelity across chained transfers, fractions, and swaps without dropping intermediate updates.",
    },
    {
        "id": "code-trace",
        "category": "Algorithmic control-flow simulation",
        "kind": "int",
        "prompt": (
            "Trace this Python function carefully and give the exact integer returned by compute(10):\n\n"
            "```python\n"
            "def compute(n):\n"
            "    total = 0\n"
            "    step = 1\n"
            "    for i in range(1, n + 1):\n"
            "        if i % 3 == 0:\n"
            "            step += 1\n"
            "            continue\n"
            "        if i % 2 == 0:\n"
            "            total += i * step\n"
            "        else:\n"
            "            total -= step\n"
            "    return total\n"
            "```"
        ),
        "format_hint": "End with 'Answer: <integer>'.",
        "answer": 68,
        "reason": "Tests faithful step-by-step mental execution (loop bounds, continue short-circuiting, mutable step, parity branches).",
    },
    {
        "id": "adversarial-pigeonhole",
        "category": "Adversarial worst-case combinatorics",
        "kind": "int",
        "prompt": (
            "A dark drawer holds 10 red socks, 8 blue socks, 6 green socks, and 4 white socks. "
            "You draw socks one at a time without looking. "
            "What is the minimum number of socks you must draw to GUARANTEE you have both "
            "(1) at least 3 socks of the same color and (2) at least 1 blue sock?"
        ),
        "format_hint": "End with 'Answer: <integer>'.",
        "answer": 21,
        "reason": "Defeats single-condition Pigeonhole pattern matching (4*2+1 = 9) by requiring worst-case reasoning over two joint goals.",
    },
    {
        "id": "modular-crt",
        "category": "Modular arithmetic (staggered schedules)",
        "kind": "int",
        "prompt": (
            "Three monitoring probes fire on repeating hourly schedules starting at hour 0:\n"
            "- Probe A fires at hour 2 and every 4 hours after that (2, 6, 10, ...).\n"
            "- Probe B fires at hour 3 and every 5 hours after that (3, 8, 13, ...).\n"
            "- Probe C fires at hour 1 and every 3 hours after that (1, 4, 7, ...).\n\n"
            "What is the first hour (greater than or equal to 0) when all three probes fire at the exact same time?"
        ),
        "format_hint": "End with 'Answer: <integer>'.",
        "answer": 58,
        "reason": "Tests systematic Chinese Remainder Theorem constraint search rather than naive LCM multiplication.",
    },
    {
        "id": "dedup-invariant",
        "category": "Non-linear ratio conservation invariant",
        "kind": "int",
        "prompt": (
            "A 200 GB log archive is 98% repetitive boilerplate and 2% unique error records (measured by size). "
            "A deduplication pass removes ONLY repetitive boilerplate, leaving all unique error records untouched, "
            "until the remaining archive is 96% repetitive boilerplate and 4% unique error records. "
            "What is the total size of the archive in GB after deduplication?"
        ),
        "format_hint": "End with 'Answer: <integer>' (in GB).",
        "answer": 100,
        "reason": "Fresh systems-engineering framing of a non-linear invariant that catches linear-subtraction heuristics (such as 196 GB).",
    },
]


def probe_endpoint(base: str, model: str | None = None) -> dict:
    """Query ``/v1/models`` for served model ID, token limits, and thinking capabilities."""
    status, d = api.request(f"{base.rstrip('/')}/v1/models", timeout=15)
    if status != 200 or not isinstance(d, dict) or not d.get("data"):
        return {"ok": False, "status": status, "model": model}
    items = d["data"]
    explicit = model if model not in (None, "", "default") else None
    entry = next((m for m in items if isinstance(m, dict) and m.get("id") == explicit), None) or items[0]
    caps = entry.get("capabilities") or {}
    limits = caps.get("limits") or {}
    ctx = entry.get("context_length") or entry.get("max_model_len") or limits.get("context_window")
    max_out = limits.get("max_output_tokens")
    return {
        "ok": True,
        "status": 200,
        "model": explicit or entry.get("id") or "default",
        "context_length": int(ctx) if isinstance(ctx, (int, float)) and ctx > 0 else None,
        "max_output_tokens": int(max_out) if isinstance(max_out, (int, float)) and max_out > 0 else None,
        "thinking_switch": caps.get("thinking_switch"),
        "reasoning": caps.get("reasoning") if "reasoning" in caps else bool(entry.get("reasoning")),
        "raw": json.dumps(d),
    }


def resolve_budget(requested: int, info: dict) -> int:
    """Cap ``requested`` max_tokens safely to what the served model window allows."""
    cap = requested
    if info.get("max_output_tokens"):
        cap = min(cap, int(info["max_output_tokens"]))
    if info.get("context_length"):
        cap = min(cap, max(MIN_OUTPUT_TOKENS, int(info["context_length"]) - PROMPT_HEADROOM))
    return max(MIN_OUTPUT_TOKENS, cap)


def _clean_tail(text: str) -> str:
    """Strip common markdown emphasis and LaTeX wrappers around final answer lines."""
    s = re.sub(r"\\text\{([^{}]*)\}", r"\1", text)
    s = re.sub(r"\\boxed\{([^{}]*)\}", r"Answer: \1", s)
    s = s.replace("**", "").replace("__", "").replace("`", "")
    return s


def extract_answer(text: str, item: dict) -> int | str | None:
    """Extract a normalized answer for ``item`` from model reply text."""
    if not text:
        return None
    cleaned = _clean_tail(text)
    kind = item["kind"]

    if kind == "int":
        m = re.findall(r"answer\s*[:=]\s*\$?(-?\d[\d,]*)", cleaned, re.I)
        if not m:
            m = re.findall(r"(?<![A-Za-z0-9_])(-?\d[\d,]*)\s*(?:%|gb|hours?|marbles?|socks?|crossings?)?\b", cleaned, re.I)
        if not m:
            return None
        try:
            return int(m[-1].replace(",", ""))
        except ValueError:
            return None

    if kind == "choice":
        allowed = {c.upper() for c in item["choices"]}
        m = re.findall(r"answer\s*[:=]\s*\(?([A-Za-z])\)?\b", cleaned, re.I)
        for cand in reversed(m):
            if cand.upper() in allowed:
                return cand.upper()
        tail = cleaned[-200:]
        m2 = re.findall(r"(?:\(([A-Za-z])\)|\boption\s+([A-Za-z])\b|\b([A-Za-z])\b)", tail, re.I)
        for grp in reversed(m2):
            cand = next((g for g in grp if g), "").upper()
            if cand in allowed:
                return cand
        return None

    if kind == "word":
        by_low = {c.lower(): c for c in item["choices"]}
        pattern = "|".join(re.escape(c) for c in item["choices"])
        m = re.findall(rf"answer\s*[:=]\s*\(?({pattern})\)?\b", cleaned, re.I)
        if m:
            return by_low[m[-1].lower()]
        m2 = re.findall(rf"\b({pattern})\b", cleaned[-240:], re.I)
        return by_low[m2[-1].lower()] if m2 else None

    raise ValueError(f"unknown question kind {kind!r}")


def grade(got: int | str | None, item: dict) -> bool:
    if got is None:
        return False
    want = item["answer"]
    if isinstance(want, str) and isinstance(got, str):
        return got.strip().lower() == want.strip().lower()
    return got == want


def _render_transcript(name: str, target: Target, mode: str, budget: int, results: list[dict]) -> str:
    """Human-readable full transcript log containing every prompt, thinking trace, and reply."""
    n = len(results)
    right = sum(1 for r in results if r["ok"])
    lines = [
        f"# Logic Transcript: {name} ({mode})",
        "",
        f"- Target: `{target.name}` (`{target.model}` at `{target.url}`)",
        f"- Score: **{right}/{n}** ({round(100.0 * right / n, 1) if n else 0.0}%)",
        f"- Token budget (`max_tokens`): `{budget}`",
        "",
    ]
    for i, r in enumerate(results, 1):
        badge = "PASS" if r["ok"] else ("CUT" if r.get("finish") == "length" else ("ERR" if r.get("status") != 200 else "FAIL"))
        lines += [
            f"## {i}. `{r['id']}` ({r['category']}): {badge}",
            "",
            f"- Expected: `{r['want']}` | Got: `{r['got']}` | Status: `{r['status']}` | Finish: `{r['finish']}` | "
            f"Time: `{r['s']} s` | Tokens: `{r['tokens']}` | Reasoning chars: `{r['reasoning_chars']}` | Leak: `{r['leak']}`",
            "",
            "### Prompt",
            "",
            r["prompt"],
            "",
        ]
        if r.get("reasoning"):
            lines += [
                "### Thinking (`reasoning_content`)",
                "",
                "```text",
                r["reasoning"].rstrip(),
                "```",
                "",
            ]
        elif mode == "thinking on":
            lines += ["### Thinking (`reasoning_content`)", "", "_(empty)_", ""]
        lines += [
            "### Reply (`content`)",
            "",
            "```text",
            (r.get("text") or "").rstrip(),
            "```",
            "",
        ]
        if r.get("error"):
            lines += [f"Error: `{r['error']}`", ""]
    return "\n".join(lines) + "\n"


def format_report(target: Target, off_res: list[dict] | None, think_res: list[dict] | None,
                  off_budget: int | None = None, think_budget: int | None = None) -> str:
    """Side-by-side Markdown findings report comparing Thinking Off vs Thinking On."""
    rec = recipes.resolve_recipe(
        target.name,
        explicit=target.get("recipe"),
        model_name=target.get("model_name") or "",
        served_model=target.model,
        hardware=target.get("hardware") or "",
        description=target.get("description") or "",
    )
    lines = [
        f"# Logic Assessment Findings: {target.name}",
        "",
        f"- Model: `{target.model}`",
        *( [f"- Recipe: [{rec['repo']}]({rec['url']})"] if rec else [] ),
        f"- Endpoint: `{target.url}`",
        f"- Recorded: `{time.strftime('%Y-%m-%d %H:%M:%S UTC', time.gmtime())}`",
    ]
    if off_res is not None:
        n = len(off_res)
        ok = sum(1 for r in off_res if r["ok"])
        cut = sum(1 for r in off_res if r.get("finish") == "length")
        tok = sum(r.get("tokens") or 0 for r in off_res)
        raw_s = sum(r.get("s") or 0 for r in off_res)
        tps = round(tok / raw_s, 1) if raw_s > 0 else 0.0
        sec = round(raw_s, 1)
        lines.append(f"- **Thinking Off** (`max_tokens={off_budget}`): **{ok}/{n}** ({round(100 * ok / n, 1) if n else 0}%) | {tps} tok/s | {tok} completion tokens | {sec} s sum | {cut} cut")
    if think_res is not None:
        n = len(think_res)
        ok = sum(1 for r in think_res if r["ok"])
        cut = sum(1 for r in think_res if r.get("finish") == "length")
        leaks = sum(1 for r in think_res if r.get("leak"))
        tok = sum(r.get("tokens") or 0 for r in think_res)
        rchars = sum(r.get("reasoning_chars") or 0 for r in think_res)
        raw_s = sum(r.get("s") or 0 for r in think_res)
        tps = round(tok / raw_s, 1) if raw_s > 0 else 0.0
        sec = round(raw_s, 1)
        lines.append(
            f"- **Thinking On** (`max_tokens={think_budget}`): **{ok}/{n}** ({round(100 * ok / n, 1) if n else 0}%) | "
            f"{tps} tok/s | {tok} completion tokens | {rchars:,} reasoning chars | {sec} s sum | {cut} cut | {leaks} leaks"
        )
    lines.append("")

    off_by = {r["id"]: r for r in (off_res or [])}
    th_by = {r["id"]: r for r in (think_res or [])}
    ids = [q["id"] for q in QUESTIONS if q["id"] in off_by or q["id"] in th_by]

    lines += [
        "| # | ID | Category | Want | Thinking Off | Thinking On | Delta |",
        "|---:|---|---|---|---|---|---|",
    ]
    for idx, qid in enumerate(ids, 1):
        q = next(x for x in QUESTIONS if x["id"] == qid)
        ro = off_by.get(qid)
        rt = th_by.get(qid)

        def cell(r: dict | None, show_think: bool) -> str:
            if not r:
                return "-"
            st = "PASS" if r["ok"] else ("CUT" if r.get("finish") == "length" else ("ERR" if r.get("status") != 200 else "FAIL"))
            tps = r.get("tps") or (round(r["tokens"] / r["s"], 1) if r.get("tokens") and r.get("s") else None)
            tps_s = f"{tps} tok/s, " if tps else ""
            extra = f", {r['reasoning_chars']}c think" if show_think else ""
            return f"**{st}** (`{r['got']}`, {tps_s}{r['s']}s, {r['tokens']} tok{extra})"

        if ro and rt:
            if not ro["ok"] and rt["ok"]:
                delta = "+thinking fixed"
            elif ro["ok"] and not rt["ok"]:
                delta = "-thinking regressed"
            elif ro["ok"] and rt["ok"]:
                delta = "both pass"
            else:
                delta = "both miss"
        else:
            delta = "-"

        lines.append(f"| {idx} | `{qid}` | {q['category']} | `{q['answer']}` | {cell(ro, False)} | {cell(rt, True)} | {delta} |")

    lines.append("")
    if off_res is not None:
        lines.append("- Full thinking-off transcript: `logic-off.transcript.md` (raw JSON: `logic-off.json`)")
    if think_res is not None:
        lines.append("- Full thinking-on transcript (including full `reasoning_content`): `logic-thinking.transcript.md` (raw JSON: `logic-thinking.json`)")
    lines.append("")
    return "\n".join(lines)


def _log_question(name: str, r: dict, log_thinking: bool) -> None:
    """Write a structured result line and optional full thinking trace atomically to run.log."""
    badge = "PASS" if r["ok"] else ("CUT" if r.get("finish") == "length" else ("ERR" if r.get("status") != 200 else "FAIL"))
    with _LOG_LOCK:
        tps_s = f", {r['tps']} tok/s" if r.get("tps") else ""
        log(
            f"[{name}] {badge} {r['id']}: got={r['got']!r} want={r['want']!r} "
            f"({r['s']}s, tokens={r['tokens']}{tps_s}, reasoning_chars={r['reasoning_chars']}, finish={r['finish']})"
        )
        if log_thinking and r.get("reasoning"):
            log(f"[{name}] --- thinking start ({r['id']}) ---")
            for line in r["reasoning"].splitlines():
                log(f"[{name}][think:{r['id']}] {line}")
            log(f"[{name}] --- thinking end ({r['id']}) ---")
        if r.get("error"):
            log(f"[{name}] error ({r['id']}): {r['error']}")


def run(target: Target, spec: dict, run_dir: Path, name: str) -> dict:
    thinking = bool(spec.get("thinking", False))
    requested_budget = int(spec.get("max_tokens", DEFAULT_THINKING_TOKENS if thinking else DEFAULT_OFF_TOKENS))
    info = probe_endpoint(target.url, target.model)
    budget = resolve_budget(requested_budget, info)
    temperature = float(spec.get("temperature", 0))
    extra = dict(spec.get("extra", {}))
    timeout = float(spec.get("timeout", 1800 if thinking else 1200))
    log_thinking = bool(spec.get("log_thinking", True))

    if "workers" in spec:
        workers = max(1, int(spec["workers"]))
    else:
        max_c = target.feature("max_concurrency", 1)
        workers = min(4, max(1, int(max_c))) if isinstance(max_c, int) else 1

    items = list(QUESTIONS)
    if spec.get("ids"):
        wanted = set(spec["ids"])
        items = [q for q in items if q["id"] in wanted]
    if "n" in spec:
        items = items[: int(spec["n"])]

    mode = "thinking on" if thinking else "thinking off"
    log(f"[{name}] starting {len(items)} logic questions ({mode}, max_tokens={budget}, workers={workers}, model={target.model})")

    def one(item: dict) -> dict:
        prompt = f"{item['prompt']}\n\n{item['format_hint']}"
        kwargs = {**extra}
        kwargs["chat_template_kwargs"] = {"enable_thinking": thinking, **kwargs.get("chat_template_kwargs", {})}
        r = api.chat(
            target.url,
            target.model,
            [{"role": "user", "content": prompt}],
            max_tokens=budget,
            temperature=temperature,
            timeout=timeout,
            **kwargs,
        )
        text = r.get("text", "")
        reasoning = r.get("reasoning", "")
        got = extract_answer(text, item) if r["status"] == 200 else None
        ok = r["status"] == 200 and r.get("finish") != "length" and grade(got, item)
        usage = r.get("usage") or {}
        comp_tok = usage.get("completion_tokens")
        sec = r.get("s")
        tps = round(comp_tok / sec, 1) if (comp_tok and sec and sec > 0) else None
        rec = {
            "id": item["id"],
            "category": item["category"],
            "prompt": item["prompt"],
            "want": item["answer"],
            "got": got,
            "ok": ok,
            "status": r["status"],
            "finish": r.get("finish"),
            "s": sec,
            "prompt_tokens": usage.get("prompt_tokens"),
            "tokens": comp_tok,
            "tps": tps,
            "reasoning_chars": len(reasoning),
            "reasoning": reasoning,
            "leak": "<think>" in text or "</think>" in text,
            "text": text,
            "error": r.get("error"),
        }
        _log_question(name, rec, log_thinking=log_thinking)
        return rec

    with cf.ThreadPoolExecutor(workers) as ex:
        res = list(ex.map(one, items))

    n = len(res)
    right = sum(1 for r in res if r["ok"])
    errors = sum(1 for r in res if r["status"] != 200)
    cut = sum(1 for r in res if r["finish"] == "length")
    leaks = sum(1 for r in res if r["leak"])
    reasoned = sum(1 for r in res if r["reasoning_chars"] > 0)
    missed = [r["id"] for r in res if not r["ok"]]
    tot_s = sum(r["s"] or 0 for r in res)
    tot_tok = sum(r["tokens"] or 0 for r in res)
    avg_s = round(tot_s / n, 2) if n else 0.0
    avg_tokens = round(tot_tok / n, 1) if n else 0.0
    avg_tps = round(tot_tok / tot_s, 1) if tot_s > 0 else 0.0
    avg_reasoning_chars = round(sum(r["reasoning_chars"] or 0 for r in res) / n, 1) if n else 0.0

    (run_dir / f"{name}.json").write_text(json.dumps(res, indent=1) + "\n")
    (run_dir / f"{name}.transcript.md").write_text(_render_transcript(name, target, mode, budget, res))

    # Automatically refresh side-by-side findings report whenever a logic check finishes in run_dir
    off_path = run_dir / "logic-off.json"
    think_path = run_dir / "logic-thinking.json"
    off_data = json.loads(off_path.read_text()) if off_path.is_file() else (res if not thinking else None)
    think_data = json.loads(think_path.read_text()) if think_path.is_file() else (res if thinking else None)
    off_sum = json.loads((run_dir / "logic-off.summary.json").read_text()) if (run_dir / "logic-off.summary.json").is_file() else {}
    think_sum = json.loads((run_dir / "logic-thinking.summary.json").read_text()) if (run_dir / "logic-thinking.summary.json").is_file() else {}
    off_b = (off_sum.get("metrics") or {}).get("max_tokens") or (budget if not thinking else None)
    think_b = (think_sum.get("metrics") or {}).get("max_tokens") or (budget if thinking else None)
    (run_dir / "logic-report.md").write_text(format_report(target, off_data, think_data, off_b, think_b))

    ok = errors == 0 and cut == 0 and right == n and (not thinking or (leaks == 0 and reasoned == n))
    miss_note = f" (missed: {', '.join(missed)})" if missed else ""
    think_note = f", {reasoned}/{n} reasoned (avg {int(avg_reasoning_chars)} chars), {leaks} leaks" if thinking else ""
    summary = f"logic ({mode}): {right}/{n} right{miss_note}; {errors} errors, {cut} cut at {budget} tok{think_note}"
    return {
        "ok": ok,
        "summary": summary,
        "metrics": {
            "mode": mode,
            "right": right,
            "n": n,
            "pct": round(100.0 * right / n, 1) if n else 0.0,
            "missed": missed,
            "per_question": {r["id"]: bool(r["ok"]) for r in res},
            "errors": errors,
            "cut": cut,
            "leaks": leaks,
            "reasoned": reasoned,
            "max_tokens": budget,
            "avg_s": avg_s,
            "avg_tokens": avg_tokens,
            "avg_tps": avg_tps,
            "avg_reasoning_chars": avg_reasoning_chars,
        },
    }


def _slug(url: str) -> str:
    s = re.sub(r"^https?://", "", url.strip()).rstrip("/")
    s = re.sub(r"[^A-Za-z0-9._-]+", "_", s)
    return s or "endpoint"


def _infer_raw_features(info: dict, existing: dict) -> dict:
    """Fill missing feature flags for raw URL runs from /v1/models capabilities metadata."""
    feats = dict(existing or {})
    raw = info.get("raw")
    if not isinstance(raw, str):
        feats.setdefault("drafts", False)
        return feats
    try:
        obj = json.loads(raw)
        items = obj.get("data") if isinstance(obj, dict) else None
        entry = items[0] if items and isinstance(items[0], dict) else {}
    except ValueError:
        feats.setdefault("drafts", False)
        return feats
    # TensorFold servers support per-request "draft": false toggling; unknown third-party servers may not
    feats.setdefault("drafts", entry.get("owned_by") == "tensorfold")
    caps = entry.get("capabilities") if isinstance(entry.get("capabilities"), dict) else {}
    limits = caps.get("limits") if isinstance(caps.get("limits"), dict) else {}
    in_types = entry.get("input_types") if isinstance(entry.get("input_types"), list) else []
    if "structured" not in feats and "structures" in caps:
        feats["structured"] = bool(caps["structures"])
    if "sampling" not in feats and "greedy_only" in caps:
        feats["sampling"] = not bool(caps["greedy_only"])
    if "tools" not in feats and "tools" in limits:
        feats["tools"] = bool(limits["tools"])
    if "vision" not in feats and ("vision" in caps or in_types):
        feats["vision"] = bool(caps.get("vision")) or ("image" in in_types)
    return feats


def quick_run(
    target: Target,
    *,
    mode: str = "both",
    off_tokens: int = DEFAULT_OFF_TOKENS,
    thinking_tokens: int = DEFAULT_THINKING_TOKENS,
    workers: int | None = None,
    ids: list[str] | None = None,
    include_caps: bool = False,
    auto_features: bool = False,
    out_dir: Path | None = None,
    root: Path | None = None,
) -> tuple[Path, dict, str]:
    """Run the initial quality gate directly against a live endpoint (no restart or lock).

    Always runs the 10-question logic battery (thinking off + on). When ``include_caps=True``,
    also runs ``structured``, ``tools``, and built-in offline ``vision`` checks (auto-skipping
    unsupported capabilities cleanly). Saves ``meta.json``, ``run.log`` (with full thinking traces),
    per-check JSON/summaries, ``*.transcript.md``, and ``logic-report.md`` under ``out_dir``.
    Returns ``(run_dir, meta, report_markdown)``.
    """
    from .. import checks as checks_mod
    from ..config import ROOT
    from ..log import to

    base_root = root or ROOT
    now_utc = time.gmtime()
    stamp = time.strftime("%Y%m%d-%H%M%S", now_utc)
    started_utc = time.strftime("%Y-%m-%dT%H:%M:%SZ", now_utc)
    run_dir = Path(out_dir) if out_dir else (base_root / "runs" / target.name / f"{stamp}-logic")
    run_dir.mkdir(parents=True, exist_ok=True)
    to(run_dir / "run.log")

    info = probe_endpoint(target.url, target.model)
    served_model = info.get("model") or target.model
    raw_cfg = dict(target.raw)
    if target.model in ("", "default") and served_model:
        raw_cfg["model"] = served_model
    if auto_features:
        raw_cfg["features"] = _infer_raw_features(info, raw_cfg.get("features") or {})
    target = Target(target.name, raw_cfg, target.vars)

    meta: dict = {
        "target": target.name,
        "model": target.model,
        "plan": "logic",
        "started": stamp,
        "started_utc": started_utc,
        "status": "running",
        "identity": {"served_model": info["raw"]} if info.get("raw") else {},
        "checks": [],
    }
    write_meta = lambda: (run_dir / "meta.json").write_text(json.dumps(meta, indent=1) + "\n")
    write_meta()

    log(f"logic quick_run: target={target.name} url={target.url} model={target.model} mode={mode} include_caps={include_caps}")
    if not info.get("ok"):
        meta["status"] = f"aborted: endpoint {target.url}/v1/models did not answer (status {info.get('status')})"
        meta["finished"] = time.strftime("%Y%m%d-%H%M%S", time.gmtime())
        write_meta()
        log(meta["status"])
        to(None)
        return run_dir, meta, f"# Logic Assessment Failed\n\n{meta['status']}\n"

    modes: list[tuple[str, bool, int]] = []
    if mode in ("both", "off"):
        modes.append(("logic-off", False, off_tokens))
    if mode in ("both", "thinking"):
        modes.append(("logic-thinking", True, thinking_tokens))

    try:
        for check_name, is_thinking, req_tok in modes:
            spec: dict = {"thinking": is_thinking, "max_tokens": req_tok, "log_thinking": True}
            if workers is not None:
                spec["workers"] = workers
            if ids:
                spec["ids"] = ids
            if is_thinking and not target.feature("thinking", True):
                entry = {"name": check_name, "type": "logic", "skipped": True, "reason": "features.thinking = false"}
                meta["checks"].append(entry)
                log(f"[{check_name}] skipped: features.thinking = false")
                write_meta()
                continue
            t0 = time.time()
            res = run(target, spec, run_dir, check_name)
            res.update(name=check_name, type="logic", seconds=round(time.time() - t0, 2))
            (run_dir / f"{check_name}.summary.json").write_text(json.dumps(res, indent=1) + "\n")
            entry = {
                "name": check_name,
                "type": "logic",
                "ok": res["ok"],
                "summary": res["summary"],
                "seconds": res["seconds"],
            }
            meta["checks"].append(entry)
            log(f"[{check_name}] {res['summary']}")
            write_meta()

        if include_caps:
            for cap_kind in ("structured", "tools", "vision", "speculative"):
                if not checks_mod.applies(target, cap_kind, {}):
                    why = checks_mod.skip_reason(target, cap_kind)
                    meta["checks"].append({"name": cap_kind, "type": cap_kind, "skipped": True, "why": why})
                    log(f"[{cap_kind}] skipped: {why}")
                    write_meta()
                    continue
                t0 = time.time()
                res = checks_mod.run(cap_kind, target, {}, run_dir, cap_kind)
                res.update(name=cap_kind, type=cap_kind, seconds=round(time.time() - t0, 2))
                (run_dir / f"{cap_kind}.summary.json").write_text(json.dumps(res, indent=1) + "\n")
                entry = {
                    "name": cap_kind,
                    "type": cap_kind,
                    "ok": res["ok"],
                    "summary": res["summary"],
                    "seconds": res["seconds"],
                }
                meta["checks"].append(entry)
                log(f"[{cap_kind}] {res['summary']}")
                write_meta()

        meta["status"] = "done"
    finally:
        meta["finished"] = time.strftime("%Y%m%d-%H%M%S", time.gmtime())
        write_meta()
        to(None)

    report_path = run_dir / "logic-report.md"
    report = report_path.read_text() if report_path.is_file() else ""
    return run_dir, meta, report

