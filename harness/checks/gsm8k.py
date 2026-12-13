"""GSM8K benchmark check: grade-school math word problems with exact numeric match (openai/grade-school-math).

Uses the exact same pinned test split (test.jsonl, SHA-256 verified), prompt template, and numeric grader
as the exhaustive quality suite, packaged as a self-contained native check so every recipe-harness target
can run it without an external suite checkout.

Default fast qualifier slice: ``n = 50`` (first 50 test problems, ~30-90 s).
Pass ``n = 250`` for the full suite sample size.
"""

from __future__ import annotations

import concurrent.futures as cf
import json
import re
import threading
import time
from pathlib import Path

from .. import api
from ..config import Target
from ..log import log
from . import logic as logic_check
from .mmlu import fetch_dataset, strip_think

_LOG_LOCK = threading.Lock()

URL = (
    "https://raw.githubusercontent.com/openai/grade-school-math/"
    "3101c7d5072418e28b9008a6636bde82a006892c/grade_school_math/data/test.jsonl"
)
SHA256 = "3730d312f6e3440559ace48831e51066acaca737f6eabec99bccb9e4b3c39d14"
FILENAME = "gsm8k-test.jsonl"

DEFAULT_N = 50
DEFAULT_OFF_TOKENS = 1536
DEFAULT_THINKING_TOKENS = 50176

PROMPT = (
    "{question}\n\n"
    "Solve step by step, then give the final answer on its own last line as "
    "'Answer: <number>' with no units."
)


def gold(answer: str) -> str:
    return answer.split("####")[-1].strip().replace(",", "")


def predicted(text: str) -> str | None:
    clean = strip_think(text)
    m = re.findall(r"Answer\s*[:\uff1a]\s*\*{0,2}\$?\s*(-?[\d,]*\.?\d+)\*{0,2}", clean)
    if m:
        return m[-1].replace(",", "")
    nums = re.findall(r"-?\d[\d,]*\.?\d*", clean)
    return nums[-1].replace(",", "").rstrip(".") if nums else None


def same(a: str | None, b: str) -> bool:
    if a is None:
        return False
    try:
        return abs(float(a) - float(b)) < 1e-6
    except ValueError:
        return a == b


def load_problems(n: int = DEFAULT_N, *, jsonl_path: Path | None = None) -> list[dict]:
    path = jsonl_path or fetch_dataset(URL, FILENAME, SHA256)
    rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    out: list[dict] = []
    for idx, r in enumerate(rows[:n]):
        out.append({
            "id": f"gsm8k-{idx}",
            "index": idx,
            "question": r["question"],
            "answer": gold(r["answer"]),
        })
    return out


def run(target: Target, spec: dict, run_dir: Path, name: str) -> dict:
    n_req = max(1, int(spec.get("n", DEFAULT_N)))
    thinking = bool(spec.get("thinking", False))
    requested_budget = int(spec.get("max_tokens", DEFAULT_THINKING_TOKENS if thinking else DEFAULT_OFF_TOKENS))
    if thinking:
        info = logic_check.probe_endpoint(target.url, target.model)
        budget = logic_check.resolve_budget(requested_budget, info)
    else:
        budget = requested_budget
    temperature = float(spec.get("temperature", 0))
    timeout = float(spec.get("timeout", 1800 if thinking else 600))
    extra = dict(spec.get("extra", {}))
    min_pct = spec.get("min_pct")

    if "workers" in spec:
        workers = max(1, int(spec["workers"]))
    else:
        max_c = target.feature("max_concurrency", 1)
        workers = min(4, max(1, int(max_c))) if isinstance(max_c, int) else 1

    jsonl_path = Path(spec["dataset_path"]) if spec.get("dataset_path") else None
    items = load_problems(n_req, jsonl_path=jsonl_path)

    mode = "thinking on" if thinking else "thinking off"
    log(
        f"[{name}] starting GSM8K ({len(items)} problems, {mode}, "
        f"max_tokens={budget}, workers={workers}, model={target.model})"
    )

    t0 = time.time()

    def one(item: dict) -> dict:
        prompt = PROMPT.format(question=item["question"])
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
        got = predicted(text) if r["status"] == 200 else None
        ok = r["status"] == 200 and r.get("finish") != "length" and same(got, item["answer"])
        usage = r.get("usage") or {}
        comp_tok = usage.get("completion_tokens")
        sec = r.get("s")
        tps = round(comp_tok / sec, 1) if (comp_tok and sec and sec > 0) else None
        return {
            "id": item["id"],
            "index": item["index"],
            "want": item["answer"],
            "got": got,
            "ok": ok,
            "status": r["status"],
            "finish": r.get("finish"),
            "s": sec,
            "tokens": comp_tok,
            "tps": tps,
            "error": r.get("error"),
        }

    with cf.ThreadPoolExecutor(workers) as ex:
        res = list(ex.map(one, items))

    elapsed_s = round(time.time() - t0, 1)
    n = len(res)
    right = sum(1 for r in res if r["ok"])
    errors = sum(1 for r in res if r["status"] != 200)
    cut = sum(1 for r in res if r["finish"] == "length")
    misses = [r["index"] for r in res if not r["ok"]][:15]
    pct = round(100.0 * right / n, 1) if n else 0.0
    tot_s = sum(r["s"] or 0 for r in res)
    tot_tok = sum(r["tokens"] or 0 for r in res)
    avg_s = round(tot_s / n, 2) if n else 0.0
    avg_tokens = round(tot_tok / n, 1) if n else 0.0
    avg_tps = round(tot_tok / tot_s, 1) if tot_s > 0 else 0.0

    (run_dir / f"{name}.json").write_text(json.dumps(res, indent=1) + "\n")

    cut_limit = 0 if thinking else max(2, n // 10)
    failed = (n == 0) or (errors > 0) or (cut > cut_limit) or (min_pct is not None and pct < float(min_pct))
    ok_verdict: bool | None = False if failed else (True if min_pct is not None else None)
    summary = (
        f"gsm8k ({mode}): {right}/{n} ({pct:.1f}%); "
        f"{errors} errors, {cut} cut, {avg_tps} tok/s ({elapsed_s:.0f}s)"
    )
    with _LOG_LOCK:
        log(f"[{name}] {summary}")

    return {
        "ok": ok_verdict,
        "summary": summary,
        "metrics": {
            "bench": "gsm8k",
            "mode": mode,
            "thinking": thinking,
            "passed": right,
            "cases": n,
            "pct": pct,
            "errors": errors,
            "cut": cut,
            "missed": misses,
            "max_tokens": budget,
            "elapsed_s": elapsed_s,
            "avg_s": avg_s,
            "avg_tokens": avg_tokens,
            "avg_tps": avg_tps,
        },
    }
