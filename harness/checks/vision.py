"""Built-in offline vision check for OpenAI-compatible multimodal endpoints (Python 3.11+ stdlib only).

Generates six deterministic, high-contrast synthetic PNG test images in pure Python (no Pillow or
network access required) and sends them as ``data:image/png;base64,...`` payloads to verify:

1. ``color-shape``: basic color and geometric shape recognition (red circle)
2. ``ocr-code``: verbatim alphanumeric OCR reading (``CODE-4829``)
3. ``object-count``: exact discrete counting (5 green squares)
4. ``spatial-layout``: left-vs-right spatial localization (blue triangle on left, orange square on right)
5. ``multi-image-compare``: two-image request + cross-image OCR arithmetic (``ALPHA-73`` + ``BETA-91`` = 164)
6. ``chart-bar-max``: simple labeled vertical bar chart reading (tallest bar = ``B``)

Automatically skips cleanly (``ok = None``) on endpoints whose ``/v1/models`` metadata explicitly
reports no vision capability, unless ``require_vision = true`` is set in the plan spec.
"""

from __future__ import annotations

import base64
import json
import re
import struct
import threading
import time
import zlib
from pathlib import Path

from .. import api
from ..config import Target
from ..log import log
from . import logic as logic_check

_LOG_LOCK = threading.Lock()
DEFAULT_VISION_TOKENS = 512

# Clean 5x7 uppercase + digit + hyphen bitmap font (each row is 5 bits, MSB on the left)
_FONT_5X7: dict[str, tuple[str, ...]] = {
    "A": ("01110", "10001", "10001", "11111", "10001", "10001", "10001"),
    "B": ("11110", "10001", "10001", "11110", "10001", "10001", "11110"),
    "C": ("01110", "10001", "10000", "10000", "10000", "10001", "01110"),
    "D": ("11110", "10001", "10001", "10001", "10001", "10001", "11110"),
    "E": ("11111", "10000", "10000", "11110", "10000", "10000", "11111"),
    "H": ("10001", "10001", "10001", "11111", "10001", "10001", "10001"),
    "L": ("10000", "10000", "10000", "10000", "10000", "10000", "11111"),
    "O": ("01110", "10001", "10001", "10001", "10001", "10001", "01110"),
    "P": ("11110", "10001", "10001", "11110", "10000", "10000", "10000"),
    "T": ("11111", "00100", "00100", "00100", "00100", "00100", "00100"),
    "-": ("00000", "00000", "00000", "11111", "00000", "00000", "00000"),
    " ": ("00000", "00000", "00000", "00000", "00000", "00000", "00000"),
    "0": ("01110", "10011", "10101", "10101", "11001", "10001", "01110"),
    "1": ("00100", "01100", "00100", "00100", "00100", "00100", "01110"),
    "2": ("01110", "10001", "00001", "00110", "01000", "10000", "11111"),
    "3": ("01110", "10001", "00001", "00110", "00001", "10001", "01110"),
    "4": ("00010", "00110", "01010", "10010", "11111", "00010", "00010"),
    "5": ("11111", "10000", "11110", "00001", "00001", "10001", "01110"),
    "6": ("01110", "10000", "11110", "10001", "10001", "10001", "01110"),
    "7": ("11111", "00001", "00010", "00100", "01000", "01000", "01000"),
    "8": ("01110", "10001", "10001", "01110", "10001", "10001", "01110"),
    "9": ("01110", "10001", "10001", "01111", "00001", "00010", "01100"),
}


class Canvas:
    """Minimal pure-Python RGB canvas with crisp geometric primitives, bitmap text, and PNG export."""

    def __init__(self, width: int, height: int, bg: tuple[int, int, int] = (255, 255, 255)) -> None:
        self.w = width
        self.h = height
        self.buf = bytearray(bytes(bg) * (width * height))

    def set_px(self, x: int, y: int, col: tuple[int, int, int]) -> None:
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.buf[i] = col[0]
            self.buf[i + 1] = col[1]
            self.buf[i + 2] = col[2]

    def fill_rect(self, x0: int, y0: int, x1: int, y1: int, col: tuple[int, int, int]) -> None:
        x0, x1 = max(0, x0), min(self.w, x1)
        y0, y1 = max(0, y0), min(self.h, y1)
        if x0 >= x1 or y0 >= y1:
            return
        row = bytes(col) * (x1 - x0)
        for y in range(y0, y1):
            i = (y * self.w + x0) * 3
            self.buf[i : i + len(row)] = row

    def stroke_rect(self, x0: int, y0: int, x1: int, y1: int, thickness: int, col: tuple[int, int, int]) -> None:
        self.fill_rect(x0, y0, x1, y0 + thickness, col)
        self.fill_rect(x0, y1 - thickness, x1, y1, col)
        self.fill_rect(x0, y0, x0 + thickness, y1, col)
        self.fill_rect(x1 - thickness, y0, x1, y1, col)

    def fill_circle(self, cx: int, cy: int, r: int, col: tuple[int, int, int]) -> None:
        r2 = r * r
        for y in range(max(0, cy - r), min(self.h, cy + r + 1)):
            dy2 = (y - cy) * (y - cy)
            for x in range(max(0, cx - r), min(self.w, cx + r + 1)):
                if (x - cx) * (x - cx) + dy2 <= r2:
                    self.set_px(x, y, col)

    def fill_triangle(self, p0: tuple[int, int], p1: tuple[int, int], p2: tuple[int, int], col: tuple[int, int, int]) -> None:
        min_x = max(0, min(p0[0], p1[0], p2[0]))
        max_x = min(self.w - 1, max(p0[0], p1[0], p2[0]))
        min_y = max(0, min(p0[1], p1[1], p2[1]))
        max_y = min(self.h - 1, max(p0[1], p1[1], p2[1]))

        def edge(a: tuple[int, int], b: tuple[int, int], x: int, y: int) -> int:
            return (x - a[0]) * (b[1] - a[1]) - (y - a[1]) * (b[0] - a[0])

        for y in range(min_y, max_y + 1):
            for x in range(min_x, max_x + 1):
                e0 = edge(p0, p1, x, y)
                e1 = edge(p1, p2, x, y)
                e2 = edge(p2, p0, x, y)
                if (e0 >= 0 and e1 >= 0 and e2 >= 0) or (e0 <= 0 and e1 <= 0 and e2 <= 0):
                    self.set_px(x, y, col)

    def draw_text(self, text: str, x: int, y: int, scale: int = 6, col: tuple[int, int, int] = (15, 23, 42)) -> None:
        cx = x
        for ch in text.upper():
            glyph = _FONT_5X7.get(ch, _FONT_5X7[" "])
            for ry, row in enumerate(glyph):
                for rx, bit in enumerate(row):
                    if bit == "1":
                        self.fill_rect(cx + rx * scale, y + ry * scale, cx + (rx + 1) * scale, y + (ry + 1) * scale, col)
            cx += 6 * scale

    def draw_text_centered(self, text: str, cy: int, scale: int = 6, col: tuple[int, int, int] = (15, 23, 42)) -> None:
        tw = max(0, (len(text) * 6 - 1) * scale)
        th = 7 * scale
        self.draw_text(text, (self.w - tw) // 2, cy - th // 2, scale=scale, col=col)

    def to_png(self) -> bytes:
        def chunk(tag: bytes, payload: bytes) -> bytes:
            return struct.pack(">I", len(payload)) + tag + payload + struct.pack(">I", zlib.crc32(tag + payload) & 0xFFFFFFFF)

        stride = self.w * 3
        raw = bytearray()
        for y in range(self.h):
            raw.append(0)  # PNG filter type 0 (None)
            raw.extend(self.buf[y * stride : (y + 1) * stride])
        ihdr = struct.pack(">IIBBBBB", self.w, self.h, 8, 2, 0, 0, 0)  # 8-bit RGB
        return (
            b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", ihdr)
            + chunk(b"IDAT", zlib.compress(bytes(raw), level=6))
            + chunk(b"IEND", b"")
        )


def _img_color_shape() -> bytes:
    c = Canvas(320, 240, (255, 255, 255))
    c.stroke_rect(4, 4, 316, 236, 3, (226, 232, 240))
    c.fill_circle(160, 120, 72, (220, 38, 38))  # vivid red circle
    return c.to_png()


def _img_ocr_code() -> bytes:
    c = Canvas(480, 180, (255, 255, 255))
    c.stroke_rect(8, 8, 472, 172, 5, (37, 99, 235))
    c.draw_text_centered("CODE-4829", 90, scale=7, col=(15, 23, 42))
    return c.to_png()


def _img_object_count() -> bytes:
    c = Canvas(480, 260, (255, 255, 255))
    c.stroke_rect(4, 4, 476, 256, 3, (226, 232, 240))
    green = (22, 163, 74)
    # 3 squares in top row, 2 squares in bottom row = 5 clearly separated green squares
    positions = [(55, 35), (205, 35), (355, 35), (130, 150), (280, 150)]
    for x0, y0 in positions:
        c.fill_rect(x0, y0, x0 + 70, y0 + 70, green)
    return c.to_png()


def _img_spatial_layout() -> bytes:
    c = Canvas(480, 240, (255, 255, 255))
    c.stroke_rect(4, 4, 476, 236, 3, (226, 232, 240))
    # Subtle center divider
    c.fill_rect(239, 20, 241, 220, (203, 213, 225))
    # Left: vivid blue triangle
    c.fill_triangle((120, 48), (52, 192), (188, 192), (37, 99, 235))
    # Right: vivid orange square
    c.fill_rect(300, 60, 420, 180, (234, 88, 12))
    return c.to_png()


def _img_multi_a() -> bytes:
    c = Canvas(380, 180, (255, 255, 255))
    c.stroke_rect(8, 8, 372, 172, 6, (220, 38, 38))
    c.draw_text_centered("ALPHA-73", 90, scale=6, col=(15, 23, 42))
    return c.to_png()


def _img_multi_b() -> bytes:
    c = Canvas(380, 180, (255, 255, 255))
    c.stroke_rect(8, 8, 372, 172, 6, (37, 99, 235))
    c.draw_text_centered("BETA-91", 90, scale=6, col=(15, 23, 42))
    return c.to_png()


def _img_chart_bar_max() -> bytes:
    c = Canvas(480, 280, (255, 255, 255))
    c.stroke_rect(4, 4, 476, 276, 3, (226, 232, 240))
    # Baseline axis
    base_y = 212
    c.fill_rect(40, base_y, 440, base_y + 4, (51, 65, 85))
    bars = [
        ("A", 48, (56, 189, 248)),
        ("B", 162, (16, 185, 129)),
        ("C", 96, (245, 158, 11)),
        ("D", 68, (139, 92, 246)),
    ]
    for i, (label, h, col) in enumerate(bars):
        x0 = 70 + i * 95
        c.fill_rect(x0, base_y - h, x0 + 54, base_y, col)
        c.draw_text(label, x0 + 15, base_y + 14, scale=5, col=(15, 23, 42))
    return c.to_png()


VISION_CASES: list[dict] = [
    {
        "id": "color-shape",
        "category": "Color and shape recognition",
        "kind": "pair",
        "answer": "red circle",
        "images": [("color-shape.png", _img_color_shape)],
        "prompt": "What color and geometric shape is centered in this image? End with 'Answer: <color> <shape>'.",
    },
    {
        "id": "ocr-code",
        "category": "Verbatim alphanumeric OCR",
        "kind": "code",
        "answer": "CODE-4829",
        "images": [("ocr-code.png", _img_ocr_code)],
        "prompt": "Read the exact alphanumeric code printed inside the blue border. End with 'Answer: <code>'.",
    },
    {
        "id": "object-count",
        "category": "Visual object counting",
        "kind": "int",
        "answer": 5,
        "images": [("object-count.png", _img_object_count)],
        "prompt": "How many green squares are shown in this image? End with 'Answer: <integer>'.",
    },
    {
        "id": "spatial-layout",
        "category": "Spatial localization (left vs right)",
        "kind": "word",
        "choices": ("triangle", "square", "circle"),
        "answer": "triangle",
        "images": [("spatial-layout.png", _img_spatial_layout)],
        "prompt": "There are two shapes separated by a vertical line. Which shape is on the LEFT side (triangle or square)? End with 'Answer: <shape>'.",
    },
    {
        "id": "multi-image-compare",
        "category": "Multi-image OCR + arithmetic",
        "kind": "int",
        "answer": 164,
        "images": [("multi-a.png", _img_multi_a), ("multi-b.png", _img_multi_b)],
        "prompt": (
            "You are given two images, each showing a label and a number. "
            "Read the number from each image and compute their exact sum. End with 'Answer: <integer>'."
        ),
    },
    {
        "id": "chart-bar-max",
        "category": "Chart / bar height comparison",
        "kind": "choice",
        "choices": ("A", "B", "C", "D"),
        "answer": "B",
        "images": [("chart-bar-max.png", _img_chart_bar_max)],
        "prompt": "This vertical bar chart has four bars labeled A, B, C, and D. Which single bar is the TALLEST? End with 'Answer: <letter>' (A, B, C, or D).",
    },
]


def _extract_vision_answer(text: str, case: dict):
    t = (text or "").strip()
    if not t:
        return None
    kind = case["kind"]
    if kind in ("int", "choice", "word"):
        return logic_check.extract_answer(t, case)
    if kind == "code":
        m = re.search(r"Answer\s*:\s*\**([A-Za-z0-9_-]+)\**", t, re.I)
        if m:
            return m.group(1).upper()
        m = re.search(r"\bCODE[-_\s]?(\d{4})\b", t, re.I)
        return f"CODE-{m.group(1)}" if m else None
    if kind == "pair":
        low = t.lower()
        m = re.search(r"answer\s*:\s*([^\n]+)", low)
        seg = m.group(1) if m else low
        has_red = "red" in seg
        has_circle = ("circle" in seg) or ("dot" in seg) or ("disc" in seg) or ("disk" in seg)
        wrong_color = any(w in seg for w in ("blue", "green", "orange", "yellow", "purple"))
        wrong_shape = any(w in seg for w in ("square", "triangle", "rectangle"))
        if has_red and has_circle and not wrong_color and not wrong_shape:
            return "red circle"
        return seg.strip(" .*`")[:40] if seg.strip() else None
    return None


def _grade_vision(got, case: dict) -> bool:
    if got is None:
        return False
    want = case["answer"]
    if isinstance(want, str):
        return str(got).strip().lower() == want.strip().lower()
    return got == want


def _probe_vision_support(base: str, model: str | None) -> tuple[bool | None, str]:
    """Inspect ``/v1/models`` for advertised vision support.

    Returns ``(True, reason)``, ``(False, reason)`` if explicitly text-only, or ``(None, reason)``
    when the server does not advertise capability metadata.
    """
    status, d = api.request(f"{base.rstrip('/')}/v1/models", timeout=15)
    if status != 200 or not isinstance(d, dict) or not d.get("data"):
        return None, f"/v1/models returned {status}"
    items = d["data"]
    explicit = model if model not in (None, "", "default") else None
    entry = next((m for m in items if isinstance(m, dict) and m.get("id") == explicit), None) or items[0]
    if not isinstance(entry, dict):
        return None, "no model metadata"
    caps = entry.get("capabilities")
    in_types = entry.get("input_types")
    if isinstance(caps, dict) and "vision" in caps:
        if caps["vision"]:
            return True, "capabilities.vision = true"
        if isinstance(in_types, list) and "image" in in_types:
            return True, "input_types includes image"
        return False, "model advertises capabilities.vision = false (text-only)"
    if isinstance(in_types, list) and in_types:
        if "image" in in_types:
            return True, "input_types includes image"
        return False, f"model advertises input_types={in_types} (no image input)"
    return None, "server did not advertise vision capability metadata"


def _render_transcript(name: str, target: Target, results: list[dict]) -> str:
    right = sum(1 for r in results if r["ok"])
    lines = [
        f"# Vision Check Transcript: {target.name} ({name})",
        "",
        f"- Model: `{target.model}`",
        f"- Score: **{right}/{len(results)}**",
        "",
    ]
    for idx, r in enumerate(results, 1):
        st = "PASS" if r["ok"] else ("CUT" if r.get("finish") == "length" else ("ERR" if r.get("status") != 200 else "FAIL"))
        tps_s = f" | Speed: `{r['tps']} tok/s`" if r.get("tps") else ""
        lines += [
            f"## {idx}. `{r['id']}` ({r['category']}): {st}",
            "",
            f"- Expected: `{r['want']}` | Got: `{r['got']}` | Images: `{', '.join(r.get('images') or [])}` | "
            f"Time: `{r['s']} s` | Tokens: `{r['tokens']}`{tps_s}",
            "",
            "```text",
            (r.get("text") or "").rstrip(),
            "```",
            "",
        ]
        if r.get("error"):
            lines += [f"Error: `{r['error']}`", ""]
    return "\n".join(lines) + "\n"


def run(target: Target, spec: dict, run_dir: Path, name: str) -> dict:
    """Run the 6-case built-in offline vision check (auto-skips text-only models unless require_vision=true)."""
    require_vision = bool(spec.get("require_vision", False))
    supported, reason = _probe_vision_support(target.url, target.model)
    if supported is False and not require_vision:
        summary = f"vision skipped: {reason}"
        log(f"[{name}] {summary}")
        (run_dir / f"{name}.json").write_text(json.dumps({"skipped": True, "reason": reason, "cases": []}, indent=1) + "\n")
        return {
            "ok": None,
            "summary": summary,
            "metrics": {"skipped": True, "reason": reason, "right": 0, "n": 0},
        }

    max_tokens = int(spec.get("max_tokens", DEFAULT_VISION_TOKENS))
    thinking = bool(spec.get("thinking", False))
    timeout = float(spec.get("timeout", 300))
    save_images = bool(spec.get("save_images", True))
    img_dir = run_dir / f"{name}_images"
    if save_images:
        img_dir.mkdir(parents=True, exist_ok=True)

    cases = list(VISION_CASES)
    if spec.get("ids"):
        wanted = set(spec["ids"])
        cases = [c for c in cases if c["id"] in wanted]

    log(f"[{name}] starting {len(cases)} built-in vision checks (thinking={'on' if thinking else 'off'}, max_tokens={max_tokens}, model={target.model})")
    res: list[dict] = []
    for case in cases:
        content: list[dict] = []
        img_names: list[str] = []
        for fname, builder in case["images"]:
            png = builder()
            img_names.append(fname)
            if save_images:
                (img_dir / fname).write_bytes(png)
            b64 = base64.b64encode(png).decode("ascii")
            content.append({"type": "image_url", "image_url": {"url": f"data:image/png;base64,{b64}"}})
        content.append({"type": "text", "text": case["prompt"]})

        r = api.chat(
            target.url,
            target.model,
            [{"role": "user", "content": content}],
            max_tokens=max_tokens,
            temperature=0,
            timeout=timeout,
            chat_template_kwargs={"enable_thinking": thinking},
        )
        text = r.get("text", "")
        got = _extract_vision_answer(text, case) if r["status"] == 200 else None
        ok = r["status"] == 200 and r.get("finish") != "length" and _grade_vision(got, case)
        usage = r.get("usage") or {}
        comp_tok = usage.get("completion_tokens")
        sec = r.get("s")
        tps = round(comp_tok / sec, 1) if (comp_tok and sec and sec > 0) else None
        rec = {
            "id": case["id"],
            "category": case["category"],
            "images": img_names,
            "want": case["answer"],
            "got": got,
            "ok": ok,
            "status": r["status"],
            "finish": r.get("finish"),
            "s": sec,
            "prompt_tokens": usage.get("prompt_tokens"),
            "tokens": comp_tok,
            "tps": tps,
            "text": text,
            "error": r.get("error"),
        }
        badge = "PASS" if ok else ("CUT" if rec["finish"] == "length" else ("ERR" if rec["status"] != 200 else "FAIL"))
        tps_s = f", {tps} tok/s" if tps else ""
        with _LOG_LOCK:
            log(f"[{name}] {badge} {case['id']}: got={got!r} want={case['answer']!r} ({sec}s, tokens={comp_tok}{tps_s})")
        res.append(rec)

    n = len(res)
    right = sum(1 for r in res if r["ok"])
    errors = sum(1 for r in res if r["status"] != 200)
    cut = sum(1 for r in res if r["finish"] == "length")
    missed = [r["id"] for r in res if not r["ok"]]
    tot_s = sum(r["s"] or 0.0 for r in res)
    tot_tok = sum(r["tokens"] or 0 for r in res)
    avg_s = round(tot_s / n, 2) if n else 0.0
    avg_tokens = round(tot_tok / n, 1) if n else 0.0
    avg_tps = round(tot_tok / tot_s, 1) if tot_s > 0 else 0.0

    (run_dir / f"{name}.json").write_text(json.dumps(res, indent=1) + "\n")
    (run_dir / f"{name}.transcript.md").write_text(_render_transcript(name, target, res))

    ok = errors == 0 and cut == 0 and right == n
    miss_note = f" (missed: {', '.join(missed)})" if missed else ""
    tps_note = f", {avg_tps} tok/s" if avg_tps else ""
    summary = f"vision: {right}/{n} right{miss_note}; {errors} errors, {cut} cut{tps_note}"
    return {
        "ok": ok,
        "summary": summary,
        "metrics": {
            "skipped": False,
            "right": right,
            "n": n,
            "pct": round(100.0 * right / n, 1) if n else 0.0,
            "missed": missed,
            "per_question": {r["id"]: bool(r["ok"]) for r in res},
            "errors": errors,
            "cut": cut,
            "avg_s": avg_s,
            "avg_tokens": avg_tokens,
            "avg_tps": avg_tps,
        },
    }
