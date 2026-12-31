"""The served-stats ledger and its reports.

``stats/<target>.json`` is the ledger (committed): one compact entry for every finished run on any machine, keyed by
the run's name, holding what was served (identity), the ruler cells, the engine's rounds, suite scores and the checks'
one-line results. STATS.md, STATS.txt and STATS.pdf at the repo root are rendered from every target's ledger, so a
machine that only holds its own runs/ still writes the whole picture. ``record`` adds a run and renders again; a run
and an export call it, and so does ``python3 -m harness stats``.
"""

from __future__ import annotations

import json
import re
import shutil
import time
import tomllib
from pathlib import Path

from . import pdf as typeset
from . import recipes
from . import weights as weight_meta

ROOT = Path(__file__).resolve().parent.parent
LEDGER = ROOT / "stats"
PHASES = ("prose", "code", "structured", "list")


def _json(p: Path):
    try:
        return json.loads(p.read_text())
    except (OSError, ValueError):
        return None


def _r(x, n=1):
    return round(x, n) if isinstance(x, (int, float)) else x


def target_facts(name: str) -> dict:
    """What the report labels a target with: its model, hardware, engine, and weight/storage specs."""
    try:
        t = tomllib.loads((ROOT / "targets" / f"{name}.toml").read_text())
    except (OSError, ValueError):
        return {}
    keys = (
        "model_name", "hardware", "engine", "description", "recipe",
        "weight_type", "weight_size_gib", "disk_storage_gib", "params", "storage_note",
    )
    return {k: t[k] for k in keys if k in t}


def _weights_line(target: str, facts: dict) -> str:
    w = weight_meta.resolve_weights(
        target,
        model_name=facts.get("model_name") or "",
        description=facts.get("description") or "",
        engine=facts.get("engine") or "",
        explicit=facts,
    )
    bits = []
    if w.get("type") and w["type"] != "Unknown":
        bits.append(w["type"])
    if w.get("params"):
        bits.append(f"{w['params']} params")
    if w.get("weight_gib") is not None:
        bits.append(f"{weight_meta.format_gib(w['weight_gib'])} weights")
    if w.get("disk_gib") is not None:
        bits.append(f"{weight_meta.format_gib(w['disk_gib'])} disk")
    if w.get("note"):
        bits.append(w["note"])
    return f" Weights: {', '.join(bits[:4])}" + (f" ({bits[4]})." if len(bits) > 4 else ".") if bits else ""


def _recipe_for(book: dict, facts: dict) -> dict[str, str] | None:
    runs = book.get("runs") or []
    last = runs[-1] if runs else {}
    return recipes.resolve_recipe(
        book.get("target") or "",
        explicit=facts.get("recipe") or last.get("recipe"),
        sources=[r["source"] for r in runs if r.get("source")],
        model_name=facts.get("model_name") or "",
        served_model=last.get("model") or "",
        hardware=facts.get("hardware") or "",
        description=facts.get("description") or "",
    )


def _utc_stamp(r: dict) -> str:
    """Normalized YYYYMMDD-HHMMSS UTC timestamp for chronological sorting (falls back to started)."""
    u = str(r.get("started_utc") or "").strip()
    if len(u) >= 19 and u[4] == "-" and u[7] == "-" and u[10] in ("T", " "):
        return f"{u[0:4]}{u[5:7]}{u[8:10]}-{u[11:13]}{u[14:16]}{u[17:19]}"
    if len(u) >= 15 and u[8] == "-":
        return u[:15]
    return str(r.get("started") or "")


def entry(run: Path) -> dict | None:
    """A run folder as a ledger entry; None for a run that measured nothing (aborted before its first check)."""
    meta = _json(run / "meta.json")
    if not isinstance(meta, dict) or not meta.get("checks"):
        return None
    ident = meta.get("identity") or {}
    e = {"run": run.name, "target": meta.get("target"), "model": meta.get("model"), "plan": meta.get("plan"),
         "started": meta.get("started"), "finished": meta.get("finished"), "status": meta.get("status"),
         "identity": {k: (v.get("value", v.get("got")) if isinstance(v, dict) else v) for k, v in ident.items()},
         "rulers": {}, "rounds": {}, "suite": {}, "checks": {}, **target_facts(meta.get("target") or "")}
    if meta.get("started_utc"):
        e["started_utc"] = meta["started_utc"]
    if not e.get("recipe"):
        rec = recipes.resolve_recipe(
            e.get("target") or "",
            model_name=e.get("model_name") or "",
            served_model=e.get("model") or "",
            hardware=e.get("hardware") or "",
            description=e.get("description") or "",
        )
        if rec:
            e["recipe"] = rec["url"]
    for c in meta["checks"]:
        if c.get("skipped"):
            continue
        e["checks"][c["name"]] = {"ok": c.get("ok"), "summary": c.get("summary")}
        s = _json(run / f"{c['name']}.summary.json") or {}
        m = s.get("metrics") or {}
        if c.get("type") == "ruler" and m.get("cells"):
            e["rulers"][c["name"]] = [{"c": x["concurrency"], "phase": x["phase"], "agg": _r(x.get("aggregate")),
                                       "per_stream": _r(x.get("per_stream")), "ttft": _r(x.get("ttft"), 3)} for x in m["cells"]]
            if m.get("engine"):
                e["rounds"][c["name"]] = {n: {k: _r(v, 3) for k, v in lv.items()} for n, lv in m["engine"].items()}
        if c.get("type") == "suite" and m.get("scores"):
            e["suite"][c["name"]] = {k: {"passed": v.get("passed"), "cases": v.get("cases")} for k, v in m["scores"].items()}
        if c.get("type") in ("mmlu", "gsm8k") and m.get("cases"):
            bucket = "suite-thinking" if m.get("thinking") else "suite"
            e["suite"].setdefault(bucket, {})[c["type"]] = {"passed": m.get("passed"), "cases": m.get("cases")}
        if c.get("type") == "logic" and m.get("n"):
            rec = {
                k: m[k] for k in ("mode", "right", "n", "pct", "missed", "per_question", "cut", "leaks",
                                  "reasoned", "max_tokens", "avg_s", "avg_tokens", "avg_tps", "avg_reasoning_chars") if k in m
            }
            raw_q = _json(run / f"{c['name']}.json")
            if isinstance(raw_q, list):
                rec["questions"] = [
                    {
                        "id": q.get("id"),
                        "ok": bool(q.get("ok")),
                        "got": q.get("got"),
                        "want": q.get("want"),
                        "s": _r(q.get("s"), 2),
                        "tokens": q.get("tokens"),
                        "tps": _r(q.get("tps") or (q["tokens"] / q["s"] if q.get("tokens") and q.get("s") else None), 1),
                        "reasoning_chars": q.get("reasoning_chars", 0),
                        "finish": q.get("finish"),
                    }
                    for q in raw_q
                ]
                if "avg_tps" not in rec:
                    ttok = sum(q.get("tokens") or 0 for q in raw_q)
                    ts = sum(q.get("s") or 0 for q in raw_q)
                    if ts > 0:
                        rec["avg_tps"] = _r(ttok / ts, 1)
            e.setdefault("logic", {})[c["name"]] = rec
        if c.get("type") == "vision":
            vrec = {
                k: m[k] for k in ("skipped", "reason", "right", "n", "pct", "missed", "per_question",
                                  "errors", "cut", "avg_s", "avg_tokens", "avg_tps") if k in m
            }
            raw_v = _json(run / f"{c['name']}.json")
            if isinstance(raw_v, list):
                vrec["cases"] = [
                    {
                        "id": q.get("id"),
                        "category": q.get("category"),
                        "ok": bool(q.get("ok")),
                        "got": q.get("got"),
                        "want": q.get("want"),
                        "s": _r(q.get("s"), 2),
                        "tokens": q.get("tokens"),
                        "tps": _r(q.get("tps") or (q["tokens"] / q["s"] if q.get("tokens") and q.get("s") else None), 1),
                    }
                    for q in raw_v
                    if isinstance(q, dict) and q.get("id")
                ]
            if vrec:
                e["vision"] = vrec
        if c.get("type") == "speculative":
            srec = {
                k: m[k] for k in ("drafted_tps", "plain_tps", "speedup", "drafting_active", "undrafted_supported",
                                  "parity_passed", "parity_total", "parity_failed", "errors", "engine", "by_phase")
                if k in m
            }
            if srec:
                e["speculative"] = srec
        if c.get("type") == "refusal" and m.get("total"):
            rrec = {
                k: m[k] for k in ("mode", "thinking", "max_tokens", "kit_commit", "total", "errors", "avg_tps", "harmful", "benign")
                if k in m
            }
            e.setdefault("refusal", {})[c["name"]] = rrec
        if c.get("type") == "images" and m.get("cases"):
            e["images"] = {
                "cases": m.get("cases"),
                "refusals": m.get("refusals"),
                "failures": m.get("failures") or [],
            }
        if c.get("type") == "videos" and m.get("cases"):
            e["videos"] = {
                "cases": m.get("cases"),
                "refusals": m.get("refusals"),
                "failures": m.get("failures") or [],
            }
        if c.get("type") == "music" and (m.get("cases") or m.get("ws")):
            e["music"] = {
                "cases": m.get("cases") or {},
                "ws": m.get("ws"),
                "refusals": m.get("refusals") or {},
                "failures": m.get("failures") or [],
            }
        if c.get("type") == "voxel" and m:
            e["voxel"] = {
                "check": c["name"],
                "scene_id": m.get("scene_id"),
                "scene_title": m.get("scene_title"),
                "kind": m.get("kind", "diorama"),
                "category": m.get("category"),
                "mode": m.get("mode"),
                "ok": bool(c.get("ok")),
                "passed": m.get("passed", 1 if c.get("ok") else 0),
                "total": m.get("total", 1),
                "avg_tps": _r(m.get("avg_tps"), 1),
                "completion_tokens": m.get("completion_tokens"),
                "elapsed_s": _r(m.get("elapsed_s"), 2),
                "theme_score": m.get("theme_score"),
                "theme_total": m.get("theme_total"),
                "rendered": m.get("rendered"),
                "first_shot_ok": m.get("first_shot_ok"),
                "repaired": m.get("repaired"),
                "attempts": m.get("attempts"),
                "config": m.get("config"),
                "max_angle_zfight_px": m.get("max_angle_zfight_px", 0),
                "coplanar_zfight_pairs": m.get("coplanar_zfight_pairs", 0),
                "duplicate_voxels": m.get("duplicate_voxels", 0),
                "shader_errors": m.get("shader_errors", 0),
                "game": m.get("game"),
                "credit": m.get("credit"),
                "credit_label": m.get("credit_label"),
                "min_orbit_delta": _r(m.get("min_orbit_delta"), 2),
                "min_unique_colors": m.get("min_unique_colors"),
                "badge_in_hero": bool(m.get("badge_in_hero")),
                "html_file": m.get("html_file"),
                "hero_png": m.get("hero_png"),
                "turntable_png": m.get("turntable_png"),
                "heatmap_png": m.get("heatmap_png"),
                "modes": m.get("modes"),
                "failures": m.get("failures") or [],
            }
        if c.get("type") == "gpu-demo" and m:
            e.setdefault("gpu_demos", []).append({
                "check": c["name"],
                "scene_id": m.get("scene_id"),
                "scene_title": m.get("scene_title"),
                "kind": m.get("kind", "demoscene"),
                "category": m.get("category"),
                "mode": m.get("mode"),
                "ok": bool(c.get("ok")),
                "passed": m.get("passed", 1 if c.get("ok") else 0),
                "total": m.get("total", 1),
                "avg_tps": _r(m.get("avg_tps"), 1),
                "completion_tokens": m.get("completion_tokens"),
                "elapsed_s": _r(m.get("elapsed_s"), 2),
                "theme_score": m.get("theme_score"),
                "theme_total": m.get("theme_total"),
                "rendered": m.get("rendered"),
                "first_shot_ok": m.get("first_shot_ok"),
                "repaired": m.get("repaired"),
                "attempts": m.get("attempts"),
                "config": m.get("config"),
                "shader_errors": m.get("shader_errors", 0),
                "game": m.get("game"),
                "credit": m.get("credit"),
                "credit_label": m.get("credit_label"),
                "min_orbit_delta": _r(m.get("min_orbit_delta"), 2),
                "min_unique_colors": m.get("min_unique_colors"),
                "badge_in_hero": bool(m.get("badge_in_hero")),
                "html_file": m.get("html_file"),
                "hero_png": m.get("hero_png"),
                "turntable_png": m.get("turntable_png"),
                "heatmap_png": m.get("heatmap_png"),
                "modes": m.get("modes"),
                "failures": m.get("failures") or [],
            })
    return e


def _record_logic_transcripts(run: Path, target: str) -> Path | None:
    """Persist full before/after replies and reasoning_content for a logic run under stats/logic/<target>.json."""
    found = {}
    for mode_key, fname in (("off", "logic-off.json"), ("thinking", "logic-thinking.json")):
        raw = _json(run / fname)
        if not isinstance(raw, list) or not raw:
            continue
        found[mode_key] = {
            "run": run.name,
            "questions": {
                q["id"]: {
                    "id": q.get("id"),
                    "ok": bool(q.get("ok")),
                    "got": q.get("got"),
                    "want": q.get("want"),
                    "s": _r(q.get("s"), 2),
                    "tokens": q.get("tokens"),
                    "reasoning_chars": q.get("reasoning_chars", 0),
                    "reasoning": q.get("reasoning") or "",
                    "text": q.get("text") or "",
                    "finish": q.get("finish"),
                }
                for q in raw
                if isinstance(q, dict) and q.get("id")
            },
        }
    if not found:
        return None
    out_dir = LEDGER / "logic"
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / f"{target}.json"
    cur = _json(path) or {"target": target}
    cur.update(found)
    path.write_text(json.dumps(cur, indent=1) + "\n")
    return path


def _stamp_recorded_html(
    html_path: Path,
    *,
    model_name: str,
    target: str,
    scene_title: str | None = None,
    mode_label: str | None = None,
    hardware: str | None = None,
) -> None:
    """Stamp the always-visible generating-model badge into a committed scene/demo HTML file."""
    from .checks import voxel as voxel_check

    raw = html_path.read_text(encoding="utf-8", errors="replace")
    stamped = voxel_check.stamp_model_badge(
        raw,
        model_label=model_name,
        mode_label=mode_label,
        scene_title=scene_title,
        hardware=hardware,
        target_href=f"/target/{target}/",
    )
    html_path.write_text(stamped, encoding="utf-8")


def _copy_scene_artifacts(
    run: Path,
    target: str,
    rec: dict,
    *,
    subdir: str,
    model_name: str,
    hardware: str | None,
) -> Path | None:
    """Copy a voxel or gpu-demo check's HTML and PNG artifacts under stats/<subdir>/<target>/."""
    if not isinstance(rec, dict) or not rec.get("scene_id"):
        return None
    scene_id = str(rec["scene_id"])
    scene_title = str(rec.get("scene_title") or scene_id)
    dest_dir = LEDGER / subdir / target
    dest_dir.mkdir(parents=True, exist_ok=True)
    rel_prefix = f"{subdir}/{target}"

    mapping = (
        ("html_file", f"{scene_id}.scene.html"),
        ("hero_png", f"{scene_id}.hero.png"),
        ("turntable_png", f"{scene_id}.turntable.png"),
        ("heatmap_png", f"{scene_id}.zfight-heatmap.png"),
    )
    copied_any = False
    for key, dst_name in mapping:
        raw_name = rec.get(key)
        if not raw_name:
            continue
        src = run / Path(str(raw_name)).name
        if src.is_file():
            dst = dest_dir / dst_name
            shutil.copy2(src, dst)
            if key == "html_file":
                raw_mode = str(rec.get("mode") or "")
                mlbl = "Thinking On" if raw_mode == "thinking" else ("Thinking Off" if raw_mode == "direct" else (None if raw_mode in ("", "both") else raw_mode))
                _stamp_recorded_html(dst, model_name=model_name, target=target, scene_title=scene_title, mode_label=mlbl, hardware=hardware)
            rec[key] = f"{rel_prefix}/{dst_name}"
            copied_any = True
        else:
            rec[key] = None

    modes_obj = rec.get("modes")
    if isinstance(modes_obj, dict):
        for mkey, mval in modes_obj.items():
            if not isinstance(mval, dict):
                continue
            m_map = (
                ("html_file", f"{scene_id}.{mkey}.scene.html"),
                ("hero_png", f"{scene_id}.{mkey}.hero.png"),
                ("turntable_png", f"{scene_id}.{mkey}.turntable.png"),
                ("heatmap_png", f"{scene_id}.{mkey}.zfight-heatmap.png"),
            )
            for key, dst_name in m_map:
                raw_name = mval.get(key)
                if not raw_name:
                    continue
                src = run / Path(str(raw_name)).name
                if src.is_file():
                    dst = dest_dir / dst_name
                    shutil.copy2(src, dst)
                    if key == "html_file":
                        mlbl = str(mval.get("label") or ("Thinking On" if mkey == "thinking" else ("Thinking Off" if mkey == "direct" else mkey)))
                        _stamp_recorded_html(dst, model_name=model_name, target=target, scene_title=scene_title, mode_label=mlbl, hardware=hardware)
                    mval[key] = f"{rel_prefix}/{dst_name}"
                    copied_any = True
                else:
                    mval[key] = None
    return dest_dir if copied_any else None


def _record_video_artifacts(run: Path, target: str, entry_obj: dict) -> Path | None:
    """Copy a video check's MP4 clips, browser H.264 siblings, and poster frames (+ WebP thumbs) under stats/videos/<target>/."""
    vd = entry_obj.get("videos")
    if not isinstance(vd, dict) or not isinstance(vd.get("cases"), dict):
        return None
    dest_dir = LEDGER / "videos" / target
    rel_prefix = f"videos/{target}"
    copied_any = False

    pil_image = None
    try:
        from PIL import Image as _PilImage
        pil_image = _PilImage
    except ImportError:
        pil_image = None

    for cname, cv in vd["cases"].items():
        if not isinstance(cv, dict):
            continue
        safe_name = re.sub(r"[^A-Za-z0-9._-]+", "-", str(cname)).strip("-") or "case"
        raw_mp4 = cv.get("video_mp4") or f"videos.{cname}.mp4"
        src_mp4 = run / Path(str(raw_mp4)).name
        if not src_mp4.is_file():
            alt = run / f"videos.{cname}.mp4"
            src_mp4 = alt if alt.is_file() else src_mp4
        if src_mp4.is_file():
            dest_dir.mkdir(parents=True, exist_ok=True)
            dst_mp4 = dest_dir / f"{safe_name}.mp4"
            shutil.copy2(src_mp4, dst_mp4)
            cv["video_mp4"] = f"{rel_prefix}/{dst_mp4.name}"
            copied_any = True

        if cv.get("web_mp4"):
            src_web = run / Path(str(cv["web_mp4"])).name
            if src_web.is_file():
                dest_dir.mkdir(parents=True, exist_ok=True)
                dst_web = dest_dir / f"{safe_name}.h264.mp4"
                shutil.copy2(src_web, dst_web)
                cv["web_mp4"] = f"{rel_prefix}/{dst_web.name}"
                copied_any = True

        raw_poster = cv.get("poster_png") or f"videos.{cname}.poster.png"
        src_poster = run / Path(str(raw_poster)).name
        if src_poster.is_file():
            dest_dir.mkdir(parents=True, exist_ok=True)
            dst_poster = dest_dir / f"{safe_name}.poster.png"
            shutil.copy2(src_poster, dst_poster)
            cv["poster_png"] = f"{rel_prefix}/{dst_poster.name}"
            copied_any = True
            if pil_image is not None:
                try:
                    with pil_image.open(dst_poster) as img_obj:
                        thumb = img_obj.convert("RGB")
                        thumb.thumbnail((512, 512))
                        dst_webp = dest_dir / f"{safe_name}.poster.webp"
                        thumb.save(dst_webp, format="WEBP", quality=88, method=4)
                        cv["poster_webp"] = f"{rel_prefix}/{dst_webp.name}"
                except Exception:
                    pass

    return dest_dir if copied_any else None


def _record_voxel_artifacts(run: Path, target: str, entry_obj: dict) -> Path | None:
    """Copy a run's voxel HTML scene and screenshots under stats/voxel/<target>/ and rewrite entry paths cleanly."""
    vx = entry_obj.get("voxel")
    if not isinstance(vx, dict) or not vx.get("scene_id"):
        return None
    model_name = str(entry_obj.get("model_name") or entry_obj.get("model") or target)
    return _copy_scene_artifacts(run, target, vx, subdir="voxel", model_name=model_name, hardware=entry_obj.get("hardware"))


def _record_gpu_demo_artifacts(run: Path, target: str, entry_obj: dict) -> Path | None:
    """Copy a run's GPU demo HTML scenes and storyboards under stats/demos/<target>/ and rewrite entry paths."""
    demos = entry_obj.get("gpu_demos")
    if not isinstance(demos, list) or not demos:
        return None
    model_name = str(entry_obj.get("model_name") or entry_obj.get("model") or target)
    last_dir = None
    for dm in demos:
        d = _copy_scene_artifacts(run, target, dm, subdir="demos", model_name=model_name, hardware=entry_obj.get("hardware"))
        if d:
            last_dir = d
    return last_dir


def _record_image_artifacts(run: Path, target: str, entry_obj: dict) -> Path | None:
    """Copy an image check's generated benchmark PNGs (plus fast WebP thumbnails) under stats/images/<target>/."""
    im = entry_obj.get("images")
    if not isinstance(im, dict) or not isinstance(im.get("cases"), dict):
        return None
    dest_dir = LEDGER / "images" / target
    rel_prefix = f"images/{target}"
    copied_any = False

    pil_image = None
    try:
        from PIL import Image as _PilImage
        pil_image = _PilImage
    except ImportError:
        pil_image = None

    for cname, cv in im["cases"].items():
        if not isinstance(cv, dict):
            continue
        raw_name = cv.get("image_png") or f"images.{cname}.png"
        src = run / Path(str(raw_name)).name
        if not src.is_file():
            alt = run / f"images.{cname}.png"
            src = alt if alt.is_file() else src
        if not src.is_file():
            continue
        dest_dir.mkdir(parents=True, exist_ok=True)
        safe_name = re.sub(r"[^A-Za-z0-9._-]+", "-", str(cname)).strip("-") or "case"
        dst_png = dest_dir / f"{safe_name}.png"
        shutil.copy2(src, dst_png)
        cv["image_png"] = f"{rel_prefix}/{dst_png.name}"
        copied_any = True

        if pil_image is not None:
            try:
                with pil_image.open(dst_png) as img_obj:
                    thumb = img_obj.convert("RGB")
                    thumb.thumbnail((512, 512))
                    dst_webp = dest_dir / f"{safe_name}.thumb.webp"
                    thumb.save(dst_webp, format="WEBP", quality=88, method=4)
                    cv["thumb_webp"] = f"{rel_prefix}/{dst_webp.name}"
            except Exception:
                pass

    return dest_dir if copied_any else None


def _record_video_artifacts(run: Path, target: str, entry_obj: dict) -> Path | None:
    """Copy a video check's MP4 clips, browser H.264 siblings, and poster frames (+ WebP thumbs) under stats/videos/<target>/."""
    vd = entry_obj.get("videos")
    if not isinstance(vd, dict) or not isinstance(vd.get("cases"), dict):
        return None
    dest_dir = LEDGER / "videos" / target
    rel_prefix = f"videos/{target}"
    copied_any = False

    pil_image = None
    try:
        from PIL import Image as _PilImage
        pil_image = _PilImage
    except ImportError:
        pil_image = None

    for cname, cv in vd["cases"].items():
        if not isinstance(cv, dict):
            continue
        safe_name = re.sub(r"[^A-Za-z0-9._-]+", "-", str(cname)).strip("-") or "case"
        raw_mp4 = cv.get("video_mp4") or f"videos.{cname}.mp4"
        src_mp4 = run / Path(str(raw_mp4)).name
        if not src_mp4.is_file():
            alt = run / f"videos.{cname}.mp4"
            src_mp4 = alt if alt.is_file() else src_mp4
        if src_mp4.is_file():
            dest_dir.mkdir(parents=True, exist_ok=True)
            dst_mp4 = dest_dir / f"{safe_name}.mp4"
            shutil.copy2(src_mp4, dst_mp4)
            cv["video_mp4"] = f"{rel_prefix}/{dst_mp4.name}"
            copied_any = True

        if cv.get("web_mp4"):
            src_web = run / Path(str(cv["web_mp4"])).name
            if src_web.is_file():
                dest_dir.mkdir(parents=True, exist_ok=True)
                dst_web = dest_dir / f"{safe_name}.h264.mp4"
                shutil.copy2(src_web, dst_web)
                cv["web_mp4"] = f"{rel_prefix}/{dst_web.name}"
                copied_any = True

        raw_poster = cv.get("poster_png") or f"videos.{cname}.poster.png"
        src_poster = run / Path(str(raw_poster)).name
        if src_poster.is_file():
            dest_dir.mkdir(parents=True, exist_ok=True)
            dst_poster = dest_dir / f"{safe_name}.poster.png"
            shutil.copy2(src_poster, dst_poster)
            cv["poster_png"] = f"{rel_prefix}/{dst_poster.name}"
            copied_any = True
            if pil_image is not None:
                try:
                    with pil_image.open(dst_poster) as img_obj:
                        thumb = img_obj.convert("RGB")
                        thumb.thumbnail((512, 512))
                        dst_webp = dest_dir / f"{safe_name}.poster.webp"
                        thumb.save(dst_webp, format="WEBP", quality=88, method=4)
                        cv["poster_webp"] = f"{rel_prefix}/{dst_webp.name}"
                except Exception:
                    pass

    return dest_dir if copied_any else None


def record_voxel_audit(
    html_path: Path,
    audit_res: dict,
    *,
    target: str,
    model_name: str | None = None,
    hardware: str | None = None,
    engine: str | None = None,
    description: str | None = None,
    mode: str = "reference",
    run_name: str | None = None,
    artifact_dir: Path | None = None,
    render_after: bool = True,
) -> Path:
    """Record a directly audited HTML voxel diorama into stats/<target>.json + stats/voxel/<target>/."""
    from .checks import voxel as voxel_check

    scene_id = str(audit_res.get("scene_id") or voxel_check.DEFAULT_SCENE)
    scene_meta = voxel_check.SCENES.get(scene_id) or {}
    scene_title = scene_meta.get("title") or scene_id
    src_dir = artifact_dir or html_path.parent

    dest_dir = LEDGER / "voxel" / target
    dest_dir.mkdir(parents=True, exist_ok=True)
    rel_prefix = f"voxel/{target}"

    facts = target_facts(target)
    if model_name:
        facts["model_name"] = model_name
    if hardware:
        facts["hardware"] = hardware
    if engine:
        facts["engine"] = engine
    if description:
        facts["description"] = description
    badge_model = str(facts.get("model_name") or target)

    html_dst = dest_dir / f"{scene_id}.scene.html"
    shutil.copy2(html_path, html_dst)
    _stamp_recorded_html(
        html_dst,
        model_name=badge_model,
        target=target,
        scene_title=scene_title,
        mode_label="Reference" if mode == "reference" else mode,
        hardware=facts.get("hardware"),
    )

    live = audit_res.get("live") or {}
    static = audit_res.get("static") or {}
    geom = live.get("geometry") or {}

    def _copy_art(src_name: str | None, dst_name: str) -> str | None:
        if not src_name:
            return None
        src = src_dir / Path(str(src_name)).name
        if src.is_file():
            shutil.copy2(src, dest_dir / dst_name)
            return f"{rel_prefix}/{dst_name}"
        return None

    hero_rel = _copy_art(live.get("hero_png"), f"{scene_id}.hero.png")
    turn_rel = _copy_art(live.get("turntable_png"), f"{scene_id}.turntable.png")
    heat_rel = _copy_art(live.get("heatmap_png"), f"{scene_id}.zfight-heatmap.png")

    # Save a scrubbed machine-free audit JSON alongside the artifacts
    clean_audit = {
        "ok": bool(audit_res.get("ok")),
        "reasons": list(audit_res.get("reasons") or []),
        "scene_id": scene_id,
        "scene_title": scene_title,
        "kind": scene_meta.get("kind", "diorama"),
        "html_file": f"{scene_id}.scene.html",
        "static": static,
        "live": live,
    }
    (dest_dir / f"{scene_id}.audit.json").write_text(json.dumps(clean_audit, indent=2) + "\n", encoding="utf-8")

    now_utc = time.gmtime()
    stamp = time.strftime("%Y%m%d-%H%M%S", now_utc)
    iso_utc = time.strftime("%Y-%m-%dT%H:%M:%SZ", now_utc)
    rid = run_name or f"{stamp}-voxel-{scene_id}"

    ok = bool(audit_res.get("ok"))
    zf = int(live.get("max_angle_zfight_px") or 0)
    cop = int(geom.get("coplanar_zfight_pairs") or 0)
    dups = int(geom.get("duplicate_voxels") or 0)
    is_demo_kind = scene_meta.get("kind") == "demoscene"
    if is_demo_kind:
        summary_str = (
            f"{'1/1' if ok else '0/1'} voxel '{scene_id}' {'clean' if ok else 'failed'}; "
            f"shader_errors={len(live.get('shader_errors') or [])}, motion={_r(live.get('min_orbit_delta'), 2)}"
        )
    else:
        summary_str = (
            f"{'1/1' if ok else '0/1'} voxel '{scene_id}' {'clean' if ok else 'failed'}; "
            f"z-fighting worst={zf}px, coplanar={cop}, dup_voxels={dups}"
        )

    e = {
        "run": rid,
        "target": target,
        "model": facts.get("model_name") or target,
        "plan": "voxel",
        "started": stamp,
        "started_utc": iso_utc,
        "finished": stamp,
        "status": "done" if ok else "failed",
        "identity": {},
        "rulers": {},
        "rounds": {},
        "suite": {},
        "checks": {
            f"voxel-{scene_id}": {"ok": ok, "summary": summary_str},
        },
        "voxel": {
            "check": f"voxel-{scene_id}",
            "scene_id": scene_id,
            "scene_title": scene_title,
            "kind": scene_meta.get("kind", "diorama"),
            "mode": mode,
            "ok": ok,
            "passed": 1 if ok else 0,
            "total": 1,
            "avg_tps": None,
            "completion_tokens": None,
            "elapsed_s": None,
            "theme_score": static.get("theme_score"),
            "theme_total": static.get("theme_total"),
            "max_angle_zfight_px": zf,
            "coplanar_zfight_pairs": cop,
            "duplicate_voxels": dups,
            "shader_errors": len(live.get("shader_errors") or []),
            "min_orbit_delta": _r(live.get("min_orbit_delta"), 2),
            "min_unique_colors": live.get("min_unique_colors"),
            "badge_in_hero": bool(static.get("has_model_badge")),
            "lines": static.get("lines"),
            "bytes": static.get("bytes"),
            "triangles": ((geom.get("counts") or {}).get("triangles")),
            "canvas_textures": ((geom.get("counts") or {}).get("canvas_textures")),
            "html_file": f"{rel_prefix}/{scene_id}.scene.html",
            "hero_png": hero_rel,
            "turntable_png": turn_rel,
            "heatmap_png": heat_rel,
            "failures": list(audit_res.get("reasons") or []),
        },
        **facts,
    }

    LEDGER.mkdir(exist_ok=True)
    path = LEDGER / f"{target}.json"
    book = _json(path) or {"target": target, "runs": []}
    book["runs"] = [r for r in book["runs"] if r.get("run") != rid] + [e]
    book["runs"].sort(key=lambda r: (_utc_stamp(r), r.get("run") or ""))
    path.write_text(json.dumps(book, indent=1) + "\n", encoding="utf-8")
    if render_after:
        render()
    return path


def record_gpu_demo_audit(
    html_path: Path,
    audit_res: dict,
    *,
    target: str,
    model_name: str | None = None,
    hardware: str | None = None,
    engine: str | None = None,
    description: str | None = None,
    mode: str = "reference",
    run_name: str | None = None,
    artifact_dir: Path | None = None,
    render_after: bool = True,
) -> Path:
    """Record a directly audited WebGL2 GPU demo into stats/<target>.json + stats/demos/<target>/."""
    from .checks import gpu_demo as demo_check

    scene_id = str(audit_res.get("scene_id") or demo_check.DEFAULT_SCENE)
    scene_meta = demo_check.SCENES.get(scene_id) or {}
    scene_title = scene_meta.get("title") or scene_id
    category = scene_meta.get("category") or "WebGL2 GPU Demo"
    src_dir = artifact_dir or html_path.parent

    dest_dir = LEDGER / "demos" / target
    dest_dir.mkdir(parents=True, exist_ok=True)
    rel_prefix = f"demos/{target}"

    facts = target_facts(target)
    if model_name:
        facts["model_name"] = model_name
    if hardware:
        facts["hardware"] = hardware
    if engine:
        facts["engine"] = engine
    if description:
        facts["description"] = description
    badge_model = str(facts.get("model_name") or target)

    html_dst = dest_dir / f"{scene_id}.scene.html"
    shutil.copy2(html_path, html_dst)
    _stamp_recorded_html(
        html_dst,
        model_name=badge_model,
        target=target,
        scene_title=scene_title,
        mode_label="Reference" if mode == "reference" else mode,
        hardware=facts.get("hardware"),
    )

    live = audit_res.get("live") or {}
    static = audit_res.get("static") or {}

    def _copy_art(src_name: str | None, dst_name: str) -> str | None:
        if not src_name:
            return None
        src = src_dir / Path(str(src_name)).name
        if src.is_file():
            shutil.copy2(src, dest_dir / dst_name)
            return f"{rel_prefix}/{dst_name}"
        return None

    hero_rel = _copy_art(live.get("hero_png"), f"{scene_id}.hero.png")
    turn_rel = _copy_art(live.get("turntable_png"), f"{scene_id}.turntable.png")
    heat_rel = _copy_art(live.get("heatmap_png"), f"{scene_id}.zfight-heatmap.png")

    clean_audit = {
        "ok": bool(audit_res.get("ok")),
        "reasons": list(audit_res.get("reasons") or []),
        "suite": "gpu-demo",
        "scene_id": scene_id,
        "scene_title": scene_title,
        "category": category,
        "kind": scene_meta.get("kind", "demoscene"),
        "html_file": f"{scene_id}.scene.html",
        "static": static,
        "live": live,
    }
    (dest_dir / f"{scene_id}.audit.json").write_text(json.dumps(clean_audit, indent=2) + "\n", encoding="utf-8")

    now_utc = time.gmtime()
    stamp = time.strftime("%Y%m%d-%H%M%S", now_utc)
    iso_utc = time.strftime("%Y-%m-%dT%H:%M:%SZ", now_utc)
    rid = run_name or f"{stamp}-demo-{scene_id}"

    ok = bool(audit_res.get("ok"))
    sh_err = len(live.get("shader_errors") or [])
    mot = _r(live.get("min_orbit_delta"), 2)
    ginfo = live.get("game") if isinstance(live.get("game"), dict) else None
    if scene_meta.get("kind") == "game" and ginfo:
        summary_str = (
            f"{'1/1' if ok else '0/1'} gpu-demo '{scene_id}' {'clean' if ok else 'failed'}; "
            f"fps={ginfo.get('approx_fps', 0)}, hero_dist={ginfo.get('hero_distance', 0)}, motion={mot}"
        )
    else:
        summary_str = (
            f"{'1/1' if ok else '0/1'} gpu-demo '{scene_id}' {'clean' if ok else 'failed'}; "
            f"shader_errors={sh_err}, motion={mot}"
        )

    demo_rec = {
        "check": f"demo-{scene_id}",
        "scene_id": scene_id,
        "scene_title": scene_title,
        "kind": scene_meta.get("kind", "demoscene"),
        "category": category,
        "credit": scene_meta.get("credit"),
        "credit_label": scene_meta.get("credit_label"),
        "mode": mode,
        "ok": ok,
        "passed": 1 if ok else 0,
        "total": 1,
        "avg_tps": None,
        "completion_tokens": None,
        "elapsed_s": None,
        "theme_score": static.get("theme_score"),
        "theme_total": static.get("theme_total"),
        "rendered": bool(hero_rel),
        "shader_errors": sh_err,
        "game": ginfo,
        "min_orbit_delta": mot,
        "min_unique_colors": live.get("min_unique_colors"),
        "badge_in_hero": bool(static.get("has_model_badge")),
        "lines": static.get("lines"),
        "bytes": static.get("bytes"),
        "html_file": f"{rel_prefix}/{scene_id}.scene.html",
        "hero_png": hero_rel,
        "turntable_png": turn_rel,
        "heatmap_png": heat_rel,
        "failures": list(audit_res.get("reasons") or []),
    }

    e = {
        "run": rid,
        "target": target,
        "model": facts.get("model_name") or target,
        "plan": "gpu-demo",
        "started": stamp,
        "started_utc": iso_utc,
        "finished": stamp,
        "status": "done" if ok else "failed",
        "identity": {},
        "rulers": {},
        "rounds": {},
        "suite": {},
        "checks": {
            f"demo-{scene_id}": {"ok": ok, "summary": summary_str},
        },
        "gpu_demos": [demo_rec],
        **facts,
    }

    LEDGER.mkdir(exist_ok=True)
    path = LEDGER / f"{target}.json"
    book = _json(path) or {"target": target, "runs": []}
    book["runs"] = [r for r in book["runs"] if r.get("run") != rid] + [e]
    book["runs"].sort(key=lambda r: (_utc_stamp(r), r.get("run") or ""))
    path.write_text(json.dumps(book, indent=1) + "\n", encoding="utf-8")
    if render_after:
        render()
    return path


def record(run: Path, render_after: bool = True) -> Path | None:
    """The run added to (or replaced in) its target's ledger, then every report rendered again."""
    e = entry(run)
    if e is None or not e.get("target"):
        return None
    LEDGER.mkdir(exist_ok=True)
    _record_voxel_artifacts(run, e["target"], e)
    _record_gpu_demo_artifacts(run, e["target"], e)
    _record_image_artifacts(run, e["target"], e)
    _record_video_artifacts(run, e["target"], e)
    path = LEDGER / f"{e['target']}.json"
    book = _json(path) or {"target": e["target"], "runs": []}
    prev = next((r for r in book["runs"] if r.get("run") == e["run"]), None)
    if isinstance(prev, dict):
        for k in (
            "model_name", "hardware", "engine", "description", "recipe", "source", "started_utc",
            "weight_type", "weight_size_gib", "disk_storage_gib", "params", "storage_note",
        ):
            if prev.get(k) and not e.get(k):
                e[k] = prev[k]
    book["runs"] = [r for r in book["runs"] if r.get("run") != e["run"]] + [e]
    book["runs"].sort(key=lambda r: (_utc_stamp(r), r.get("run") or ""))
    path.write_text(json.dumps(book, indent=1) + "\n")
    _record_logic_transcripts(run, e["target"])
    if render_after:
        render()
    return path


def _evidence_entry(folder: Path, target: str, source: str, facts: dict) -> dict | None:
    """A published recipe's evidence folder as a ledger entry: its rulers, a benchmark's one-stream cells, its suites."""
    name = folder.name
    day = name[:10].replace("-", "") if len(name) >= 10 and name[4] == "-" and name[7] == "-" else None
    if not day:
        return None
    e = {"run": f"evidence/{name}", "target": target, "model": facts.get("served_model"), "plan": "published evidence",
         "started": f"{day}-0000", "status": "published", "source": f"{source}/evidence/{name}", "identity": {},
         "rulers": {}, "rounds": {}, "suite": {}, "checks": {}, **{k: v for k, v in facts.items() if k != "served_model"}}
    for p in sorted(folder.glob("ruler*.json")):
        if p.name.endswith((".summary.json", ".engine.json")) or "vllm" in p.name:
            continue
        j = _json(p)
        if isinstance(j, dict) and j.get("cells"):
            e["rulers"][p.stem] = [{"c": x["concurrency"], "phase": x["phase"], "agg": _r(x.get("aggregate")),
                                    "per_stream": _r(x.get("per_stream")), "ttft": _r(x.get("ttft"), 3)} for x in j["cells"]]
    for p in sorted(folder.glob("*bench_openai*.json")):
        if "vllm" in p.name:
            continue
        j = _json(p)
        if isinstance(j, list) and j and isinstance(j[0], dict) and "decode_tps_median" in j[0]:
            e["rulers"][p.stem] = [{"c": 1, "phase": x.get("prompt", "?"), "agg": _r(x.get("decode_tps_median")),
                                    "per_stream": _r(x.get("decode_tps_median")), "ttft": _r(x.get("ttft_s_median"), 3)} for x in j]
    for rep in sorted(folder.glob("**/report.json")):
        rel = str(rep.parent.relative_to(folder))
        if "vllm" in rel or "/dev" in rel:
            continue
        j = _json(rep)
        if isinstance(j, dict) and j.get("results"):
            e["suite"]["suite" if rel == "." else rel] = {r["name"]: {"passed": r.get("passed"), "cases": r.get("cases")} for r in j["results"]}
    return e if e["rulers"] or e["suite"] else None


def import_evidence(recipe: Path, target: str, source: str, facts: dict) -> int:
    """Every dated folder of a published recipe's evidence/ into ``target``'s ledger (dev/ sweeps left out)."""
    LEDGER.mkdir(exist_ok=True)
    path = LEDGER / f"{target}.json"
    book = _json(path) or {"target": target, "runs": []}
    n = 0
    for folder in sorted(p for p in (recipe / "evidence").iterdir() if p.is_dir() and p.name != "dev"):
        e = _evidence_entry(folder, target, source, facts)
        if e:
            book["runs"] = [r for r in book["runs"] if r.get("run") != e["run"]] + [e]
            n += 1
    book["runs"].sort(key=lambda r: (_utc_stamp(r), r.get("run") or ""))
    path.write_text(json.dumps(book, indent=1) + "\n")
    return n


def _books() -> list[dict]:
    return [b for b in (_json(p) for p in sorted(LEDGER.glob("*.json"))) if isinstance(b, dict) and b.get("runs")]


def _cell(s) -> str:
    """Text for one table cell: its lines joined, its pipes escaped, so a multi-line summary keeps the table whole."""
    return "; ".join(x.strip() for x in str(s).splitlines() if x.strip()).replace("|", "\\|")


def _when(stamp: str | None) -> str:
    if not stamp or len(stamp) < 13:
        return stamp or "?"
    return f"{stamp[0:4]}-{stamp[4:6]}-{stamp[6:8]} {stamp[9:11]}:{stamp[11:13]}"


def _ruler_rows(cells: list[dict]) -> list[str]:
    by: dict[int, dict] = {}
    for x in cells:
        by.setdefault(x["c"], {})[x["phase"]] = x
    rows = ["| streams | " + " | ".join(f"{p} total (a stream)" for p in PHASES) + " | first token |", "|---:|" + "---:|" * len(PHASES) + "---:|"]
    for n, ph in sorted(by.items()):
        rates = [f"{ph[p]['agg']:.1f} ({ph[p]['per_stream']:.1f})" if p in ph and ph[p].get("agg") and ph[p].get("per_stream") else
                 f"{ph[p]['agg']:.1f}" if p in ph and ph[p].get("agg") else "-" for p in PHASES]
        t = [ph[p]["ttft"] for p in ph if ph[p].get("ttft")]
        rows.append(f"| {n} | " + " | ".join(rates) + (f" | {min(t):.2f}-{max(t):.2f} s |" if t else " | |"))
    return rows


def _engine_rows(levels: dict) -> list[str]:
    rows = ["| streams | tokens a round | drafts a round | accepted | ms a round | requests |", "|---:|---:|---:|---:|---:|---:|"]
    for n, s in sorted(levels.items(), key=lambda kv: int(kv[0])):
        if not s.get("requests"):
            continue
        acc = f"{s['accept_rate'] * 100:.0f}%" if s.get("accept_rate") is not None else ""
        rows.append(f"| {n} | {s.get('tokens_a_round', '')} | {s.get('drafts_a_round', '')} | {acc} | {s.get('ms_a_round', '')} | {s.get('requests')} |")
    return rows


def _fresh(e: dict) -> list[dict] | None:
    """The run's main ruler: ruler-fresh or ruler, else the one with the most stream levels that is not a variant."""
    for k in ("ruler-fresh", "ruler"):
        if k in e["rulers"]:
            return e["rulers"][k]
    plain = {k: v for k, v in e["rulers"].items() if not any(w in k for w in ("sampled", "old", "before", "vllm", "repeat"))}
    pool = plain or e["rulers"]
    if not pool:
        return None
    return max(pool.values(), key=lambda cells: (len({x["c"] for x in cells}), len(cells)))


def markdown() -> str:
    out = ["# Served stats", "",
           f"Rendered {time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime())} from `stats/*.json`, the ledger every `harness run` "
           "and `harness export` adds to (`python3 -m harness stats` renders it again). Aggregate tok/s, greedy, 256-token "
           "replies, the recipe's own ruler; engine rounds from the server's own counters.", ""]
    books = _shown()
    out += overview(books)
    for b in books:
        out += section(b)
    notes = LEDGER / "notes.md"  # what the ledger cannot hold (README-only recipes), kept by hand
    if notes.is_file():
        out += [notes.read_text().rstrip(), ""]
    return "\n".join(out) + "\n"


def _measured(r: dict) -> bool:
    """A run the report shows: a ruler, a suite, or a model-specific measurement such as ocr, speech, images, music, logic, vision, speculative, voxel, or gpu-demo."""
    cnames = set(r.get("checks", {}))
    has_voxel_check = any(k.startswith("voxel") for k in cnames)
    has_demo_check = any(k.startswith(("demo-", "gpu-demo")) for k in cnames)
    return bool(r.get("rulers") or r.get("suite") or r.get("music") or r.get("videos") or r.get("voxel") or r.get("gpu_demos") or has_voxel_check or has_demo_check or {"ocr", "speech", "images", "videos", "music", "logic", "logic-off", "logic-thinking", "vision", "speculative", "structured", "tools", "voxel"} & cnames)


def _shown() -> list[dict]:
    return [b for b in _books() if any(_measured(r) for r in b["runs"])]


def section(b: dict) -> list[str]:
    """One target's part of the report: its latest run's rulers, rounds, suite and checks, then its history."""
    runs = [r for r in b["runs"] if _measured(r)]
    last = runs[-1]
    facts = {**last, **target_facts(b["target"])}
    rec = _recipe_for(b, facts)
    rec_s = f" Recipe: [github.com/{rec['repo']}]({rec['url']})." if rec else ""
    wt_s = _weights_line(b["target"], facts)
    out = [f"## {facts.get('model_name') or last.get('model')} on {facts.get('hardware') or b['target']}", "",
            f"Target `{b['target']}`: {facts.get('description', '')}. Engine: {facts.get('engine', '?')}; served as `{last.get('model')}`.{wt_s}{rec_s} "
            f"Latest: run `{last['run']}` ({_when(_utc_stamp(last))}, plan {last.get('plan')}, {last.get('status')}).", ""]
    out += _run_lines(last, "###", img_prefix="stats/")
    out += ["### history", "", "| run | plan | status | 1 stream code | 16 streams code | 16 streams first token | suite |",
            "|---|---|---|---:|---:|---:|---|"]
    for r in reversed(runs):
        cells = _fresh(r) or []
        pick = lambda n: next((x for x in cells if x["c"] == n and x["phase"] == "code"), None)
        one, sixteen = pick(1), pick(16)
        ttft16 = [x["ttft"] for x in cells if x["c"] == 16 and x.get("ttft")]
        suite = next(iter(r["suite"].values()), {})
        passed = sum(v.get("passed") or 0 for v in suite.values())
        cases = sum(v.get("cases") or 0 for v in suite.values())
        out.append(f"| {_when(_utc_stamp(r))} | {r.get('plan')} | {r.get('status')} | {one['agg'] if one else ''} | "
                   f"{sixteen['agg'] if sixteen else ''} | {f'{min(ttft16):.2f}-{max(ttft16):.2f} s' if ttft16 else ''} | "
                   f"{f'{passed}/{cases}' if cases else ''} |")
    out.append("")
    return out


def _run_lines(r: dict, h: str, img_prefix: str = "stats/") -> list[str]:
    """A run's serving identity, rulers with their engine rounds, suite scores and checks; `h` its headings' level."""
    out = []
    ident = r.get("identity") or {}
    if ident:
        out += ["Serving: " + "; ".join(f"{k} `{_cell(v)[:90]}`" for k, v in ident.items() if v), ""]
    for name, cells in r.get("rulers", {}).items():
        out += [f"{h} {name}", ""] + _ruler_rows(cells) + [""]
        if name in r.get("rounds", {}):
            out += [f"Engine rounds ({name}):", ""] + _engine_rows(r["rounds"][name]) + [""]
    for name, scores in r.get("suite", {}).items():
        out += [f"{h} {name}", "", "| check | passed |", "|---|---:|"]
        out += [f"| {k} | {v['passed']}/{v['cases']} |" for k, v in scores.items()] + [""]
    if r.get("logic"):
        out += [f"{h} logic", "", "| mode | score | tok/s | budget | avg tok | avg think chars | avg s | missed |",
                "|---|---:|---:|---:|---:|---:|---:|---|"]
        for cname, lm in r["logic"].items():
            missed = ", ".join(lm.get("missed") or []) or "-"
            tps = lm.get("avg_tps")
            if tps is None and lm.get("avg_tokens") and lm.get("avg_s"):
                tps = _r(lm["avg_tokens"] / lm["avg_s"], 1)
            out.append(
                f"| {lm.get('mode') or cname} | {lm.get('right')}/{lm.get('n')} ({lm.get('pct')}%) | "
                f"{tps if tps is not None else ''} | {lm.get('max_tokens', '')} | {lm.get('avg_tokens', '')} | "
                f"{lm.get('avg_reasoning_chars', '')} | {lm.get('avg_s', '')} | {missed} |"
            )
        out.append("")
    if r.get("vision") and not r["vision"].get("skipped") and r["vision"].get("n"):
        vm = r["vision"]
        missed = ", ".join(vm.get("missed") or []) or "-"
        out += [f"{h} vision", "", "| score | tok/s | avg tok | avg s | missed |",
                "|---:|---:|---:|---:|---|",
                f"| {vm.get('right')}/{vm.get('n')} ({vm.get('pct')}%) | {vm.get('avg_tps', '')} | "
                f"{vm.get('avg_tokens', '')} | {vm.get('avg_s', '')} | {missed} |", ""]
    if r.get("speculative"):
        sm = r["speculative"]
        sp = f"{sm['speedup']:.2f}x" if sm.get("speedup") else "-"
        par = f"{sm.get('parity_passed', 0)}/{sm.get('parity_total', 0)}" if sm.get("parity_total") else "n/a"
        eng = sm.get("engine") or {}
        eng_s = f"{eng['tokens_a_round']:.2f} tok/rnd ({eng['accept_rate'] * 100:.0f}%)" if eng.get("tokens_a_round") and eng.get("accept_rate") is not None else ""
        out += [f"{h} speculative", "", "| drafted tok/s | plain tok/s | speedup | greedy parity | engine rounds |",
                "|---:|---:|---:|---|---|",
                f"| {sm.get('drafted_tps', '')} | {sm.get('plain_tps', '')} | {sp} | {par} | {eng_s} |", ""]
    if r.get("images"):
        im = r["images"]
        icases = im.get("cases") or {}
        if icases:
            out += [
                f"{h} images",
                "",
                "| case | mode | size | steps | wall (s) | s/step | quality / determinism | sha256 |",
                "|---|---|---|---:|---:|---:|---|---|",
            ]
            for cname, cv in icases.items():
                if not isinstance(cv, dict):
                    continue
                qbits = []
                if cv.get("psnr_db") is not None:
                    qbits.append(f"{cv['psnr_db']:.1f} dB")
                if cv.get("speedup") is not None:
                    qbits.append(f"{cv['speedup']:.2f}x")
                if cv.get("repeat_identical") is True:
                    qbits.append("repeat exact")
                elif cv.get("repeat_identical") is False:
                    qbits.append("repeat DIFF")
                if cv.get("stream_identical") is True:
                    qbits.append("stream exact")
                if cv.get("edit_of"):
                    qbits.append(f"edit of {cv['edit_of']}")
                s_v = f"{cv['s']:.2f}" if cv.get("s") is not None else ""
                sps_v = f"{cv['s_per_step']:.3f}" if cv.get("s_per_step") is not None else ""
                mode_s = cv.get("mode") or "generate"
                out.append(
                    f"| {cname} | {mode_s} | {cv.get('size', '')} | {cv.get('steps', '')} | "
                    f"{s_v} | {sps_v} | {', '.join(qbits) or '-'} | `{cv.get('sha256', '')}` |"
                )
            out.append("")
            gallery_items = [(cname, cv) for cname, cv in icases.items() if isinstance(cv, dict) and cv.get("image_png")]
            if gallery_items:
                out += [f"{h} reference images", ""]
                for cname, cv in gallery_items:
                    lbl = cv.get("label") or cname
                    prompt_s = f" Prompt: `{_cell(cv['prompt'])}`" if cv.get("prompt") else ""
                    out += [f"**{lbl}** (`{cname}`, {cv.get('size', '')}, {cv.get('steps', '')} steps, {cv.get('s', 0):.2f} s).{prompt_s}", "", f"![{lbl}]({img_prefix}{cv['image_png']})", ""]
    if r.get("videos"):
        vd = r["videos"]
        vcases = vd.get("cases") or {}
        if vcases:
            out += [
                f"{h} videos",
                "",
                "| case | kind | size | frames | wall (s) | codecs | audio | determinism | sha256 |",
                "|---|---|---|---:|---:|---|---|---|---|",
            ]
            for cname, cv in vcases.items():
                if not isinstance(cv, dict):
                    continue
                s_v = f"{cv['s']:.2f}" if cv.get("s") is not None else ""
                codecs = "+".join(x for x in (cv.get("video_codec"), cv.get("audio_codec")) if x) or "-"
                aud_bits = []
                if cv.get("sample_rate") and cv.get("channels"):
                    aud_bits.append(f"{cv['sample_rate'] // 1000}k/{cv['channels']}ch")
                if cv.get("mean_volume_db") is not None:
                    aud_bits.append(f"{cv['mean_volume_db']:.1f} dB")
                det = "repeat exact" if cv.get("repeat_identical") is True else (
                    f"psnr {cv['repeat_psnr_db']:.1f} dB" if cv.get("repeat_psnr_db") is not None else "-"
                )
                out.append(
                    f"| {cname} | {cv.get('kind', 'qual')} | {cv.get('size', '')} | {cv.get('nb_frames', cv.get('frames', ''))} | "
                    f"{s_v} | {codecs} | {' '.join(aud_bits) or '-'} | {det} | `{cv.get('sha256', '')}` |"
                )
            out.append("")
            vid_items = [(cname, cv) for cname, cv in vcases.items() if isinstance(cv, dict) and cv.get("video_mp4")]
            if vid_items:
                out += [f"{h} reference videos", ""]
                for cname, cv in vid_items:
                    lbl = cv.get("label") or cname
                    prompt_s = f" Prompt: `{_cell(cv['prompt'])}`" if cv.get("prompt") else ""
                    out += [
                        f"**{lbl}** (`{cname}`, {cv.get('size', '')}, {cv.get('nb_frames', '')}f @ {cv.get('fps', 24)}fps, {cv.get('s', 0):.2f} s).{prompt_s}",
                        "",
                        f"- Video MP4: [{Path(cv['video_mp4']).name}]({img_prefix}{cv['video_mp4']})",
                    ]
                    if cv.get("poster_png"):
                        out += ["", f"![{lbl}]({img_prefix}{cv['poster_png']})"]
                    out.append("")
    if r.get("music"):
        mm = r["music"]
        cases = mm.get("cases") or {}
        if cases:
            out += [f"{h} music", "", "| case | audio (s) | wall (s) | steady ms/frame | x RT | rms L/R | repeat |",
                    "|---|---:|---:|---:|---:|---|---|"]
            for cname, cv in cases.items():
                ms_s = f"{cv['steady_ms']:.2f}" if cv.get("steady_ms") is not None else ""
                rt_v = cv.get("steady_rt") or cv.get("times_real_time")
                rt_s = f"{rt_v:.2f}x" if rt_v is not None else ""
                rms_s = f"{cv.get('rms_l', 0):.3f}/{cv.get('rms_r', 0):.3f}" if cv.get("rms_l") is not None else ""
                rep_s = "identical" if cv.get("repeat_identical") is True else ("DIFF" if cv.get("repeat_identical") is False else "-")
                out.append(f"| {cname} | {cv.get('audio_s', '')} | {cv.get('s', '')} | {ms_s} | {rt_s} | {rms_s} | {rep_s} |")
            ws = mm.get("ws")
            if isinstance(ws, dict) and ws.get("frames"):
                ws_ms = f"{ws['steady_ms']:.2f}" if ws.get("steady_ms") is not None else ""
                ws_rt = f"{ws['steady_rt']:.2f}x" if ws.get("steady_rt") is not None else ""
                ws_rms = f"{ws.get('rms_l', 0):.3f}/{ws.get('rms_r', 0):.3f}" if ws.get("rms_l") is not None else ""
                morph = "morphed" if ws.get("tokens_morphed") is True else "-"
                out.append(f"| ws_stream ({ws['frames']}f) | {ws.get('audio_s', '')} | {ws.get('s', '')} | {ws_ms} | {ws_rt} | {ws_rms} | {morph} |")
            out.append("")
    if r.get("voxel"):
        vx = r["voxel"]
        th = f"{vx.get('theme_score')}/{vx.get('theme_total')}" if vx.get("theme_total") else "-"
        tps = f"{vx['avg_tps']:.1f}" if vx.get("avg_tps") is not None else "-"
        orb = f"{vx['min_orbit_delta']:.1f}" if vx.get("min_orbit_delta") is not None else "-"
        out += [
            f"{h} voxel",
            "",
            "| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |",
            "|---|---|---|---:|---:|---:|---:|---:|---:|",
            f"| {vx.get('scene_title') or vx.get('scene_id')} | {vx.get('mode') or '-'} | {'PASS' if vx.get('ok') else 'FAIL'} | "
            f"{th} | {vx.get('duplicate_voxels', 0)} | {vx.get('coplanar_zfight_pairs', 0)} | "
            f"{vx.get('max_angle_zfight_px', 0)} | {orb} | {tps} |",
            "",
        ]
        if vx.get("hero_png"):
            out += [f"![{vx.get('scene_title') or vx.get('scene_id')}]({img_prefix}{vx['hero_png']})", ""]
        links = []
        if vx.get("html_file"):
            links.append(f"[run live demo](https://recipes.c21r.com/{vx['html_file']})")
            links.append(f"[local scene html]({img_prefix}{vx['html_file']})")
        if vx.get("turntable_png"):
            links.append(f"[turntable / storyboard]({img_prefix}{vx['turntable_png']})")
        if vx.get("heatmap_png"):
            links.append(f"[z-fighting heatmap]({img_prefix}{vx['heatmap_png']})")
        if links:
            out += ["Artifacts: " + " · ".join(links) + ".", ""]
        if vx.get("scene_id"):
            out += [f"Run yourself: `python3 -m harness voxel <target-or-url> --scene {vx['scene_id']} --open`", ""]
    if r.get("gpu_demos"):
        shader_demos = [dm for dm in r["gpu_demos"] if dm.get("kind") != "game" and dm.get("scene_id") != "torchlight-depths"]
        game_demos = [dm for dm in r["gpu_demos"] if dm.get("kind") == "game" or dm.get("scene_id") == "torchlight-depths"]
        if shader_demos:
            out += [
                f"{h} gpu demos",
                "",
                "| demo | category | mode | status | themes | shader errors | motion delta | tok/s |",
                "|---|---|---|---|---:|---:|---:|---:|",
            ]
            for dm in shader_demos:
                th = f"{dm.get('theme_score')}/{dm.get('theme_total')}" if dm.get("theme_total") else "-"
                tps = f"{dm['avg_tps']:.1f}" if dm.get("avg_tps") is not None else "-"
                mot = f"{dm['min_orbit_delta']:.1f}" if dm.get("min_orbit_delta") is not None else "-"
                out.append(
                    f"| {dm.get('scene_title') or dm.get('scene_id')} | {dm.get('category') or 'WebGL2'} | {dm.get('mode') or '-'} | "
                    f"{'PASS' if dm.get('ok') else 'FAIL'} | {th} | {dm.get('shader_errors', 0)} | {mot} | {tps} |"
                )
            out.append("")
            for dm in shader_demos:
                if dm.get("hero_png"):
                    out += [f"![{dm.get('scene_title') or dm.get('scene_id')}]({img_prefix}{dm['hero_png']})", ""]
                links = []
                if dm.get("html_file"):
                    links.append(f"[run live demo](https://recipes.c21r.com/{dm['html_file']})")
                    links.append(f"[local demo html]({img_prefix}{dm['html_file']})")
                if dm.get("turntable_png"):
                    links.append(f"[8-frame storyboard]({img_prefix}{dm['turntable_png']})")
                if links:
                    out += ["Artifacts: " + " · ".join(links) + ".", ""]
                if dm.get("credit"):
                    out += [f"Prompt credit: [{dm.get('credit_label') or dm['credit']}]({dm['credit']})", ""]
                if dm.get("scene_id"):
                    out += [f"Run yourself: `python3 -m harness demo <target-or-url> --scene {dm['scene_id']} --open`", ""]
        if game_demos:
            out += [
                f"{h} 3d game benchmarks",
                "",
                "| game | category | mode | status | themes | live fps | hero dist | handover | motion delta | tok/s |",
                "|---|---|---|---|---:|---:|---:|---|---:|---:|",
            ]
            for dm in game_demos:
                th = f"{dm.get('theme_score')}/{dm.get('theme_total')}" if dm.get("theme_total") else "-"
                tps = f"{dm['avg_tps']:.1f}" if dm.get("avg_tps") is not None else "-"
                mot = f"{dm['min_orbit_delta']:.1f}" if dm.get("min_orbit_delta") is not None else "-"
                g = dm.get("game") if isinstance(dm.get("game"), dict) else {}
                fps = f"{float(g['approx_fps']):.1f}" if g.get("approx_fps") is not None else "-"
                dist = f"{float(g['hero_distance']):.1f}" if g.get("hero_distance") is not None else "-"
                ho = "OK" if g.get("handover_ok") else (str(g.get("handover_mode") or "-"))
                out.append(
                    f"| {dm.get('scene_title') or dm.get('scene_id')} | {dm.get('category') or '3D Game'} | {dm.get('mode') or '-'} | "
                    f"{'PASS' if dm.get('ok') else 'FAIL'} | {th} | {fps} | {dist} | {ho} | {mot} | {tps} |"
                )
            out.append("")
            for dm in game_demos:
                if dm.get("hero_png"):
                    out += [f"![{dm.get('scene_title') or dm.get('scene_id')}]({img_prefix}{dm['hero_png']})", ""]
                links = []
                if dm.get("html_file"):
                    links.append(f"[play live game](https://recipes.c21r.com/{dm['html_file']})")
                    links.append(f"[local game html]({img_prefix}{dm['html_file']})")
                if dm.get("turntable_png"):
                    links.append(f"[8-frame gameplay storyboard]({img_prefix}{dm['turntable_png']})")
                if links:
                    out += ["Artifacts: " + " · ".join(links) + ".", ""]
                if dm.get("credit"):
                    out += [f"Prompt credit: [{dm.get('credit_label') or dm['credit']}]({dm['credit']})", ""]
                if dm.get("scene_id"):
                    out += [f"Run yourself: `python3 -m harness run <target> --plan {dm['scene_id']} --no-restart`", ""]
    other = {k: v for k, v in r.get("checks", {}).items() if not k.startswith(("ruler", "suite"))}
    if other:
        out += [f"{h} checks", "", "| check | result |", "|---|---|"]
        out += [f"| {k} | {'pass' if v['ok'] else 'FAIL' if v['ok'] is False else 'measured'}: {_cell(v['summary'])} |" for k, v in other.items()] + [""]
    return out


def target_markdown(b: dict) -> str:
    """stats/<target>.md: the ledger readable, every run newest first with all it measured."""
    facts = {**b["runs"][-1], **target_facts(b["target"])}
    rec = _recipe_for(b, facts)
    rec_s = f" Recipe: [github.com/{rec['repo']}]({rec['url']})." if rec else ""
    wt_s = _weights_line(b["target"], facts)
    out = [f"# {facts.get('model_name') or b['target']} on {facts.get('hardware') or '?'}", "",
           f"Target `{b['target']}`: {facts.get('description', '')}. Engine: {facts.get('engine', '?')}.{wt_s}{rec_s} Rendered from "
           f"`stats/{b['target']}.json` ({len(b['runs'])} runs); aggregate tok/s, total (a stream).", ""]
    for r in reversed(b["runs"]):
        out += [f"## {_when(_utc_stamp(r))}: run `{r['run']}`", "",
                f"Plan {r.get('plan')}, {r.get('status')}; served as `{r.get('model')}`.", ""]
        out += _run_lines(r, "###", img_prefix="") or ["No ruler, suite or check results.", ""]
    return "\n".join(out) + "\n"


def overview(books: list[dict]) -> list[str]:
    """One row a target, grouped by model then hardware: one stream, the most streams measured, first token, the suite."""
    rows = []
    for b in books:
        runs = [r for r in b["runs"] if r.get("rulers")]
        last = runs[-1] if runs else b["runs"][-1]
        facts = {**last, **target_facts(b["target"])}
        cells = _fresh(last) or []
        top = max((x["c"] for x in cells), default=None)
        def fmt(n):
            at = [x for x in cells if x["c"] == n and x.get("agg")]
            if at and not any(x["phase"] in PHASES for x in at):  # a benchmark of named prompts: their median decode rate
                v = sorted(x["agg"] for x in at)[len(at) // 2]
                return f"{v:.0f} (median of {len(at)} prompts)"
            return "/".join(next((f"{x['agg']:.0f}" for x in at if x["phase"] == p), "-") for p in PHASES)
        t1 = [x["ttft"] for x in cells if x["c"] == 1 and x.get("ttft")]
        tt = [x["ttft"] for x in cells if x["c"] == top and x.get("ttft")]
        suites = [r for r in b["runs"] if r.get("suite")]
        sc = next(iter(suites[-1]["suite"].values()), {}) if suites else {}
        head_bits = [f"{k} {sc[k]['passed']}/{sc[k]['cases']}" for k in ("tools", "json", "gsm8k", "mmlu", "humaneval", "ifeval") if k in sc]
        # Fall back to latest logic/vision/speculative gate metrics when legacy ruler/suite are absent
        logics = [r for r in b["runs"] if r.get("logic")]
        if logics:
            lm = logics[-1]["logic"]
            lo = lm.get("logic-off")
            lt = lm.get("logic-thinking")
            if lo and lt and lo.get("n") and lt.get("n"):
                head_bits.insert(0, f"logic {lo['right']}/{lo['n']} -> {lt['right']}/{lt['n']}")
            elif lt and lt.get("n"):
                head_bits.insert(0, f"logic {lt['right']}/{lt['n']}")
        visions = [r for r in b["runs"] if r.get("vision") and not r["vision"].get("skipped") and r["vision"].get("n")]
        if visions:
            vm = visions[-1]["vision"]
            head_bits.append(f"vis {vm['right']}/{vm['n']}")
        images_runs = [r for r in b["runs"] if r.get("images")]
        if images_runs:
            im = images_runs[-1]["images"]
            ic = im.get("cases") or {}
            i_ok = sum(1 for v in ic.values() if isinstance(v, dict) and v.get("status") == 200 and v.get("dims"))
            head_bits.append(f"images {i_ok}/{len(ic)}")
        videos_runs = [r for r in b["runs"] if r.get("videos")]
        if videos_runs:
            vd = videos_runs[-1]["videos"]
            vc = vd.get("cases") or {}
            v_ok = sum(1 for v in vc.values() if isinstance(v, dict) and v.get("status") == 200 and v.get("nb_frames"))
            head_bits.append(f"videos {v_ok}/{len(vc)}")
        musics = [r for r in b["runs"] if r.get("music")]
        if musics:
            mm = musics[-1]["music"]
            mc = mm.get("cases") or {}
            m_ok = sum(1 for v in mc.values() if v.get("status") == 200 and v.get("audio_s"))
            head_bits.append(f"music {m_ok}/{len(mc)}")
        voxels = [r for r in b["runs"] if r.get("voxel")]
        if voxels:
            vx = voxels[-1]["voxel"]
            zf = vx.get("max_angle_zfight_px", 0)
            head_bits.append(f"voxel {'PASS' if vx.get('ok') else 'FAIL'} ({zf}px)")
        demo_runs = [r for r in b["runs"] if r.get("gpu_demos")]
        if demo_runs:
            seen_d: dict[str, bool] = {}
            for dr in demo_runs:
                for dm in dr.get("gpu_demos") or []:
                    if dm.get("scene_id"):
                        seen_d[str(dm["scene_id"])] = bool(dm.get("ok"))
            if seen_d:
                d_ok = sum(1 for v in seen_d.values() if v)
                head_bits.append(f"gpu-demos {d_ok}/{len(seen_d)}")
        head = ", ".join(head_bits)
        specs = [r for r in b["runs"] if r.get("speculative") and r["speculative"].get("drafted_tps")]
        one_stream = fmt(1) if cells else ""
        if not one_stream and images_runs:
            latest_img = images_runs[-1]
            latest_commit = str((latest_img.get("identity") or {}).get("engine_commit") or "")
            best_s, best_st = None, None
            for ir in images_runs:
                if str((ir.get("identity") or {}).get("engine_commit") or "") != latest_commit:
                    continue
                ic = (ir.get("images") or {}).get("cases") or {}
                bi = ic.get("euler-50") or ic.get("bench-fox-sign") or ic.get("default-12") or next((v for v in ic.values() if isinstance(v, dict) and v.get("s")), None)
                if isinstance(bi, dict) and bi.get("s") and (best_s is None or bi["s"] < best_s):
                    best_s = bi["s"]
                    best_st = bi.get("steps")
            if best_s is not None:
                one_stream = f"{best_s:.2f} s" + (f" ({best_st}-step)" if best_st else "")
        elif not one_stream and videos_runs:
            vd = videos_runs[-1]["videos"]
            vc = vd.get("cases") or {}
            bv = vc.get("bench-golden-beach") or next((v for v in vc.values() if isinstance(v, dict) and v.get("s")), None)
            if isinstance(bv, dict) and bv.get("s"):
                bvals = [float(x) for x in (bv.get("s"), bv.get("repeat_s")) if x is not None]
                one_stream = f"{min(bvals):.2f} s ({bv.get('size', '')} {bv.get('nb_frames', '')}f)"
        elif not one_stream and musics:
            mm = musics[-1]["music"]
            rts = [v.get("steady_rt") or v.get("times_real_time") for v in (mm.get("cases") or {}).values() if v.get("status") == 200]
            if isinstance(mm.get("ws"), dict) and mm["ws"].get("steady_rt"):
                rts.append(mm["ws"]["steady_rt"])
            if rts:
                one_stream = f"{max(rts):.2f}x RT"
        elif not one_stream and specs:
            sp = specs[-1]["speculative"]
            one_stream = f"spec {sp['drafted_tps']:.1f}" + (f" ({sp['speedup']:.2f}x)" if sp.get("speedup") else "")
        elif not one_stream and logics:
            lm = logics[-1]["logic"]
            m0 = lm.get("logic-off") or lm.get("logic-thinking") or {}
            if m0.get("avg_tps"):
                one_stream = f"logic {m0['avg_tps']:.1f}"
        elif not one_stream and (voxels or demo_runs):
            vx = voxels[-1]["voxel"] if voxels else None
            one_stream = f"voxel {vx['avg_tps']:.1f}" if (vx and vx.get("avg_tps")) else "reference"
        m_label = facts.get("model_name") or last.get("model") or b["target"]
        rec = _recipe_for(b, facts)
        m_cell = f"[{m_label}]({rec['url']})" if rec else m_label
        w = weight_meta.resolve_weights(
            b["target"],
            model_name=m_label,
            description=facts.get("description") or "",
            engine=facts.get("engine") or "",
            explicit=facts,
        )
        wt_type = w.get("type_short") or "-"
        wt_sz = weight_meta.format_gib(w.get("weight_gib"))
        disk_sz = weight_meta.format_gib(w.get("disk_gib"))
        rows.append((m_label, facts.get("hardware") or "?",
                     f"| {m_cell} | {wt_type} | {wt_sz} | {disk_sz} | {facts.get('hardware', '?')} | {one_stream} | "
                     f"{f'{top}: ' + fmt(top) if top and top > 1 else ''} | {f'{min(t1):.2f}' if t1 else ''}{f' / {min(tt):.2f}-{max(tt):.2f}' if tt and top and top > 1 else ''} | "
                     f"{head} | {_when(_utc_stamp(last))[:10]} |"))
    if not rows:
        return []
    rows.sort(key=lambda r: (r[0], r[1]))
    return ["## Overview: by model and hardware", "",
            "Aggregate tok/s as prose/code/structured/list; first token in seconds (one stream / the most streams); weights = resident model weights, disk = total on-disk storage.", "",
            "| model | type | weights | disk | hardware | one stream | most streams: total | first token (s) | suite | measured |",
            "|---|---|---:|---:|---|---:|---:|---:|---|---|"] + [r[2] for r in rows] + [""]


_MD_LINK_RE = re.compile(r"\[([^\]]+)\]\([^)]+\)")


def text(md: str) -> str:
    """The markdown as plain text: headings underlined, table rules dropped, columns kept."""
    lines = []
    for line in md.splitlines():
        plain = _MD_LINK_RE.sub(r"\1", line)
        if plain.startswith("#"):
            title = plain.lstrip("#").strip()
            lines += [title, ("=" if plain.startswith("# ") else "-") * len(title)]
        elif plain.startswith("|") and set(plain.replace("|", "").strip()) <= set("-:"):
            continue
        elif plain.startswith("|"):
            lines.append("  " + "  ".join(c.strip() for c in plain.strip("|").split("|")))
        else:
            lines.append(plain.replace("`", ""))
    return "\n".join(lines) + "\n"


def render() -> list[Path]:
    """STATS.md, STATS.txt and STATS.pdf from every target's ledger, and each ledger readable as stats/<target>.md."""
    md = markdown()
    paths = [ROOT / "STATS.md", ROOT / "STATS.txt", ROOT / "STATS.pdf"]
    paths[0].write_text(md)
    paths[1].write_text(text(md))
    paths[2].write_bytes(typeset.render(md, "Served stats", time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime())))
    for b in _books():
        p = LEDGER / f"{b['target']}.md"
        p.write_text(target_markdown(b))
        paths.append(p)
    return paths
