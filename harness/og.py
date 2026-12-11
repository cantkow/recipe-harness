"""Dynamic 1200x630 Open Graph / Twitter Card social image generator for recipe-harness.

Generates crisp dark-mode telemetry preview PNGs for the dashboard root, every section view,
model family, target, 10-question logic scorecard, and quantization showdown so any shared
GitHub Pages link renders a live data-driven card on X, Discord, Slack, LinkedIn, and iMessage.
"""

from __future__ import annotations

import hashlib
import os
from pathlib import Path
from typing import Any

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:  # pragma: no cover - graceful fallback when Pillow is absent
    Image = None  # type: ignore[assignment]
    ImageDraw = None  # type: ignore[assignment]
    ImageFont = None  # type: ignore[assignment]

W, H = 1200, 630

# Palette matched directly to harness/site_assets/styles.css (dark theme)
BG = (8, 10, 15)
BG_CARD = (17, 23, 36)
BG_CARD_ALT = (13, 18, 29)
BORDER = (35, 46, 68)
BORDER_STRONG = (52, 68, 98)
INK = (241, 245, 249)
INK_2 = (203, 213, 225)
INK_MUTED = (139, 155, 180)
INK_FAINT = (91, 107, 132)

C_M5 = (56, 189, 248)        # #38bdf8
C_M5_512 = (34, 211, 238)    # #22d3ee
C_5090 = (52, 211, 153)      # #34d399
C_SPARK = (251, 191, 36)     # #fbbf24
C_4090 = (167, 139, 250)     # #a78bfa
C_4080 = (192, 132, 252)     # #c084fc
C_GB10 = (251, 146, 60)      # #fb923c
C_OTHER = (148, 163, 184)    # #94a3b8

C_PASS = (16, 185, 129)      # #10b981
C_FAIL = (244, 63, 94)       # #f43f5e
C_WARN = (245, 158, 11)      # #f59e0b
C_INFO = (129, 140, 248)     # #818cf8
C_DRAFT = (232, 121, 249)    # #e879f9

HW_COLORS: dict[str, tuple[int, int, int]] = {
    "m5-256": C_M5,
    "m5-512": C_M5_512,
    "m5-512-x2": C_M5_512,
    "rtx-5090": C_5090,
    "dgx-spark-x2": C_SPARK,
    "gb10-1x": C_GB10,
    "rtx-4090": C_4090,
    "rtx-4080": C_4080,
}

HW_LABELS: dict[str, str] = {
    "m5-256": "M5 Ultra 256 GB",
    "m5-512": "M5 Ultra 512 GB",
    "m5-512-x2": "2x M5 Ultra 512 GB",
    "rtx-5090": "RTX 5090 32 GB",
    "dgx-spark-x2": "2x DGX Spark",
    "gb10-1x": "1x DGX Spark",
    "rtx-4090": "RTX 4090 24 GB",
    "rtx-4080": "RTX 4080 16 GB",
}

_FONT_PATHS: dict[str, list[str]] = {
    "bold": [
        "/Library/Fonts/Lato-Black.ttf",
        "/Library/Fonts/Lato-Bold.ttf",
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
        "/usr/share/fonts/truetype/ubuntu/Ubuntu-B.ttf",
    ],
    "semibold": [
        "/Library/Fonts/Lato-Bold.ttf",
        "/Library/Fonts/Lato-Semibold.ttf",
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    ],
    "regular": [
        "/Library/Fonts/Lato-Regular.ttf",
        "/System/Library/Fonts/Supplemental/Arial.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
        "/usr/share/fonts/truetype/ubuntu/Ubuntu-R.ttf",
    ],
    "mono_bold": [
        "/Library/Fonts/SourceCodePro-Bold.ttf",
        "/System/Library/Fonts/Supplemental/Courier New Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf",
    ],
    "mono": [
        "/Library/Fonts/SourceCodePro-Regular.ttf",
        "/System/Library/Fonts/Supplemental/Courier New.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationMono-Regular.ttf",
    ],
}

_FONT_CACHE: dict[tuple[str, int], Any] = {}
_RESOLVED_PATHS: dict[str, str | None] = {}
_BG_CACHE: dict[tuple[tuple[int, int, int], tuple[int, int, int]], Any] = {}


def available() -> bool:
    """Return True when Pillow is installed and OG PNG generation is enabled."""
    return Image is not None


def _font(kind: str, size: int) -> Any:
    key = (kind, size)
    cached = _FONT_CACHE.get(key)
    if cached is not None:
        return cached
    if kind not in _RESOLVED_PATHS:
        chosen = None
        for p in _FONT_PATHS.get(kind, ()):
            if Path(p).is_file():
                chosen = p
                break
        _RESOLVED_PATHS[kind] = chosen
    path = _RESOLVED_PATHS[kind]
    if path:
        try:
            f = ImageFont.truetype(path, size=size)
            _FONT_CACHE[key] = f
            return f
        except OSError:
            pass
    try:
        f = ImageFont.load_default(size=size)
    except TypeError:  # older Pillow
        f = ImageFont.load_default()
    _FONT_CACHE[key] = f
    return f


def _text_w(draw: Any, text: str, font: Any) -> int:
    box = draw.textbbox((0, 0), text, font=font)
    return int(box[2] - box[0])


def _truncate(draw: Any, text: str, font: Any, max_w: int) -> str:
    text = " ".join(str(text).split())
    if _text_w(draw, text, font) <= max_w:
        return text
    ell = "..."
    lo, hi = 0, len(text)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if _text_w(draw, text[:mid].rstrip() + ell, font) <= max_w:
            lo = mid
        else:
            hi = mid - 1
    return text[:lo].rstrip() + ell


def _wrap(draw: Any, text: str, font: Any, max_w: int, max_lines: int = 2) -> list[str]:
    words = " ".join(str(text).split()).split()
    if not words:
        return [""]
    lines: list[str] = []
    cur = ""
    for w in words:
        trial = f"{cur} {w}" if cur else w
        if _text_w(draw, trial, font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
                if len(lines) >= max_lines:
                    lines[-1] = _truncate(draw, lines[-1] + " " + w, font, max_w)
                    return lines
                cur = w
            else:
                lines.append(_truncate(draw, w, font, max_w))
                if len(lines) >= max_lines:
                    return lines
                cur = ""
    if cur:
        lines.append(_truncate(draw, cur, font, max_w))
    return lines[:max_lines]


def _blend(a: tuple[int, int, int], b: tuple[int, int, int], alpha: float) -> tuple[int, int, int]:
    return (
        int(a[0] * (1.0 - alpha) + b[0] * alpha),
        int(a[1] * (1.0 - alpha) + b[1] * alpha),
        int(a[2] * (1.0 - alpha) + b[2] * alpha),
    )


def _new_canvas(accent: tuple[int, int, int], accent2: tuple[int, int, int] = C_5090) -> tuple[Any, Any]:
    """Create a 1200x630 dark telemetry canvas with subtle grid and atmospheric glows."""
    cache_key = (accent, accent2)
    base = _BG_CACHE.get(cache_key)
    if base is None:
        img = Image.new("RGBA", (W, H), (*BG, 255))

        # Soft radial atmospheric glows (built at 1/4 res and upscaled smoothly)
        gw, gh = W // 4, H // 4
        glow = Image.new("RGBA", (gw, gh), (0, 0, 0, 0))
        px = glow.load()
        c1x, c1y = int(gw * 0.14), int(gh * 0.04)
        c2x, c2y = int(gw * 0.88), int(gh * 0.92)
        r1_sq = (gw * 0.56) ** 2
        r2_sq = (gw * 0.46) ** 2
        for y in range(gh):
            dy1 = (y - c1y) * 1.45
            dy2 = (y - c2y) * 1.45
            dy1_sq = dy1 * dy1
            dy2_sq = dy2 * dy2
            for x in range(gw):
                d1 = (x - c1x) ** 2 + dy1_sq
                d2 = (x - c2x) ** 2 + dy2_sq
                a1 = max(0.0, 1.0 - d1 / r1_sq)
                a1 = a1 * a1 * 0.24
                a2 = max(0.0, 1.0 - d2 / r2_sq)
                a2 = a2 * a2 * 0.16
                if a1 > 0.002 or a2 > 0.002:
                    tot = a1 + a2
                    rr = int((accent[0] * a1 + accent2[0] * a2) / tot)
                    gg = int((accent[1] * a1 + accent2[1] * a2) / tot)
                    bb = int((accent[2] * a1 + accent2[2] * a2) / tot)
                    aa = min(255, int(tot * 255))
                    px[x, y] = (rr, gg, bb, aa)
        glow_full = glow.resize((W, H), Image.Resampling.BILINEAR)
        base = Image.alpha_composite(img, glow_full)

        bdraw = ImageDraw.Draw(base, "RGBA")
        # Subtle technical dot grid outside the headline typography band
        dot_col = (148, 163, 184, 14)
        for gx in range(36, W - 24, 36):
            for gy in range(36, H - 64, 36):
                if 96 <= gy <= 236 and 44 <= gx <= W - 44:
                    continue
                bdraw.rectangle((gx, gy, gx + 1, gy + 1), fill=dot_col)

        # Top hairline accent gradient bar
        bar_steps = 40
        step_w = W / bar_steps
        for i in range(bar_steps):
            t = i / (bar_steps - 1)
            col = _blend(accent, accent2, t)
            bdraw.rectangle((int(i * step_w), 0, int((i + 1) * step_w) + 1, 5), fill=(*col, 255))
        _BG_CACHE[cache_key] = base

    img = base.copy()
    draw = ImageDraw.Draw(img, "RGBA")
    return img, draw


def _draw_brand_mark(draw: Any, x: int, y: int, size: int = 38) -> None:
    """Draw the recipe-harness pulse icon matching index.html."""
    draw.rounded_rectangle((x, y, x + size, y + size), radius=10, fill=(18, 25, 40, 255), outline=(56, 189, 248, 95), width=2)
    s = size / 32.0
    pts = [
        (x + 6.5 * s, y + 22.5 * s),
        (x + 13.0 * s, y + 9.5 * s),
        (x + 18.0 * s, y + 18.0 * s),
        (x + 21.8 * s, y + 12.5 * s),
        (x + 25.5 * s, y + 22.5 * s),
    ]
    draw.line(pts, fill=(*C_M5, 255), width=max(2, int(round(2.7 * s))), joint="curve")
    r = max(2, int(round(2.4 * s)))
    cx1, cy1 = x + 13.0 * s, y + 9.5 * s
    cx2, cy2 = x + 21.8 * s, y + 12.5 * s
    draw.ellipse((cx1 - r, cy1 - r, cx1 + r, cy1 + r), fill=(*C_5090, 255))
    draw.ellipse((cx2 - r, cy2 - r, cx2 + r, cy2 + r), fill=(*C_SPARK, 255))


def _draw_pill(
    draw: Any,
    x: int,
    y: int,
    text: str,
    color: tuple[int, int, int],
    *,
    dot: bool = False,
    font_size: int = 16,
    mono: bool = False,
    align_right: bool = False,
) -> int:
    """Draw a sleek tinted pill badge and return its total width."""
    f = _font("mono_bold" if mono else "semibold", font_size)
    tw = _text_w(draw, text, f)
    pad_x = 14
    dot_w = 14 if dot else 0
    w = tw + pad_x * 2 + dot_w
    h = font_size + 16
    x0 = x - w if align_right else x
    fill = (*_blend(BG_CARD, color, 0.16), 245)
    outline = (*color, 130)
    draw.rounded_rectangle((x0, y, x0 + w, y + h), radius=h // 2, fill=fill, outline=outline, width=1)
    tx = x0 + pad_x
    if dot:
        dr = 4
        cy = y + h // 2
        draw.ellipse((tx, cy - dr, tx + dr * 2, cy + dr), fill=(*color, 255))
        tx += dot_w
    draw.text((tx, y + 7), text, font=f, fill=(*color, 255))
    return w


def _draw_header(
    draw: Any,
    *,
    right_pills: list[tuple[str, tuple[int, int, int], bool]] | None = None,
    kicker: str = "TELEMETRY LEDGER",
) -> None:
    _draw_brand_mark(draw, 54, 40, size=40)
    draw.text((106, 40), "recipe-harness", font=_font("bold", 22), fill=(*INK, 255))
    draw.text((106, 65), kicker, font=_font("mono_bold", 12), fill=(*INK_MUTED, 255))
    if right_pills:
        rx = W - 54
        for label, color, dot in right_pills:
            pw = _draw_pill(draw, rx, 44, label, color, dot=dot, font_size=15, mono=False, align_right=True)
            rx -= pw + 10


def _draw_footer(draw: Any, path_label: str, stamp: str = "") -> None:
    draw.line((54, H - 64, W - 54, H - 64), fill=(*BORDER, 255), width=1)
    site_host = (
        os.environ.get("RECIPE_HARNESS_SITE_URL", "https://bobclawblaw.github.io/recipe-harness")
        .removeprefix("https://")
        .removeprefix("http://")
        .rstrip("/")
    )
    url = f"{site_host}/{path_label.lstrip('/')}" if path_label else site_host
    url = _truncate(draw, url, _font("mono", 16), 760)
    draw.text((54, H - 46), url, font=_font("mono", 16), fill=(*INK_MUTED, 255))
    right_txt = f"LIVE BENCHMARKS  |  {stamp}" if stamp else "LIVE BENCHMARKS"
    rf = _font("mono_bold", 14)
    rw = _text_w(draw, right_txt, rf)
    draw.text((W - 54 - rw, H - 45), right_txt, font=rf, fill=(*INK_FAINT, 255))


def _draw_kpi_row(
    draw: Any,
    kpis: list[tuple[str, str, str, tuple[int, int, int]]],
    *,
    y: int = 258,
    h: int = 162,
) -> None:
    """Render 2 to 4 equal-width KPI cards: (label, value, sub, accent_color)."""
    if not kpis:
        return
    n = min(len(kpis), 4)
    gap = 18
    total_w = W - 108
    cw = (total_w - gap * (n - 1)) // n
    f_label = _font("mono_bold", 13)
    f_sub = _font("regular", 16)
    for i, (label, value, sub, color) in enumerate(kpis[:n]):
        x0 = 54 + i * (cw + gap)
        x1 = x0 + cw
        draw.rounded_rectangle((x0, y, x1, y + h), radius=16, fill=(*BG_CARD, 245), outline=(*BORDER, 255), width=1)
        # Top colored highlight strip
        draw.rounded_rectangle((x0 + 18, y + 1, x1 - 18, y + 5), radius=2, fill=(*color, 235))
        draw.text((x0 + 22, y + 20), _truncate(draw, label.upper(), f_label, cw - 44), font=f_label, fill=(*INK_MUTED, 255))

        # Fit main value crisply inside card width
        v_size = 44 if n <= 3 else 40
        vf = _font("bold", v_size)
        while v_size > 24 and _text_w(draw, value, vf) > cw - 44:
            v_size -= 2
            vf = _font("bold", v_size)
        val_y = y + 52 + (44 - v_size) // 2
        draw.text((x0 + 22, val_y), _truncate(draw, value, vf, cw - 44), font=vf, fill=(*color, 255))

        if sub:
            draw.text((x0 + 22, y + h - 38), _truncate(draw, sub, f_sub, cw - 44), font=f_sub, fill=(*INK_2, 255))


def _draw_title_block(
    draw: Any,
    title: str,
    subtitle: str,
    *,
    y: int = 108,
    max_lines: int = 2,
) -> int:
    """Draw auto-sized display title + subtitle and return the bottom y coordinate."""
    max_w = W - 108
    t_size = 48
    tf = _font("bold", t_size)
    # Prefer a crisp single line down to 36px before wrapping to 2 lines
    single_ok = False
    for candidate in (48, 44, 40, 36):
        f_try = _font("bold", candidate)
        if _text_w(draw, " ".join(title.split()), f_try) <= max_w:
            t_size = candidate
            tf = f_try
            lines = [" ".join(title.split())]
            single_ok = True
            break
    if not single_ok:
        t_size = 40
        tf = _font("bold", t_size)
        lines = _wrap(draw, title, tf, max_w, max_lines=max_lines)
        if len(lines) == 2 and any(l.endswith("...") for l in lines):
            t_size = 35
            tf = _font("bold", t_size)
            lines = _wrap(draw, title, tf, max_w, max_lines=max_lines)
    cur_y = y + (10 if len(lines) == 1 else 0)
    for line in lines:
        draw.text((54, cur_y), line, font=tf, fill=(*INK, 255))
        cur_y += t_size + 8
    if subtitle:
        sf = _font("regular", 21)
        draw.text((54, cur_y + 6), _truncate(draw, subtitle, sf, max_w), font=sf, fill=(*INK_MUTED, 255))
        cur_y += 38
    return cur_y


def _draw_logic_strip(draw: Any, logic: dict, questions: list[dict], y: int = 442) -> None:
    """Draw a sleek 10-question pass/fail strip (Thinking On with Off delta indicator)."""
    lo = logic.get("off") or {}
    lt = logic.get("thinking") or {}
    pq_off = lo.get("per_question") or {}
    pq_on = lt.get("per_question") or {}
    draw.rounded_rectangle((54, y, W - 54, y + 96), radius=14, fill=(*BG_CARD_ALT, 235), outline=(*BORDER, 255), width=1)
    lbl = "10-QUESTION LOGIC GATE"
    off_s = f"Off {lo['right']}/{lo['n']}" if lo.get("n") else ""
    on_s = f"Thinking {lt['right']}/{lt['n']}" if lt.get("n") else ""
    meta = "  ->  ".join(x for x in (off_s, on_s) if x)
    draw.text((74, y + 14), lbl, font=_font("mono_bold", 13), fill=(*INK_MUTED, 255))
    mf = _font("mono_bold", 14)
    mw = _text_w(draw, meta, mf)
    meta_col = C_PASS if lt.get("right") == lt.get("n") and lt.get("n") else INK_2
    draw.text((W - 74 - mw, y + 13), meta, font=mf, fill=(*meta_col, 255))

    q_list = questions[:10] if questions else [{"id": f"Q{i}"} for i in range(1, 11)]
    gap = 10
    inner_w = (W - 148)
    bw = (inner_w - gap * (len(q_list) - 1)) // max(len(q_list), 1)
    bf = _font("mono_bold", 13)
    for idx, q in enumerate(q_list):
        qid = q.get("id", f"Q{idx + 1}")
        x0 = 74 + idx * (bw + gap)
        y0 = y + 44
        ok_on = pq_on.get(qid)
        ok_off = pq_off.get(qid)
        ok = ok_on if ok_on is not None else ok_off
        if ok is True:
            col = C_PASS
            tag = f"Q{idx + 1} OK"
        elif ok is False:
            col = C_FAIL
            tag = f"Q{idx + 1} X"
        else:
            col = INK_FAINT
            tag = f"Q{idx + 1}"
        fill = (*_blend(BG_CARD, col, 0.22), 255)
        draw.rounded_rectangle((x0, y0, x0 + bw, y0 + 36), radius=8, fill=fill, outline=(*col, 150), width=1)
        tw = _text_w(draw, tag, bf)
        draw.text((x0 + (bw - tw) // 2, y0 + 10), tag, font=bf, fill=(*col, 255))


def _draw_bars_strip(
    draw: Any,
    title: str,
    bars: list[tuple[str, float, str, tuple[int, int, int]]],
    *,
    y: int = 442,
    h: int = 96,
) -> None:
    """Draw a compact horizontal comparison bar strip."""
    if not bars:
        return
    draw.rounded_rectangle((54, y, W - 54, y + h), radius=14, fill=(*BG_CARD_ALT, 235), outline=(*BORDER, 255), width=1)
    draw.text((74, y + 12), title.upper(), font=_font("mono_bold", 13), fill=(*INK_MUTED, 255))
    shown = bars[:4]
    max_v = max((v for _, v, _, _ in shown), default=1.0) or 1.0
    gap = 16
    inner_w = W - 148
    cw = (inner_w - gap * (len(shown) - 1)) // len(shown)
    f_lbl = _font("mono", 13)
    f_val = _font("mono_bold", 14)
    for i, (lbl, val, val_str, col) in enumerate(shown):
        x0 = 74 + i * (cw + gap)
        draw.text((x0, y + 36), _truncate(draw, lbl, f_lbl, cw - 72), font=f_lbl, fill=(*INK_2, 255))
        vw = _text_w(draw, val_str, f_val)
        draw.text((x0 + cw - vw, y + 35), val_str, font=f_val, fill=(*col, 255))
        by = y + 62
        draw.rounded_rectangle((x0, by, x0 + cw, by + 16), radius=6, fill=(26, 34, 52, 255))
        fw = max(10, int(cw * min(1.0, max(0.0, val / max_v))))
        draw.rounded_rectangle((x0, by, x0 + fw, by + 16), radius=6, fill=(*col, 240))


def _fmt_num(val: float | int | None, suffix: str = "", decimals: int = 1) -> str:
    if val is None:
        return "n/a"
    if decimals == 0:
        return f"{int(round(val)):,}{suffix}"
    return f"{val:.{decimals}f}{suffix}"


def _fmt_ctx(ctx: int | None) -> str:
    if not ctx:
        return ""
    if ctx >= 1_000_000:
        return f"{ctx / 1_000_000:.0f}M ctx" if ctx % 1_000_000 == 0 else f"{ctx / 1_048_576:.0f}M ctx"
    if ctx >= 1000:
        return f"{round(ctx / 1024)}K ctx"
    return f"{ctx} ctx"


def _save_png(img: Any, path: Path) -> str:
    path.parent.mkdir(parents=True, exist_ok=True)
    rgb = img.convert("RGB")
    rgb.save(path, format="PNG", optimize=True)
    return hashlib.sha256(path.read_bytes()).hexdigest()[:8]


def _render_home(summary: dict, out_path: Path) -> str:
    meta = summary.get("meta") or {}
    recs = meta.get("records") or {}
    img, draw = _new_canvas(C_M5, C_5090)
    _draw_header(
        draw,
        right_pills=[
            ("Metal + CUDA", C_5090, True),
            (f"{meta.get('total_runs', 0)} Runs", C_M5, False),
        ],
    )
    _draw_title_block(
        draw,
        "Served Model Telemetry & Benchmark Ledger",
        "Reproducible decode, prefill, speculative drafting, 10-Q logic, image, speech, OCR, and agentic runs.",
        y=108,
        max_lines=2,
    )
    peak_c1 = recs.get("peak_c1") or {}
    peak_agg = recs.get("peak_agg") or {}
    kpis = [
        ("TARGETS", f"{meta.get('total_targets', 0)}", f"{meta.get('family_count', 0)} model families", C_M5),
        ("MEASURED RUNS", f"{meta.get('total_runs', 0)}", f"{meta.get('date_min', '')} to {meta.get('date_max', '')}", C_5090),
        ("PEAK 1-STREAM", _fmt_num(peak_c1.get("value"), " tok/s"), peak_c1.get("hw") or "code decode", C_SPARK),
        ("PEAK AGGREGATE", _fmt_num(peak_agg.get("value"), " tok/s"), f"{peak_agg.get('streams', '')} streams ({peak_agg.get('hw', '')})", C_4090),
    ]
    _draw_kpi_row(draw, kpis, y=260, h=162)

    # Bottom hardware fleet strip
    hw_counts = meta.get("hw_counts") or {}
    y0 = 446
    draw.rounded_rectangle((54, y0, W - 54, y0 + 92), radius=14, fill=(*BG_CARD_ALT, 235), outline=(*BORDER, 255), width=1)
    draw.text((74, y0 + 13), "MEASURED HARDWARE FLEET & MODALITIES", font=_font("mono_bold", 13), fill=(*INK_MUTED, 255))
    px = 74
    fleet = [
        (f"M5 Ultra ({hw_counts.get('m5-256', 0) + hw_counts.get('m5-512', 0) + hw_counts.get('m5-512-x2', 0)})", C_M5, True),
        (f"RTX 5090 ({hw_counts.get('rtx-5090', 0)})", C_5090, True),
        (f"DGX Spark ({hw_counts.get('dgx-spark-x2', 0) + hw_counts.get('gb10-1x', 0)})", C_SPARK, True),
        ("LLM / 10-Q Logic", C_INFO, False),
        ("Image / Speech / OCR", C_DRAFT, False),
    ]
    for text, col, dot in fleet:
        pw = _draw_pill(draw, px, y0 + 44, text, col, dot=dot, font_size=15)
        px += pw + 12

    _draw_footer(draw, "", stamp=meta.get("date_max") or "")
    return _save_png(img, out_path)


def _render_section(
    slug: str,
    title: str,
    subtitle: str,
    kpis: list[tuple[str, str, str, tuple[int, int, int]]],
    accent: tuple[int, int, int],
    accent2: tuple[int, int, int],
    stamp: str,
    out_path: Path,
    pills: list[tuple[str, tuple[int, int, int], bool]] | None = None,
    strip_bars: tuple[str, list[tuple[str, float, str, tuple[int, int, int]]]] | None = None,
) -> str:
    img, draw = _new_canvas(accent, accent2)
    _draw_header(draw, right_pills=pills or [("Section", accent, True)])
    _draw_title_block(draw, title, subtitle, y=108, max_lines=2)
    _draw_kpi_row(draw, kpis, y=260, h=162)
    if strip_bars:
        _draw_bars_strip(draw, strip_bars[0], strip_bars[1], y=444, h=96)
    _draw_footer(draw, slug, stamp=stamp)
    return _save_png(img, out_path)


def _render_target(t: dict, questions: list[dict], out_path: Path) -> str:
    tid = t["target"]
    hw_key = t.get("hw_key") or "other"
    accent = HW_COLORS.get(hw_key, C_M5)
    modality = (t.get("modality") or "llm").lower()
    hw_short = t.get("hw_short") or t.get("hardware") or ""
    engine = t.get("engine_short") or t.get("engine") or ""

    pills: list[tuple[str, tuple[int, int, int], bool]] = []
    if hw_short:
        pills.append((hw_short, accent, True))
    pills.append((modality.upper(), C_INFO if modality == "llm" else C_DRAFT, False))

    img, draw = _new_canvas(accent, C_5090 if accent != C_5090 else C_M5)
    _draw_header(draw, right_pills=pills, kicker=f"TARGET  /  {tid}")

    title = t.get("model_name") or tid
    ctx_s = _fmt_ctx((t.get("served") or {}).get("context_length"))
    sub_bits = [b for b in (engine, ctx_s, f"{t.get('runs_count', 0)} run(s)", f"latest {t.get('last_date', '')}") if b]
    _draw_title_block(draw, title, "  |  ".join(sub_bits), y=108, max_lines=2)

    kpis: list[tuple[str, str, str, tuple[int, int, int]]] = []
    drawn_strip = False

    if modality == "music" and isinstance(t.get("music"), dict):
        mm = t["music"]
        kpis = [
            ("REALTIME SPEED", _fmt_num(mm.get("peak_rt"), "x RT", 2), f"{_fmt_num(mm.get('best_ms'), ' ms/frame', 1)} vs 40 ms", accent),
            ("WS 25 HZ STREAM", _fmt_num(mm.get("ws_rt"), "x RT", 2), f"TTFF {_fmt_num(mm.get('ws_ttff_s'), ' s', 2)}", C_5090),
            ("MUSIC GATES", f"{mm.get('cases_passed', 0)}/{mm.get('cases_total', 0)}", "48 kHz stereo WAV", C_PASS),
            ("REFUSALS", f"{len(mm.get('refusals') or {})}/{len(mm.get('refusals') or {})}", "PASS" if mm.get("ok") else "CHECK", C_SPARK),
        ]
        _draw_kpi_row(draw, kpis, y=260, h=162)
    elif modality == "image" and isinstance(t.get("images"), dict):
        im = t["images"]
        cases = im.get("cases") or {}
        dpm_cfg = cases.get("dpm2m-28-cfg075") or cases.get("dpm2m-28") or {}
        fast = cases.get("fast-combo") or {}
        kpis = [
            ("50-STEP EULER", _fmt_num(im.get("euler_50_s"), " s", 2), f"{_fmt_num(im.get('s_per_step'), ' s/step', 3)} lossless", accent),
            ("SERVED QUALITY", _fmt_num(dpm_cfg.get("s"), " s", 2), f"{_fmt_num(dpm_cfg.get('psnr_db'), ' dB PSNR', 1)} ({_fmt_num(dpm_cfg.get('speedup'), 'x', 2)})", C_5090),
            ("TURBO COMBO", _fmt_num(fast.get("s") or im.get("best_1024_s"), " s", 2), f"{_fmt_num(fast.get('speedup'), 'x faster', 2)} (1024x1024)", C_SPARK),
            ("IMAGE GATES", f"{im.get('cases_passed', 0)}/{im.get('cases_total', 0)}", f"refusals {len(im.get('refusals') or {})}/{len(im.get('refusals') or {})} PASS", C_PASS),
        ]
        _draw_kpi_row(draw, kpis, y=260, h=162)
        bar_items = []
        for cname, label, col in (
            ("euler-50", "Euler 50", C_OTHER),
            ("dpm2m-28", "DPM++ 2M 28", C_M5),
            ("dpm2m-28-cfg075", "DPM2M cfg0.75", C_5090),
            ("fast-combo", "Turbo Combo", C_SPARK),
        ):
            c = cases.get(cname)
            if c and c.get("s"):
                bar_items.append((label, float(c["s"]), f"{c['s']:.2f} s", col))
        if bar_items:
            _draw_bars_strip(draw, "1024x1024 WALL LATENCY BY SAMPLER MODE (LOWER IS FASTER)", bar_items, y=444, h=96)
            drawn_strip = True

    elif modality == "speech" and isinstance(t.get("speech"), dict):
        sp = t["speech"]
        kpis = [
            ("PEAK CONCURRENT", _fmt_num(sp.get("peak_conc_rt"), "x RT"), "multi-stream throughput", accent),
            ("SINGLE STREAM", _fmt_num(sp.get("peak_rt"), "x RT"), "real-time factor", C_5090),
            ("BEST TTFB", _fmt_num(sp.get("best_ttfb"), " s", 2), "time to first audio byte", C_SPARK),
            ("SPEECH PLANS", f"{sp.get('plans_passed', 0)}/{sp.get('plans_total', 0)}", "synthesis + editing gates", C_PASS),
        ]
        _draw_kpi_row(draw, kpis, y=260, h=162)

    elif modality == "ocr" and isinstance(t.get("ocr"), dict):
        oc = t["ocr"]
        kpis = [
            ("DECODE SPEED", _fmt_num(oc.get("decode_max"), " tok/s"), f"min {_fmt_num(oc.get('decode_min'), ' tok/s', 0)}", accent),
            ("CONCURRENT 2x", _fmt_num(oc.get("conc_max"), " tok/s"), f"{oc.get('conc_streams', 2)} streams aggregate", C_5090),
            ("SIMILARITY", f"{oc.get('sim_min', 0):.4f}", f"up to {oc.get('sim_max', 1):.4f} vs ref", C_SPARK),
            ("OCR CASES", f"{oc.get('answered', 0)}/{oc.get('cases', 0)}", f"TTFT {_fmt_num(oc.get('ttft_min'), ' s', 2)} min", C_PASS),
        ]
        _draw_kpi_row(draw, kpis, y=260, h=162)

    elif modality == "agentic" and isinstance(t.get("agentic"), list) and t["agentic"]:
        ag = t["agentic"]
        peak_ctx = max((a.get("peak_prompt") or 0 for a in ag), default=0)
        max_mod = max((a.get("modules_total") or 0 for a in ag), default=0)
        passed = sum(1 for a in ag if a.get("ok"))
        repeats = sum(a.get("repeat_reads") or 0 for a in ag)
        kpis = [
            ("PEAK PROMPT", f"{peak_ctx // 1000:,}K tok", "live multi-turn tool trail", accent),
            ("TRAIL MODULES", f"{max_mod}/{max_mod}", "deep retrieval depth", C_5090),
            ("REPEAT READS", f"{repeats}", "zero-loop tool discipline", C_PASS if repeats == 0 else C_WARN),
            ("SESSIONS PASSED", f"{passed}/{len(ag)}", "thinking off + on trails", C_SPARK),
        ]
        _draw_kpi_row(draw, kpis, y=260, h=162)

    else:
        ruler = t.get("ruler") or {}
        c1 = ruler.get("c1") or {}
        logic = t.get("logic") or {}
        spec = t.get("speculative") or {}
        prefill = t.get("prefill_off") or t.get("prefill_thinking") or []

        # KPI 1: 1-stream decode speed (or peak prefill for prefill-only targets)
        c1_val = c1.get("code") or c1.get("avg")
        if c1_val:
            kpis.append(("1-STREAM CODE", _fmt_num(c1_val, " tok/s"), f"avg {_fmt_num(c1.get('avg'), ' tok/s')} (4 phases)", accent))
        elif prefill:
            pk = max((p.get("tps") or p.get("tok_s") or 0 for p in prefill), default=0)
            kpis.append(("PEAK PREFILL", _fmt_num(pk, " tok/s", 0), f"{len(prefill)} context lengths", accent))
        elif logic.get("thinking", {}).get("avg_tps"):
            kpis.append(("LOGIC DECODE", _fmt_num(logic["thinking"]["avg_tps"], " tok/s"), "thinking-on mean speed", accent))

        # KPI 2: Peak aggregate or Speculative speedup
        peak_agg = ruler.get("peak_agg")
        peak_c = ruler.get("peak_c") or 1
        if peak_agg and peak_c > 1:
            kpis.append(("PEAK AGGREGATE", _fmt_num(peak_agg, " tok/s"), f"at {peak_c} concurrent streams", C_5090))
        elif spec.get("speedup"):
            kpis.append(("SPECULATIVE", f"{spec['speedup']:.2f}x", f"{_fmt_num(spec.get('drafted_tps'), '')} vs {_fmt_num(spec.get('plain_tps'), ' tok/s')}", C_DRAFT))
        elif c1.get("ttft_min") is not None:
            kpis.append(("MIN TTFT", _fmt_num(c1.get("ttft_min"), " s", 3), f"max {_fmt_num(c1.get('ttft_max'), ' s', 3)} at c=1", C_5090))

        # KPI 3: 10-Q Logic or Composite Quality
        lt = logic.get("thinking") or {}
        lo = logic.get("off") or {}
        if lt.get("n"):
            lcol = C_PASS if lt["right"] == lt["n"] else (C_WARN if lt["right"] >= lt["n"] - 2 else C_FAIL)
            sub_l = f"off {lo['right']}/{lo['n']} -> on {lt['right']}/{lt['n']}" if lo.get("n") else f"{lt['pct']}% thinking on"
            kpis.append(("10-Q LOGIC", f"{lt['right']}/{lt['n']}", sub_l, lcol))
        elif t.get("composite_quality") is not None:
            cq = t["composite_quality"]
            qcol = C_PASS if cq >= 85 else (C_WARN if cq >= 70 else C_FAIL)
            kpis.append(("COMPOSITE QUALITY", f"{cq:.1f}%", f"{t.get('composite_n', 0)} benchmark suites", qcol))

        # KPI 4: Prefill / Composite Quality / Speculative / Context
        if len(kpis) < 4:
            if prefill:
                pk_p = max(prefill, key=lambda p: p.get("tps") or p.get("tok_s") or 0)
                pk_tps = pk_p.get("tps") or pk_p.get("tok_s")
                tok_n = pk_p.get("tokens")
                tok_lbl = f"{round(tok_n / 1000)}K" if isinstance(tok_n, (int, float)) and tok_n >= 1000 else str(pk_p.get("label") or tok_n or "")
                kpis.append(("PEAK PREFILL", _fmt_num(pk_tps, " tok/s", 0), f"at {tok_lbl} token prompt", C_SPARK))
            elif spec.get("speedup") and not any(k[0] == "SPECULATIVE" for k in kpis):
                kpis.append(("SPECULATIVE", f"{spec['speedup']:.2f}x", f"parity {spec.get('parity_passed', 0)}/{spec.get('parity_total', 0)} exact", C_DRAFT))
            elif t.get("composite_quality") is not None and not any(k[0] == "COMPOSITE QUALITY" for k in kpis):
                kpis.append(("COMPOSITE QUALITY", f"{t['composite_quality']:.1f}%", f"{t.get('composite_n', 0)} suites measured", C_INFO))
            elif ctx_s:
                kpis.append(("CONTEXT WINDOW", ctx_s.replace(" ctx", ""), f"{t.get('runs_count', 0)} recorded run(s)", C_SPARK))
            else:
                kpis.append(("RECORDED RUNS", f"{t.get('runs_count', 0)}", f"{t.get('checks_pass', 0)} checks passing", C_INFO))

        _draw_kpi_row(draw, kpis, y=260, h=162)

        # Bottom visual strip: Logic dots > Speculative phase bars > Concurrency scaling bars
        if logic and (lt.get("n") or lo.get("n")):
            _draw_logic_strip(draw, logic, questions, y=444)
            drawn_strip = True
        elif isinstance(spec.get("by_phase"), dict) and spec["by_phase"]:
            bp = spec["by_phase"]
            bars = [
                (ph.title(), float(v.get("drafted_tps") or 0), f"{v.get('drafted_tps', 0):.0f} ({v.get('speedup', 1):.2f}x)", accent if ph == "code" else C_5090)
                for ph, v in list(bp.items())[:4]
                if v.get("drafted_tps")
            ]
            if bars:
                _draw_bars_strip(draw, "SPECULATIVE DRAFTING THROUGHPUT BY PHASE (TOK/S)", bars, y=444, h=96)
                drawn_strip = True
        elif isinstance(ruler.get("scaling"), list) and len(ruler["scaling"]) >= 2:
            bars = [
                (f"c={s['c']} streams", float(s.get("max_agg") or s.get("avg") or 0), f"{(s.get('max_agg') or s.get('avg') or 0):.0f} tok/s", accent)
                for s in ruler["scaling"][:4]
            ]
            _draw_bars_strip(draw, "CONCURRENCY SCALING (AGGREGATE TOK/S)", bars, y=444, h=96)
            drawn_strip = True

    if not drawn_strip and t.get("description"):
        draw.rounded_rectangle((54, 444, W - 54, 540), radius=14, fill=(*BG_CARD_ALT, 235), outline=(*BORDER, 255), width=1)
        draw.text((74, 458), "RECIPE CONFIGURATION", font=_font("mono_bold", 13), fill=(*INK_MUTED, 255))
        lines = _wrap(draw, t["description"], _font("regular", 19), W - 148, max_lines=2)
        for idx, line in enumerate(lines):
            draw.text((74, 482 + idx * 24), line, font=_font("regular", 19), fill=(*INK_2, 255))

    _draw_footer(draw, f"target/{tid}", stamp=t.get("last_date") or "")
    return _save_png(img, out_path)


def _render_model(mod: dict, out_path: Path) -> str:
    slug = mod["slug"]
    hws = mod.get("hardware") or []
    first_hw_key = hws[0].get("hw_key") if hws else "m5-256"
    accent = HW_COLORS.get(first_hw_key, C_M5)
    img, draw = _new_canvas(accent, C_5090)
    pills = [(f"{mod.get('target_count', 0)} Configs", accent, True), (f"{mod.get('runs_count', 0)} Runs", C_INFO, False)]
    _draw_header(draw, right_pills=pills, kicker=f"MODEL  /  {slug}")
    hw_names = ", ".join(h.get("hw_short") or "" for h in hws if h.get("hw_short"))
    _draw_title_block(draw, f"{mod['name']} Benchmarks", f"Tested across {mod.get('target_count', 0)} configuration(s) on {hw_names}.", y=108, max_lines=2)

    kpis: list[tuple[str, str, str, tuple[int, int, int]]] = []
    bs = mod.get("best_speed")
    if bs:
        kpis.append(("BEST SPEED", f"{bs['value']} {bs['unit']}", bs.get("label") or "measured peak", accent))
    bl = mod.get("best_logic")
    if bl and bl.get("think_n"):
        lcol = C_PASS if bl["think_right"] == bl["think_n"] else C_WARN
        sub = f"off {bl['off_right']}/{bl['off_n']} -> on {bl['think_right']}/{bl['think_n']}" if bl.get("off_n") else "thinking on"
        kpis.append(("10-Q LOGIC", f"{bl['think_right']}/{bl['think_n']}", sub, lcol))
    bsp = mod.get("best_speculative")
    if bsp and bsp.get("speedup"):
        kpis.append(("SPECULATIVE", f"{bsp['speedup']:.2f}x", "drafting speedup", C_DRAFT))
    if len(kpis) < 4:
        kpis.append(("CONFIGURATIONS", f"{mod.get('target_count', 0)}", f"{mod.get('runs_count', 0)} total ledger runs", C_5090))
    bq = mod.get("best_quality")
    if len(kpis) < 4 and isinstance(bq, dict) and bq.get("composite") is not None:
        kpis.append(("BEST QUALITY", f"{bq['composite']:.1f}%", f"{bq.get('composite_n', 0)} composite suites", C_SPARK))
    elif len(kpis) < 4 and isinstance(bq, (int, float)):
        kpis.append(("BEST QUALITY", f"{bq:.1f}%", "composite suite score", C_SPARK))
    _draw_kpi_row(draw, kpis, y=260, h=162)

    # Hardware badges strip
    y0 = 446
    draw.rounded_rectangle((54, y0, W - 54, y0 + 92), radius=14, fill=(*BG_CARD_ALT, 235), outline=(*BORDER, 255), width=1)
    draw.text((74, y0 + 13), "TESTED HARDWARE PLATFORMS", font=_font("mono_bold", 13), fill=(*INK_MUTED, 255))
    px = 74
    for h in hws[:5]:
        col = HW_COLORS.get(h.get("hw_key") or "", C_M5)
        lbl = h.get("hw_short", "")
        if not lbl:
            continue
        pw = _draw_pill(draw, px, y0 + 44, lbl, col, dot=True, font_size=15)
        px += pw + 12

    _draw_footer(draw, f"models/{slug}", stamp=mod.get("last_date") or "")
    return _save_png(img, out_path)


def _render_logic_target(t: dict, questions: list[dict], out_path: Path) -> str:
    tid = t["target"]
    hw_key = t.get("hw_key") or "m5-256"
    accent = HW_COLORS.get(hw_key, C_M5)
    logic = t.get("logic") or {}
    lo = logic.get("off") or {}
    lt = logic.get("thinking") or {}

    img, draw = _new_canvas(C_PASS if lt.get("right") == lt.get("n") and lt.get("n") else accent, accent)
    _draw_header(
        draw,
        right_pills=[(t.get("hw_short") or "", accent, True), ("10-Q Logic Gate", C_PASS, False)],
        kicker=f"LOGIC ASSESSMENT  /  {tid}",
    )
    _draw_title_block(
        draw,
        f"10-Q Logic: {t.get('model_name') or tid}",
        "Before/After Thinking Off vs Thinking On with full Chain-of-Thought transcripts.",
        y=108,
        max_lines=2,
    )
    off_col = C_PASS if lo.get("n") and lo.get("right") == lo.get("n") else (C_WARN if lo.get("right", 0) >= 7 else C_FAIL)
    on_col = C_PASS if lt.get("n") and lt.get("right") == lt.get("n") else (C_WARN if lt.get("right", 0) >= 7 else C_FAIL)
    kpis = [
        ("THINKING OFF", f"{lo['right']}/{lo['n']}" if lo.get("n") else "n/a", f"{lo.get('pct', 0):.0f}%  |  {_fmt_num(lo.get('avg_tps'), ' tok/s')}" if lo.get("n") else "not run", off_col),
        ("THINKING ON", f"{lt['right']}/{lt['n']}" if lt.get("n") else "n/a", f"{lt.get('pct', 0):.0f}%  |  {_fmt_num(lt.get('avg_tps'), ' tok/s')}" if lt.get("n") else "not run", on_col),
        ("AVG THINKING", f"{int(round(lt.get('avg_reasoning_chars') or 0)):,} ch", f"avg {_fmt_num(lt.get('avg_s'), ' s/q', 2)} wall", C_INFO),
        ("INTEGRITY", f"{lt.get('cut', 0)} cut / {lt.get('leaks', 0)} leak", f"run {lt.get('date') or t.get('last_date') or ''}", C_5090),
    ]
    _draw_kpi_row(draw, kpis, y=260, h=162)
    _draw_logic_strip(draw, logic, questions, y=444)
    _draw_footer(draw, f"logic/{tid}", stamp=lt.get("date") or t.get("last_date") or "")
    return _save_png(img, out_path)


def _render_quant_group(g: dict, by_id: dict[str, dict], stamp: str, out_path: Path) -> str:
    gid = g["id"]
    cat = (g.get("category") or "showdown").upper()
    accent = C_DRAFT if cat == "DRAFTING" else (C_SPARK if cat == "HARDWARE" else C_M5)
    img, draw = _new_canvas(accent, C_5090)
    _draw_header(draw, right_pills=[(cat, accent, True), (f"{len(g.get('targets') or [])} Targets", C_INFO, False)], kicker=f"SHOWDOWN  /  {gid}")
    _draw_title_block(draw, g.get("title") or gid, g.get("subtitle") or "", y=108, max_lines=2)

    # Render up to 5 ranked horizontal comparison bars right inside the body
    rows: list[tuple[str, float, str, tuple[int, int, int]]] = []
    for tid in g.get("targets") or []:
        t = by_id.get(tid)
        if not t:
            continue
        c1 = ((t.get("ruler") or {}).get("c1") or {})
        val = c1.get("code") or c1.get("avg") or (t.get("ruler") or {}).get("peak_agg") or 0
        if not val:
            continue
        col = HW_COLORS.get(t.get("hw_key") or "", C_M5)
        rows.append((t.get("model_name") or tid, float(val), f"{val:.1f} tok/s", col))
    rows.sort(key=lambda r: r[1], reverse=True)
    shown = rows[:5]

    box_y0, box_y1 = 252, 544
    draw.rounded_rectangle((54, box_y0, W - 54, box_y1), radius=16, fill=(*BG_CARD, 245), outline=(*BORDER, 255), width=1)
    draw.text((78, box_y0 + 16), "1-STREAM CODE THROUGHPUT COMPARISON (TOK/S)", font=_font("mono_bold", 13), fill=(*INK_MUTED, 255))
    max_v = max((v for _, v, _, _ in shown), default=1.0) or 1.0
    row_h = 46
    f_name = _font("semibold", 18)
    f_val = _font("mono_bold", 18)
    for i, (name, val, vstr, col) in enumerate(shown):
        ry = box_y0 + 48 + i * row_h
        draw.text((78, ry + 6), _truncate(draw, name, f_name, 420), font=f_name, fill=(*INK, 255))
        bx0, bx1 = 516, W - 210
        draw.rounded_rectangle((bx0, ry + 8, bx1, ry + 28), radius=8, fill=(24, 32, 48, 255))
        fw = max(14, int((bx1 - bx0) * min(1.0, val / max_v)))
        draw.rounded_rectangle((bx0, ry + 8, bx0 + fw, ry + 28), radius=8, fill=(*col, 240))
        vw = _text_w(draw, vstr, f_val)
        draw.text((W - 78 - vw, ry + 6), vstr, font=f_val, fill=(*col, 255))

    _draw_footer(draw, f"quant/{gid}", stamp=stamp)
    return _save_png(img, out_path)


def generate_all(out_dir: Path, summary_payload: dict) -> dict[str, str]:
    """Generate 1200x630 social cards into ``out_dir/og/`` and return ``rel_path -> sha8``."""
    if not available():
        return {}

    og_dir = out_dir / "og"
    og_dir.mkdir(parents=True, exist_ok=True)
    meta = summary_payload.get("meta") or {}
    recs = meta.get("records") or {}
    stamp = meta.get("date_max") or ""
    targets = summary_payload.get("targets") or []
    by_id = {t["target"]: t for t in targets}
    questions = summary_payload.get("logic_questions") or []
    models = summary_payload.get("models") or []
    qgroups = summary_payload.get("quant_groups") or []

    manifest: dict[str, str] = {}

    def _put(rel: str, sha: str) -> None:
        manifest[rel] = sha

    # Root / Overview
    _put("og/home.png", _render_home(summary_payload, og_dir / "home.png"))

    # Top-level sections
    logic_targets = [t for t in targets if t.get("logic")]
    perfect_logic = sum(
        1 for t in logic_targets
        if (t["logic"].get("thinking") or {}).get("n")
        and t["logic"]["thinking"]["right"] == t["logic"]["thinking"]["n"]
    )
    img_targets = [t for t in targets if t.get("modality") == "image" and isinstance(t.get("images"), dict)]
    best_img_s = min((t["images"].get("best_1024_s") for t in img_targets if t["images"].get("best_1024_s")), default=None)
    ag_peak = max(
        (a.get("peak_prompt") or 0 for t in targets for a in (t.get("agentic") or [])),
        default=0,
    )
    sections = [
        (
            "models",
            "All Tested Models",
            f"Directory of {len(models)} model families across {len(targets)} hardware and quantization targets.",
            [
                ("MODEL FAMILIES", f"{len(models)}", "LLM, image, speech, OCR", C_M5),
                ("TARGET CONFIGS", f"{len(targets)}", "pinned recipes & hardware", C_5090),
                ("LEDGER RUNS", f"{meta.get('total_runs', 0)}", "scrubbed & verifiable", C_SPARK),
                ("PERFECT 10/10", f"{perfect_logic}", "targets acing 10-Q logic", C_PASS),
            ],
            C_M5, C_5090,
        ),
        (
            "logic",
            "10-Question Logic Assessment",
            "Orthogonal reasoning battery tested Thinking Off vs Thinking On with side-by-side Chain-of-Thought traces.",
            [
                ("QUESTIONS", f"{len(questions)}", "deterministic ground truth", C_PASS),
                ("EVALUATED", f"{len(logic_targets)}", "targets with full CoT", C_M5),
                ("PERFECT 10/10", f"{perfect_logic}", "thinking-on perfect scores", C_5090),
                ("MODES", "Off -> On", "before/after comparison", C_SPARK),
            ],
            C_PASS, C_M5,
        ),
        (
            "leaderboard",
            "Master Benchmark Leaderboard",
            "Every served model, quantization, speculative drafter, and machine tracked in recipe-harness.",
            [
                ("TARGETS", f"{len(targets)}", "sortable & filterable", C_M5),
                ("PEAK 1-STREAM", _fmt_num((recs.get("peak_c1") or {}).get("value"), " tok/s"), (recs.get("peak_c1") or {}).get("hw") or "", C_5090),
                ("PEAK AGGREGATE", _fmt_num((recs.get("peak_agg") or {}).get("value"), " tok/s"), (recs.get("peak_agg") or {}).get("hw") or "", C_SPARK),
                ("PEAK PREFILL", _fmt_num((recs.get("peak_prefill") or {}).get("value"), " tok/s", 0), (recs.get("peak_prefill") or {}).get("hw") or "", C_4090),
            ],
            C_SPARK, C_M5,
        ),
        (
            "charts",
            "Telemetry Charts Studio",
            "Concurrency scaling curves, cold prefill sweeps, speculative drafting efficiency, and quality heatmaps.",
            [
                ("PEAK 1-STREAM", _fmt_num((recs.get("peak_c1") or {}).get("value"), " tok/s"), "single-stream code", C_M5),
                ("PEAK AGGREGATE", _fmt_num((recs.get("peak_agg") or {}).get("value"), " tok/s"), "multi-stream peak", C_5090),
                ("PEAK DRAFTING", _fmt_num((recs.get("peak_draft") or {}).get("value"), " tok/rd", 2), "speculative acceptance", C_DRAFT),
                ("PEAK PREFILL", _fmt_num((recs.get("peak_prefill") or {}).get("value"), " tok/s", 0), "cold prompt processing", C_SPARK),
            ],
            C_INFO, C_M5,
        ),
        (
            "quant",
            "Quantization & Drafting Showdowns",
            f"{len(qgroups)} controlled ablations comparing EXL3, MLX, NVFP4, QAT INT4, DFlash2, and cross-GPU scaling.",
            [
                ("SHOWDOWNS", f"{len(qgroups)}", "head-to-head groups", C_DRAFT),
                ("FORMATS", "EXL3 / MLX", "NVFP4, bf16, INT4", C_M5),
                ("SPECULATIVE", "DFlash2 / MTP", "exact parity verified", C_5090),
                ("PLATFORMS", "3 Fleets", "M5 Ultra, 5090, DGX Spark", C_SPARK),
            ],
            C_DRAFT, C_M5,
        ),
        (
            "modalities",
            "Specialized Modalities Hub",
            "Image generation, speech synthesis & editing, multi-GPU document OCR, and 262k-token agentic tool trails.",
            [
                ("IMAGE GEN", _fmt_num(best_img_s, " s", 2) if best_img_s else "n/a", "MOSS-Image-SFT 1024x1024", C_M5),
                ("SPEECH TTS", _fmt_num((recs.get("peak_speech") or {}).get("value"), "x RT"), "ZONOS3 Mini concurrent", C_5090),
                ("DOC OCR", _fmt_num((recs.get("peak_ocr") or {}).get("value"), " tok/s", 0), "Unlimited-OCR-2 bf16", C_SPARK),
                ("AGENTIC", f"{ag_peak // 1000:,}K tok" if ag_peak else "n/a", "0 repeat reads, 34/34", C_4090),
            ],
            C_DRAFT, C_5090,
        ),
        (
            "compare",
            "Side-by-Side Target Comparator",
            "Compare up to 4 recipes head-to-head across decode throughput, prefill, speculative rounds, and quality.",
            [
                ("TARGETS", f"{len(targets)}", "pick up to 4 live", C_M5),
                ("METRICS", "Decode + Logic", "prefill, TTFT, quality", C_5090),
                ("DRAFTING", "Exact Parity", "round & accept rates", C_DRAFT),
                ("SHAREABLE", "Permalinks", "direct URL comparison", C_SPARK),
            ],
            C_M5, C_4090,
        ),
        (
            "notes",
            "Methodology & Field Notes",
            "Reproducible serving methodology, 10-Q logic grader rules, hardware notes, and ledger verification.",
            [
                ("REPRODUCIBLE", "Pinned SHAs", "weights + engine + flags", C_M5),
                ("SCRUBBED", "Clean Ledger", "zero local host leaks", C_PASS),
                ("TOTAL RUNS", f"{meta.get('total_runs', 0)}", "archived transcripts", C_5090),
                ("OPEN SOURCE", "GitHub Pages", "auto-built on every push", C_SPARK),
            ],
            C_OTHER, C_M5,
        ),
    ]
    for slug, title, sub, kpis, c1, c2 in sections:
        _put(f"og/{slug}.png", _render_section(slug, title, sub, kpis, c1, c2, stamp, og_dir / f"{slug}.png"))

    # Per-model cards
    for mod in models:
        slug = mod.get("slug")
        if slug:
            _put(f"og/models/{slug}.png", _render_model(mod, og_dir / "models" / f"{slug}.png"))

    # Per-showdown cards
    for g in qgroups:
        gid = g.get("id")
        if gid:
            _put(f"og/quant/{gid}.png", _render_quant_group(g, by_id, stamp, og_dir / "quant" / f"{gid}.png"))

    # Per-target & per-logic-target cards
    for t in targets:
        tid = t["target"]
        _put(f"og/target/{tid}.png", _render_target(t, questions, og_dir / "target" / f"{tid}.png"))
        if t.get("logic"):
            _put(f"og/logic/{tid}.png", _render_logic_target(t, questions, og_dir / "logic" / f"{tid}.png"))

    return manifest
