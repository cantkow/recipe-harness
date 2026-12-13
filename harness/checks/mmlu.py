"""MMLU benchmark check: four-way multiple choice across all 57 subjects (openai/simple-evals).

Uses the exact same pinned dataset (mmlu.csv, SHA-256 verified), stratified sampling (fixed seed 2026),
prompt template, and letter parser as the exhaustive quality suite, packaged as a self-contained native
check so every recipe-harness target can run it without an external suite checkout.

Default fast qualifier slice: ``per_subject = 1`` (57 questions, 1 per subject, ~35-75 s).
Pass ``per_subject = 6`` (342 questions) for the full suite sample size.
"""

from __future__ import annotations

import concurrent.futures as cf
import csv
import hashlib
import json
import os
import random
import re
import subprocess
import threading
import time
import urllib.request
from collections import defaultdict
from pathlib import Path

from .. import api
from ..config import Target
from ..log import log
from . import logic as logic_check

_LOG_LOCK = threading.Lock()

URL = "https://openaipublic.blob.core.windows.net/simple-evals/mmlu.csv"
SHA256 = "15b6785d49e0012602e089558a7a0dfb916baf97e9295aa25b48062f13c6afbb"
FILENAME = "mmlu.csv"

DEFAULT_PER_SUBJECT = 1
DEFAULT_SEED = 2026
DEFAULT_OFF_TOKENS = 1024
DEFAULT_THINKING_TOKENS = 50176

PROMPT = (
    "Answer the following multiple choice question. Think briefly if you need to, then give the answer on the "
    "last line as 'Answer: X' where X is one of A, B, C, D.\n\n"
    "{q}\n\nA) {a}\nB) {b}\nC) {c}\nD) {d}"
)


def _cache_dirs() -> list[Path]:
    dirs: list[Path] = []
    for env_key in ("HARNESS_DATA_CACHE", "QUALITY_CACHE"):
        v = os.environ.get(env_key)
        if v:
            dirs.append(Path(v).expanduser())
    home = Path.home()
    dirs += [
        home / ".cache" / "recipe-harness" / "datasets",
        home / ".cache" / "glm53-flash-quality",
        home / ".cache" / "qwen38-int4mixed-quality",
    ]
    out: list[Path] = []
    seen: set[str] = set()
    for d in dirs:
        k = str(d)
        if k not in seen:
            seen.add(k)
            out.append(d)
    return out


def fetch_dataset(url: str, filename: str, sha256: str) -> Path:
    """Return a locally cached, SHA-256 verified dataset file, downloading once if needed."""
    candidates = _cache_dirs()
    for d in candidates:
        p = d / filename
        if p.is_file():
            have = hashlib.sha256(p.read_bytes()).hexdigest()
            if have == sha256:
                return p

    primary_dir = candidates[0]
    primary_dir.mkdir(parents=True, exist_ok=True)
    dst = primary_dir / filename
    tmp = dst.with_suffix(dst.suffix + ".part")
    data: bytes | None = None
    try:
        with urllib.request.urlopen(url, timeout=300) as r:
            data = r.read()
    except Exception:
        # Fallback to curl when local Python lacks system root certificates
        res = subprocess.run(["curl", "-fsSL", url, "-o", str(tmp)], capture_output=True, timeout=300)
        if res.returncode != 0 or not tmp.is_file():
            err = res.stderr.decode(errors="replace").strip()[:300]
            raise RuntimeError(f"failed to download {filename} from {url}: {err}")
        data = tmp.read_bytes()
    else:
        tmp.write_bytes(data)

    have = hashlib.sha256(data).hexdigest()
    if have != sha256:
        tmp.unlink(missing_ok=True)
        raise ValueError(f"{filename}: sha256 {have} does not match pinned {sha256}")
    tmp.replace(dst)
    return dst


def strip_think(text: str) -> str:
    return re.sub(r"<think>.*?</think>", "", text or "", flags=re.S).strip()


def letter(text: str) -> str | None:
    clean = strip_think(text)
    m = re.findall(r"Answer\s*[:\uff1a]\s*\*{0,2}\(?([ABCD])\)?\*{0,2}", clean)
    if m:
        return m[-1]
    m = re.findall(r"\b([ABCD])\)?\s*$", clean.strip())
    return m[-1] if m else None


def sample(per_subject: int = DEFAULT_PER_SUBJECT, seed: int = DEFAULT_SEED, *, csv_path: Path | None = None) -> list[dict]:
    path = csv_path or fetch_dataset(URL, FILENAME, SHA256)
    with path.open(newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    by: dict[str, list[dict]] = defaultdict(list)
    for r in rows:
        by[r["Subject"]].append(r)
    rng = random.Random(seed)
    out: list[dict] = []
    for subject in sorted(by):
        picks = rng.sample(by[subject], min(per_subject, len(by[subject])))
        for idx, item in enumerate(picks, 1):
            out.append({
                "id": f"{subject}-{idx}",
                "subject": subject,
                "question": item["Question"],
                "A": item["A"],
                "B": item["B"],
                "C": item["C"],
                "D": item["D"],
                "answer": item["Answer"].strip().upper(),
            })
    return out


def run(target: Target, spec: dict, run_dir: Path, name: str) -> dict:
    per_subject = max(1, int(spec.get("per_subject", DEFAULT_PER_SUBJECT)))
    seed = int(spec.get("seed", DEFAULT_SEED))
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

    csv_path = Path(spec["dataset_path"]) if spec.get("dataset_path") else None
    items = sample(per_subject, seed, csv_path=csv_path)
    if "n" in spec:
        items = items[: max(1, int(spec["n"]))]

    mode = "thinking on" if thinking else "thinking off"
    log(
        f"[{name}] starting MMLU ({len(items)} questions, {per_subject}/subject, seed={seed}, "
        f"{mode}, max_tokens={budget}, workers={workers}, model={target.model})"
    )

    t0 = time.time()

    def one(item: dict) -> dict:
        prompt = PROMPT.format(q=item["question"], a=item["A"], b=item["B"], c=item["C"], d=item["D"])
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
        got = letter(text) if r["status"] == 200 else None
        ok = r["status"] == 200 and r.get("finish") != "length" and got == item["answer"]
        usage = r.get("usage") or {}
        comp_tok = usage.get("completion_tokens")
        sec = r.get("s")
        tps = round(comp_tok / sec, 1) if (comp_tok and sec and sec > 0) else None
        return {
            "id": item["id"],
            "subject": item["subject"],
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
    pct = round(100.0 * right / n, 1) if n else 0.0
    tot_s = sum(r["s"] or 0 for r in res)
    tot_tok = sum(r["tokens"] or 0 for r in res)
    avg_s = round(tot_s / n, 2) if n else 0.0
    avg_tokens = round(tot_tok / n, 1) if n else 0.0
    avg_tps = round(tot_tok / tot_s, 1) if tot_s > 0 else 0.0

    by_subj: dict[str, list[int]] = defaultdict(lambda: [0, 0])
    for r in res:
        by_subj[r["subject"]][0] += int(r["ok"])
        by_subj[r["subject"]][1] += 1
    weakest = [
        f"{k} {v[0]}/{v[1]}"
        for k, v in sorted(by_subj.items(), key=lambda kv: (kv[1][0] / kv[1][1], kv[0]))[:3]
    ]

    (run_dir / f"{name}.json").write_text(json.dumps(res, indent=1) + "\n")

    cut_limit = 0 if thinking else max(2, n // 10)
    failed = (n == 0) or (errors > 0) or (cut > cut_limit) or (min_pct is not None and pct < float(min_pct))
    ok_verdict: bool | None = False if failed else (True if min_pct is not None else None)
    summary = (
        f"mmlu ({mode}): {right}/{n} ({pct:.1f}%, {len(by_subj)} subj x {per_subject}); "
        f"{errors} errors, {cut} cut, {avg_tps} tok/s ({elapsed_s:.0f}s)"
    )
    with _LOG_LOCK:
        log(f"[{name}] {summary}")

    return {
        "ok": ok_verdict,
        "summary": summary,
        "metrics": {
            "bench": "mmlu",
            "mode": mode,
            "thinking": thinking,
            "passed": right,
            "cases": n,
            "pct": pct,
            "per_subject": per_subject,
            "subjects": len(by_subj),
            "seed": seed,
            "errors": errors,
            "cut": cut,
            "max_tokens": budget,
            "elapsed_s": elapsed_s,
            "avg_s": avg_s,
            "avg_tokens": avg_tokens,
            "avg_tps": avg_tps,
            "weakest": weakest,
        },
    }
