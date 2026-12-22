"""Image generation & editing on POST /v1/images/generations and /v1/images/edits: default reference benchmark suite,
latency, PNG validity, byte-exact determinism, SSE live previews, fast sampling PSNR parity, edits, and API refusals."""

from __future__ import annotations

import hashlib
import json
import math
import struct
from pathlib import Path

from .. import api
from ..config import Target

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
OWN = (
    "name",
    "benchmark_id",
    "label",
    "category",
    "edit_of",
    "expect_width",
    "expect_height",
    "compare_to",
    "repeat",
    "stream_preview_interval",
    "min_psnr",
)

# Standardized cross-model default benchmark prompts so every served image model can be compared side by side on
# identical prompts, seeds, and 1024x1024 resolution across photorealism, typography, night reflections, product macro,
# botanical illustration, and architectural volumetric light.
BENCHMARK_PROMPTS: dict[str, dict] = {
    "bench-fox-sign": {
        "id": "bench-fox-sign",
        "order": 1,
        "title": "Dawn Fox & Painted Sign",
        "category": "Photorealism + Typography",
        "size": "1024x1024",
        "seed": 42,
        "focus": "Natural fur detail, dawn snow exposure, and crisp painted lettering on weathered wood.",
        "prompt": (
            'A red fox sitting in fresh snow at dawn, soft golden light, a rustic wooden sign beside it '
            'clearly painted with the words "TENSORFOLD BENCHMARK".'
        ),
    },
    "bench-poster-type": {
        "id": "bench-poster-type",
        "order": 2,
        "title": "Swiss Graphic Poster",
        "category": "Graphic Design + Multi-Line Text",
        "size": "1024x1024",
        "seed": 7,
        "focus": "Exact multi-line typography, spelling fidelity, Swiss grid alignment, and clean flat paper grain.",
        "prompt": (
            'Minimalist Swiss graphic design exhibition poster on matte off-white paper with bold black geometric '
            'typography reading "LOCAL METAL 4", red accent circle, crisp Swiss grid layout, subtitle "APPLE SILICON 2026".'
        ),
    },
    "bench-neon-ramen": {
        "id": "bench-neon-ramen",
        "order": 3,
        "title": "Rainy Tokyo Ramen Alley",
        "category": "Night Lighting + Reflections",
        "size": "1024x1024",
        "seed": 101,
        "focus": "Wet cobblestone reflections, glowing neon signage, rising steam, and cinematic 35mm depth of field.",
        "prompt": (
            'Rainy Tokyo alleyway at night, warm glowing neon sign reading "RAMEN 24H" reflected in wet cobblestone '
            'puddles, steam rising from a small wooden counter, cinematic 35mm photography.'
        ),
    },
    "bench-watch-macro": {
        "id": "bench-watch-macro",
        "order": 4,
        "title": "Chronograph Watch Macro",
        "category": "Product Macro + Fine Detail",
        "size": "1024x1024",
        "seed": 202,
        "focus": "Brushed titanium finish, sapphire crystal reflections, dial symmetry, and legible mechanical numerals.",
        "prompt": (
            "Studio macro product photograph of a mechanical chronograph wristwatch resting on dark slate stone, "
            "brushed titanium case, sapphire crystal catching soft key light, visible blued steel hands and crisp "
            "dial numerals, shallow depth of field."
        ),
    },
    "bench-botanical-ink": {
        "id": "bench-botanical-ink",
        "order": 5,
        "title": "Monarch Botanical Plate",
        "category": "Illustration + Latin Script",
        "size": "1024x1024",
        "seed": 303,
        "focus": "Vintage ink linework, watercolor wash fidelity, wing symmetry, and delicate handwritten Latin text.",
        "prompt": (
            "Detailed vintage botanical field-guide illustration of a monarch butterfly resting on a blooming orange "
            'milkweed branch, fine ink linework and delicate watercolor washes on aged cream parchment, small '
            'handwritten Latin label "Danaus plexippus".'
        ),
    },
    "bench-cathedral-light": {
        "id": "bench-cathedral-light",
        "order": 6,
        "title": "Brutalist Library Atrium",
        "category": "Architecture + Volumetric Light",
        "size": "1024x1024",
        "seed": 404,
        "focus": "Straight architectural lines, dramatic diagonal sunbeams, perspective coherence, and tonal range.",
        "prompt": (
            "Wide-angle architectural photograph inside a sunlit brutalist concrete library atrium, dramatic diagonal "
            "sunbeams cutting through tall clerestory windows onto warm oak reading tables and tiered bookshelves, "
            "ultra-sharp architectural lines."
        ),
    },
}


def _png_dims(data: bytes) -> tuple[int, int] | None:
    if len(data) < 24 or not data.startswith(PNG_MAGIC) or data[12:16] != b"IHDR":
        return None
    return struct.unpack(">II", data[16:24])


def _psnr(a_bytes: bytes, b_bytes: bytes) -> tuple[float | None, float | None]:
    """(psnr_db, mean_abs_diff) via Pillow/numpy when installed, else (None, None)."""
    try:
        import io
        import numpy as np
        from PIL import Image
    except ImportError:
        return None, None
    ia = np.asarray(Image.open(io.BytesIO(a_bytes)).convert("RGB"), dtype=np.float32)
    ib = np.asarray(Image.open(io.BytesIO(b_bytes)).convert("RGB"), dtype=np.float32)
    if ia.shape != ib.shape:
        return None, None
    diff = np.abs(ia - ib)
    mse = float(np.mean(diff * diff))
    psnr = 99.0 if mse <= 1e-12 else 20.0 * math.log10(255.0 / math.sqrt(mse))
    return round(psnr, 2), round(float(np.mean(diff)), 2)


def _resolve_case(case: dict) -> dict:
    """Fill defaults from BENCHMARK_PROMPTS when ``benchmark_id`` is set (explicit case fields win)."""
    bid = case.get("benchmark_id")
    if not bid or bid not in BENCHMARK_PROMPTS:
        return dict(case)
    bp = BENCHMARK_PROMPTS[bid]
    merged = {
        "prompt": bp["prompt"],
        "size": bp["size"],
        "seed": bp["seed"],
        "label": bp["title"],
        "category": bp["category"],
        **case,
    }
    if "expect_width" not in merged and "x" in str(merged.get("size", "")):
        w, h = str(merged["size"]).lower().split("x", 1)
        if w.isdigit() and h.isdigit():
            merged["expect_width"] = int(w)
            merged["expect_height"] = int(h)
    return merged


def _body(target: Target, case: dict) -> dict:
    return {"model": target.model, **{k: v for k, v in case.items() if k not in OWN}}


def run(target: Target, spec: dict, run_dir: Path, name: str) -> dict:
    res: dict = {"cases": {}, "refusals": {}}
    png_map: dict[str, bytes] = {}
    bad: list[str] = []

    for raw_case in spec.get("cases", []):
        case = _resolve_case(raw_case)
        cname = case["name"]
        body = _body(target, case)
        edit_of = case.get("edit_of")
        mode = "edit" if edit_of else "generate"

        entry: dict = {"mode": mode}
        if case.get("benchmark_id"):
            entry["benchmark_id"] = str(case["benchmark_id"])
        if case.get("label"):
            entry["label"] = str(case["label"])
        if case.get("category"):
            entry["category"] = str(case["category"])
        if edit_of:
            entry["edit_of"] = str(edit_of)
        if body.get("prompt"):
            entry["prompt"] = str(body["prompt"])
        if "seed" in body:
            entry["seed"] = body["seed"]
        for k in ("size", "sampler", "teacache", "cfg_stop", "guidance"):
            if k in body:
                entry[k] = body[k]

        if edit_of:
            ref_bytes = png_map.get(str(edit_of))
            if not ref_bytes:
                entry["status"] = 0
                entry["s"] = 0.0
                entry["error"] = f"missing source case '{edit_of}' for edit"
                bad.append(f"{cname}: {entry['error']}")
                res["cases"][cname] = entry
                continue
            r = api.images_edit(target.url, body, ref_bytes, timeout=600)
        else:
            r = api.images(target.url, body, timeout=600)

        entry["status"] = r["status"]
        entry["s"] = r["s"]
        if "steps" in body:
            entry["steps"] = body["steps"]
            entry["s_per_step"] = round(r["s"] / max(int(body["steps"]), 1), 3)

        if r["status"] != 200 or not r["pngs"]:
            entry["error"] = r.get("error", "")[:200]
            bad.append(f"{cname}: status {r['status']} {entry['error'][:100]}")
            res["cases"][cname] = entry
            continue

        raw = r["pngs"][0]
        dims = _png_dims(raw)
        entry["bytes"] = len(raw)
        entry["sha256"] = hashlib.sha256(raw).hexdigest()[:16]
        entry["dims"] = list(dims) if dims else None
        want_w, want_h = case.get("expect_width"), case.get("expect_height")
        if dims is None:
            bad.append(f"{cname}: reply is not a valid PNG")
        elif (want_w and dims[0] != want_w) or (want_h and dims[1] != want_h):
            bad.append(f"{cname}: dims {dims[0]}x{dims[1]}, expected {want_w}x{want_h}")
        else:
            png_map[cname] = raw
            png_name = f"{name}.{cname}.png"
            (run_dir / png_name).write_bytes(raw)
            entry["image_png"] = png_name

        if case.get("compare_to") and case["compare_to"] in png_map and cname in png_map:
            psnr, mad = _psnr(png_map[case["compare_to"]], raw)
            if psnr is not None:
                entry["psnr_db"] = psnr
                entry["mean_abs_diff"] = mad
                if "min_psnr" in case and psnr < float(case["min_psnr"]):
                    bad.append(f"{cname}: PSNR {psnr} dB below {case['min_psnr']} dB")
            ref_s = res["cases"].get(case["compare_to"], {}).get("s")
            if ref_s and r["s"] > 0:
                entry["speedup"] = round(ref_s / r["s"], 2)

        if case.get("repeat") and cname in png_map:
            r2 = api.images_edit(target.url, body, png_map[str(edit_of)], timeout=600) if edit_of else api.images(target.url, body, timeout=600)
            entry["repeat_s"] = r2["s"]
            entry["repeat_identical"] = r2["status"] == 200 and bool(r2["pngs"]) and r2["pngs"][0] == raw
            if not entry["repeat_identical"]:
                bad.append(f"{cname}: repeated request was not byte-identical")

        if case.get("stream_preview_interval") and cname in png_map and not edit_of:
            iv = int(case["stream_preview_interval"])
            rs = api.images_stream(target.url, {**body, "preview_interval": iv}, timeout=600)
            valid_previews = sum(1 for p in rs["previews"] if _png_dims(p) is not None and max(_png_dims(p)) <= 128)
            want_steps = int(body.get("steps", 50))
            want_previews = want_steps // iv
            entry["stream_s"] = rs["s"]
            entry["stream_first_s"] = rs.get("first")
            entry["stream_progress"] = rs["progress"]
            entry["stream_previews"] = valid_previews
            entry["stream_identical"] = rs["status"] == 200 and bool(rs["pngs"]) and rs["pngs"][0] == raw
            if rs["status"] != 200 or rs["progress"] != want_steps or valid_previews != want_previews or not entry["stream_identical"]:
                bad.append(
                    f"{cname}: stream status={rs['status']} progress={rs['progress']}/{want_steps} "
                    f"previews={valid_previews}/{want_previews} identical={entry['stream_identical']}"
                )

        res["cases"][cname] = entry

    for ref in spec.get("refusals", []):
        got = api.images(target.url, {"model": target.model, **ref["body"]}, timeout=60)
        want = int(ref.get("status", 400))
        res["refusals"][ref["name"]] = {"status": got["status"], "expected": want, "message": got.get("error", "")[:200]}
        if got["status"] != want:
            bad.append(f"refusal {ref['name']}: status {got['status']}, expected {want}")

    (run_dir / f"{name}.json").write_text(json.dumps(res, indent=1) + "\n")

    ok_cases = [v for v in res["cases"].values() if v.get("status") == 200 and v.get("dims")]
    parts = [f"{len(ok_cases)}/{len(res['cases'])} images generated"]
    base = (
        res["cases"].get("euler-50")
        or res["cases"].get("bench-fox-sign")
        or res["cases"].get("default-12")
        or (next(iter(res["cases"].values())) if res["cases"] else None)
    )
    if base and base.get("s"):
        b_size = base.get("size", "1024x1024")
        b_steps = base.get("steps", 50)
        b_label = "Euler" if base.get("sampler", "euler") == "euler" else str(base.get("sampler"))
        parts.append(f"{b_size} {b_steps}-step {b_label} {base['s']:.2f} s ({base.get('s_per_step', 0):.3f} s/step)")
    fast_bits = []
    for k, v in res["cases"].items():
        if k == "euler-50" or not v.get("speedup"):
            continue
        p_s = f" {v['psnr_db']:.1f} dB" if v.get("psnr_db") is not None else ""
        fast_bits.append(f"{k} {v['s']:.2f} s ({v['speedup']:.2f}x{p_s})")
    if fast_bits:
        parts.append(", ".join(fast_bits))
    edit_cases = [v for v in res["cases"].values() if v.get("mode") == "edit"]
    if edit_cases:
        edit_ok = sum(1 for v in edit_cases if v.get("status") == 200 and v.get("dims"))
        parts.append(f"edits {edit_ok}/{len(edit_cases)}")
    rep_cases = [v for v in res["cases"].values() if "repeat_identical" in v]
    if rep_cases:
        parts.append(f"repeat identical {sum(1 for v in rep_cases if v['repeat_identical'])}/{len(rep_cases)}")
    str_cases = [v for v in res["cases"].values() if "stream_identical" in v]
    if str_cases:
        parts.append(f"stream+previews identical {sum(1 for v in str_cases if v['stream_identical'])}/{len(str_cases)}")
    if res["refusals"]:
        ref_ok = sum(1 for v in res["refusals"].values() if v["status"] == v["expected"])
        parts.append(f"refusals {ref_ok}/{len(res['refusals'])}")
    if bad:
        parts.append("failed: " + "; ".join(bad))
    summary = "; ".join(parts)
    return {"ok": not bad, "summary": summary, "metrics": {**res, "failures": bad}}
