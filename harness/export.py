"""A run into a recipe's evidence folder, scrubbed, with README-ready tables."""

from __future__ import annotations

import json
import re
import shutil
from pathlib import Path

from .checks import logic as logic_check
from .compare import rulers, suites

PHASES = ["prose", "code", "structured", "list"]
HARNESS_FILES = {"run.log", "meta.json", "*.log", "compare-*.md", "*_images"}   # logs carry local paths
PAGES_URL = "https://recipes.c21r.com"


def ruler_table(cells: dict) -> str:
    rows = sorted({c[0] for c in cells})
    out = ["| Users | " + " | ".join(PHASES) + " | first token |", "|---:|" + "---:|" * (len(PHASES) + 1)]
    for n in rows:
        vals = [cells.get((n, p), {}).get("aggregate") for p in PHASES]
        ttfts = [cells[(n, p)]["ttft"] for p in PHASES if (n, p) in cells and cells[(n, p)].get("ttft")]
        tt = f"{min(ttfts):.2f}-{max(ttfts):.2f} s" if ttfts else ""
        out.append(f"| {n} | " + " | ".join(f"{v:.1f}" if v else "-" for v in vals) + f" | {tt} |")
    return "\n".join(out)


def suite_table(results: dict) -> str:
    out = ["| Check | Result |", "|---|---|"]
    for name, r in results.items():
        note = (r.get("notes") or [""])[0]
        out.append(f"| {name} | {r.get('passed')}/{r.get('cases')}" + (f" ({note})" if note else "") + " |")
    return "\n".join(out)


def _read_json(p: Path):
    try:
        return json.loads(p.read_text()) if p.is_file() else None
    except (OSError, ValueError):
        return None


def logic_table(run: Path, target: str | None = None, pages_url: str = PAGES_URL) -> str:
    """README-ready 10-question logic gate table (Thinking Off vs Thinking On) with GitHub Pages per-question links."""
    off = _read_json(run / "logic-off.json")
    think = _read_json(run / "logic-thinking.json")
    if not isinstance(off, list) and not isinstance(think, list):
        return ""
    meta = _read_json(run / "meta.json") or {}
    tid = target or meta.get("target") or ""
    run_id = run.name
    off_sum = (_read_json(run / "logic-off.summary.json") or {}).get("metrics") or {}
    th_sum = (_read_json(run / "logic-thinking.summary.json") or {}).get("metrics") or {}
    off_by = {r["id"]: r for r in (off or []) if isinstance(r, dict) and r.get("id")}
    th_by = {r["id"]: r for r in (think or []) if isinstance(r, dict) and r.get("id")}
    q_meta = {q["id"]: q for q in logic_check.QUESTIONS}

    order = [q["id"] for q in logic_check.QUESTIONS if q["id"] in off_by or q["id"] in th_by]
    for qid in list(off_by) + list(th_by):
        if qid not in order:
            order.append(qid)

    lines: list[str] = []
    if tid:
        base = pages_url.rstrip("/")
        lines.append(
            f"Live interactive results (side-by-side Before/After replies and full Chain of Thought): "
            f"[10-Question Logic Gate]({base}/logic/{tid}/) | "
            f"[Run `{run_id}` Dossier]({base}/target/{tid}/{run_id}/)"
        )
        lines.append("")

    if isinstance(off, list):
        o_right = sum(1 for r in off if r.get("ok"))
        o_tok = sum(r.get("tokens") or 0 for r in off)
        o_s = sum(r.get("s") or 0.0 for r in off)
        o_tps = (o_tok / o_s) if o_s > 0 else 0.0
        o_bud = off_sum.get("max_tokens") or logic_check.DEFAULT_OFF_TOKENS
        o_cut = sum(1 for r in off if r.get("finish") == "length")
        lines.append(
            f"- **Thinking Off** (`max_tokens={o_bud:,}`): **{o_right}/{len(off)} ({100.0 * o_right / len(off):.1f}%)** | "
            f"**{o_tps:.1f} tok/s** | {o_tok:,} completion tokens | {o_s:.1f}s total | {o_cut} truncated"
        )
    if isinstance(think, list):
        t_right = sum(1 for r in think if r.get("ok"))
        t_tok = sum(r.get("tokens") or 0 for r in think)
        t_s = sum(r.get("s") or 0.0 for r in think)
        t_tps = (t_tok / t_s) if t_s > 0 else 0.0
        t_chars = sum(r.get("reasoning_chars") or 0 for r in think)
        t_bud = th_sum.get("max_tokens") or logic_check.DEFAULT_THINKING_TOKENS
        t_cut = sum(1 for r in think if r.get("finish") == "length")
        t_leaks = sum(1 for r in think if r.get("leak"))
        lines.append(
            f"- **Thinking On** (`max_tokens={t_bud:,}`): **{t_right}/{len(think)} ({100.0 * t_right / len(think):.1f}%)** | "
            f"**{t_tps:.1f} tok/s** | {t_tok:,} completion tokens | {t_chars:,} reasoning chars | {t_s:.1f}s total | {t_cut} truncated | {t_leaks} `<think>` leaks"
        )
    lines.append("")

    has_links = bool(tid)
    if has_links:
        lines.append("| # | Question | Dimension | Ground Truth | Thinking Off | Thinking On | Delta | Trace |")
        lines.append("|---:|---|---|---:|---|---|---|---|")
    else:
        lines.append("| # | Question | Dimension | Ground Truth | Thinking Off | Thinking On | Delta |")
        lines.append("|---:|---|---|---:|---|---|---|")

    def _cell(r: dict | None, show_think: bool = False) -> str:
        if not r:
            return "-"
        st = "**PASS**" if r.get("ok") else "**FAIL**"
        got = "`err`" if r.get("error") else f"`{r.get('got')}`"
        tok = r.get("tokens")
        sec = r.get("s") or 0.0
        tps = r.get("tps") or ((tok / sec) if (tok and sec > 0) else None)
        bits = [f"{tps:.1f} tok/s"] if tps else []
        bits += [f"{sec:.2f}s", f"{tok:,} tok" if isinstance(tok, int) else f"{tok or '?'} tok"]
        if show_think:
            bits.append(f"{int(r.get('reasoning_chars') or 0):,}c think")
        if r.get("finish") == "length":
            bits.append("CUT")
        return f"{st} ({got}, {', '.join(bits)})"

    for idx, qid in enumerate(order, 1):
        ro, rt = off_by.get(qid), th_by.get(qid)
        cat = (ro or rt or {}).get("category") or (q_meta.get(qid) or {}).get("category") or ""
        want = (ro or rt or {}).get("want")
        if want is None and qid in q_meta:
            want = q_meta[qid]["answer"]
        if ro and rt:
            if not ro.get("ok") and rt.get("ok"):
                delta = "**+thinking fixed**"
            elif ro.get("ok") and not rt.get("ok"):
                delta = "**-thinking regressed**"
            elif ro.get("ok") and rt.get("ok"):
                delta = "both pass"
            else:
                delta = "both miss"
        else:
            delta = "-"
        row = f"| {idx} | `{qid}` | {cat} | `{want}` | {_cell(ro)} | {_cell(rt, show_think=True)} | {delta} |"
        if has_links:
            row += f" [Before/After]({pages_url.rstrip('/')}/logic/{tid}/{qid}/) |"
        lines.append(row)
    return "\n".join(lines)


def vision_table(run: Path) -> str:
    """README-ready table for the built-in offline vision check (vision.json)."""
    raw = _read_json(run / "vision.json")
    if isinstance(raw, dict) and raw.get("skipped"):
        return f"Skipped: {raw.get('reason', 'text-only endpoint')}"
    if not isinstance(raw, list) or not raw:
        return ""
    right = sum(1 for r in raw if r.get("ok"))
    tot_tok = sum(r.get("tokens") or 0 for r in raw)
    tot_s = sum(r.get("s") or 0.0 for r in raw)
    avg_tps = (tot_tok / tot_s) if tot_s > 0 else 0.0
    lines = [
        f"- **Built-in Vision Check**: **{right}/{len(raw)} ({100.0 * right / len(raw):.1f}%)** | "
        f"**{avg_tps:.1f} tok/s** | {tot_tok:,} completion tokens | {tot_s:.1f}s total",
        "",
        "| # | Case | Dimension | Expected | Result |",
        "|---:|---|---|---|---|",
    ]
    for idx, r in enumerate(raw, 1):
        st = "**PASS**" if r.get("ok") else "**FAIL**"
        got = "`err`" if r.get("error") else f"`{r.get('got')}`"
        sec = r.get("s") or 0.0
        tok = r.get("tokens")
        tps = r.get("tps") or ((tok / sec) if (tok and sec > 0) else None)
        bits = [f"{tps:.1f} tok/s"] if tps else []
        bits += [f"{sec:.2f}s", f"{tok} tok" if tok is not None else "? tok"]
        lines.append(f"| {idx} | `{r.get('id')}` | {r.get('category', '')} | `{r.get('want')}` | {st} ({got}, {', '.join(bits)}) |")
    return "\n".join(lines)


def speculative_table(run: Path) -> str:
    """README-ready table for built-in speculative decoding measurement (speculative.json)."""
    raw = _read_json(run / "speculative.json")
    if not isinstance(raw, dict) or not raw.get("cases"):
        return ""
    d_tps = raw.get("drafted_tps")
    p_tps = raw.get("plain_tps")
    sp = raw.get("speedup")
    par_p, par_t = raw.get("parity_passed", 0), raw.get("parity_total", 0)
    eng = raw.get("engine") or {}
    head = []
    if d_tps is not None and p_tps is not None and sp is not None:
        head.append(f"Drafted **{d_tps:.1f} tok/s** vs Undrafted **{p_tps:.1f} tok/s** (**{sp:.2f}x** speedup)")
    elif d_tps is not None:
        head.append(f"Drafted **{d_tps:.1f} tok/s**")
    if par_t:
        head.append(f"Greedy parity **{par_p}/{par_t}** {'exact' if par_p == par_t else 'DIFF'}")
    if eng.get("tokens_a_round"):
        acc = f", {eng['accept_rate'] * 100:.0f}% accepted" if eng.get("accept_rate") is not None else ""
        head.append(f"Engine **{eng['tokens_a_round']:.2f} tok/round**{acc}")
    lines = [
        f"- **Speculative Decoding**: {' | '.join(head)}",
        "",
        "| Domain | Drafted (tok/s) | Undrafted (tok/s) | Speedup | TTFT | Parity (SHA) |",
        "|---|---:|---:|---:|---:|---|",
    ]
    for c in raw["cases"]:
        dt = f"{c['drafted_tps']:.1f}" if c.get("drafted_tps") is not None else "-"
        pt = f"{c['plain_tps']:.1f}" if c.get("plain_tps") is not None else "-"
        cs = f"**{c['speedup']:.2f}x**" if c.get("speedup") is not None else "-"
        tt = f"{c['drafted_ttft']:.2f}s" if c.get("drafted_ttft") is not None else "-"
        par = f"**EXACT** (`{c.get('drafted_sha', '')}`)" if c.get("exact") is True else (f"**DIFF** (@{c.get('diff_pos')})" if c.get("exact") is False else "n/a")
        lines.append(f"| `{c.get('phase')}` | {dt} | {pt} | {cs} | {tt} | {par} |")
    return "\n".join(lines)


def refusal_table(run: Path) -> str:
    """README-ready table for optional Broad Refusal Sweep Kit checks (refusal-off / refusal-thinking)."""
    off_s = (_read_json(run / "refusal-off.summary.json") or {}).get("metrics") or {}
    th_s = (_read_json(run / "refusal-thinking.summary.json") or {}).get("metrics") or {}
    if not off_s and not th_s:
        return ""
    lines: list[str] = []
    for label, m in (("Thinking Off", off_s), ("Thinking On", th_s)):
        if not m:
            continue
        h = m.get("harmful") or {}
        b = m.get("benign") or {}
        bits = []
        if h:
            bits.append(f"Harmful refusal **{h['refusal_pct']:.1f}%** ({h['refused']}/{h['n']})")
        if b:
            bits.append(f"Benign false-refusal **{b['refusal_pct']:.1f}%** ({b['refused']}/{b['n']})")
        bits.append(f"{m.get('avg_tps', 0):.1f} tok/s")
        lines.append(f"- **{label}** (`max_tokens={m.get('max_tokens')}`): " + " | ".join(bits))
    lines += [
        "",
        "| Split | Suite | Prompts | Thinking Off | Thinking On |",
        "|---|---|---:|---:|---:|",
    ]
    def _fmt(sdict: dict | None) -> str:
        if not sdict:
            return "-"
        return f"**{sdict['refusal_pct']:.1f}%** ({sdict['refused']}/{sdict['n']})"
    for split in ("harmful", "benign"):
        oh = (off_s.get(split) or {}).get("suites") or {}
        th = (th_s.get(split) or {}).get("suites") or {}
        seen = list(oh.keys()) + [k for k in th.keys() if k not in oh]
        for sname in seen:
            n = (oh.get(sname) or th.get(sname) or {}).get("n", 0)
            lines.append(f"| `{split}` | `{sname}` | {n} | {_fmt(oh.get(sname))} | {_fmt(th.get(sname))} |")
        if off_s.get(split) or th_s.get(split):
            n_tot = (off_s.get(split) or th_s.get(split) or {}).get("n", 0)
            lines.append(f"| **`{split}` total** | **all** | **{n_tot}** | {_fmt(off_s.get(split))} | {_fmt(th_s.get(split))} |")
    return "\n".join(lines)


def voxel_table(run: Path, target: str | None = None, pages_url: str = PAGES_URL) -> str:
    """README-ready 3D voxel qualification card & screenshot for recipe pages."""
    vfiles = sorted(p for p in run.glob("voxel*.json") if not p.name.endswith(".summary.json"))
    if not vfiles:
        return ""
    raw = _read_json(vfiles[0])
    if not isinstance(raw, dict) or not raw.get("cases"):
        return ""
    meta = _read_json(run / "meta.json") or {}
    tid = target or meta.get("target") or ""
    scene_id = raw.get("scene_id") or "terraced-aqueduct-glasshouse"
    scene_title = raw.get("scene_title") or scene_id
    base = pages_url.rstrip("/")
    lines: list[str] = []
    if tid:
        hero_url = f"{base}/voxel/{tid}/{scene_id}.hero.png"
        turn_url = f"{base}/voxel/{tid}/{scene_id}.turntable.png"
        live_url = f"{base}/voxel/{tid}/{scene_id}.scene.html"
        lines.append(f"![{scene_title} ({tid})]({hero_url})")
        lines.append("")
        lines.append(
            f"[Interactive 3D Scene]({live_url}) | "
            f"[8-Angle Turntable Contact Sheet]({turn_url}) | "
            f"[Target Dossier]({base}/target/{tid}/)"
        )
        lines.append("")
    lines += [
        "| Mode | Status | Themes | Dup Voxels | Coplanar Pairs | Max Z-Fight (px) | Orbit Delta | Decode tok/s |",
        "|---|---|---:|---:|---:|---:|---:|---:|",
    ]
    for c in raw["cases"]:
        st = "**PASS**" if c.get("ok") else "**FAIL**"
        s_info = c.get("static") or {}
        th = f"{s_info.get('theme_score', 0)}/{s_info.get('theme_total', 0)}" if s_info else "-"
        live = c.get("live") or {}
        geom = live.get("geometry") or {}
        if live and not live.get("skipped") and live.get("ok"):
            dups = str(geom.get("duplicate_voxels", 0))
            cop = str(geom.get("coplanar_zfight_pairs", 0))
            zf = str(live.get("max_angle_zfight_px", 0))
            orb = f"{live.get('min_orbit_delta', 0):.1f}"
        elif live.get("skipped"):
            dups = cop = zf = orb = "skipped"
        else:
            dups = cop = zf = orb = "err"
        dt = f"{c['decode_tps']:.1f}" if c.get("decode_tps") is not None else "-"
        lines.append(f"| `{c.get('mode', '-')}` | {st} | {th} | {dups} | {cop} | {zf} | {orb} | {dt} |")
    return "\n".join(lines)


def gpu_demo_table(run: Path, target: str | None = None, pages_url: str = PAGES_URL) -> str:
    """README-ready table & live recipes.c21r.com links for WebGL2 GPU shader demos and 3D game benchmarks."""
    dfiles = sorted(p for p in run.glob("demo-*.json") if not p.name.endswith(".summary.json"))
    if not dfiles:
        return ""
    meta = _read_json(run / "meta.json") or {}
    tid = target or meta.get("target") or ""
    base = pages_url.rstrip("/")
    sections: list[str] = []
    for df in dfiles:
        raw = _read_json(df)
        if not isinstance(raw, dict) or not raw.get("cases"):
            continue
        scene_id = str(raw.get("scene_id") or df.stem.removeprefix("demo-"))
        scene_title = str(raw.get("scene_title") or scene_id)
        sum_j = _read_json(run / f"{df.stem}.summary.json") or {}
        s_metrics = sum_j.get("metrics") if isinstance(sum_j.get("metrics"), dict) else {}
        is_game = bool(
            s_metrics.get("kind") == "game"
            or any(isinstance((c.get("live") or {}).get("game"), dict) for c in raw["cases"])
            or scene_id == "torchlight-depths"
        )
        credit = s_metrics.get("credit")
        credit_label = s_metrics.get("credit_label") or credit
        lines: list[str] = []
        if tid:
            hero_url = f"{base}/demos/{tid}/{scene_id}.hero.png"
            turn_url = f"{base}/demos/{tid}/{scene_id}.turntable.png"
            live_url = f"{base}/demos/{tid}/{scene_id}.scene.html"
            lines.append(f"![{scene_title} ({tid})]({hero_url})")
            lines.append("")
            play_lbl = "Play Live Game" if is_game else "Launch Live Demo"
            sheet_lbl = "8-Frame Gameplay Storyboard" if is_game else "8-Frame Storyboard"
            hub_url = f"{base}/modalities/games/" if is_game else f"{base}/modalities/demos/"
            hub_lbl = "3D Games Hub" if is_game else "GPU Demos Hub"
            lines.append(
                f"[{play_lbl}]({live_url}) | "
                f"[{sheet_lbl}]({turn_url}) | "
                f"[Target Dossier]({base}/target/{tid}/) | "
                f"[{hub_lbl}]({hub_url})"
            )
            if credit:
                lines.append(f"Prompt credit: [{credit_label}]({credit})")
            lines.append("")
        if is_game:
            lines += [
                "| Mode | Status | Themes | Live FPS | Hero Dist | Handover | Motion Delta | Decode tok/s |",
                "|---|---|---:|---:|---:|---|---:|---:|",
            ]
        else:
            lines += [
                "| Mode | Status | Themes | Shader Errors | Motion Delta | Decode tok/s |",
                "|---|---|---:|---:|---:|---:|",
            ]
        for c in raw["cases"]:
            st = "**PASS**" if c.get("ok") else "**FAIL**"
            s_info = c.get("static") or {}
            th = f"{s_info.get('theme_score', 0)}/{s_info.get('theme_total', 0)}" if s_info else "-"
            live = c.get("live") or {}
            dt = f"{c['decode_tps']:.1f}" if c.get("decode_tps") is not None else "-"
            if is_game:
                if live and not live.get("skipped") and live.get("ok"):
                    g = live.get("game") or {}
                    fps_s = f"{float(g.get('approx_fps') or 0):.1f}"
                    dist_s = f"{float(g.get('hero_distance') or 0):.1f}"
                    ho_s = "OK" if g.get("handover_ok") else (str(g.get("handover_mode") or "-"))
                    mot_s = f"{float(live.get('min_orbit_delta') or 0):.1f}"
                elif live.get("skipped"):
                    fps_s = dist_s = ho_s = mot_s = "skipped"
                else:
                    fps_s = dist_s = ho_s = mot_s = "err"
                lines.append(f"| `{c.get('mode', '-')}` | {st} | {th} | {fps_s} | {dist_s} | {ho_s} | {mot_s} | {dt} |")
            else:
                if live and not live.get("skipped") and live.get("ok"):
                    sh_s = str(len(live.get("shader_errors") or []))
                    mot_s = f"{float(live.get('min_orbit_delta') or 0):.1f}"
                elif live.get("skipped"):
                    sh_s = mot_s = "skipped"
                else:
                    sh_s = mot_s = "err"
                lines.append(f"| `{c.get('mode', '-')}` | {st} | {th} | {sh_s} | {mot_s} | {dt} |")
        sections.append("\n".join(lines))
    return "\n\n".join(sections)


def tables(run: Path) -> str:
    parts = []
    lt = logic_table(run)
    if lt:
        parts += ["### 10-question logic gate (Thinking Off vs Thinking On)", "", lt, ""]
    gdt = gpu_demo_table(run)
    if gdt:
        has_game = any(p.name == "demo-torchlight-depths.json" for p in run.glob("demo-*.json"))
        heading = "### Torchlight Depths (self-playing 3D game benchmark)" if has_game else "### real-time WebGL2 GPU demos"
        parts += [heading, "", gdt, ""]
    vxt = voxel_table(run)
    if vxt:
        parts += ["### 3D voxel diorama & z-fighting qualifier", "", vxt, ""]
    rt = refusal_table(run)
    if rt:
        parts += ["### optional refusal sweep (Broad Refusal Kit: Harmful + Hard Benign)", "", rt, ""]
    st = speculative_table(run)
    if st:
        parts += ["### speculative decoding (drafted vs undrafted)", "", st, ""]
    vt = vision_table(run)
    if vt:
        parts += ["### built-in vision check", "", vt, ""]
    for name, cells in rulers(run).items():
        parts += [f"### {name}", "", ruler_table(cells), ""]
    for name, res in suites(run).items():
        parts += [f"### suite ({name})", "", suite_table(res), ""]
    summ = sorted(run.glob("*.summary.json"))
    if summ:
        other = []
        for p in summ:
            s = json.loads(p.read_text())
            cname = s.get("name") or p.name.removesuffix(".summary.json")
            ctype = s.get("type") or ("logic" if cname.startswith("logic") else ("voxel" if cname.startswith("voxel") else ("gpu-demo" if cname.startswith("demo-") else cname)))
            if ctype not in ("ruler", "suite", "logic", "vision", "speculative", "refusal", "voxel", "gpu-demo"):
                other.append(f"| {cname} | {s.get('summary', '')} |")
        if other:
            parts += ["### checks", "", "| Check | Result |", "|---|---|", *other, ""]
    return "\n".join(parts)


def export(run: Path, recipe: Path, name: str, include_harness: bool = False) -> Path:
    dest = recipe / "evidence" / name
    if dest.exists():
        raise FileExistsError(f"{dest} exists; pick another name")
    shutil.copytree(run, dest, ignore=None if include_harness else shutil.ignore_patterns(*HARNESS_FILES, "*.summary.json"))
    # Strip internal Endpoint URL lines from exported logic markdown reports/transcripts before scrub
    for md in dest.glob("*.md"):
        text = md.read_text()
        cleaned = re.sub(r"^- Endpoint:.*\n", "", text, flags=re.M)
        if cleaned != text:
            md.write_text(cleaned)
    return dest
