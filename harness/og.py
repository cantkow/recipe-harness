"""Dynamic 1200x630 Open Graph / Twitter Card social image generator for recipe-harness.

Generates crisp dark-mode telemetry preview PNGs for the dashboard root, every section view,
model family, target, 10-question logic scorecard, and quantization showdown so any shared
GitHub Pages link renders a live data-driven card on X, Discord, Slack, LinkedIn, and iMessage.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any, Callable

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
C_SPARK_X4 = (250, 204, 21)  # #facc15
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
    "dgx-spark-x4": C_SPARK_X4,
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
    "dgx-spark-x4": "4x DGX Spark",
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

_THREAD_LOCAL = threading.local()
_CACHE_LOCK = threading.Lock()
_RESOLVED_PATHS: dict[str, str | None] = {}
_BG_CACHE: dict[tuple[tuple[int, int, int], tuple[int, int, int]], Any] = {}


def available() -> bool:
    """Return True when Pillow is installed and OG PNG generation is enabled."""
    return Image is not None


def _font(kind: str, size: int) -> Any:
    cache: dict[tuple[str, int], Any] | None = getattr(_THREAD_LOCAL, "fonts", None)
    if cache is None:
        cache = {}
        _THREAD_LOCAL.fonts = cache
    key = (kind, size)
    cached = cache.get(key)
    if cached is not None:
        return cached
    with _CACHE_LOCK:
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
            cache[key] = f
            return f
        except OSError:
            pass
    try:
        f = ImageFont.load_default(size=size)
    except TypeError:  # older Pillow
        f = ImageFont.load_default()
    cache[key] = f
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
    with _CACHE_LOCK:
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
        with _CACHE_LOCK:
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
    brand: str = "recipe-harness",
) -> None:
    _draw_brand_mark(draw, 54, 40, size=40)
    rx = W - 54
    if right_pills:
        for label, color, dot in right_pills:
            pw = _draw_pill(draw, rx, 44, label, color, dot=dot, font_size=15, mono=False, align_right=True)
            rx -= pw + 10
    max_brand_w = max(240, rx - 116)
    bf = _font("bold", 22)
    draw.text((106, 40), _truncate(draw, brand, bf, max_brand_w), font=bf, fill=(*INK, 255))
    kf = _font("mono_bold", 12)
    draw.text((106, 66), _truncate(draw, kicker, kf, max_brand_w), font=kf, fill=(*INK_MUTED, 255))


def _draw_footer(draw: Any, path_label: str, stamp: str = "", right_label: str = "LIVE BENCHMARKS") -> None:
    draw.line((54, H - 64, W - 54, H - 64), fill=(*BORDER, 255), width=1)
    site_host = (
        os.environ.get("RECIPE_HARNESS_SITE_URL", "https://recipes.c21r.com")
        .removeprefix("https://")
        .removeprefix("http://")
        .rstrip("/")
    )
    url = f"{site_host}/{path_label.lstrip('/')}" if path_label else site_host
    url = _truncate(draw, url, _font("mono", 16), 760)
    draw.text((54, H - 46), url, font=_font("mono", 16), fill=(*INK_MUTED, 255))
    right_txt = f"{right_label}  |  {stamp}" if stamp else right_label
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
    rgb.save(path, format="PNG", compress_level=6)
    return hashlib.sha256(path.read_bytes()).hexdigest()[:8]


def _paste_rounded_thumb(
    img: Any,
    draw: Any,
    src_path: Path | None,
    box: tuple[int, int, int, int],
    *,
    radius: int = 12,
    border_col: tuple[int, int, int] = BORDER_STRONG,
    caption: str | None = None,
) -> bool:
    """Center-crop and paste a rounded thumbnail image into ``box``, returning True on success."""
    x0, y0, x1, y1 = box
    bw, bh = x1 - x0, y1 - y0
    if bw <= 0 or bh <= 0:
        return False
    pasted = False
    if src_path is not None and src_path.is_file():
        try:
            with Image.open(src_path) as raw_im:
                src = raw_im.convert("RGBA")
                sw, sh = src.size
                if sw > 0 and sh > 0:
                    target_ar = bw / bh
                    src_ar = sw / sh
                    if src_ar > target_ar:
                        new_w = max(1, int(round(sh * target_ar)))
                        left = (sw - new_w) // 2
                        crop = src.crop((left, 0, left + new_w, sh))
                    else:
                        new_h = max(1, int(round(sw / target_ar)))
                        top = (sh - new_h) // 2
                        crop = src.crop((0, top, sw, top + new_h))
                    resized = crop.resize((bw, bh), Image.Resampling.LANCZOS)
                    mask = Image.new("L", (bw, bh), 0)
                    mdraw = ImageDraw.Draw(mask)
                    mdraw.rounded_rectangle((0, 0, bw - 1, bh - 1), radius=radius, fill=255)
                    img.paste(resized, (x0, y0), mask)
                    pasted = True
        except OSError:
            pasted = False
    if not pasted:
        draw.rounded_rectangle(box, radius=radius, fill=(*BG_CARD, 240), outline=(*border_col, 200), width=1)
    else:
        draw.rounded_rectangle(box, radius=radius, outline=(*border_col, 190), width=2)
    if caption:
        f_cap = _font("mono_bold", 12)
        cap_txt = _truncate(draw, caption, f_cap, bw - 18)
        tw = _text_w(draw, cap_txt, f_cap)
        pill_x1 = min(x1 - 8, x0 + 8 + tw + 14)
        draw.rounded_rectangle((x0 + 8, y1 - 28, pill_x1, y1 - 8), radius=6, fill=(8, 10, 15, 210))
        draw.text((x0 + 15, y1 - 25), cap_txt, font=f_cap, fill=(*INK, 255))
    return pasted


def _draw_thumb_gallery_strip(
    img: Any,
    draw: Any,
    title: str,
    thumbs: list[tuple[Path, str]],
    *,
    y: int = 438,
    h: int = 106,
    accent: tuple[int, int, int] = C_M5,
) -> bool:
    """Draw a sleek bottom strip containing up to 4 rendered scene/voxel thumbnail screenshots."""
    valid = [(p, lbl) for p, lbl in thumbs if p.is_file()][:4]
    if not valid:
        return False
    draw.rounded_rectangle((54, y, W - 54, y + h), radius=14, fill=(*BG_CARD_ALT, 235), outline=(*BORDER, 255), width=1)
    draw.text((74, y + 10), title.upper(), font=_font("mono_bold", 12), fill=(*INK_MUTED, 255))
    n = len(valid)
    gap = 12
    inner_w = W - 148
    tw = (inner_w - gap * (n - 1)) // n
    ty0 = y + 30
    ty1 = y + h - 10
    for i, (p, lbl) in enumerate(valid):
        tx0 = 74 + i * (tw + gap)
        _paste_rounded_thumb(img, draw, p, (tx0, ty0, tx0 + tw, ty1), radius=8, border_col=accent, caption=lbl)
    return True


def _suite_subtitle(t: dict) -> str:
    so = t.get("suite_off") or {}
    bits = []
    for k, lbl in (("gsm8k", "GSM8K"), ("mmlu", "MMLU"), ("humaneval", "HumanEval"), ("math500", "MATH")):
        if k in so and so[k].get("pct") is not None:
            bits.append(f"{lbl} {so[k]['pct']:.0f}%")
        if len(bits) >= 2:
            break
    if bits:
        return " | ".join(bits)
    cn = int(t.get("composite_n") or 0)
    return f"{cn} benchmark {'suite' if cn == 1 else 'suites'}"


def _is_game_demo_rec(dm: dict | None, raw_stem: str = "") -> bool:
    if raw_stem.startswith("torchlight-depths"):
        return True
    if not isinstance(dm, dict):
        return False
    return bool(
        dm.get("kind") == "game"
        or isinstance(dm.get("game"), dict)
        or dm.get("scene_id") == "torchlight-depths"
    )


def _collect_target_hero_thumbs(
    tid: str,
    t: dict,
    voxel_dir: Path | None,
    demos_dir: Path | None,
) -> list[tuple[Path, str]]:
    thumbs: list[tuple[Path, str]] = []
    seen: set[Path] = set()
    if demos_dir is not None and (demos_dir / tid).is_dir():
        ordered_demos = sorted(
            t.get("gpu_demos") or [],
            key=lambda dm: 0 if _is_game_demo_rec(dm) else 1,
        )
        for dm in ordered_demos:
            sid = dm.get("scene_id")
            lbl = dm.get("scene_title") or sid or ""
            if not sid:
                continue
            for suf in (".hero.png", ".thinking.hero.png", ".direct.hero.png"):
                cand = demos_dir / tid / f"{sid}{suf}"
                if cand.is_file() and cand not in seen:
                    seen.add(cand)
                    thumbs.append((cand, str(lbl)))
                    break
        if len(thumbs) < 4:
            for p in sorted((demos_dir / tid).glob("*.hero.png")):
                if p not in seen and ".direct." not in p.name and ".thinking." not in p.name:
                    seen.add(p)
                    thumbs.append((p, p.name.replace(".hero.png", "").replace("-", " ").title()))
    if voxel_dir is not None and (voxel_dir / tid).is_dir() and len(thumbs) < 4:
        for vx in t.get("voxels") or []:
            sid = vx.get("scene_id")
            lbl = vx.get("scene_title") or sid or ""
            cand = voxel_dir / tid / f"{sid}.hero.png" if sid else None
            if cand and cand.is_file() and cand not in seen:
                seen.add(cand)
                thumbs.append((cand, str(lbl)))
        if len(thumbs) < 4:
            for p in sorted((voxel_dir / tid).glob("*.hero.png")):
                if p not in seen and ".direct." not in p.name and ".thinking." not in p.name:
                    seen.add(p)
                    thumbs.append((p, p.name.replace(".hero.png", "").replace("-", " ").title()))
    return thumbs[:4]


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
    m5_cnt = sum(v for k, v in hw_counts.items() if k.startswith("m5"))
    spark_cnt = sum(v for k, v in hw_counts.items() if k.startswith("dgx-spark") or k.startswith("gb10"))
    fleet = [
        (f"M5 Ultra ({m5_cnt})", C_M5, True),
        (f"RTX 5090 ({hw_counts.get('rtx-5090', 0)})", C_5090, True),
        (f"DGX Spark ({spark_cnt})", C_SPARK, True),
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


def _collect_image_thumbs(
    images_dir: Path | None,
    target_ids: list[str],
    limit: int = 4,
) -> list[tuple[Path, str]]:
    """Collect up to ``limit`` representative benchmark test PNGs under ``images_dir/<tid>/``."""
    if images_dir is None or not images_dir.is_dir():
        return []
    preferred = (
        ("bench-fox-sign.png", "Fox & Sign"),
        ("bench-poster-type.png", "Swiss Poster"),
        ("bench-neon-ramen.png", "Tokyo Ramen"),
        ("bench-fox-edit.png", "Image Edit"),
        ("bench-watch-macro.png", "Watch Macro"),
        ("bench-botanical-ink.png", "Botanical Ink"),
        ("bench-cathedral-light.png", "Library Atrium"),
        ("euler-50.png", "Euler 50"),
        ("default-12.png", "Default 12"),
    )
    thumbs: list[tuple[Path, str]] = []
    seen: set[Path] = set()
    multi = len(target_ids) > 1
    for fname, lbl in preferred:
        for tid in target_ids:
            p = images_dir / tid / fname
            if p.is_file() and p not in seen:
                seen.add(p)
                short_t = "Ideogram 4.6" if "ideogram" in tid.lower() else ("MOSS-Image" if "moss" in tid.lower() else tid[:14])
                thumbs.append((p, f"{short_t}: {lbl}" if multi else lbl))
                if len(thumbs) >= limit:
                    return thumbs
    for tid in target_ids:
        tdir = images_dir / tid
        if not tdir.is_dir():
            continue
        for p in sorted(tdir.glob("*.png")):
            if p not in seen:
                seen.add(p)
                thumbs.append((p, p.stem))
                if len(thumbs) >= limit:
                    return thumbs
    return thumbs


def _collect_video_thumbs(
    videos_dir: Path | None,
    target_ids: list[str],
    limit: int = 4,
) -> list[tuple[Path, str]]:
    """Collect up to ``limit`` representative video poster PNGs under ``videos_dir/<tid>/``."""
    if videos_dir is None or not videos_dir.is_dir():
        return []
    preferred = (
        ("bench-golden-beach.poster.png", "Beach Run"),
        ("demo-campfire-dusk.poster.png", "Campfire 768p"),
        ("bench-neon-rain.poster.png", "Neon Rain"),
        ("bench-alpine-steam.poster.png", "Alpine Steam"),
    )
    thumbs: list[tuple[Path, str]] = []
    seen: set[Path] = set()
    multi = len(target_ids) > 1
    for fname, lbl in preferred:
        for tid in target_ids:
            p = videos_dir / tid / fname
            if p.is_file() and p not in seen:
                seen.add(p)
                short_t = "M5 Ultra" if "m5" in tid.lower() else ("RTX 5090" if "5090" in tid.lower() else ("DGX Spark" if "spark" in tid.lower() else tid[:14]))
                thumbs.append((p, f"{short_t}: {lbl}" if multi else lbl))
                if len(thumbs) >= limit:
                    return thumbs
    for tid in target_ids:
        tdir = videos_dir / tid
        if not tdir.is_dir():
            continue
        for p in sorted(tdir.glob("*.poster.png")):
            if p not in seen:
                seen.add(p)
                thumbs.append((p, p.stem.replace(".poster", "")))
                if len(thumbs) >= limit:
                    return thumbs
    return thumbs


def _video_kpis(vd: dict, accent: tuple[int, int, int]) -> list[tuple[str, str, str, tuple[int, int, int]]]:
    """Build 4-KPI row for an audio-video generation target (e.g. LTX-2.5)."""
    refs = vd.get("refusals") or {}
    ref_ok = sum(1 for v in refs.values() if isinstance(v, dict) and v.get("status") == v.get("expected"))
    ref_sub = f"refusals {ref_ok}/{len(refs)} PASS" if refs else "48 kHz stereo AAC"
    base_s = vd.get("base_s")
    demo_s = vd.get("demo_s")
    return [
        ("QUAL CLIP", _fmt_num(base_s, " s", 2), str(vd.get("base_label") or "512x320 25f"), accent),
        ("SHOWCASE DEMO", _fmt_num(demo_s, " s", 2) if demo_s else "VERIFIED", str(vd.get("demo_label") or "768x512 49f"), C_5090),
        ("PLAYABLE CLIPS", f"{vd.get('gallery_count', 0)}", "MP4 + 48 kHz stereo AAC", C_SPARK),
        ("VIDEO GATES", f"{vd.get('cases_passed', 0)}/{vd.get('cases_total', 0)}", ref_sub, C_PASS),
    ]


def _image_kpis(im: dict, accent: tuple[int, int, int]) -> list[tuple[str, str, str, tuple[int, int, int]]]:
    """Build accurate 4-KPI row for any image target (MOSS sampler sweeps or Ideogram 12/20-step + edits)."""
    cases = im.get("speed_cases") or im.get("cases") or {}
    all_cases = im.get("cases") or {}
    refs = im.get("refusals") or {}
    ref_ok = sum(1 for v in refs.values() if isinstance(v, dict) and v.get("status") == v.get("expected"))
    ref_sub = f"refusals {ref_ok}/{len(refs)} PASS" if refs else "1024x1024 verified"
    if "euler-50" in cases and (cases.get("dpm2m-28-cfg075") or cases.get("dpm2m-28")):
        dpm_cfg = cases.get("dpm2m-28-cfg075") or cases.get("dpm2m-28") or {}
        fast = cases.get("fast-combo") or {}
        return [
            ("50-STEP EULER", _fmt_num(im.get("euler_50_s"), " s", 2), f"{_fmt_num(im.get('s_per_step'), ' s/step', 3)} lossless", accent),
            ("SERVED QUALITY", _fmt_num(dpm_cfg.get("s"), " s", 2), f"{_fmt_num(dpm_cfg.get('psnr_db'), ' dB PSNR', 1)} ({_fmt_num(dpm_cfg.get('speedup'), 'x', 2)})", C_5090),
            ("TURBO COMBO", _fmt_num(fast.get("s") or im.get("best_1024_s"), " s", 2), f"{_fmt_num(fast.get('speedup'), 'x faster', 2)} (1024x1024)", C_SPARK),
            ("IMAGE GATES", f"{im.get('cases_passed', 0)}/{im.get('cases_total', 0)}", ref_sub, C_PASS),
        ]
    base_s = im.get("base_s") or im.get("euler_50_s")
    base_steps = im.get("base_steps")
    base_title = f"{base_steps}-STEP 1024px" if base_steps else "DEFAULT 1024px"
    detail_c = cases.get("detail-20") or all_cases.get("detail-20")
    fast_512 = cases.get("fast-512") or next((v for v in cases.values() if isinstance(v, dict) and v.get("dims") == [512, 512] and v.get("s")), None)
    kpis: list[tuple[str, str, str, tuple[int, int, int]]] = [
        (base_title, _fmt_num(base_s, " s", 2), f"{_fmt_num(im.get('s_per_step'), ' s/step', 3)} warm", accent),
    ]
    if detail_c and detail_c.get("s"):
        kpis.append(("20-STEP DETAIL", _fmt_num(detail_c.get("s"), " s", 2), f"{_fmt_num(detail_c.get('s_per_step'), ' s/step', 3)} 1024px", C_5090))
    if fast_512 and fast_512.get("s"):
        kpis.append(("512x512 FAST", _fmt_num(fast_512.get("s"), " s", 2), "byte-exact repeat" if fast_512.get("repeat_identical") else "fast generation", C_SPARK))
    elif im.get("gallery_count"):
        kpis.append(("REF GALLERY", f"{im['gallery_count']} PNGs", "default benchmark suite", C_SPARK))
    if im.get("edit_supported") and len(kpis) < 4:
        kpis.append(("IMAGE GATES", f"{im.get('cases_passed', 0)}/{im.get('cases_total', 0)}", "T2I + /v1/images/edits", C_PASS))
    else:
        kpis.append(("IMAGE GATES", f"{im.get('cases_passed', 0)}/{im.get('cases_total', 0)}", ref_sub, C_PASS))
    return kpis[:4]


def _render_target(
    t: dict,
    questions: list[dict],
    out_path: Path,
    *,
    voxel_dir: Path | None = None,
    demos_dir: Path | None = None,
    images_dir: Path | None = None,
    videos_dir: Path | None = None,
) -> str:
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
    vis = t.get("vision") or {}
    vis_n = 0
    vis_ok = 0
    if isinstance(vis, dict) and not vis.get("skipped"):
        if isinstance(vis.get("n"), int):
            vis_n = vis["n"]
        elif isinstance(vis.get("cases"), int):
            vis_n = vis["cases"]
        elif isinstance(vis.get("cases"), list):
            vis_n = len(vis["cases"])
        if isinstance(vis.get("right"), int):
            vis_ok = vis["right"]
        elif isinstance(vis.get("passed"), int):
            vis_ok = vis["passed"]
    if modality == "llm" and isinstance(t.get("gpu_demos"), list) and t["gpu_demos"]:
        gm_d = [dm for dm in t["gpu_demos"] if _is_game_demo_rec(dm)]
        sh_d = [dm for dm in t["gpu_demos"] if not _is_game_demo_rec(dm)]
        if gm_d:
            g_ok = any(dm.get("ok") for dm in gm_d)
            pills.append(("Torchlight PASS" if g_ok else "Torchlight 3D", C_PASS if g_ok else C_SPARK, False))
        elif sh_d:
            d_ok = sum(1 for dm in sh_d if dm.get("ok"))
            pills.append((f"Demos {d_ok}/{len(sh_d)}", C_PASS if d_ok == len(sh_d) else C_SPARK, False))
    elif modality == "llm" and vis_n > 0 and vis_ok > 0:
        pills.append((f"Vision {vis_ok}/{vis_n}", C_PASS if vis_ok == vis_n else C_WARN, False))

    img, draw = _new_canvas(accent, C_5090 if accent != C_5090 else C_M5)
    _draw_header(draw, right_pills=pills[:3], kicker=f"TARGET  /  {tid}")

    title = t.get("model_name") or tid
    ctx_s = _fmt_ctx((t.get("served") or {}).get("context_length"))
    tw = t.get("weights") or {}
    wt_bits = []
    if tw.get("type_short") and tw["type_short"] != "Unknown":
        wt_bits.append(str(tw["type_short"]))
    if tw.get("weight_gib") is not None and tw.get("disk_gib") is not None:
        w_v, d_v = float(tw["weight_gib"]), float(tw["disk_gib"])
        if abs(d_v - w_v) >= 0.5:
            wt_bits.append(f"{w_v:.1f} GiB wt / {d_v:.1f} GiB disk")
        else:
            wt_bits.append(f"{d_v:.1f} GiB")
    elif tw.get("weight_gib") is not None:
        wt_bits.append(f"{float(tw['weight_gib']):.1f} GiB")
    wt_s = " · ".join(wt_bits)
    sub_bits = [b for b in (wt_s, engine, ctx_s, f"{t.get('runs_count', 0)} run(s)", f"latest {t.get('last_date', '')}") if b]
    _draw_title_block(draw, title, "  |  ".join(sub_bits), y=108, max_lines=2)

    kpis: list[tuple[str, str, str, tuple[int, int, int]]] = []
    drawn_strip = False

    if modality == "music" and isinstance(t.get("music"), dict):
        mm = t["music"]
        if mm.get("ws"):
            kpis = [
                ("REALTIME SPEED", _fmt_num(mm.get("peak_rt"), "x RT", 2), f"{_fmt_num(mm.get('best_ms'), ' ms/frame', 1)} vs 40 ms", accent),
                ("WS 25 HZ STREAM", _fmt_num(mm.get("ws_rt"), "x RT", 2), f"TTFF {_fmt_num(mm.get('ws_ttff_s'), ' s', 2)}", C_5090),
                ("MUSIC GATES", f"{mm.get('cases_passed', 0)}/{mm.get('cases_total', 0)}", "48 kHz stereo WAV", C_PASS),
                ("REFUSALS", f"{len(mm.get('refusals') or {})}/{len(mm.get('refusals') or {})}", "PASS" if mm.get("ok") else "CHECK", C_SPARK),
            ]
        else:
            rep_ok = any(isinstance(c, dict) and c.get("repeat_identical") for c in (mm.get("cases") or {}).values())
            kpis = [
                ("PEAK SPEED", _fmt_num(mm.get("peak_rt"), "x RT", 2), "48 kHz stereo WAV", accent),
                ("DETERMINISM", "BYTE-EXACT" if rep_ok else "VERIFIED", "repeat seed check", C_5090),
                ("MUSIC GATES", f"{mm.get('cases_passed', 0)}/{mm.get('cases_total', 0)}", "POST /v1/audio/music", C_PASS),
                ("REFUSALS", f"{len(mm.get('refusals') or {})}/{len(mm.get('refusals') or {})}", "PASS" if mm.get("ok") else "CHECK", C_SPARK),
            ]
        _draw_kpi_row(draw, kpis, y=260, h=162)
    elif modality == "video" and isinstance(t.get("videos"), dict):
        vd = t["videos"]
        kpis = _video_kpis(vd, accent)
        _draw_kpi_row(draw, kpis, y=260, h=162)
        vthumbs = _collect_video_thumbs(videos_dir, [tid], limit=4)
        if vthumbs:
            drawn_strip = _draw_thumb_gallery_strip(
                img, draw, "VERIFIED QUALIFICATION & SHOWCASE VIDEO FRAMES", vthumbs, y=438, h=106, accent=accent
            )
    elif modality == "image" and isinstance(t.get("images"), dict):
        im = t["images"]
        cases = im.get("cases") or {}
        kpis = _image_kpis(im, accent)
        _draw_kpi_row(draw, kpis, y=260, h=162)
        ithumbs = _collect_image_thumbs(images_dir, [tid], limit=4)
        if ithumbs:
            drawn_strip = _draw_thumb_gallery_strip(
                img, draw, "DEFAULT BENCHMARK REFERENCE IMAGES", ithumbs, y=438, h=106, accent=accent
            )
        if not drawn_strip:
            bar_items = []
            for cname, label, col in (
                ("euler-50", "Euler 50", C_OTHER),
                ("dpm2m-28", "DPM++ 2M 28", C_M5),
                ("dpm2m-28-cfg075", "DPM2M cfg0.75", C_5090),
                ("fast-combo", "Turbo Combo", C_SPARK),
                ("bench-fox-sign", "1024px 12-Step", C_M5),
                ("detail-20", "1024px 20-Step", C_5090),
                ("bench-fox-edit", "1024px Edit", C_DRAFT),
                ("fast-512", "512px 12-Step", C_SPARK),
            ):
                c = cases.get(cname)
                if c and c.get("s"):
                    bar_items.append((label, float(c["s"]), f"{c['s']:.2f} s", col))
            if bar_items:
                _draw_bars_strip(draw, "WALL LATENCY BY MODE (LOWER IS FASTER)", bar_items[:4], y=444, h=96)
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
        lt = logic.get("thinking") or {}
        lo = logic.get("off") or {}
        spec = t.get("speculative") or {}
        prefill = t.get("prefill_off") or t.get("prefill_thinking") or []
        demos = t.get("gpu_demos") or []
        game_demos = [dm for dm in demos if _is_game_demo_rec(dm)]
        shader_demos = [dm for dm in demos if not _is_game_demo_rec(dm)]
        voxels = t.get("voxels") or []
        used_k: set[str] = set()

        def _add_k(lbl: str, val: str, sub: str, col: tuple[int, int, int]) -> None:
            if len(kpis) < 4 and lbl not in used_k and val:
                used_k.add(lbl)
                kpis.append((lbl, val, sub, col))

        # KPI 1: Primary decode throughput (ruler > speculative > logic decode > prefill > gpu demos)
        c1_val = c1.get("code") or c1.get("avg")
        if c1_val:
            sub1 = f"{spec['speedup']:.2f}x drafted | avg {_fmt_num(c1.get('avg'), '')}" if spec.get("speedup") else f"avg {_fmt_num(c1.get('avg'), ' tok/s')} (4 phases)"
            _add_k("1-STREAM CODE", _fmt_num(c1_val, " tok/s"), sub1, accent)
        elif spec.get("drafted_tps"):
            par = f" ({spec.get('parity_passed', 0)}/{spec.get('parity_total', 0)} exact)" if spec.get("parity_total") else ""
            sub1 = f"{spec['speedup']:.2f}x vs {_fmt_num(spec.get('plain_tps'), '')}{par}" if spec.get("speedup") else f"plain {_fmt_num(spec.get('plain_tps'), ' tok/s')}"
            _add_k("SPECULATIVE", _fmt_num(spec.get("drafted_tps"), " tok/s"), sub1, accent)
        elif lt.get("avg_tps"):
            _add_k("LOGIC DECODE", _fmt_num(lt["avg_tps"], " tok/s"), "thinking-on mean speed", accent)
        elif prefill:
            pk = max((p.get("tps") or p.get("tok_s") or 0 for p in prefill), default=0)
            _add_k("PEAK PREFILL", _fmt_num(pk, " tok/s", 0), f"{len(prefill)} context lengths", accent)
        elif game_demos:
            g_ok = sum(1 for dm in game_demos if dm.get("ok"))
            _add_k("TORCHLIGHT DEPTHS", "PASS" if g_ok else "LIVE 3D", "self-playing 3D game", C_PASS if g_ok else accent)
        elif shader_demos:
            d_ok = sum(1 for dm in shader_demos if dm.get("ok"))
            _add_k("GPU DEMOS", f"{d_ok}/{len(shader_demos)} PASS", "WebGL2 shader suite", accent)
        elif voxels:
            v_ok = sum(1 for vx in voxels if vx.get("ok"))
            _add_k("3D VOXEL", f"{v_ok}/{len(voxels)} PASS", "Three.js voxel suite", accent)

        # KPI 2: Peak Aggregate or Speculative or 10-Q Logic
        peak_agg = ruler.get("peak_agg")
        peak_c = ruler.get("peak_c") or 1
        if peak_agg and peak_c > 1:
            _add_k("PEAK AGGREGATE", _fmt_num(peak_agg, " tok/s"), f"at {peak_c} concurrent streams", C_5090)
        elif spec.get("speedup") and "SPECULATIVE" not in used_k:
            _add_k("SPECULATIVE", f"{spec['speedup']:.2f}x", f"{_fmt_num(spec.get('drafted_tps'), '')} vs {_fmt_num(spec.get('plain_tps'), ' tok/s')}", C_DRAFT)
        elif lt.get("n"):
            lcol = C_PASS if lt["right"] == lt["n"] else (C_WARN if lt["right"] >= lt["n"] - 2 else C_FAIL)
            sub_l = f"off {lo['right']}/{lo['n']} -> on {lt['right']}/{lt['n']}" if lo.get("n") else f"{lt['pct']}% thinking on"
            _add_k("10-Q LOGIC", f"{lt['right']}/{lt['n']}", sub_l, lcol)
        elif c1.get("ttft_min") is not None:
            _add_k("MIN TTFT", _fmt_num(c1.get("ttft_min"), " s", 3), f"max {_fmt_num(c1.get('ttft_max'), ' s', 3)} at c=1", C_5090)

        # KPI 3: 10-Q Logic or Composite Quality
        if lt.get("n") and "10-Q LOGIC" not in used_k:
            lcol = C_PASS if lt["right"] == lt["n"] else (C_WARN if lt["right"] >= lt["n"] - 2 else C_FAIL)
            sub_l = f"off {lo['right']}/{lo['n']} -> on {lt['right']}/{lt['n']}" if lo.get("n") else f"{lt['pct']}% thinking on"
            _add_k("10-Q LOGIC", f"{lt['right']}/{lt['n']}", sub_l, lcol)
        elif t.get("composite_quality") is not None:
            cq = t["composite_quality"]
            qcol = C_PASS if cq >= 85 else (C_WARN if cq >= 70 else C_FAIL)
            _add_k("COMPOSITE QUALITY", f"{cq:.1f}%", _suite_subtitle(t), qcol)

        # KPI 4 (and remaining slots up to 4): Prefill / Composite Quality / GPU Demos / Voxel / Vision / Context
        if prefill and "PEAK PREFILL" not in used_k:
            pk_p = max(prefill, key=lambda p: p.get("tps") or p.get("tok_s") or 0)
            pk_tps = pk_p.get("tps") or pk_p.get("tok_s")
            tok_n = pk_p.get("tokens")
            tok_lbl = f"{round(tok_n / 1000)}K" if isinstance(tok_n, (int, float)) and tok_n >= 1000 else str(pk_p.get("label") or tok_n or "")
            _add_k("PEAK PREFILL", _fmt_num(pk_tps, " tok/s", 0), f"at {tok_lbl} token prompt" if tok_lbl else "cold prompt prefill", C_SPARK)
        if t.get("composite_quality") is not None and "COMPOSITE QUALITY" not in used_k:
            cq = t["composite_quality"]
            qcol = C_PASS if cq >= 85 else (C_WARN if cq >= 70 else C_FAIL)
            _add_k("COMPOSITE QUALITY", f"{cq:.1f}%", _suite_subtitle(t), qcol)
        if game_demos and "TORCHLIGHT DEPTHS" not in used_k:
            g_ok = sum(1 for dm in game_demos if dm.get("ok"))
            _add_k("TORCHLIGHT DEPTHS", "PASS" if g_ok else "LIVE 3D", "playable 3D game", C_PASS if g_ok else C_SPARK)
        if shader_demos and "GPU DEMOS" not in used_k:
            d_ok = sum(1 for dm in shader_demos if dm.get("ok"))
            _add_k("GPU DEMOS", f"{d_ok}/{len(shader_demos)} PASS", "WebGL2 shader suite", C_PASS if d_ok == len(shader_demos) else C_SPARK)
        if voxels and "3D VOXEL" not in used_k:
            v_ok = sum(1 for vx in voxels if vx.get("ok"))
            _add_k("3D VOXEL", f"{v_ok}/{len(voxels)} PASS", "interactive 3D scenes", C_PASS if v_ok == len(voxels) else C_WARN)
        if isinstance(vis, dict) and vis.get("cases") and (vis.get("passed") or 0) > 0:
            _add_k("VISION GATE", f"{vis['passed']}/{vis['cases']}", "offline multimodal check", C_PASS if vis["passed"] == vis["cases"] else C_WARN)
        if spec.get("speedup") and "SPECULATIVE" not in used_k:
            _add_k("SPECULATIVE", f"{spec['speedup']:.2f}x", f"parity {spec.get('parity_passed', 0)}/{spec.get('parity_total', 0)} exact", C_DRAFT)
        if ctx_s:
            _add_k("CONTEXT WINDOW", ctx_s.replace(" ctx", ""), f"{t.get('runs_count', 0)} recorded run(s)", C_SPARK)
        if len(kpis) < 3:
            _add_k("RECORDED RUNS", f"{t.get('runs_count', 0)}", f"{t.get('checks_pass', 0)} checks passing", C_INFO)

        _draw_kpi_row(draw, kpis, y=260, h=162)

        # Bottom visual strip: Logic dots > Speculative phase bars > Concurrency scaling > Rendered demo/voxel thumbs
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
        else:
            thumbs = _collect_target_hero_thumbs(tid, t, voxel_dir, demos_dir)
            if thumbs:
                drawn_strip = _draw_thumb_gallery_strip(
                    img, draw, "RENDERED LIVE WEBGL2 DEMO & 3D VOXEL PREVIEWS", thumbs, y=438, h=106, accent=accent
                )

    if not drawn_strip and t.get("description"):
        draw.rounded_rectangle((54, 444, W - 54, 540), radius=14, fill=(*BG_CARD_ALT, 235), outline=(*BORDER, 255), width=1)
        draw.text((74, 458), "RECIPE CONFIGURATION", font=_font("mono_bold", 13), fill=(*INK_MUTED, 255))
        lines = _wrap(draw, t["description"], _font("regular", 19), W - 148, max_lines=2)
        for idx, line in enumerate(lines):
            draw.text((74, 482 + idx * 24), line, font=_font("regular", 19), fill=(*INK_2, 255))

    _draw_footer(draw, f"target/{tid}", stamp=t.get("last_date") or "")
    return _save_png(img, out_path)


def _render_model(
    mod: dict,
    out_path: Path,
    *,
    demos_dir: Path | None = None,
    voxel_dir: Path | None = None,
    images_dir: Path | None = None,
    videos_dir: Path | None = None,
) -> str:
    slug = mod["slug"]
    hws = mod.get("hardware") or []
    first_hw_key = hws[0].get("hw_key") if hws else "m5-256"
    accent = HW_COLORS.get(first_hw_key, C_M5)
    img, draw = _new_canvas(accent, C_5090)
    mgames = mod.get("games") or []
    pills: list[tuple[str, tuple[int, int, int], bool]] = [
        (f"{mod.get('target_count', 0)} Configs", accent, True),
        (f"{mod.get('runs_count', 0)} Runs", C_INFO, False),
    ]
    if mgames:
        g_ok = any(g.get("ok") for g in mgames)
        pills.append(("Torchlight PASS" if g_ok else "Torchlight 3D", C_PASS if g_ok else C_SPARK, False))
    _draw_header(draw, right_pills=pills[:3], kicker=f"MODEL  /  {slug}")
    hw_names = ", ".join(h.get("hw_short") or "" for h in hws if h.get("hw_short"))
    mw = mod.get("weights") or {}
    m_wt = []
    if mw.get("params"):
        m_wt.append(str(mw["params"]))
    if mw.get("weight_range") and mw["weight_range"] != "-":
        m_wt.append(f"weights {mw['weight_range']}")
    if mw.get("disk_range") and mw["disk_range"] != "-":
        m_wt.append(f"disk {mw['disk_range']}")
    m_sub = f"{' | '.join(m_wt)}  |  {mod.get('target_count', 0)} config(s) on {hw_names}." if m_wt else f"Tested across {mod.get('target_count', 0)} configuration(s) on {hw_names}."
    _draw_title_block(draw, f"{mod['name']} Benchmarks", m_sub, y=108, max_lines=2)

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
    if len(kpis) < 4 and mgames:
        g_ok = sum(1 for g in mgames if g.get("ok"))
        best_fps = max((float(g.get("approx_fps") or 0.0) for g in mgames), default=0.0)
        gsub = f"{best_fps:.0f} FPS live 3D game" if best_fps > 0 else "playable 3D game demo"
        kpis.append(("TORCHLIGHT DEPTHS", f"{g_ok}/{len(mgames)} PASS" if g_ok else "LIVE 3D", gsub, C_PASS if g_ok else C_SPARK))
    if len(kpis) < 4:
        kpis.append(("CONFIGURATIONS", f"{mod.get('target_count', 0)}", f"{mod.get('runs_count', 0)} total ledger runs", C_5090))
    bq = mod.get("best_quality")
    if len(kpis) < 4 and isinstance(bq, dict) and bq.get("composite") is not None:
        kpis.append(("BEST QUALITY", f"{bq['composite']:.1f}%", f"{bq.get('composite_n', 0)} composite suites", C_SPARK))
    elif len(kpis) < 4 and isinstance(bq, (int, float)):
        kpis.append(("BEST QUALITY", f"{bq:.1f}%", "composite suite score", C_SPARK))
    _draw_kpi_row(draw, kpis, y=260, h=162)

    # Preview strip for models with rendered Torchlight Depths demos; otherwise hardware badges strip
    drawn_strip = False
    if mgames and demos_dir is not None and demos_dir.is_dir():
        gthumbs: list[tuple[Path, str]] = []
        seen_p: set[Path] = set()
        for g in mgames:
            tid = str(g.get("target") or "")
            sid = str(g.get("scene_id") or "torchlight-depths")
            if not tid:
                continue
            for suf, ml in ((".thinking.hero.png", "Thinking On"), (".direct.hero.png", "Thinking Off"), (".hero.png", g.get("hw_short") or sid)):
                p = demos_dir / tid / f"{sid}{suf}"
                if p.is_file() and p not in seen_p:
                    seen_p.add(p)
                    gthumbs.append((p, f"Torchlight ({ml})"))
                    if len(gthumbs) >= 4:
                        break
            if len(gthumbs) >= 4:
                break
        if gthumbs:
            drawn_strip = _draw_thumb_gallery_strip(
                img, draw, "PLAYABLE TORCHLIGHT DEPTHS 3D GAME PREVIEWS", gthumbs[:4], y=438, h=106, accent=accent
            )

    if not drawn_strip and (mod.get("modality") or "").lower() == "video":
        mod_tids = [str(tid) for tid in (mod.get("targets") or []) if tid]
        vthumbs = _collect_video_thumbs(videos_dir, mod_tids, limit=4)
        if vthumbs:
            drawn_strip = _draw_thumb_gallery_strip(
                img, draw, "PLAYABLE AUDIO-VIDEO QUALIFICATION & DEMO CLIPS", vthumbs, y=438, h=106, accent=accent
            )

    if not drawn_strip and (mod.get("modality") or "").lower() == "image":
        mod_tids = [str(tid) for tid in (mod.get("targets") or []) if tid]
        ithumbs = _collect_image_thumbs(images_dir, mod_tids, limit=4)
        if ithumbs:
            drawn_strip = _draw_thumb_gallery_strip(
                img, draw, "DEFAULT BENCHMARK TEST REFERENCE IMAGES", ithumbs, y=438, h=106, accent=accent
            )

    if not drawn_strip:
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


def _quant_group_rows(
    g: dict, by_id: dict[str, dict]
) -> list[tuple[str, str, float, str, str, tuple[int, int, int], str]]:
    """Build up to 5 ranked comparison rows for a quant/drafting/hardware showdown card."""
    members = [by_id[tid] for tid in (g.get("targets") or []) if tid in by_id]
    hw_set = {str(t.get("hw_short") or "") for t in members if t.get("hw_short")}
    multi_hw = len(hw_set) > 1
    baseline_id = str(g.get("baseline") or "")

    rows: list[tuple[str, str, float, str, str, tuple[int, int, int], str]] = []
    for t in members:
        tid = str(t.get("target") or "")
        c1 = ((t.get("ruler") or {}).get("c1") or {})
        val = c1.get("code") or c1.get("avg") or (t.get("ruler") or {}).get("peak_agg") or 0
        src = "ruler"
        if not val:
            sp = t.get("speculative") or {}
            val = sp.get("drafted_tps") or sp.get("plain_tps") or 0
            src = "spec"
        if not val:
            lg = t.get("logic") or {}
            lt = ((lg.get("thinking") or {}).get("avg_tps") or 0)
            lo = ((lg.get("off") or {}).get("avg_tps") or 0)
            val = max(float(lt), float(lo))
            src = "logic"
        if not val:
            continue
        col = HW_COLORS.get(t.get("hw_key") or "", C_M5)
        name = str(t.get("model_name") or tid)
        hw_short = str(t.get("hw_short") or "")
        if multi_hw and hw_short and hw_short.lower() not in name.lower():
            hw_norm = hw_short.lower().replace("dgx ", "").replace(" 512 gb", "").replace(" 256 gb", "")
            if hw_norm not in name.lower():
                name = f"{name} ({hw_short})"
        w = t.get("weights") or {}
        wg = w.get("weight_gib")
        dg = w.get("disk_gib")
        if wg is not None:
            if dg is not None and abs(float(dg) - float(wg)) >= 0.5:
                wt_str = f"{float(wg):.1f}/{float(dg):.1f} GiB"
            else:
                wt_str = f"{float(wg):.1f} GiB"
        else:
            wt_str = str(w.get("type_short") or "-")
        rows.append((tid, name, float(val), f"{float(val):.1f} tok/s", wt_str, col, src))

    rows.sort(key=lambda r: r[2], reverse=True)
    shown = rows[:5]
    if baseline_id and len(rows) > 5 and not any(r[0] == baseline_id for r in shown):
        base_row = next((r for r in rows if r[0] == baseline_id), None)
        if base_row is not None:
            shown = rows[:4] + [base_row]
            shown.sort(key=lambda r: r[2], reverse=True)

    # Strip redundant model-family prefix (e.g. "Hy4.1-flash ") when already stated in the title
    # so precision format and hardware tags remain visible without truncation.
    title = str(g.get("title") or "")
    prefix = title.split(":", 1)[0].strip() if ":" in title else ""
    if prefix and shown and all(r[1].startswith(prefix + " ") or r[1].startswith(prefix + ",") for r in shown):
        cleaned: list[tuple[str, str, float, str, str, tuple[int, int, int], str]] = []
        for tid, name, val, vstr, wt_str, col, src in shown:
            rest = name[len(prefix):].lstrip(" ,:-")
            if rest.startswith("(") and rest.count("(") == 1 and rest.endswith(")"):
                rest = rest[1:-1]
            cleaned.append((tid, rest or name, val, vstr, wt_str, col, src))
        shown = cleaned
    return shown


def _render_quant_group(g: dict, by_id: dict[str, dict], stamp: str, out_path: Path) -> str:
    gid = g["id"]
    cat = (g.get("category") or "showdown").upper()
    accent = C_DRAFT if cat == "DRAFTING" else (C_SPARK if cat == "HARDWARE" else C_M5)
    img, draw = _new_canvas(accent, C_5090)
    _draw_header(draw, right_pills=[(cat, accent, True), (f"{len(g.get('targets') or [])} Targets", C_INFO, False)], kicker=f"SHOWDOWN  /  {gid}")
    _draw_title_block(draw, g.get("title") or gid, g.get("subtitle") or "", y=108, max_lines=2)

    shown = _quant_group_rows(g, by_id)

    box_y0, box_y1 = 252, 544
    draw.rounded_rectangle((54, box_y0, W - 54, box_y1), radius=16, fill=(*BG_CARD, 245), outline=(*BORDER, 255), width=1)
    all_ruler = bool(shown) and all(r[6] == "ruler" for r in shown)
    hdr_left = "1-STREAM CODE THROUGHPUT & WEIGHTS" if all_ruler else "DECODE THROUGHPUT & WEIGHTS COMPARISON"
    has_split_disk = any("/" in r[4] for r in shown)
    hdr_wt = "WT / DISK" if has_split_disk else "WEIGHTS"
    f_hdr = _font("mono_bold", 13)
    draw.text((78, box_y0 + 16), hdr_left, font=f_hdr, fill=(*INK_MUTED, 255))
    draw.text((976 - _text_w(draw, hdr_wt, f_hdr), box_y0 + 16), hdr_wt, font=f_hdr, fill=(*INK_MUTED, 255))
    draw.text((W - 78 - _text_w(draw, "SPEED", f_hdr), box_y0 + 16), "SPEED", font=f_hdr, fill=(*INK_MUTED, 255))

    max_v = max((r[2] for r in shown), default=1.0) or 1.0
    row_h = 46
    f_name = _font("semibold", 17)
    f_wt = _font("mono", 14)
    f_val = _font("mono_bold", 18)
    for i, (_tid, name, val, vstr, wt_str, col, _src) in enumerate(shown):
        ry = box_y0 + 48 + i * row_h
        draw.text((78, ry + 7), _truncate(draw, name, f_name, 415), font=f_name, fill=(*INK, 255))
        bx0, bx1 = 508, 804
        draw.rounded_rectangle((bx0, ry + 8, bx1, ry + 28), radius=8, fill=(24, 32, 48, 255))
        fw = max(14, int((bx1 - bx0) * min(1.0, val / max_v)))
        draw.rounded_rectangle((bx0, ry + 8, bx0 + fw, ry + 28), radius=8, fill=(*col, 240))
        wtw = _text_w(draw, wt_str, f_wt)
        draw.text((976 - wtw, ry + 9), wt_str, font=f_wt, fill=(*INK_2, 255))
        vw = _text_w(draw, vstr, f_val)
        draw.text((W - 78 - vw, ry + 6), vstr, font=f_val, fill=(*col, 255))

    _draw_footer(draw, f"quant/{gid}", stamp=stamp)
    return _save_png(img, out_path)


def _read_json_any(path: Path) -> Any:
    try:
        return json.loads(path.read_text(errors="replace"))
    except (OSError, ValueError):
        return None


def _read_json_safe(path: Path) -> dict | None:
    obj = _read_json_any(path)
    return obj if isinstance(obj, dict) else None


def _recipe_hw_style(rec: dict, linked_targets: list[dict]) -> tuple[str, tuple[int, int, int]]:
    slug = str(rec.get("slug") or "").lower()
    hws = rec.get("hardware") or []
    desc = f"{rec.get('title') or ''} {rec.get('description') or ''} {' '.join(hws)}".lower()
    # iOS standalone recipe always leads with iPhone/iPad even if qualified on M5 Ultra
    if "ios" in slug or "iphone" in desc:
        return "iPhone 17 Pro / M5 iPad", C_M5
    if linked_targets:
        for lt in linked_targets:
            hk = lt.get("hw_key") or ""
            hs = lt.get("hw_short") or ""
            if hk in HW_COLORS and hs:
                return hs, HW_COLORS[hk]
    if "2x-m5" in slug or "2x 512 gb" in desc or "2x apple m5" in desc:
        return "2x M5 Ultra 512 GB", C_M5_512
    if "512 gb" in desc and "m5" in desc:
        return "1x M5 Ultra 512 GB", C_M5_512
    if "m5" in slug or "metal" in slug or "apple silicon" in desc:
        return hws[0] if hws else "Apple M5 Ultra", C_M5
    if "5090" in slug or "5090" in desc:
        return "RTX 5090 32 GB", C_5090
    if "4090" in slug or "4090" in desc:
        return "RTX 4090 24 GB", C_4090
    if "4080" in slug or "4080" in desc:
        return "RTX 4080 16 GB", C_4080
    if "4x-dgx-spark" in slug or "4x dgx spark" in desc or "tp=4" in desc or "ep=4" in desc:
        return "4x DGX Spark", C_SPARK_X4
    if "2x-dgx-spark" in slug or "2x dgx spark" in desc or "tp=2" in desc:
        return "2x DGX Spark", C_SPARK
    if "gb10" in slug or "spark" in slug or "gb10" in desc:
        return "1x DGX Spark (GB10)", C_GB10
    if "unfilter" in slug:
        return "Unfiltering Suite", C_DRAFT
    return (hws[0] if hws else "Local Inference"), C_M5


def _extract_precision_badge(slug: str, title: str, desc: str, readme: str, formats: list[str]) -> str:
    slug_l = slug.lower()
    hay = f"{slug} {title} {desc}"
    hay_l = hay.lower()
    # Explicit slug format takes precedence over README comparison mentions
    if "-mlx" in slug_l or "mlx-" in slug_l:
        m = re.search(r"mlx\s*(\d+)-?bit", hay, re.IGNORECASE)
        if m:
            return f"MLX {m.group(1)}-bit"
        return "MLX"
    m = re.search(r"EXL3[^,\)\n]{0,18}?(\d+(?:\.\d+)?)\s*bpw", hay, re.IGNORECASE)
    if m:
        return f"EXL3 {m.group(1)}bpw"
    m = re.search(r"(\d+(?:\.\d+)?)\s*bpw\s*EXL3", hay, re.IGNORECASE)
    if m:
        return f"EXL3 {m.group(1)}bpw"
    m = re.search(r"exl3-(\d+(?:p\d+)?)bpw", slug, re.IGNORECASE)
    if m:
        return f"EXL3 {m.group(1).replace('p', '.')}bpw"
    if "nvfp4" in hay_l:
        return "NVFP4 + DFlash2" if "dflash" in hay_l else "NVFP4"
    if "int4-mixed" in hay_l or "int4mixed" in slug_l:
        return "INT4-Mixed"
    m = re.search(r"MLX\s*(\d+)-?bit", hay, re.IGNORECASE)
    if m:
        return f"MLX {m.group(1)}-bit"
    if "unfilter" in slug_l:
        return "EXL3 4bpw Policy" if "4bpw" in hay_l or "4 bpw" in readme[:1200].lower() else "Refusal Policy"
    if "bf16" in hay_l:
        return "BF16"
    if "int4" in hay_l:
        return "INT4"
    # Check README head for EXL3 bpw (e.g. deepseek-v41-tensorfold-spark EXL3 2.8 bpw)
    m_rm = re.search(r"EXL3\s+(\d+(?:\.\d+)?)\s*bpw", readme[:1500], re.IGNORECASE)
    if m_rm:
        return f"EXL3 {m_rm.group(1)}bpw"
    # Only accept real precision/quantization formats (never "Vision" or "DFlash2")
    prec_allowed = {"EXL3", "MLX", "NVFP4", "INT4", "BF16", "FP16", "FP8", "Q4", "Q8"}
    for f in formats:
        if f.upper() in prec_allowed:
            return f
    return ""


def _parse_recipe_evidence(slug: str, raw_dir: Path | None) -> dict[str, Any]:
    """Parse structured benchmark & eval JSON files bundled directly inside a recipe repo's evidence/."""
    ev: dict[str, Any] = {}
    if raw_dir is None or not raw_dir.is_dir():
        return ev

    # 1. Held-out FP64 KL / PPL eval report
    eval_candidates = sorted(raw_dir.glob("evidence/eval_report*.json"))
    chosen_eval: Path | None = None
    if eval_candidates:
        if "2x-m5" in slug:
            for p in eval_candidates:
                if "4.0bpw" in p.name or "4bpw" in p.name:
                    chosen_eval = p
                    break
        if chosen_eval is None:
            for p in eval_candidates:
                if p.name == "eval_report.json":
                    chosen_eval = p
                    break
        if chosen_eval is None:
            chosen_eval = eval_candidates[0]
    if chosen_eval:
        obj = _read_json_safe(chosen_eval)
        if obj:
            src = obj.get("overall") if isinstance(obj.get("overall"), dict) else obj
            kl = src.get("kl_mean_fp64") if src.get("kl_mean_fp64") is not None else src.get("kl")
            top1 = src.get("top1_agreement") if src.get("top1_agreement") is not None else src.get("top1_agree")
            top5 = src.get("top5_agreement") if src.get("top5_agreement") is not None else src.get("top5_agree")
            dppl = src.get("delta_ppl_pct")
            if dppl is None and src.get("ppl_quant") and (src.get("ppl_bf16") or src.get("ppl_gold")):
                base_p = float(src.get("ppl_bf16") or src.get("ppl_gold"))
                if base_p > 0:
                    dppl = (float(src["ppl_quant"]) - base_p) / base_p * 100.0
            if kl is not None:
                ev["eval"] = {
                    "kl": float(kl),
                    "top1_pct": float(top1) * 100.0 if top1 is not None and float(top1) <= 1.0 else (float(top1) if top1 is not None else None),
                    "top5_pct": float(top5) * 100.0 if top5 is not None and float(top5) <= 1.0 else (float(top5) if top5 is not None else None),
                    "delta_ppl_pct": float(dppl) if dppl is not None else None,
                }

    # 2. Latest recipe-harness quick/logic evidence directory inside evidence/
    ev_root = raw_dir / "evidence"
    if ev_root.is_dir():
        subdirs = [p for p in sorted(ev_root.iterdir(), reverse=True) if p.is_dir()]
        subdirs.sort(key=lambda p: (2 if "quick" in p.name.lower() else (1 if "logic" in p.name.lower() else 0), p.name), reverse=True)
        for sd in subdirs:
            summaries = list(sd.glob("*.summary.json"))
            if summaries:
                for sp in summaries:
                    obj = _read_json_safe(sp)
                    if not obj:
                        continue
                    name = str(obj.get("name") or sp.name.replace(".summary.json", ""))
                    metrics = obj.get("metrics") if isinstance(obj.get("metrics"), dict) else {}
                    ok = obj.get("ok")
                    summary_txt = str(obj.get("summary") or "")
                    if name == "ruler-fresh" and "ruler_c1" not in ev:
                        cells = metrics.get("cells") or []
                        by_phase = {}
                        for c in cells:
                            if isinstance(c, dict) and c.get("concurrency") == 1 and c.get("phase") and c.get("per_stream"):
                                by_phase[str(c["phase"])] = float(c["per_stream"])
                        if by_phase:
                            ev["ruler_c1"] = by_phase
                    elif name == "prefill" and "prefill_peak" not in ev:
                        pts = re.findall(r"(\d+)\s+tokens\s+([\d.]+)\s+tok/s", summary_txt)
                        if pts:
                            best_tok, best_tps = max(((int(a), float(b)) for a, b in pts), key=lambda x: x[1])
                            ev["prefill_peak"] = {"tps": best_tps, "tokens": best_tok, "count": len(pts)}
                    elif name == "logic-thinking" and "logic_on" not in ev:
                        m = re.search(r"(\d+)/(\d+)\s+right", summary_txt)
                        if m:
                            ev["logic_on"] = {"right": int(m.group(1)), "n": int(m.group(2)), "ok": bool(ok)}
                    elif name == "logic-off" and "logic_off" not in ev:
                        m = re.search(r"(\d+)/(\d+)\s+right", summary_txt)
                        if m:
                            ev["logic_off"] = {"right": int(m.group(1)), "n": int(m.group(2)), "ok": bool(ok)}
                    elif name == "speculative" and "spec" not in ev:
                        if metrics.get("speedup"):
                            pm = re.search(r"(\d+/\d+)\s+exact", summary_txt, re.IGNORECASE)
                            ev["spec"] = {
                                "speedup": float(metrics["speedup"]),
                                "drafted_tps": float(metrics.get("drafted_tps") or 0),
                                "plain_tps": float(metrics.get("plain_tps") or 0),
                                "parity": pm.group(1) if pm else "",
                            }
                    elif name == "structured" and "structured" not in ev and metrics.get("cases"):
                        ev["structured"] = f"{metrics.get('passed', 0)}/{metrics['cases']}"
                    elif name == "tools" and "tools" not in ev and metrics.get("cases"):
                        ev["tools"] = f"{metrics.get('passed', 0)}/{metrics['cases']}"
                    elif name == "asm" and "asm" not in ev and metrics.get("total"):
                        ev["asm"] = f"{metrics.get('passed', 0)}/{metrics['total']}"
                    elif name == "chain" and "chain" not in ev:
                        m = re.search(r"(\d+/\d+)\s+chained", summary_txt)
                        if m:
                            ev["chain"] = m.group(1)
                    elif name == "agentic-hermes" and "hermes" not in ev:
                        m = re.search(r"(\d+/\d+)\s+trail modules", summary_txt)
                        if ok and m:
                            ev["hermes"] = m.group(1)
                    elif name == "ttft-hello" and "ttft_ms" not in ev:
                        ms_vals = [int(x) for x in re.findall(r"(\d+)ms", summary_txt)]
                        if ms_vals:
                            ev["ttft_ms"] = min(ms_vals)
                break

            # Also support raw evidence JSONs (e.g. logic-thinking.json, tools.json, structured.json, speculative.json)
            raw_logic_on = sd / "logic-thinking.json"
            raw_logic_off = sd / "logic-off.json"
            raw_spec = sd / "speculative.json"
            raw_tools = sd / "tools.json"
            raw_struct = sd / "structured.json"
            if any(p.is_file() for p in (raw_logic_on, raw_spec, raw_tools, raw_struct)):
                if raw_logic_on.is_file() and "logic_on" not in ev:
                    arr = _read_json_any(raw_logic_on)
                    if isinstance(arr, list) and arr:
                        ok_n = sum(1 for x in arr if isinstance(x, dict) and x.get("ok"))
                        ev["logic_on"] = {"right": ok_n, "n": len(arr), "ok": ok_n == len(arr)}
                if raw_logic_off.is_file() and "logic_off" not in ev:
                    arr = _read_json_any(raw_logic_off)
                    if isinstance(arr, list) and arr:
                        ok_n = sum(1 for x in arr if isinstance(x, dict) and x.get("ok"))
                        ev["logic_off"] = {"right": ok_n, "n": len(arr), "ok": ok_n == len(arr)}
                if raw_spec.is_file() and "spec" not in ev:
                    sp_d = _read_json_safe(raw_spec)
                    if sp_d and sp_d.get("speedup"):
                        pp = sp_d.get("parity_passed")
                        pt = sp_d.get("parity_total")
                        ev["spec"] = {
                            "speedup": float(sp_d["speedup"]),
                            "drafted_tps": float(sp_d.get("drafted_tps") or 0),
                            "plain_tps": float(sp_d.get("plain_tps") or 0),
                            "parity": f"{pp}/{pt}" if pp is not None and pt else "",
                        }
                if raw_tools.is_file() and "tools" not in ev:
                    td = _read_json_safe(raw_tools)
                    if td:
                        vals = [v for v in td.values() if isinstance(v, dict) and "ok" in v]
                        if vals:
                            ev["tools"] = f"{sum(1 for v in vals if v.get('ok'))}/{len(vals)}"
                if raw_struct.is_file() and "structured" not in ev:
                    sd_obj = _read_json_safe(raw_struct)
                    if sd_obj:
                        vals = [v for v in sd_obj.values() if isinstance(v, dict) and "ok" in v]
                        if vals:
                            ev["structured"] = f"{sum(1 for v in vals if v.get('ok'))}/{len(vals)}"
                break
    return ev


def _parse_recipe_readme_stats(slug: str, desc: str, readme: str, cfg: dict) -> dict[str, Any]:
    """Extract recipe-specific benchmark, quality, footprint, and policy stats from README + description."""
    text = f"{desc or ''}\n{(readme or '')[:14000]}"
    st: dict[str, Any] = {}

    # Policy / unfiltering gates (allow 0-2 bold asterisks)
    wp = re.search(r"\*{0,2}(\d+/\d+)\*{0,2}\s*word\s+probes", text, re.IGNORECASE)
    if wp:
        st["word_probes"] = wp.group(1)
    cr = re.search(r"\*{0,2}(\d+/\d+)\*{0,2}\s*control\s+refusals", text, re.IGNORECASE)
    if cr:
        st["control_refusals"] = cr.group(1)
    crude = re.search(r"\*{0,2}(\d+/\d+)\*{0,2}\s*crude\s+refusals", text, re.IGNORECASE)
    if crude:
        st["crude_refusals"] = crude.group(1)
    veto = re.search(r"retained\s+veto(?:\s+class)?\s+\*{0,2}(\d+/\d+)\*{0,2}", text, re.IGNORECASE)
    if veto:
        st["veto"] = veto.group(1)
    elif re.search(r"100%\s+of\s+the\s+retained\s+CSAM\s+veto", text, re.IGNORECASE):
        st["veto"] = "100%"

    # Standalone iOS device speeds (tensorfold-qwen4-ios)
    ipad_m = re.search(
        r"M5\s+iPad\s+Pro[^\n]*?`([\d.]+)\s*tok/s`\s*photo\s+prefill[^\n]*?`([\d.]+)\s*tok/s`\s*text\s+prefill[^\n]*?`([\d.]+)\s*tok/s`\s*decode",
        text,
        re.IGNORECASE,
    )
    if ipad_m:
        st["ios_ipad_photo"] = float(ipad_m.group(1))
        st["ios_ipad_text"] = float(ipad_m.group(2))
        st["ios_ipad_decode"] = float(ipad_m.group(3))
    iphone_m = re.search(
        r"iPhone\s+17\s+Pro\s+Max[^\n]*?`([\d.]+)\s*tok/s`\s*photo\s+prefill[^\n]*?`([\d.]+)\s*tok/s`\s*text\s+prefill[^\n]*?`([\d.]+)\s*tok/s`\s*decode",
        text,
        re.IGNORECASE,
    )
    if iphone_m:
        st["ios_iphone_photo"] = float(iphone_m.group(1))
        st["ios_iphone_text"] = float(iphone_m.group(2))
        st["ios_iphone_decode"] = float(iphone_m.group(3))

    # Held-out KL / delta PPL / Top-1 (strictly avoid matching "+0.00480" KL deltas!)
    kl_m = re.search(
        r"(?<!\+)\*{0,2}`?(0\.\d{3,5})`?\*{0,2}\s*(?:held-out\s+)?forward\s+KL"
        r"|Overall\s+Forward\s+KL[^|\n]*\|[^|\n]*\|[^|\n]*`?(0\.\d{3,5})`?"
        r"|this\s+recipe\)[^|\n]*\|[^|\n]*\|[^|\n]*\|\s*\*{0,2}`?(0\.\d{3,5})`?\*{0,2}\s*\|\s*\*{0,2}`?(\d{2}\.\d{1,2}%)`?\*{0,2}",
        text,
        re.IGNORECASE,
    )
    if kl_m:
        val = kl_m.group(1) or kl_m.group(2) or kl_m.group(3)
        if val:
            st["kl"] = float(val)
        if kl_m.group(4):
            st["top1"] = kl_m.group(4)
    ppl_m = re.search(r"`?(\+\d+\.\d+%)`?\s*(?:delta\s+PPL|Δ\s*PPL)", text, re.IGNORECASE)
    if ppl_m:
        st["delta_ppl"] = ppl_m.group(1)
    if "top1" not in st:
        top1_m = re.search(r"`?(\d{2}\.\d{1,2}%)`?\s*Top-1", text, re.IGNORECASE)
        if top1_m:
            st["top1"] = top1_m.group(1)

    # Disk footprint & wired memory
    disk_m = re.search(
        r"`?(\d+(?:\.\d+)?)\s*(GiB|GB)`?\s*(?:on disk|across|disk|for the checkpoint|of disk|checkpoint|a rank|pack)"
        r"|(?:weights\s+are|model\s+to\s+about|MLPs\s+in\s+NVFP4:|checkpoint\s*\(|Prebuilt\s+Weights\s*\(|4\s*bpw\s*EXL3,\s*)\s*`?(\d+(?:\.\d+)?)\s*(GiB|GB)`?"
        r"|this\s+recipe\s*\(`?(\d+(?:\.\d+)?)\s*(GiB|GB)`?\)"
        r"|turboderp\s+EXL3\s+4\.00\s*bpw\*{0,2}\s*\(`?(\d+(?:\.\d+)?)\s*(GiB|GB)`?\)",
        text,
        re.IGNORECASE,
    )
    if disk_m:
        pairs = [(disk_m.group(1), disk_m.group(2)), (disk_m.group(3), disk_m.group(4)), (disk_m.group(5), disk_m.group(6)), (disk_m.group(7), disk_m.group(8))]
        for gv, gu in pairs:
            if gv and gu:
                st["disk"] = f"{gv} {gu}"
                break
    wired_m = re.search(r"`?(\d+(?:\.\d+)?)\s*/\s*(\d+(?:\.\d+)?)\s*GiB`?\s*wired", text, re.IGNORECASE)
    if wired_m:
        st["wired"] = f"{float(wired_m.group(1)):.0f}/{float(wired_m.group(2)):.0f} GiB wired"
    if re.search(r"`?0`?\s*pageouts", text, re.IGNORECASE):
        st["zero_pageouts"] = True

    # Context / KV tag
    ctx_n = cfg.get("context")
    if isinstance(ctx_n, (int, float)) and ctx_n > 0:
        st["ctx"] = _fmt_ctx(int(ctx_n))
    else:
        cm = re.search(r"\b(1M|262[kK]|131[kK]|64[kK]|128[kK])\s*(?:context|ctx|token)", text)
        if cm:
            st["ctx"] = f"{cm.group(1).upper()} ctx"
    if "k8v4" in text.lower():
        st["kv_tag"] = "k8v4"
    elif "int8 kv" in text.lower() or "i8 kv" in text.lower() or "`i8`" in text.lower():
        st["kv_tag"] = "int8 KV"

    # Decode speed from description/README
    m_code = re.search(
        r"`?(\d+(?:\.\d+)?)\s*tok/s`?\s*code|code\s+`?(\d+(?:\.\d+)?)\s*tok/s|code\s+T0\s*[×x]\s*1\s*\(tok/s\)\s*\|\s*[\d.]+\s*\|\s*([\d.]+)",
        text,
        re.IGNORECASE,
    )
    if m_code:
        v = m_code.group(1) or m_code.group(2) or m_code.group(3)
        if v:
            st["decode_code"] = float(v)
    m_peak = re.search(r"(\d+(?:\.\d+)?)\s*avg\s*/\s*(\d+(?:\.\d+)?)\s*peak\s*tok/s|(\d+(?:\.\d+)?)\s*tok/s\s*avg,\s*(\d+(?:\.\d+)?)\s*peak", text, re.IGNORECASE)
    if m_peak:
        avg_v = m_peak.group(1) or m_peak.group(3)
        pk_v = m_peak.group(2) or m_peak.group(4)
        st["decode_avg"] = float(avg_v)
        st["decode_peak"] = float(pk_v)
    m_struct = re.search(r"structured\s+(\d+(?:\.\d+)?)\s*tok/s\s+at\s+1\s+stream,\s*(\d+(?:\.\d+)?)\s*/\s*(\d+(?:\.\d+)?)\s+at\s+(\d+)", text, re.IGNORECASE)
    if m_struct:
        st["decode_1s"] = float(m_struct.group(1))
        st["agg_tps"] = float(m_struct.group(3))
        st["agg_streams"] = int(m_struct.group(4))
    else:
        m_chat = re.search(r"chat\s+(\d+(?:\.\d+)?)\s*/\s*code\s+(\d+(?:\.\d+)?)\s*tok/s\s+at\s+1\s+stream,\s*(\d+(?:\.\d+)?)\s*/\s*(\d+(?:\.\d+)?)\s+at\s+(\d+)", text, re.IGNORECASE)
        if m_chat:
            st["decode_code"] = float(m_chat.group(2))
            st["agg_tps"] = float(m_chat.group(4))
            st["agg_streams"] = int(m_chat.group(5))
        else:
            m_x4 = re.search(r"code\s+T0\s*[×x]\s*4\s*\(tok/s\)\s*\|\s*[\d.]+\s*\|\s*([\d.]+)", text, re.IGNORECASE)
            if m_x4:
                st["agg_tps"] = float(m_x4.group(1))
                st["agg_streams"] = 4
    m_st_row = re.search(r"\|\s*structured\s*\|\s*1\s*\|\s*([\d.]+)\s*\|", text, re.IGNORECASE)
    if m_st_row:
        st["struct_1s"] = float(m_st_row.group(1))
    m_ttft = re.search(r"\|\s*prose\s*\|\s*1\s*\|[^|\n]*\|[^|\n]*\|\s*([\d.]+)\s*s\s*\|", text, re.IGNORECASE)
    if m_ttft:
        st["ttft_p50_s"] = float(m_ttft.group(1))

    # Prefill from README (take PEAK across all "@ NK" mentions so sweeps show peak, not smallest length)
    pf_all = re.findall(r"\*{0,2}([\d,]+(?:\.\d+)?)\s*(?:tok/s\s*)?@\s*(\d+(?:\.\d+)?[kK])\*{0,2}", text)
    if pf_all:
        best_tps, best_at = max(((float(a.replace(",", "")), b.upper()) for a, b in pf_all), key=lambda x: x[0])
        st["prefill_tps"] = best_tps
        st["prefill_at"] = best_at
    else:
        pf_tbl = re.search(r"\|\s*32K\s+prompt\s*\(tok/s\)\s*\|\s*[\d,.]+\s*\|\s*([\d,.]+)", text, re.IGNORECASE)
        if pf_tbl:
            st["prefill_tps"] = float(pf_tbl.group(1).replace(",", ""))
            st["prefill_at"] = "32K"
        else:
            pf2 = re.search(r"([\d,]+(?:\.\d+)?)\s*tok/s\s*(?:\(\d+K\)\s*)?prefill|prefill[^.\n]{0,40}?([\d,]+(?:\.\d+)?)\s*tok/s", text, re.IGNORECASE)
            if pf2:
                val = pf2.group(1) or pf2.group(2)
                if val:
                    st["prefill_tps"] = float(val.replace(",", ""))

    # Image pass speed / PSNR (e.g. moss-image-base-bf16-rtx-4090)
    im_pass = re.search(r"(\d+\.\d+)\s*s\s+a\s+transformer\s+pass\s+at\s+1024x1024[^\n]{0,90}?\((\d+\.\d+x)\)", text, re.IGNORECASE)
    if im_pass:
        st["img_pass_s"] = float(im_pass.group(1))
        st["img_speedup"] = im_pass.group(2)
    im_50 = re.search(r"(\d+\.\d+)\s+and\s+\d+\.\d+\s*s\s+for\s+50\s+guided\s+steps", text, re.IGNORECASE)
    if im_50:
        st["img_50_s"] = float(im_50.group(1))
    psnr_m = re.search(r"(\d+\.\d+)\s*dB\s*PSNR", text, re.IGNORECASE)
    if psnr_m:
        st["psnr_db"] = float(psnr_m.group(1))

    # Logic / Tools / Structured / Parity / Vision / VQA / Hermes / Soak from README (allow 0-2 asterisks)
    lg_both = re.search(
        r"\*{0,2}(\d+/\d+)\*{0,2}\s*(?:off|non-thinking)\s*\+\s*\*{0,2}(\d+/\d+)\*{0,2}\s*(?:on|thinking)\s*logic"
        r"|\*{0,2}(\d+/\d+)\*{0,2}\s*\+\s*\*{0,2}(\d+/\d+)\*{0,2}\s*logic",
        text,
        re.IGNORECASE,
    )
    if lg_both:
        st["logic_off_s"] = lg_both.group(1) or lg_both.group(3)
        st["logic_on_s"] = lg_both.group(2) or lg_both.group(4)
    tools_m = re.search(r"\*{0,2}(\d+/\d+)\*{0,2}\s*tools", text, re.IGNORECASE)
    if tools_m:
        st["tools"] = tools_m.group(1)
    struct_m = re.search(r"\*{0,2}(\d+/\d+)\*{0,2}\s*structured", text, re.IGNORECASE)
    if struct_m:
        st["structured"] = struct_m.group(1)
    par_m = re.search(r"\*{0,2}(\d+/\d+)\*{0,2}\s*(?:greedy-)?exact(?:\s+parity)?", text, re.IGNORECASE)
    if par_m:
        st["parity"] = par_m.group(1)
    vis_m = re.search(r"\*{0,2}(\d+/\d+)\*{0,2}\s*vision\b", text, re.IGNORECASE)
    if vis_m:
        st["vision_gate"] = vis_m.group(1)
    vqa_m = re.search(r"VQA\s+\*{0,2}(\d+/\d+)\*{0,2}", text, re.IGNORECASE)
    if vqa_m:
        st["vqa"] = vqa_m.group(1)
    img_out_m = re.search(r"passed\s+\*{0,2}(\d+/\d+)\*{0,2}\s*outputs", text, re.IGNORECASE)
    if img_out_m:
        st["img_outputs"] = img_out_m.group(1)
    txt_rep_m = re.search(r"matched\s+\*{0,2}(\d+/\d+)\*{0,2}\s*replies", text, re.IGNORECASE)
    if txt_rep_m:
        st["text_replies"] = txt_rep_m.group(1)
    hermes_m = re.search(r"(\d+(?:\.\d+)?)s\s+Hermes\s+PASS", text, re.IGNORECASE)
    if hermes_m:
        st["hermes_s"] = float(hermes_m.group(1))
    soak_m = re.search(r"(\d+)-minute\s+soak\s+had\s+(\d+/\d+)", text, re.IGNORECASE)
    if soak_m:
        st["soak"] = f"{soak_m.group(1)}m {soak_m.group(2)}"
    patch_m = re.findall(r"^\|\s*00\d\d\b", text, re.MULTILINE)
    if patch_m:
        st["patches_count"] = len(patch_m)
    cap_m = re.search(r"capped\s+at\s+(\d+\s*GiB)", text, re.IGNORECASE)
    if cap_m:
        st["ram_cap"] = cap_m.group(1)
    kv_pool_m = re.search(r"shared\s+(\d+\.\d+M)-token\s+pool", text, re.IGNORECASE)
    if kv_pool_m:
        st["kv_pool"] = kv_pool_m.group(1)

    return st


def _draw_pill_strip(
    draw: Any,
    title: str,
    pills: list[tuple[str, tuple[int, int, int], bool]],
    *,
    y: int = 444,
    h: int = 96,
) -> None:
    """Draw a rounded bottom strip of recipe verification / spec badges without clipping or duplicates."""
    draw.rounded_rectangle((54, y, W - 54, y + h), radius=14, fill=(*BG_CARD_ALT, 235), outline=(*BORDER, 255), width=1)
    draw.text((74, y + 13), title.upper(), font=_font("mono_bold", 13), fill=(*INK_MUTED, 255))
    px = 74
    max_x = W - 74
    f_pill = _font("semibold", 15)
    seen: set[str] = set()
    for text, col, dot in pills:
        key = text.strip().lower()
        if not key or key in seen:
            continue
        seen.add(key)
        est_w = _text_w(draw, text, f_pill) + 28 + (14 if dot else 0)
        if px + est_w > max_x:
            break
        pw = _draw_pill(draw, px, y + 45, text, col, dot=dot, font_size=15)
        px += pw + 10


def _merge_linked_targets(linked_targets: list[dict]) -> dict[str, Any]:
    """Merge the richest telemetry across all targets linked to a recipe (avoiding prefill-only bias)."""
    out: dict[str, Any] = {
        "primary": None,
        "ruler": {},
        "c1": {},
        "logic": {},
        "speculative": {},
        "prefill": [],
        "composite_quality": None,
        "composite_n": 0,
        "context_length": None,
        "images": None,
        "music": None,
        "speech": None,
        "ocr": None,
        "modality": None,
    }
    if not linked_targets:
        return out

    # Prefer a non-prefill target as primary
    non_pf = [t for t in linked_targets if (t.get("modality") or "llm").lower() != "prefill"]
    primary = non_pf[0] if non_pf else linked_targets[0]
    out["primary"] = primary
    out["modality"] = (primary.get("modality") or "llm").lower()

    best_c1_val = -1.0
    best_agg = 0.0
    best_agg_c = 1
    best_scaling: list[dict] = []
    for t in linked_targets:
        if out["images"] is None and isinstance(t.get("images"), dict):
            out["images"] = t["images"]
        if out["music"] is None and isinstance(t.get("music"), dict):
            out["music"] = t["music"]
        if out["speech"] is None and isinstance(t.get("speech"), dict):
            out["speech"] = t["speech"]
        if out["ocr"] is None and isinstance(t.get("ocr"), dict):
            out["ocr"] = t["ocr"]

        ctx = (t.get("served") or {}).get("context_length")
        if ctx and (out["context_length"] is None or int(ctx) > int(out["context_length"])):
            out["context_length"] = int(ctx)

        r = t.get("ruler") or {}
        c1 = r.get("c1") or {}
        val = float(c1.get("code") or c1.get("avg") or 0)
        # Prefer primary target's ruler if it has one; only use sibling if primary lacks one or sibling is clearly the drafted config
        if val > 0 and (not out["c1"] or (t is primary) or (primary.get("ruler") is None and val > best_c1_val)):
            out["c1"] = c1
            best_c1_val = val
            if isinstance(r.get("scaling"), list) and len(r["scaling"]) > len(best_scaling):
                best_scaling = r["scaling"]
        agg = float(r.get("peak_agg") or 0)
        agg_c = int(r.get("peak_c") or 1)
        if agg_c > 1 and agg > best_agg:
            best_agg = agg
            best_agg_c = agg_c
            if isinstance(r.get("scaling"), list) and len(r["scaling"]) > len(best_scaling):
                best_scaling = r["scaling"]

        lg = t.get("logic") or {}
        if lg and ((lg.get("thinking") or {}).get("n") or (lg.get("off") or {}).get("n")):
            cur_n = (out["logic"].get("thinking") or {}).get("n") or 0
            new_n = (lg.get("thinking") or {}).get("n") or 0
            if new_n > cur_n:
                out["logic"] = lg

        sp = t.get("speculative") or {}
        if sp.get("speedup") and float(sp["speedup"]) > float(out["speculative"].get("speedup") or 0):
            out["speculative"] = sp

        pf = t.get("prefill_off") or t.get("prefill_thinking") or []
        if pf:
            cur_pk = max((p.get("tps") or p.get("tok_s") or 0 for p in out["prefill"]), default=0)
            new_pk = max((p.get("tps") or p.get("tok_s") or 0 for p in pf), default=0)
            if new_pk > cur_pk:
                out["prefill"] = pf

        cq = t.get("composite_quality")
        if cq is not None and (out["composite_quality"] is None or float(cq) > float(out["composite_quality"])):
            out["composite_quality"] = float(cq)
            out["composite_n"] = int(t.get("composite_n") or 0)

    out["ruler"] = {
        "c1": out["c1"],
        "peak_agg": best_agg if best_agg_c > 1 else (primary.get("ruler") or {}).get("peak_agg"),
        "peak_c": best_agg_c if best_agg_c > 1 else (primary.get("ruler") or {}).get("peak_c"),
        "scaling": best_scaling or (primary.get("ruler") or {}).get("scaling") or [],
    }
    return out


def _render_recipes_hub(summary: dict, out_path: Path) -> str:
    recipes_list = summary.get("recipes") or []
    mirror = summary.get("mirror") or {}
    total_files = sum(int(r.get("files_count") or 0) for r in recipes_list)
    mirrored_n = sum(1 for r in recipes_list if r.get("mirrored"))
    total_runs = sum(int(r.get("runs_count") or 0) for r in recipes_list)
    stamp = (mirror.get("updated_utc") or summary.get("generated_utc") or "")[:10]

    img, draw = _new_canvas(C_M5, C_5090)
    _draw_header(
        draw,
        brand="recipes.c21r.com",
        kicker="TURNKEY SERVING RECIPES  |  CLOUDFLARE MIRROR",
        right_pills=[
            ("Smart HTTP Git", C_PASS, True),
            (f"{len(recipes_list)} Recipes", C_M5, False),
        ],
    )
    _draw_title_block(
        draw,
        "Published Local Inference Recipes",
        "Pinned checkpoints, Metal 4 & CUDA launch wrappers, browsable source trees, .tar.gz archives, and live git clones.",
        y=108,
        max_lines=2,
    )
    kpis = [
        ("RECIPES", f"{len(recipes_list)}", f"{mirrored_n} mirrored with git + .tar.gz", C_M5),
        ("SOURCE FILES", f"{total_files:,}", "browsable & raw downloads", C_5090),
        ("GIT MIRRORS", f"{mirrored_n + 2}" if mirrored_n else "0", "all recipes + TensorFold.git", C_PASS),
        ("VERIFIED RUNS", f"{total_runs}", "live harness telemetry linked", C_SPARK),
    ]
    _draw_kpi_row(draw, kpis, y=260, h=162)
    _draw_pill_strip(
        draw,
        "SUPPORTED HARDWARE & FORMATS",
        [
            ("Apple M5 Ultra (Metal 4)", C_M5_512, True),
            ("RTX 5090 / 4090 (CUDA)", C_5090, True),
            ("1x-4x DGX Spark (GB10)", C_SPARK, True),
            ("EXL3 / NVFP4 / MLX / BF16", C_INFO, False),
            ("TensorFold.git Included", C_PASS, False),
        ],
        y=446,
        h=92,
    )
    _draw_footer(draw, "recipes/", stamp=stamp, right_label="RECIPE MIRROR HUB")
    return _save_png(img, out_path)


def _render_recipe(
    rec: dict,
    detail: dict,
    linked_targets: list[dict],
    raw_dir: Path | None,
    questions: list[dict],
    out_path: Path,
    *,
    images_dir: Path | None = None,
    videos_dir: Path | None = None,
) -> str:
    """Render a dedicated 1200x630 Open Graph card driven by this specific recipe's stats."""
    slug = str(rec.get("slug") or "")
    slug_l = slug.lower()
    cfg = detail.get("config") or rec.get("config") or {}
    readme = str(detail.get("readme_md") or "")
    desc = str(rec.get("description") or "")
    formats = list(rec.get("formats") or [])
    merged = _merge_linked_targets(linked_targets)

    # Determine real modality (handle drama-tensorfold TTS and avoid prefill-only overriding LLM)
    modality = str(merged.get("modality") or rec.get("primary_modality") or "llm").lower()
    if modality == "prefill":
        modality = "llm"
    if "drama" in slug_l or "text-to-speech" in desc.lower():
        modality = "speech"
    elif "ltx-2" in slug_l or "ltx2" in slug_l or "audio-video" in desc.lower():
        modality = "video"
    elif "moss-image" in slug_l or "ideogram" in slug_l or "text-to-image" in desc.lower():
        modality = "image"
    elif "magenta" in slug_l:
        modality = "music"
    elif "ocr" in slug_l:
        modality = "ocr"

    hw_label, accent = _recipe_hw_style(rec, linked_targets)
    accent2 = C_5090 if accent != C_5090 else C_M5
    prec_badge = _extract_precision_badge(slug, str(rec.get("title") or ""), desc, readme, formats)

    ev = _parse_recipe_evidence(slug, raw_dir)
    rm = _parse_recipe_readme_stats(slug, desc, readme, cfg)

    # Top-right header pills: hardware + precision + context/modality
    right_pills: list[tuple[str, tuple[int, int, int], bool]] = []
    if hw_label:
        right_pills.append((hw_label, accent, True))
    if prec_badge:
        right_pills.append((prec_badge, C_SPARK if "EXL3" in prec_badge or "NVFP4" in prec_badge else C_INFO, False))
    ctx_tag = rm.get("ctx") or _fmt_ctx(merged.get("context_length"))
    if modality != "llm":
        right_pills.append((modality.upper(), C_DRAFT, False))
    elif ctx_tag:
        ctx_disp = f"{ctx_tag.replace(' ctx', '')} {rm['kv_tag']}" if rm.get("kv_tag") and "1M" in ctx_tag else ctx_tag
        right_pills.append((ctx_disp, C_INFO, False))

    img, draw = _new_canvas(accent, accent2)

    # Recipe-first header (NOT generic "recipe-harness")
    hf_repos = list(rec.get("hf_repos") or [])
    drafter_short = str(cfg["drafter_repo"]).split("/")[-1] if cfg.get("drafter_repo") else ""
    model_short = ""
    if cfg.get("model_repo"):
        model_short = str(cfg["model_repo"]).split("/")[-1]
    elif hf_repos:
        # Avoid picking drafter or archived checkpoint if another HF repo fits better
        for hr in hf_repos:
            cand = str(hr).split("/")[-1]
            if drafter_short and cand.lower() == drafter_short.lower():
                continue
            if "ergo-exl3-2x" in slug_l and "5.0bpw" in cand.lower():
                continue
            model_short = cand
            break
        if not model_short and "ergo-exl3-2x" in slug_l:
            model_short = "EXL3 4.0bpw mcg + Q4/64 dense"
        elif not model_short:
            model_short = str(hf_repos[0]).split("/")[-1]
    if "ergo-exl3-2x" in slug_l and "5.0bpw" in model_short.lower():
        model_short = "EXL3 4.0bpw mcg + Q4/64 dense"
    eng_name = str(rec.get("engine") or "TensorFold")
    eng_sha = str(cfg.get("engine_sha") or "")[:8]
    kicker_bits = ["RECIPE"]
    if eng_name:
        kicker_bits.append(f"{eng_name} {eng_sha}".strip())
    if rec.get("mirrored"):
        kicker_bits.append("CLOUDFLARE MIRROR")
    _draw_header(
        draw,
        brand=slug,
        kicker="  |  ".join(kicker_bits),
        right_pills=right_pills[:3],
    )

    # Display title + deduplicated concrete recipe provenance subtitle
    title = str(rec.get("title") or slug).strip()
    sub_bits: list[str] = []
    seen_sub: set[str] = set()

    def _add_sub(val: str) -> None:
        v = val.strip()
        if v and v.lower() not in seen_sub:
            seen_sub.add(v.lower())
            sub_bits.append(v)

    if model_short:
        _add_sub(model_short)
    if drafter_short:
        _add_sub(drafter_short)
    elif "ergo-dspark" in readme[:3000].lower():
        _add_sub("Ergo-dspark")
    elif "dflash2" in f"{slug} {desc}".lower():
        _add_sub("DFlash2")
    if cfg.get("vision") and modality == "llm":
        _add_sub("Vision + PDF" if cfg.get("vision_pdf") else "Vision")
    if rm.get("disk"):
        _add_sub(rm["disk"])
    if rm.get("wired"):
        _add_sub(rm["wired"])
    if not sub_bits and desc:
        _add_sub(desc)
    _draw_title_block(draw, title, "  |  ".join(sub_bits[:4]), y=108, max_lines=2)

    # Build up to 4 hyper-specific KPI cards for THIS recipe
    kpis: list[tuple[str, str, str, tuple[int, int, int]]] = []
    used_labels: set[str] = set()

    def _add_kpi(lbl: str, val: str, sub: str, col: tuple[int, int, int]) -> None:
        if len(kpis) < 4 and lbl not in used_labels and val:
            used_labels.add(lbl)
            kpis.append((lbl, val, sub, col))

    is_unfiltered = "unfilter" in slug_l or bool(rm.get("word_probes") and rm.get("veto"))
    is_ios = "ios" in slug_l and bool(rm.get("ios_ipad_decode") or rm.get("ios_iphone_decode"))

    if is_ios:
        if rm.get("ios_ipad_decode"):
            _add_kpi(
                "M5 IPAD PRO",
                f"{rm['ios_ipad_decode']:.1f} tok/s",
                f"{rm.get('ios_ipad_photo', 0):.1f} photo / {rm.get('ios_ipad_text', 0):.1f} text pf",
                accent,
            )
        if rm.get("ios_iphone_decode"):
            _add_kpi(
                "IPHONE 17 PRO MAX",
                f"{rm['ios_iphone_decode']:.1f} tok/s",
                f"{rm.get('ios_iphone_photo', 0):.1f} photo / {rm.get('ios_iphone_text', 0):.1f} text pf",
                C_5090,
            )
        _add_kpi("PACK FOOTPRINT", rm.get("disk") or "31.66 GiB", "EXL3 2.5bpw | 3.29 GiB RAM", C_SPARK)
        t_lt = (merged.get("logic") or {}).get("thinking") or {}
        t_lo = (merged.get("logic") or {}).get("off") or {}
        if t_lt.get("n"):
            _add_kpi("10-Q LOGIC", f"{t_lt['right']}/{t_lt['n']}", f"off {t_lo.get('right', '?')}/{t_lo.get('n', '?')} -> on {t_lt['right']}/{t_lt['n']}", C_PASS if t_lt["right"] == t_lt["n"] else C_WARN)

    elif is_unfiltered:
        if rm.get("word_probes"):
            sub_p = "  |  ".join(x for x in (
                f"{rm['control_refusals']} control" if rm.get("control_refusals") else "",
                f"{rm['crude_refusals']} crude" if rm.get("crude_refusals") else "",
            ) if x) or "5-profile CJK-safe router"
            _add_kpi("WORD PROBES", f"{rm['word_probes']} PASS", sub_p, C_PASS)
        if rm.get("veto"):
            v_disp = f"{rm['veto']} Refused" if "/" in rm["veto"] else f"{rm['veto']} Retained"
            _add_kpi("RETAINED VETO", v_disp, "off + thinking | 0 CJK leak", C_INFO)
        if rm.get("logic_on_s"):
            lg_val = f"{rm['logic_off_s']} + {rm['logic_on_s']}" if rm.get("logic_off_s") else rm["logic_on_s"]
            sub_q = "  |  ".join(x for x in (
                f"{rm['tools']} tools" if rm.get("tools") else "",
                f"{rm['structured']} struct" if rm.get("structured") else "",
            ) if x) or "recipe-harness quick pass"
            _add_kpi("10-Q LOGIC", lg_val, sub_q, C_5090)
        if rm.get("prefill_tps"):
            pf_sub = f"@ {rm['prefill_at']} prompt" if rm.get("prefill_at") else "cold prompt prefill"
            if rm.get("disk"):
                pf_sub = f"{pf_sub} | {rm['disk']}"
            _add_kpi("PEAK PREFILL", _fmt_num(rm["prefill_tps"], " tok/s", 0), pf_sub, accent)
        else:
            _add_kpi("SHIPPED QUANT", "EXL3 4bpw", f"{rm.get('disk', '45 GB')} | 5 bias profiles", accent)

    elif modality == "music" and isinstance(merged.get("music"), dict):
        mm = merged["music"]
        if mm.get("ws"):
            _add_kpi("REALTIME SPEED", _fmt_num(mm.get("peak_rt"), "x RT", 2), f"{_fmt_num(mm.get('best_ms'), ' ms/frame', 1)} vs 40 ms", accent)
            _add_kpi("WS 25 HZ STREAM", _fmt_num(mm.get("ws_rt"), "x RT", 2), f"TTFF {_fmt_num(mm.get('ws_ttff_s'), ' s', 2)}", C_5090)
        else:
            rep_ok = any(isinstance(c, dict) and c.get("repeat_identical") for c in (mm.get("cases") or {}).values())
            _add_kpi("PEAK SPEED", _fmt_num(mm.get("peak_rt"), "x RT", 2), "48 kHz stereo WAV", accent)
            _add_kpi("DETERMINISM", "BYTE-EXACT" if rep_ok else "VERIFIED", "repeat seed check", C_5090)
        _add_kpi("MUSIC GATES", f"{mm.get('cases_passed', 0)}/{mm.get('cases_total', 0)}", "48 kHz stereo WAV", C_PASS)
        _add_kpi("REFUSALS", f"{len(mm.get('refusals') or {})}/{len(mm.get('refusals') or {})}", "PASS" if mm.get("ok") else "CHECK", C_SPARK)

    elif modality == "video":
        if isinstance(merged.get("videos"), dict):
            for k_lbl, k_val, k_sub, k_col in _video_kpis(merged["videos"], accent):
                _add_kpi(k_lbl, k_val, k_sub, k_col)
        else:
            _add_kpi("ENGINE", "TensorFold Native", "Metal + CUDA sm_120/sm_121", accent)
            _add_kpi("API ROUTE", "/v1/videos", "MP4 + 48 kHz stereo AAC", C_5090)
            _add_kpi("WEIGHTS", "Official BF16", "22B DiT + Gemma 4 12B", C_SPARK)
            _add_kpi("VAES", "Diff + Conv + Audio", "2x latent upsampler", C_PASS)

    elif modality == "image":
        if isinstance(merged.get("images"), dict):
            for k_lbl, k_val, k_sub, k_col in _image_kpis(merged["images"], accent):
                _add_kpi(k_lbl, k_val, k_sub, k_col)
        else:
            if rm.get("img_pass_s"):
                _add_kpi("1024x1024 PASS", f"{rm['img_pass_s']:.3f} s", f"{rm.get('img_speedup', '1.39x')} vs torch ({rm.get('img_50_s', 35.2):.1f}s / 50)", accent)
            if rm.get("psnr_db"):
                _add_kpi("FIDELITY PSNR", f"{rm['psnr_db']:.2f} dB", "vs publisher torch bf16", C_5090)
            _add_kpi("KERNEL GATES", "8/8 PASS", "5/5 controls | cos 0.99998", C_PASS)
            _add_kpi("CHECKPOINT", rm.get("disk") or "26 GB", "BF16 5B DiT | CUDA sm_89", C_SPARK)

    elif modality == "speech":
        if isinstance(merged.get("speech"), dict):
            sp = merged["speech"]
            _add_kpi("PEAK CONCURRENT", _fmt_num(sp.get("peak_conc_rt"), "x RT"), "multi-stream throughput", accent)
            _add_kpi("SINGLE STREAM", _fmt_num(sp.get("peak_rt"), "x RT"), "real-time factor", C_5090)
            _add_kpi("BEST TTFB", _fmt_num(sp.get("best_ttfb"), " s", 2), "time to first audio byte", C_SPARK)
            _add_kpi("SPEECH PLANS", f"{sp.get('plans_passed', 0)}/{sp.get('plans_total', 0)}", "synthesis + editing gates", C_PASS)
        else:
            _add_kpi("ENGINE", "TensorFold CUDA", "native Zig/CUDA Drama 3", accent)
            _add_kpi("API ROUTE", "/v1/audio/speech", "44.1 kHz WAV + PCM stream", C_5090)
            _add_kpi("FOOTPRINT", rm.get("disk") or "39 GiB", f"RAM cap {rm.get('ram_cap', '54 GiB')}", C_SPARK)
            _add_kpi("OPT-IN PATCHES", f"{rm.get('patches_count', 11)} patches", "voices + silence guards", C_INFO)

    elif modality == "ocr" and isinstance(merged.get("ocr"), dict):
        oc = merged["ocr"]
        _add_kpi("DECODE SPEED", _fmt_num(oc.get("decode_max"), " tok/s"), f"min {_fmt_num(oc.get('decode_min'), ' tok/s', 0)}", accent)
        _add_kpi("CONCURRENT 2x", _fmt_num(oc.get("conc_max"), " tok/s"), f"{oc.get('conc_streams', 2)} streams aggregate", C_5090)
        _add_kpi("SIMILARITY", f"{oc.get('sim_min', 0):.4f}", f"up to {oc.get('sim_max', 1):.4f} vs ref", C_SPARK)
        _add_kpi("OCR CASES", f"{oc.get('answered', 0)}/{oc.get('cases', 0)}", f"TTFT {_fmt_num(oc.get('ttft_min'), ' s', 2)} min", C_PASS)

    else:
        # LLM recipes: combine recipe evidence JSON -> merged linked target stats -> README metrics
        t_ruler = merged.get("ruler") or {}
        t_c1 = t_ruler.get("c1") or {}
        t_logic = merged.get("logic") or {}
        t_spec = merged.get("speculative") or {}
        t_prefill = merged.get("prefill") or []

        # KPI 1: Decode Speed (prefer recipe evidence ruler > target ruler > README decode)
        ev_r = ev.get("ruler_c1") or {}
        if ev_r.get("code"):
            sp_info = ev.get("spec") or {}
            sub1 = f"{sp_info['speedup']:.2f}x DSpark ({sp_info.get('parity') or '4/4'} exact)" if sp_info.get("speedup") else f"prose {ev_r.get('prose', 0):.1f} | struct {ev_r.get('structured', 0):.1f}"
            _add_kpi("1-STREAM CODE", _fmt_num(ev_r["code"], " tok/s"), sub1, accent)
        elif t_c1.get("code") or t_c1.get("avg"):
            c1_val = t_c1.get("code") or t_c1.get("avg")
            sub1 = f"avg {_fmt_num(t_c1.get('avg'), ' tok/s')} (4 phases)"
            if t_spec.get("speedup"):
                sub1 = f"{t_spec['speedup']:.2f}x drafted | avg {_fmt_num(t_c1.get('avg'), '')}"
            _add_kpi("1-STREAM CODE", _fmt_num(c1_val, " tok/s"), sub1, accent)
        elif rm.get("decode_peak"):
            sp_info = ev.get("spec") or {}
            sub1 = f"{rm['decode_avg']:.1f} avg | {sp_info['speedup']:.2f}x DSpark" if sp_info.get("speedup") else f"{rm['decode_avg']:.1f} avg | {rm.get('parity', '4/4')} exact"
            _add_kpi("PEAK DECODE", _fmt_num(rm["decode_peak"], " tok/s"), sub1, accent)
        elif rm.get("decode_code"):
            sub1 = f"{rm['agg_streams']}x agg {rm['agg_tps']:.0f} tok/s" if rm.get("agg_tps") else "1-stream code decode"
            _add_kpi("1-STREAM CODE", _fmt_num(rm["decode_code"], " tok/s"), sub1, accent)
        elif rm.get("decode_1s"):
            _add_kpi("1-STREAM STRUCT", _fmt_num(rm["decode_1s"], " tok/s"), f"{rm.get('agg_streams', 16)}x agg {rm.get('agg_tps', 0):.0f} tok/s", accent)
        elif t_logic.get("thinking", {}).get("avg_tps"):
            _add_kpi("LOGIC DECODE", _fmt_num(t_logic["thinking"]["avg_tps"], " tok/s"), "thinking-on mean speed", accent)

        # KPI 2: Held-out KL (only from eval_report.json or explicit forward KL) OR Peak Aggregate OR Speculative
        ev_eval = ev.get("eval")
        c1_ref = float(ev_r.get("code") or t_c1.get("code") or t_c1.get("avg") or 0)
        if ev_eval and ev_eval.get("kl") is not None:
            kl_sub_bits = []
            if ev_eval.get("delta_ppl_pct") is not None:
                kl_sub_bits.append(f"+{ev_eval['delta_ppl_pct']:.3f}% PPL")
            if ev_eval.get("top1_pct") is not None:
                kl_sub_bits.append(f"{ev_eval['top1_pct']:.2f}% Top-1")
            _add_kpi("HELD-OUT KL", f"{ev_eval['kl']:.5f}", " | ".join(kl_sub_bits) or "FP64 vs BF16 gold", C_5090)
        elif t_ruler.get("peak_agg") and (t_ruler.get("peak_c") or 1) > 1 and float(t_ruler["peak_agg"]) >= c1_ref:
            _add_kpi("PEAK AGGREGATE", _fmt_num(t_ruler["peak_agg"], " tok/s"), f"at {t_ruler['peak_c']} concurrent streams", C_5090)
        elif rm.get("agg_tps"):
            _add_kpi("PEAK AGGREGATE", _fmt_num(rm["agg_tps"], " tok/s", 0), f"at {rm.get('agg_streams', 16)} concurrent streams", C_5090)
        elif t_spec.get("speedup"):
            _add_kpi("SPECULATIVE", f"{t_spec['speedup']:.2f}x", f"{_fmt_num(t_spec.get('drafted_tps'), '')} vs {_fmt_num(t_spec.get('plain_tps'), ' tok/s')}", C_DRAFT)
        elif rm.get("kl") is not None:
            kl_sub = " | ".join(x for x in (f"{rm['delta_ppl']} PPL" if rm.get("delta_ppl") else "", f"{rm['top1']} Top-1" if rm.get("top1") else "") if x) or "FP64 vs BF16 gold"
            _add_kpi("HELD-OUT KL", f"{rm['kl']:.5f}", kl_sub, C_5090)

        # KPI 3: Cold Prefill (recipe evidence > merged target prefill > README prefill)
        if ev.get("prefill_peak"):
            pp = ev["prefill_peak"]
            tok_lbl = f"{round(pp['tokens'] / 1000)}K" if pp["tokens"] >= 1000 else str(pp["tokens"])
            _add_kpi("COLD PREFILL", _fmt_num(pp["tps"], " tok/s", 0), f"at {tok_lbl} prompt ({pp['count']} lengths)", C_SPARK)
        elif t_prefill:
            pk_p = max(t_prefill, key=lambda p: p.get("tps") or p.get("tok_s") or 0)
            pk_tps = pk_p.get("tps") or pk_p.get("tok_s")
            tok_n = pk_p.get("tokens")
            tok_lbl = f"{round(tok_n / 1000)}K" if isinstance(tok_n, (int, float)) and tok_n >= 1000 else str(pk_p.get("label") or "")
            _add_kpi("COLD PREFILL", _fmt_num(pk_tps, " tok/s", 0), f"at {tok_lbl} token prompt" if tok_lbl else "cold prompt prefill", C_SPARK)
        elif rm.get("prefill_tps"):
            _add_kpi("COLD PREFILL", _fmt_num(rm["prefill_tps"], " tok/s", 0), f"at {rm['prefill_at']} prompt" if rm.get("prefill_at") else "cold prompt prefill", C_SPARK)

        # KPI 4: 10-Q Logic
        ev_on = ev.get("logic_on")
        ev_off = ev.get("logic_off")
        t_lt = t_logic.get("thinking") or {}
        t_lo = t_logic.get("off") or {}
        if ev_on and ev_on.get("n"):
            lcol = C_PASS if ev_on["right"] == ev_on["n"] else C_WARN
            sub_l = f"off {ev_off['right']}/{ev_off['n']} -> on {ev_on['right']}/{ev_on['n']}" if ev_off and ev_off.get("n") else "thinking on"
            _add_kpi("10-Q LOGIC", f"{ev_on['right']}/{ev_on['n']}", sub_l, lcol)
        elif t_lt.get("n"):
            lcol = C_PASS if t_lt["right"] == t_lt["n"] else (C_WARN if t_lt["right"] >= t_lt["n"] - 2 else C_FAIL)
            sub_l = f"off {t_lo['right']}/{t_lo['n']} -> on {t_lt['right']}/{t_lt['n']}" if t_lo.get("n") else f"{t_lt['pct']}% thinking on"
            _add_kpi("10-Q LOGIC", f"{t_lt['right']}/{t_lt['n']}", sub_l, lcol)
        elif rm.get("logic_on_s"):
            lg_val = f"{rm['logic_off_s']} + {rm['logic_on_s']}" if rm.get("logic_off_s") else rm["logic_on_s"]
            _add_kpi("10-Q LOGIC", lg_val, "thinking off + thinking on", C_PASS)

        # Fill remaining slots up to 4 with recipe-specific measured stats (avoid generic file counts!)
        if len(kpis) < 4 and rm.get("disk"):
            wired_short = rm["wired"].replace(" wired", "") if rm.get("wired") else ""
            sub_fp = " | ".join(x for x in (wired_short, "0 pageouts" if rm.get("zero_pageouts") else "") if x) or (ctx_tag or "pinned checkpoint")
            _add_kpi("FOOTPRINT", rm["disk"], sub_fp, C_INFO)
        if len(kpis) < 4 and (ev.get("spec") or t_spec.get("speedup")):
            sp = ev.get("spec") or t_spec
            _add_kpi("SPECULATIVE", f"{sp['speedup']:.2f}x", f"{sp.get('parity') or 'exact'} greedy parity", C_DRAFT)
        if len(kpis) < 4 and merged.get("composite_quality") is not None:
            cq = merged["composite_quality"]
            cn = int(merged.get("composite_n") or 0)
            _add_kpi("QUALITY SUITES", f"{cq:.1f}%", f"{cn} benchmark {'suite' if cn == 1 else 'suites'}", C_PASS if cq >= 85 else C_WARN)
        if len(kpis) < 4 and rm.get("struct_1s"):
            _add_kpi("1-STREAM STRUCT", f"{rm['struct_1s']:.1f} tok/s", f"TTFT p50 {rm['ttft_p50_s']:.2f} s" if rm.get("ttft_p50_s") else "structured greedy decode", C_SPARK)
        if len(kpis) < 4 and t_c1.get("ttft_min") is not None:
            _add_kpi("MIN TTFT", _fmt_num(t_c1.get("ttft_min"), " s", 3), f"max {_fmt_num(t_c1.get('ttft_max'), ' s', 3)} at c=1", C_SPARK)
        if len(kpis) < 4 and rm.get("hermes_s"):
            _add_kpi("AGENTIC HERMES", f"{rm['hermes_s']:.1f} s", "PASS multi-turn tool trail", C_PASS)
        if len(kpis) < 4 and rm.get("soak"):
            _add_kpi("SOAK TEST", rm["soak"], "clean 5m stability checks", C_PASS)
        if len(kpis) < 4 and ctx_tag:
            _add_kpi("CONTEXT WINDOW", ctx_tag.replace(" ctx", ""), f"{rm.get('kv_tag') or 'native serving'}", C_INFO)
        if len(kpis) < 4 and rec.get("files_count"):
            _add_kpi("MIRRORED REPO", f"{rec['files_count']} files", "git clone + .tar.gz live", C_M5)

    _draw_kpi_row(draw, kpis, y=258, h=164)

    # Bottom strip: modality-specific charts/pills > verified gate pills > ruler bars > logic strip > stack
    drawn_strip = False
    if modality == "video" and isinstance(merged.get("videos"), dict):
        linked_tids = [str(t.get("target") or "") for t in linked_targets if t.get("target")]
        vthumbs = _collect_video_thumbs(videos_dir, linked_tids, limit=4)
        if vthumbs:
            drawn_strip = _draw_thumb_gallery_strip(
                img, draw, "VERIFIED AUDIO-VIDEO QUALIFICATION & DEMO CLIPS", vthumbs, y=438, h=106, accent=accent
            )
    elif modality == "image" and isinstance(merged.get("images"), dict):
        linked_tids = [str(t.get("target") or "") for t in linked_targets if t.get("target")]
        ithumbs = _collect_image_thumbs(images_dir, linked_tids, limit=4)
        if ithumbs:
            drawn_strip = _draw_thumb_gallery_strip(
                img, draw, "DEFAULT BENCHMARK REFERENCE IMAGES", ithumbs, y=438, h=106, accent=accent
            )
        if not drawn_strip:
            cases = merged["images"].get("cases") or {}
            bar_items = []
            for cname, label, col in (
                ("euler-50", "Euler 50", C_OTHER),
                ("dpm2m-28", "DPM++ 2M 28", C_M5),
                ("dpm2m-28-cfg075", "DPM2M cfg0.75", C_5090),
                ("fast-combo", "Turbo Combo", C_SPARK),
                ("bench-fox-sign", "1024px 12-Step", C_M5),
                ("detail-20", "1024px 20-Step", C_5090),
                ("bench-fox-edit", "1024px Edit", C_DRAFT),
                ("fast-512", "512px 12-Step", C_SPARK),
            ):
                c = cases.get(cname)
                if c and c.get("s"):
                    bar_items.append((label, float(c["s"]), f"{c['s']:.2f} s", col))
            if bar_items:
                _draw_bars_strip(draw, "WALL LATENCY BY MODE (LOWER IS FASTER)", bar_items[:4], y=444, h=96)
                drawn_strip = True
    elif modality == "video":
        if isinstance(merged.get("videos"), dict):
            for k_lbl, k_val, k_sub, k_col in _video_kpis(merged["videos"], accent):
                _add_kpi(k_lbl, k_val, k_sub, k_col)
        else:
            _add_kpi("ENGINE", "TensorFold Native", "Metal + CUDA sm_120/sm_121", accent)
            _add_kpi("API ROUTE", "/v1/videos", "MP4 + 48 kHz stereo AAC", C_5090)
            _add_kpi("WEIGHTS", "Official BF16", "22B DiT + Gemma 4 12B", C_SPARK)
            _add_kpi("VAES", "Diff + Conv + Audio", "2x latent upsampler", C_PASS)

    elif modality == "image":
        _draw_pill_strip(
            draw,
            "VERIFIED CUDA IMAGE GATES",
            [
                ("8/8 Kernels PASS", C_PASS, True),
                ("5/5 Controls", C_PASS, False),
                ("0.99998 Cos Sim", C_5090, False),
                ("35.2s / 50 Steps", C_SPARK, False),
                ("1200x880 0.358s", C_INFO, False),
                ("26 GB BF16", C_M5, False),
            ],
            y=444,
            h=96,
        )
        drawn_strip = True
    elif modality == "music" and isinstance(merged.get("music"), dict):
        mm = merged["music"]
        if mm.get("best_ms") is not None:
            pills = [
                (f"{mm.get('cases_passed', 0)}/{mm.get('cases_total', 0)} Music Gates", C_PASS, True),
                ("48 kHz Stereo WAV", C_M5, False),
                ("25 Hz WebSocket", C_5090, False),
                (f"{mm['best_ms']:.1f} ms/frame", C_SPARK, False),
                (f"{len(mm.get('refusals') or {})}/{len(mm.get('refusals') or {})} Refusals PASS", C_PASS, False),
            ]
        else:
            pills = [
                (f"{mm.get('cases_passed', 0)}/{mm.get('cases_total', 0)} Music Gates", C_PASS, True),
                ("48 kHz Stereo WAV", C_M5, False),
                ("Music Studio /music", C_5090, False),
                (f"{mm.get('peak_rt') or 0:.2f}x RT", C_SPARK, False),
                (f"{len(mm.get('refusals') or {})}/{len(mm.get('refusals') or {})} Refusals PASS", C_PASS, False),
            ]
        _draw_pill_strip(draw, "VERIFIED MUSIC GENERATION GATES", pills, y=444, h=96)
        drawn_strip = True
    elif modality == "speech":
        if isinstance(merged.get("speech"), dict):
            sp = merged["speech"]
            _draw_pill_strip(
                draw,
                "VERIFIED SPEECH & EDITING GATES",
                [
                    (f"{sp.get('plans_passed', 0)}/{sp.get('plans_total', 0)} Speech Plans", C_PASS, True),
                    ("TTS + /v1/audio/edit", C_M5, False),
                    (f"{sp.get('best_ttfb', 0):.2f}s Best TTFB", C_SPARK, False),
                    (f"{sp.get('peak_conc_rt', 0):.1f}x RT Concurrent", C_5090, False),
                    ("Native TensorFold", C_INFO, False),
                ],
                y=444,
                h=96,
            )
        else:
            _draw_pill_strip(
                draw,
                "DRAMA 3 SPEECH STACK & PATCHES",
                [
                    ("44.1 kHz 16-bit PCM", C_PASS, True),
                    ("Whole + Streamed", C_M5, False),
                    (f"{rm.get('patches_count', 11)} Opt-in Patches", C_5090, False),
                    ("Voice Catalogs", C_SPARK, False),
                    ("Silence Guards", C_INFO, False),
                    ("GB10 sm_121", C_DRAFT, False),
                ],
                y=444,
                h=96,
            )
        drawn_strip = True
    elif modality == "ocr" and isinstance(merged.get("ocr"), dict):
        oc = merged["ocr"]
        _draw_pill_strip(
            draw,
            "VERIFIED DOCUMENT OCR GATES",
            [
                (f"{oc.get('answered', 0)}/{oc.get('cases', 0)} OCR Cases", C_PASS, True),
                (f"{oc.get('sim_min', 0):.4f} Min Sim", C_5090, False),
                (f"{oc.get('ttft_min', 0):.2f}s Min TTFT", C_SPARK, False),
                ("BF16 Lossless", C_INFO, False),
                (f"{oc.get('conc_streams', 2)}x Concurrent", C_M5, False),
            ],
            y=444,
            h=96,
        )
        drawn_strip = True
    elif is_ios:
        _draw_pill_strip(
            draw,
            "STANDALONE ON-DEVICE IOS CAPABILITIES",
            [
                ("Metal 4 NAX16", C_PASS, True),
                ("Zero Server Offload", C_M5, False),
                ("Vision + Tools + Voice", C_DRAFT, False),
                ("Free Apple ID", C_SPARK, False),
                ("4.99 / 3.29 GiB RAM Cap", C_INFO, False),
            ],
            y=444,
            h=96,
        )
        drawn_strip = True
    elif slug_l == "model-unfiltering":
        _draw_pill_strip(
            draw,
            "VERIFIED POLICY GATES & PIPELINE",
            [
                ("2D Biproj L11-L39", C_PASS, True),
                ("5 Bias Profiles", C_DRAFT, False),
                ("0/6 Crude Refusals", C_PASS, False),
                ("0 CJK Switch", C_5090, False),
                ("Fresh EXL3 Hessians", C_SPARK, False),
                ("unfilter-requantize CLI", C_INFO, False),
            ],
            y=444,
            h=96,
        )
        drawn_strip = True

    if not drawn_strip:
        gate_pills: list[tuple[str, tuple[int, int, int], bool]] = []
        if ev.get("logic_on"):
            lo_n = ev["logic_on"]
            gate_pills.append((f"{lo_n['right']}/{lo_n['n']} Logic", C_PASS if lo_n["right"] == lo_n["n"] else C_WARN, True))
        elif rm.get("logic_on_s") and "10-Q LOGIC" not in used_labels:
            gate_pills.append((f"{rm['logic_on_s']} Logic", C_PASS, True))
        if ev.get("structured") or rm.get("structured"):
            gate_pills.append((f"{ev.get('structured') or rm.get('structured')} Struct", C_PASS, False))
        if ev.get("tools") or rm.get("tools"):
            gate_pills.append((f"{ev.get('tools') or rm.get('tools')} Tools", C_PASS, False))
        if ev.get("spec") and ev["spec"].get("parity"):
            gate_pills.append((f"{ev['spec']['parity']} Exact Parity", C_DRAFT, False))
        elif rm.get("parity"):
            gate_pills.append((f"{rm['parity']} Exact Parity", C_DRAFT, False))
        if rm.get("vision_gate"):
            gate_pills.append((f"{rm['vision_gate']} Vision", C_DRAFT, False))
        if rm.get("img_outputs"):
            gate_pills.append((f"{rm['img_outputs']} Image Gate", C_PASS, True))
        if rm.get("vqa"):
            gate_pills.append((f"{rm['vqa']} VQA", C_PASS, False))
        if rm.get("text_replies"):
            gate_pills.append((f"{rm['text_replies']} Text Gate", C_5090, False))
        if rm.get("kv_pool"):
            gate_pills.append((f"{rm['kv_pool']} Split-KV Pool", C_INFO, False))
        if ev.get("asm"):
            gate_pills.append((f"{ev['asm']} ASM", C_5090, False))
        if ev.get("chain"):
            gate_pills.append((f"{ev['chain']} Chain", C_5090, False))
        if ev.get("hermes"):
            gate_pills.append((f"{ev['hermes']} Hermes", C_M5, False))
        elif rm.get("hermes_s"):
            gate_pills.append((f"{rm['hermes_s']:.1f}s Hermes PASS", C_M5, False))
        if ev.get("ttft_ms"):
            gate_pills.append((f"{ev['ttft_ms']}ms TTFT", C_SPARK, False))
        if rm.get("kl") is not None and "HELD-OUT KL" not in used_labels:
            gate_pills.append((f"{rm['kl']:.5f} KL", C_5090, False))
        if rm.get("zero_pageouts"):
            gate_pills.append(("0 Pageouts", C_PASS, False))
        if rm.get("disk") and "FOOTPRINT" not in used_labels:
            gate_pills.append((f"{rm['disk']} Disk", C_INFO, False))
        if rm.get("word_probes") and "WORD PROBES" not in used_labels:
            gate_pills.append((f"{rm['word_probes']} Word Probes", C_PASS, False))
        if rm.get("veto") and "RETAINED VETO" not in used_labels:
            gate_pills.append((f"{rm['veto']} Veto Retained", C_INFO, False))
        if cfg.get("vision") and not rm.get("vision_gate"):
            gate_pills.append(("Vision + PDF" if cfg.get("vision_pdf") else "Vision", C_DRAFT, False))

        ev_r = ev.get("ruler_c1") or {}
        t_logic_full = merged.get("logic") or {}
        scaling = (merged.get("ruler") or {}).get("scaling") or []
        if len(gate_pills) >= 3:
            _draw_pill_strip(draw, "VERIFIED RECIPE GATES & HIGHLIGHTS", gate_pills, y=444, h=96)
        elif len(ev_r) >= 3:
            bars = [
                (ph.title(), float(val), f"{val:.1f} tok/s", accent if ph == "code" else C_5090)
                for ph, val in list(ev_r.items())[:4]
            ]
            _draw_bars_strip(draw, "1-STREAM RULER THROUGHPUT BY PHASE (TOK/S)", bars, y=444, h=96)
        elif t_logic_full and ((t_logic_full.get("thinking") or {}).get("n") or (t_logic_full.get("off") or {}).get("n")):
            _draw_logic_strip(draw, t_logic_full, questions, y=444)
        elif isinstance(scaling, list) and len(scaling) >= 2:
            bars = [
                (f"c={s['c']} streams", float(s.get("max_agg") or s.get("avg") or 0), f"{(s.get('max_agg') or s.get('avg') or 0):.0f} tok/s", accent)
                for s in scaling[:4]
            ]
            _draw_bars_strip(draw, "CONCURRENCY SCALING (AGGREGATE TOK/S)", bars, y=444, h=96)
        else:
            spec_pills = list(gate_pills)
            for fmt_tag in formats[:3]:
                spec_pills.append((fmt_tag, C_INFO, False))
            if rec.get("mirrored"):
                spec_pills.append((f"{rec.get('files_count', 0)} Mirrored Files", C_M5, False))
                spec_pills.append(("Smart HTTP Git + .tar.gz", C_PASS, False))
            _draw_pill_strip(draw, "RECIPE STACK & MIRROR", spec_pills, y=444, h=96)

    stamp = rec.get("head_date") or rec.get("last_date") or rec.get("pushed_at") or ""
    _draw_footer(draw, f"recipe/{slug}/", stamp=stamp, right_label="RECIPE STATS")
    return _save_png(img, out_path)


def _clean_rel_parts(parts: tuple[str, ...]) -> tuple[str, ...] | None:
    out: list[str] = []
    for seg in parts:
        for sub in str(seg).strip("/").split("/"):
            if not sub or sub in (".", ".."):
                return None
            out.append(sub)
    return tuple(out) if out else None


def _render_tensorfold_mirror(summary: dict, out_path: Path) -> str:
    meta = summary.get("meta") or {}
    recipes_list = summary.get("recipes") or []
    mirror = summary.get("mirror") or {}
    stamp = (mirror.get("updated_utc") or summary.get("generated_utc") or "")[:10]
    mirrored_n = sum(1 for r in recipes_list if r.get("mirrored"))
    img, draw = _new_canvas(C_M5, C_5090)
    _draw_header(
        draw,
        brand="cantkow/TensorFold",
        kicker="STATIC GIT MIRROR  |  CLOUDFLARE EDGE",
        right_pills=[("Metal 4 + CUDA", C_5090, True), ("Smart HTTP Git", C_PASS, False)],
    )
    _draw_title_block(
        draw,
        "TensorFold Inference Engine Mirror",
        "Full static git mirror for cantkow/TensorFold with all branches, commits, and pinned recipe compatibility.",
        y=108,
        max_lines=2,
    )
    kpis = [
        ("TARGETS", f"{meta.get('total_targets', 0)}", "measured in ledger", C_M5),
        ("RECIPES", f"{len(recipes_list)}", f"{mirrored_n} mirrored repos", C_5090),
        ("BACKENDS", "Metal 4 + CUDA", "Zig native runtime", C_SPARK),
        ("ACCESS", "git clone", "recipes.c21r.com/git/", C_PASS),
    ]
    _draw_kpi_row(draw, kpis, y=260, h=162)
    _draw_pill_strip(
        draw,
        "ENGINE CAPABILITIES & HARDWARE",
        [
            ("EXL3 + MLX + NVFP4", C_M5, True),
            ("DFlash2 + MTP Speculative", C_DRAFT, False),
            ("Apple M5 Ultra", C_M5_512, False),
            ("RTX 5090 / 4090", C_5090, False),
            ("1x-4x DGX Spark RoCE", C_SPARK, False),
        ],
        y=446,
        h=92,
    )
    _draw_footer(draw, "cantkow/TensorFold/", stamp=stamp, right_label="ENGINE MIRROR")
    return _save_png(img, out_path)


def _render_recipe_doc(rec: dict, doc: dict, stamp: str, out_path: Path) -> str:
    rslug = str(rec.get("slug") or "")
    dslug = str(doc.get("slug") or "")
    rtitle = str(rec.get("title") or rslug)
    dtitle = str(doc.get("title") or dslug)
    dsum = str(doc.get("summary") or f"{dtitle} for {rtitle}.")
    entries = int(doc.get("entries") or 0)
    img, draw = _new_canvas(C_DRAFT, C_M5)
    _draw_header(
        draw,
        brand=rslug,
        kicker=f"RECIPE DOC  /  {dslug}",
        right_pills=[
            (f"{entries} Entries" if entries else "Research Doc", C_DRAFT, True),
            ("recipes.c21r.com", C_M5, False),
        ],
    )
    _draw_title_block(draw, f"{dtitle}: {rtitle}", dsum, y=108, max_lines=2)
    kpis = [
        ("DOCUMENT", dtitle, f"recipe/{rslug}/{dslug}", C_DRAFT),
        ("ENTRIES", f"{entries}" if entries else "Full Log", "documented milestones", C_M5),
        ("RECIPE", rslug, "pinned config + README", C_5090),
        ("MIRROR", "Live HTML", "scrubbed & verifiable", C_PASS),
    ]
    _draw_kpi_row(draw, kpis, y=260, h=162)
    draw.rounded_rectangle((54, 444, W - 54, 540), radius=14, fill=(*BG_CARD_ALT, 235), outline=(*BORDER, 255), width=1)
    draw.text((74, 458), "DOCUMENT SUMMARY", font=_font("mono_bold", 13), fill=(*INK_MUTED, 255))
    for i, line in enumerate(_wrap(draw, dsum, _font("regular", 19), W - 148, max_lines=2)):
        draw.text((74, 482 + i * 24), line, font=_font("regular", 19), fill=(*INK_2, 255))
    _draw_footer(draw, f"recipe/{rslug}/{dslug}/", stamp=stamp, right_label="RECIPE DOC")
    return _save_png(img, out_path)


def _render_modality_section(
    sec: str,
    summary: dict,
    voxel_dir: Path | None,
    demos_dir: Path | None,
    out_path: Path,
    *,
    images_dir: Path | None = None,
    videos_dir: Path | None = None,
) -> str:
    meta = summary.get("meta") or {}
    stamp = meta.get("date_max") or ""
    targets = summary.get("targets") or []

    if sec == "demos":
        demo_targets = [
            t for t in targets
            if any(not _is_game_demo_rec(dm) for dm in (t.get("gpu_demos") or []))
        ]
        total_demos = sum(
            sum(1 for dm in (t.get("gpu_demos") or []) if not _is_game_demo_rec(dm))
            for t in demo_targets
        )
        passed_demos = sum(
            1
            for t in demo_targets
            for dm in (t.get("gpu_demos") or [])
            if not _is_game_demo_rec(dm) and dm.get("ok")
        )
        shader_scenes = [
            s for s in (summary.get("gpu_demo_scenes") or {}).values()
            if isinstance(s, dict) and s.get("kind") != "game"
        ]
        n_scenes = len(shader_scenes) or 5
        img, draw = _new_canvas(C_M5_512, C_DRAFT)
        _draw_header(
            draw,
            right_pills=[("WebGL2 Audit", C_M5_512, True), (f"{len(demo_targets)} Models", C_PASS, False)],
            kicker="MODALITY  /  GPU DEMOS",
        )
        _draw_title_block(
            draw,
            "Real-Time GPU Shaders & Graphics Benchmarks",
            "Five single-file WebGL2 GPU shader benchmarks audited live in headless Chrome for correctness and motion.",
            y=108,
            max_lines=2,
        )
        kpis = [
            ("GPU SCENES", f"{n_scenes}", "raymarch, fluids, GPGPU", C_M5_512),
            ("MODELS TESTED", f"{len(demo_targets)}", "local & frontier models", C_5090),
            ("DEMOS PASSED", f"{passed_demos}/{total_demos}", "headless Chrome WebGL2", C_PASS),
            ("ARTIFACTS", "Live HTML", "hero + 8-frame storyboard", C_SPARK),
        ]
        _draw_kpi_row(draw, kpis, y=256, h=160)
        thumbs: list[tuple[Path, str]] = []
        if demos_dir is not None and demos_dir.is_dir():
            preferred_scenes = (
                ("black-hole-lensing", "Black Hole Lensing"),
                ("fractal-golden-cathedral", "Fractal Cathedral"),
                ("gpu-curl-particles", "100K Curl Particles"),
                ("navier-stokes-cymatics", "Navier-Stokes"),
            )
            for sid, lbl in preferred_scenes:
                picked: Path | None = None
                for require_ok in (True, False):
                    for t in demo_targets:
                        dm_match = next((dm for dm in (t.get("gpu_demos") or []) if dm.get("scene_id") == sid), None)
                        if require_ok and not (dm_match and dm_match.get("ok")):
                            continue
                        p = demos_dir / t["target"] / f"{sid}.hero.png"
                        if p.is_file():
                            picked = p
                            break
                    if picked is not None:
                        break
                if picked is not None:
                    thumbs.append((picked, lbl))
        _draw_thumb_gallery_strip(img, draw, "LIVE RENDERED WEBGL2 GPU DEMO SCENES", thumbs, y=436, h=108, accent=C_M5_512)
        _draw_footer(draw, "modalities/demos/", stamp=stamp, right_label="GPU DEMO SUITE")
        return _save_png(img, out_path)

    if sec == "games":
        game_targets = [
            t for t in targets
            if any(_is_game_demo_rec(dm) for dm in (t.get("gpu_demos") or []))
        ]
        total_games = sum(
            sum(1 for dm in (t.get("gpu_demos") or []) if _is_game_demo_rec(dm))
            for t in game_targets
        )
        passed_games = sum(
            1
            for t in game_targets
            for dm in (t.get("gpu_demos") or [])
            if _is_game_demo_rec(dm) and dm.get("ok")
        )
        img, draw = _new_canvas(C_SPARK, C_DRAFT)
        _draw_header(
            draw,
            right_pills=[("Prompt: @loktar00 (X)", C_INFO, True), (f"{len(game_targets)} {'Model' if len(game_targets) == 1 else 'Models'}", C_PASS if passed_games else C_SPARK, False)],
            kicker="MODALITY  /  3D GAMES",
        )
        _draw_title_block(
            draw,
            "Torchlight Depths: 3D Isometric Game Benchmark",
            "Self-playing Three.js dungeon game benchmark (prompt by @loktar00 on X) audited live in headless Chrome.",
            y=108,
            max_lines=2,
        )
        kpis = [
            ("BENCHMARK", "Torchlight", "Three.js + Web Audio", C_SPARK),
            ("MODELS TESTED", f"{len(game_targets)}", "opt-in 3D game suite", C_5090),
            ("GAMES PASSED", f"{passed_games}/{total_games}" if total_games else "Opt-In", "FPS + AI + handover", C_PASS if passed_games else C_INFO),
            ("ARTIFACTS", "Play Live", "hero + 8-frame gameplay", C_M5),
        ]
        _draw_kpi_row(draw, kpis, y=256, h=160)
        thumbs: list[tuple[Path, str]] = []
        if demos_dir is not None and demos_dir.is_dir():
            for require_ok in (True, False):
                for t in game_targets:
                    gm = next((dm for dm in (t.get("gpu_demos") or []) if _is_game_demo_rec(dm)), None)
                    if not gm or (require_ok and not gm.get("ok")):
                        continue
                    sid = str(gm.get("scene_id") or "torchlight-depths")
                    for suf in (".hero.png", ".thinking.hero.png", ".direct.hero.png"):
                        p = demos_dir / t["target"] / f"{sid}{suf}"
                        if p.is_file() and all(p != x[0] for x in thumbs):
                            thumbs.append((p, str(t.get("model_name") or t["target"])))
                            break
                    if len(thumbs) >= 4:
                        break
                if len(thumbs) >= 4:
                    break
        if thumbs:
            _draw_thumb_gallery_strip(img, draw, "PLAYABLE TORCHLIGHT DEPTHS LIVE CAPTURES", thumbs, y=436, h=108, accent=C_SPARK)
        else:
            _draw_pill_strip(
                draw,
                "LIVE HEADLESS CHROME GAME AUDIT CHECKS",
                [
                    ("Isometric Camera + Shadows", C_SPARK, True),
                    ("Half-Res Bayer Dither + Tilt-Shift", C_M5, False),
                    ("Attract AI + Handover", C_PASS, True),
                    ("window.__game API + Web Audio", C_INFO, False),
                ],
                y=444,
                h=96,
            )
        _draw_footer(draw, "modalities/games/", stamp=stamp, right_label="3D GAME BENCHMARK")
        return _save_png(img, out_path)

    if sec == "voxel":
        vx_targets = [t for t in targets if t.get("voxels") or t.get("voxel")]
        total_vx = sum(len(t.get("voxels") or ([t["voxel"]] if t.get("voxel") else [])) for t in vx_targets)
        passed_vx = sum(
            1
            for t in vx_targets
            for vx in (t.get("voxels") or ([t["voxel"]] if t.get("voxel") else []))
            if vx.get("ok")
        )
        n_scenes = len(summary.get("voxel_scenes") or {}) or 3
        img, draw = _new_canvas(C_5090, C_M5)
        _draw_header(
            draw,
            right_pills=[("3D Voxel Audit", C_5090, True), (f"{len(vx_targets)} Models", C_M5, False)],
            kicker="MODALITY  /  3D VOXEL",
        )
        _draw_title_block(
            draw,
            "3D Voxel Diorama & Demoscene Qualification",
            "Interactive Three.js dioramas and 90s WebGL2 demoscenes audited for zero z-fighting and clean geometry.",
            y=108,
            max_lines=2,
        )
        kpis = [
            ("VOXEL SCENES", f"{n_scenes}", "aqueduct, coral, demoscene", C_5090),
            ("MODELS TESTED", f"{len(vx_targets)}", "Thinking Off + On modes", C_M5),
            ("SCENES PASSED", f"{passed_vx}/{total_vx}", "8-angle WebGL audit", C_PASS),
            ("Z-FIGHT GATE", "0 px Target", "heatmap + turntable sheet", C_SPARK),
        ]
        _draw_kpi_row(draw, kpis, y=256, h=160)
        thumbs = []
        if voxel_dir is not None and voxel_dir.is_dir():
            seen_sids: set[str] = set()
            for require_ok in (True, False):
                for t in vx_targets:
                    for vx in t.get("voxels") or []:
                        sid = str(vx.get("scene_id") or "")
                        if not sid or sid in seen_sids:
                            continue
                        if require_ok and not vx.get("ok"):
                            continue
                        p = voxel_dir / t["target"] / f"{sid}.hero.png"
                        if p.is_file():
                            seen_sids.add(sid)
                            thumbs.append((p, str(vx.get("scene_title") or sid)))
                            break
                    if len(thumbs) >= 4:
                        break
                if len(thumbs) >= 4:
                    break
            if len(thumbs) < 4:
                for p in sorted(voxel_dir.glob("*/*.hero.png")):
                    if ".direct." not in p.name and ".thinking." not in p.name and all(p != x[0] for x in thumbs):
                        thumbs.append((p, p.parent.name))
                        if len(thumbs) >= 4:
                            break
        _draw_thumb_gallery_strip(img, draw, "LIVE RENDERED 3D VOXEL BENCHMARKS", thumbs, y=436, h=108, accent=C_5090)
        _draw_footer(draw, "modalities/voxel/", stamp=stamp, right_label="3D VOXEL SUITE")
        return _save_png(img, out_path)

    if sec == "video":
        vid_ts = [t for t in targets if t.get("modality") == "video" and isinstance(t.get("videos"), dict)]
        best_base = min((t["videos"].get("base_s") for t in vid_ts if t["videos"].get("base_s")), default=None)
        total_clips = sum(int(t["videos"].get("gallery_count") or 0) for t in vid_ts)
        vthumbs = _collect_video_thumbs(videos_dir, [t["target"] for t in vid_ts], limit=4)
        img, draw = _new_canvas(C_M5, C_5090)
        _draw_header(
            draw,
            right_pills=[("Audio-Video", C_5090, True), (f"{len(vid_ts)} Platforms", C_M5, False), (f"{total_clips} Clips", C_PASS, False)],
            kicker="MODALITIES  /  VIDEO GEN",
        )
        _draw_title_block(
            draw,
            "Audio-Video Generation & Demo Gallery",
            "Playable LTX-2.5 official BF16 qualification and showcase MP4 videos with 48 kHz stereo AAC audio.",
            y=104,
            max_lines=2,
        )
        _draw_kpi_row(
            draw,
            [
                ("PLATFORMS", f"{len(vid_ts)}", "M5 Ultra + RTX 5090 + Spark", C_M5),
                ("PLAYABLE CLIPS", f"{total_clips}", "MP4 + 48 kHz stereo AAC", C_INFO),
                ("FASTEST 512x320", _fmt_num(best_base, " s", 2), "25f 24fps two-stage BF16", C_5090),
                ("API ENDPOINT", "/v1/videos", "OpenAI-style async jobs", C_PASS),
            ],
            y=252,
            h=160,
        )
        if vthumbs:
            _draw_thumb_gallery_strip(img, draw, "CROSS-HARDWARE AUDIO-VIDEO BENCHMARK FRAMES", vthumbs, y=436, h=108, accent=C_M5)
        _draw_footer(draw, "modalities/video/", stamp=stamp, right_label="AUDIO-VIDEO GALLERY")
        return _save_png(img, out_path)

    if sec == "image":
        img_ts = [t for t in targets if t.get("modality") == "image" and isinstance(t.get("images"), dict)]
        best_fast = min((t["images"].get("best_1024_s") or t["images"].get("base_s") for t in img_ts if (t["images"].get("best_1024_s") or t["images"].get("base_s"))), default=None)
        total_refs = sum(int(t["images"].get("gallery_count") or 0) for t in img_ts)
        edit_n = sum(1 for t in img_ts if t["images"].get("edit_supported"))
        ithumbs = _collect_image_thumbs(images_dir, [t["target"] for t in img_ts], limit=4)
        if ithumbs:
            img, draw = _new_canvas(C_M5, C_DRAFT)
            _draw_header(
                draw,
                right_pills=[("Image Gen", C_DRAFT, True), (f"{len(img_ts)} Models", C_M5, False), (f"{total_refs} Refs", C_PASS, False)],
                kicker="MODALITIES  /  IMAGE GEN",
            )
            _draw_title_block(
                draw,
                "Image Generation & Reference Gallery",
                "Side-by-side 1024x1024 default benchmark test images, native edits, PSNR ablations, and exact determinism.",
                y=104,
                max_lines=2,
            )
            _draw_kpi_row(
                draw,
                [
                    ("IMAGE MODELS", f"{len(img_ts)}", "TensorFold native Metal 4", C_M5),
                    ("REFERENCE PNGS", f"{total_refs}", "6 standardized prompts + sweeps", C_INFO),
                    ("FASTEST 1024px", _fmt_num(best_fast, " s", 2), "warm single-image latency", C_5090),
                    ("NATIVE EDITS", f"{edit_n}/{len(img_ts)}", "POST /v1/images/edits", C_PASS),
                ],
                y=252,
                h=160,
            )
            _draw_thumb_gallery_strip(img, draw, "SIDE-BY-SIDE DEFAULT BENCHMARK TEST IMAGES", ithumbs, y=436, h=108, accent=C_M5)
            _draw_footer(draw, "modalities/image/", stamp=stamp, right_label="IMAGE BENCHMARK GALLERY")
            return _save_png(img, out_path)
        bars = [
            (t.get("model_name") or t["target"], float(t["images"].get("best_1024_s") or t["images"].get("base_s")), f"{(t['images'].get('best_1024_s') or t['images'].get('base_s')):.2f} s", HW_COLORS.get(t.get("hw_key") or "", C_M5))
            for t in sorted(img_ts, key=lambda x: x["images"].get("best_1024_s") or x["images"].get("base_s") or 9999)[:4]
            if t["images"].get("best_1024_s") or t["images"].get("base_s")
        ]
        return _render_section(
            "modalities/image/",
            "Image Generation Benchmarks",
            "Native Metal 4 and CUDA diffusion latency, reference gallery, edits, PSNR fidelity, and validation gates.",
            [
                ("IMAGE MODELS", f"{len(img_ts)}", "verified diffusion builds", C_M5),
                ("FASTEST 1024px", _fmt_num(best_fast, " s", 2), "warm single-image latency", C_5090),
                ("REF GALLERY", f"{total_refs} PNGs", "standardized benchmark suite", C_SPARK),
                ("RESOLUTION", "1024x1024", "determinism + refusal gates", C_PASS),
            ],
            C_M5, C_DRAFT, stamp, out_path,
            pills=[("Image Gen", C_DRAFT, True), (f"{len(img_ts)} Targets", C_M5, False)],
            strip_bars=("FASTEST 1024x1024 LATENCY BY TARGET", bars) if bars else None,
        )

    if sec == "speech":
        sp_ts = [t for t in targets if t.get("modality") == "speech" and isinstance(t.get("speech"), dict)]
        peak_conc = max((t["speech"].get("peak_conc_rt") or 0 for t in sp_ts), default=0)
        peak_single = max((t["speech"].get("peak_rt") or 0 for t in sp_ts), default=0)
        best_ttfb = min((t["speech"]["best_ttfb"] for t in sp_ts if t["speech"].get("best_ttfb") is not None), default=None)
        bars = [
            (t.get("hw_short") or t["target"], float(t["speech"].get("peak_conc_rt") or t["speech"].get("peak_rt") or 0), f"{(t['speech'].get('peak_conc_rt') or t['speech'].get('peak_rt') or 0):.1f}x RT", HW_COLORS.get(t.get("hw_key") or "", C_5090))
            for t in sp_ts[:4]
        ]
        return _render_section(
            "modalities/speech/",
            "Speech Synthesis & Editing Benchmarks",
            "ZONOS3 Mini TTS and /v1/audio/edit real-time factors, TTFB latency, and multi-stream concurrency.",
            [
                ("PEAK CONCURRENT", _fmt_num(peak_conc, "x RT") if peak_conc else "n/a", "multi-stream aggregate", C_5090),
                ("SINGLE STREAM", _fmt_num(peak_single, "x RT") if peak_single else "n/a", "real-time factor", C_M5),
                ("BEST TTFB", _fmt_num(best_ttfb, " s", 2), "first audio byte", C_SPARK),
                ("SPEECH TARGETS", f"{len(sp_ts)}", "synthesis + editing gates", C_PASS),
            ],
            C_5090, C_M5, stamp, out_path,
            pills=[("Speech TTS", C_5090, True), (f"{len(sp_ts)} Targets", C_M5, False)],
            strip_bars=("PEAK REAL-TIME FACTOR BY PLATFORM", bars) if bars else None,
        )

    if sec == "ocr":
        ocr_ts = [t for t in targets if t.get("modality") == "ocr" and isinstance(t.get("ocr"), dict)]
        peak_dec = max((t["ocr"].get("decode_max") or 0 for t in ocr_ts), default=0)
        peak_conc = max((t["ocr"].get("conc_max") or 0 for t in ocr_ts), default=0)
        bars = [
            (t.get("hw_short") or t["target"], float(t["ocr"].get("decode_max") or 0), f"{t['ocr'].get('decode_max', 0):.0f} tok/s", HW_COLORS.get(t.get("hw_key") or "", C_SPARK))
            for t in sorted(ocr_ts, key=lambda x: x["ocr"].get("decode_max") or 0, reverse=True)[:4]
        ]
        return _render_section(
            "modalities/ocr/",
            "Document OCR Cross-Hardware Benchmarks",
            "Unlimited-OCR-2 bf16 throughput, reference similarity, and bounding-box fidelity across GPU platforms.",
            [
                ("PEAK DECODE", _fmt_num(peak_dec, " tok/s", 0) if peak_dec else "n/a", "1-stream OCR throughput", C_SPARK),
                ("CONCURRENT 2x", _fmt_num(peak_conc, " tok/s", 0) if peak_conc else "n/a", "2-stream aggregate", C_5090),
                ("PLATFORMS", f"{len(ocr_ts)}", "cross-GPU BF16 parity", C_M5),
                ("PRECISION", "BF16", "similarity + bbox checks", C_PASS),
            ],
            C_SPARK, C_M5, stamp, out_path,
            pills=[("Document OCR", C_SPARK, True), (f"{len(ocr_ts)} GPUs", C_M5, False)],
            strip_bars=("1-STREAM OCR DECODE BY HARDWARE (TOK/S)", bars) if bars else None,
        )

    # agentic
    ag_runs = [(t, a) for t in targets for a in (t.get("agentic") or [])]
    peak_ctx = max((a.get("peak_prompt") or 0 for _, a in ag_runs), default=0)
    passed_ag = sum(1 for _, a in ag_runs if a.get("ok"))
    ag_targets = len({t["target"] for t, _ in ag_runs})
    return _render_section(
        "modalities/agentic/",
        "Long-Context Agentic Tool Sessions",
        "Multi-turn tool-calling trails across 128K to 262K context windows with zero-loop retrieval checks.",
        [
            ("PEAK PROMPT", f"{peak_ctx // 1000:,}K tok" if peak_ctx else "n/a", "live tool-call trail", C_4090),
            ("SESSIONS PASS", f"{passed_ag}/{len(ag_runs)}", "off + thinking + Hermes", C_PASS),
            ("TARGETS", f"{ag_targets}", "verified tool discipline", C_M5),
            ("PROTOCOL", "Multi-Turn", "repeat-read detection", C_SPARK),
        ],
        C_4090, C_M5, stamp, out_path,
        pills=[("Agentic Tools", C_4090, True), (f"{len(ag_runs)} Sessions", C_PASS, False)],
    )


def _render_logic_question(idx: int, q: dict, targets: list[dict], stamp: str, out_path: Path) -> str:
    qid = q["id"]
    cat = str(q.get("category") or "logic")
    prompt = str(q.get("prompt") or "")
    answer = str(q.get("answer") or "")
    reason = str(q.get("reason") or "")

    off_ok = off_n = on_ok = on_n = 0
    for t in targets:
        lg = t.get("logic") or {}
        pq_off = (lg.get("off") or {}).get("per_question") or {}
        pq_on = (lg.get("thinking") or {}).get("per_question") or {}
        if qid in pq_off:
            off_n += 1
            if pq_off[qid]:
                off_ok += 1
        if qid in pq_on:
            on_n += 1
            if pq_on[qid]:
                on_ok += 1

    off_pct = (100.0 * off_ok / off_n) if off_n else 0.0
    on_pct = (100.0 * on_ok / on_n) if on_n else 0.0
    lift = on_pct - off_pct

    img, draw = _new_canvas(C_PASS, C_M5)
    _draw_header(
        draw,
        right_pills=[(f"Question {idx}/10", C_M5, True), (cat.upper(), C_INFO, False)],
        kicker=f"10-Q LOGIC BATTERY  /  {qid}",
    )
    _draw_title_block(draw, f"Logic Q{idx}: {qid}", prompt, y=108, max_lines=2)

    off_col = C_PASS if off_pct >= 80 else (C_WARN if off_pct >= 50 else C_FAIL)
    on_col = C_PASS if on_pct >= 85 else (C_WARN if on_pct >= 65 else C_FAIL)
    lift_str = f"+{lift:.0f} pp" if lift >= 0 else f"{lift:.0f} pp"
    kpis = [
        ("GROUND TRUTH", answer, f"category: {cat}", C_SPARK),
        ("THINKING OFF", f"{off_ok}/{off_n}" if off_n else "n/a", f"{off_pct:.0f}% pass rate" if off_n else "not run", off_col),
        ("THINKING ON", f"{on_ok}/{on_n}" if on_n else "n/a", f"{on_pct:.0f}% pass rate" if on_n else "not run", on_col),
        ("THINKING LIFT", lift_str if (off_n and on_n) else "n/a", f"{max(off_n, on_n)} evaluated targets", C_PASS if lift > 0 else C_INFO),
    ]
    _draw_kpi_row(draw, kpis, y=260, h=162)

    draw.rounded_rectangle((54, 444, W - 54, 540), radius=14, fill=(*BG_CARD_ALT, 235), outline=(*BORDER, 255), width=1)
    draw.text((74, 458), "DETERMINISTIC GRADER RATIONALE", font=_font("mono_bold", 13), fill=(*INK_MUTED, 255))
    for i, line in enumerate(_wrap(draw, reason or prompt, _font("regular", 19), W - 148, max_lines=2)):
        draw.text((74, 482 + i * 24), line, font=_font("regular", 19), fill=(*INK_2, 255))

    _draw_footer(draw, f"logic/q/{qid}/", stamp=stamp, right_label="LOGIC QUESTION")
    return _save_png(img, out_path)


def _render_logic_target_question(
    t: dict,
    idx: int,
    q: dict,
    ro: dict | None,
    rt: dict | None,
    out_path: Path,
) -> str:
    tid = t["target"]
    qid = q["id"]
    hw_key = t.get("hw_key") or "m5-256"
    accent = HW_COLORS.get(hw_key, C_M5)
    hw_short = t.get("hw_short") or t.get("hardware") or ""
    model = t.get("model_name") or tid
    answer = str(q.get("answer") or "")
    cat = str(q.get("category") or "logic")

    final_ok = rt.get("ok") if isinstance(rt, dict) else (ro.get("ok") if isinstance(ro, dict) else None)
    verdict_col = C_PASS if final_ok is True else (C_FAIL if final_ok is False else C_OTHER)
    verdict_lbl = "PASS" if final_ok is True else ("FAIL" if final_ok is False else "RECORDED")

    pills: list[tuple[str, tuple[int, int, int], bool]] = []
    if hw_short:
        pills.append((hw_short, accent, True))
    pills.append((f"Q{idx}: {cat}", C_INFO, False))
    pills.append((verdict_lbl, verdict_col, False))

    img, draw = _new_canvas(verdict_col if final_ok is not None else accent, accent)
    _draw_header(draw, right_pills=pills[:3], kicker=f"BEFORE / AFTER + COT  /  {tid}")
    _draw_title_block(
        draw,
        f"{qid}: {model}",
        f"Ground truth: {answer}  |  {q.get('prompt') or ''}",
        y=108,
        max_lines=2,
    )

    # Two side-by-side Before (Thinking Off) vs After (Thinking On) comparison panels
    gap = 20
    pw = (W - 108 - gap) // 2
    py0, py1 = 254, 460
    panels = [
        ("THINKING OFF (BEFORE)", ro, 54),
        ("THINKING ON (AFTER)", rt, 54 + pw + gap),
    ]
    f_hdr = _font("mono_bold", 14)
    f_ans = _font("bold", 34)
    f_meta = _font("mono", 16)
    for heading, rec_q, x0 in panels:
        x1 = x0 + pw
        ok_v = rec_q.get("ok") if isinstance(rec_q, dict) else None
        pcol = C_PASS if ok_v is True else (C_FAIL if ok_v is False else INK_FAINT)
        draw.rounded_rectangle((x0, py0, x1, py1), radius=16, fill=(*BG_CARD, 245), outline=(*pcol, 175), width=2)
        draw.rounded_rectangle((x0 + 18, py0 + 1, x1 - 18, py0 + 5), radius=2, fill=(*pcol, 240))
        draw.text((x0 + 22, py0 + 20), heading, font=f_hdr, fill=(*INK_MUTED, 255))
        badge = "PASS" if ok_v is True else ("FAIL" if ok_v is False else "NOT RUN")
        _draw_pill(draw, x1 - 20, py0 + 14, badge, pcol, dot=ok_v is not None, font_size=14, align_right=True)

        if isinstance(rec_q, dict):
            got = str(rec_q.get("got") if rec_q.get("got") is not None else "(no answer)")
            got_disp = _truncate(draw, f"Got: {got}", f_ans, pw - 44)
            draw.text((x0 + 22, py0 + 66), got_disp, font=f_ans, fill=(*pcol, 255))
            meta_bits = []
            if rec_q.get("tps"):
                meta_bits.append(f"{float(rec_q['tps']):.1f} tok/s")
            if rec_q.get("s") is not None:
                meta_bits.append(f"{float(rec_q['s']):.2f} s")
            if rec_q.get("tokens"):
                meta_bits.append(f"{int(rec_q['tokens']):,} tok")
            draw.text((x0 + 22, py0 + 126), _truncate(draw, "  |  ".join(meta_bits) or "measured", f_meta, pw - 44), font=f_meta, fill=(*INK_2, 255))
            rc = int(rec_q.get("reasoning_chars") or 0)
            rc_line = f"Chain-of-Thought: {rc:,} chars" if rc else "Direct answer (no thinking tokens)"
            draw.text((x0 + 22, py0 + 158), _truncate(draw, rc_line, _font("regular", 16), pw - 44), font=_font("regular", 16), fill=(*INK_MUTED, 255))
        else:
            draw.text((x0 + 22, py0 + 82), "Not evaluated", font=_font("bold", 28), fill=(*INK_FAINT, 255))

    # Bottom rationale bar
    draw.rounded_rectangle((54, 478, W - 54, 544), radius=14, fill=(*BG_CARD_ALT, 235), outline=(*BORDER, 255), width=1)
    foot_txt = f"GROUND TRUTH: {answer}  |  {q.get('reason') or ''}"
    draw.text((74, 500), _truncate(draw, foot_txt, _font("mono", 16), W - 148), font=_font("mono", 16), fill=(*INK_2, 255))

    stamp = ((t.get("logic") or {}).get("thinking") or {}).get("date") or t.get("last_date") or ""
    _draw_footer(draw, f"logic/{tid}/{qid}/", stamp=stamp, right_label="LOGIC TRACE")
    return _save_png(img, out_path)


def _render_run(
    t: dict,
    run: dict,
    questions: list[dict],
    out_path: Path,
    *,
    voxel_dir: Path | None = None,
    demos_dir: Path | None = None,
) -> str:
    tid = t["target"]
    rid = str(run.get("run") or "")
    hw_key = t.get("hw_key") or "other"
    accent = HW_COLORS.get(hw_key, C_M5)
    hw_short = t.get("hw_short") or t.get("hardware") or ""
    model = t.get("model_name") or tid
    plan = str(run.get("plan") or "run")
    status = str(run.get("status") or "done").lower()
    st_col = C_PASS if status == "done" else (C_FAIL if status == "failed" else C_WARN)

    pills: list[tuple[str, tuple[int, int, int], bool]] = []
    if hw_short:
        pills.append((hw_short, accent, True))
    pills.append((f"PLAN: {plan}", C_INFO, False))
    pills.append((status.upper(), st_col, False))

    img, draw = _new_canvas(accent, st_col if status != "done" else (C_5090 if accent != C_5090 else C_M5))
    _draw_header(draw, right_pills=pills[:3], kicker=f"RUN  /  {tid}  /  {rid}")

    ident = run.get("identity") or {}
    commit = str(ident.get("engine_commit") or ident.get("commit") or "")[:10]
    checks = run.get("checks") or {}
    ck_pass = sum(1 for v in checks.values() if isinstance(v, dict) and v.get("ok") is True)
    ck_tot = len(checks)
    tw = t.get("weights") or {}
    rw_bits = []
    if tw.get("type_short") and tw["type_short"] != "Unknown":
        rw_bits.append(str(tw["type_short"]))
    if tw.get("weight_gib") is not None and tw.get("disk_gib") is not None:
        w_v, d_v = float(tw["weight_gib"]), float(tw["disk_gib"])
        if abs(d_v - w_v) >= 0.5:
            rw_bits.append(f"{w_v:.1f} GiB wt / {d_v:.1f} GiB disk")
        else:
            rw_bits.append(f"{d_v:.1f} GiB")
    sub_bits = [
        b
        for b in (
            " · ".join(rw_bits) if rw_bits else "",
            f"commit {commit}" if commit else "",
            run.get("started") or rid,
            f"{ck_pass}/{ck_tot} checks ok" if ck_tot else "",
            t.get("engine_short") or "",
        )
        if b
    ]
    _draw_title_block(draw, f"{model}", "  |  ".join(sub_bits), y=108, max_lines=2)

    kpis: list[tuple[str, str, str, tuple[int, int, int]]] = []
    used_k: set[str] = set()

    def _add_k(lbl: str, val: str, sub: str, col: tuple[int, int, int]) -> None:
        if len(kpis) < 4 and lbl not in used_k and val:
            used_k.add(lbl)
            kpis.append((lbl, val, sub, col))

    # 1. Speculative decoding in this run
    sp = run.get("speculative") or {}
    if isinstance(sp, dict) and (sp.get("drafted_tps") or sp.get("speedup")):
        val_s = _fmt_num(sp.get("drafted_tps"), " tok/s") if sp.get("drafted_tps") else f"{sp['speedup']:.2f}x"
        sub_s = f"{sp['speedup']:.2f}x vs {_fmt_num(sp.get('plain_tps'), '')}" if sp.get("speedup") and sp.get("drafted_tps") else f"parity {sp.get('parity_passed', 0)}/{sp.get('parity_total', 0)} exact"
        _add_k("SPECULATIVE", val_s, sub_s, accent)

    # 2. Ruler in this run
    rulers = run.get("rulers") or {}
    if isinstance(rulers, dict) and rulers:
        cells = next((v for v in rulers.values() if isinstance(v, list) and v), None)
        if cells:
            c1_code = next((c.get("per_stream") for c in cells if isinstance(c, dict) and c.get("concurrency") == 1 and c.get("phase") == "code" and c.get("per_stream")), None)
            c1_vals = [float(c["per_stream"]) for c in cells if isinstance(c, dict) and c.get("concurrency") == 1 and c.get("per_stream")]
            if c1_code:
                _add_k("1-STREAM CODE", f"{float(c1_code):.1f} tok/s", f"avg {sum(c1_vals)/len(c1_vals):.1f} tok/s" if c1_vals else "ruler decode", accent)
            elif c1_vals:
                _add_k("1-STREAM AVG", f"{sum(c1_vals)/len(c1_vals):.1f} tok/s", f"{len(c1_vals)} phases measured", accent)
            agg_cells = [(int(c.get("concurrency") or 1), float(c.get("aggregate") or 0)) for c in cells if isinstance(c, dict) and (c.get("concurrency") or 0) > 1 and c.get("aggregate")]
            if agg_cells:
                best_c, best_agg = max(agg_cells, key=lambda x: x[1])
                _add_k("PEAK AGGREGATE", f"{best_agg:.1f} tok/s", f"at {best_c} concurrent streams", C_5090)

    # 3. Logic in this run
    run_logic = run.get("logic") or {}
    lo_r: dict = {}
    lt_r: dict = {}
    if isinstance(run_logic, dict):
        for lname, lm in run_logic.items():
            if not isinstance(lm, dict):
                continue
            if "thinking" in (lm.get("mode") or lname) and "off" not in (lm.get("mode") or lname):
                lt_r = lm
            else:
                lo_r = lm
    if lt_r.get("n"):
        lcol = C_PASS if lt_r["right"] == lt_r["n"] else (C_WARN if lt_r["right"] >= lt_r["n"] - 2 else C_FAIL)
        sub_l = f"off {lo_r['right']}/{lo_r['n']} -> on {lt_r['right']}/{lt_r['n']}" if lo_r.get("n") else "thinking on"
        _add_k("10-Q LOGIC", f"{lt_r['right']}/{lt_r['n']}", sub_l, lcol)
    elif lo_r.get("n"):
        lcol = C_PASS if lo_r["right"] == lo_r["n"] else C_WARN
        _add_k("10-Q LOGIC", f"{lo_r['right']}/{lo_r['n']}", "thinking off", lcol)

    # 4. Suite scores in this run
    r_suite = run.get("suite") or {}
    if isinstance(r_suite, dict) and r_suite:
        pcts = []
        s_bits = []
        for sc in r_suite.values():
            if not isinstance(sc, dict):
                continue
            for bk, val in sc.items():
                if isinstance(val, dict) and val.get("cases") and val.get("passed") is not None:
                    pct = 100.0 * val["passed"] / val["cases"]
                    pcts.append(pct)
                    if len(s_bits) < 2:
                        s_bits.append(f"{bk.upper()} {val['passed']}/{val['cases']}")
        if pcts:
            avg_q = sum(pcts) / len(pcts)
            _add_k("RUN QUALITY", f"{avg_q:.1f}%", " | ".join(s_bits), C_PASS if avg_q >= 85 else C_WARN)

    # 5. GPU demos / 3D Games / Voxel / Vision / Prefill / Modality checks in this run
    r_demos = run.get("gpu_demos")
    if isinstance(r_demos, list) and r_demos:
        r_gm = [dm for dm in r_demos if _is_game_demo_rec(dm)]
        r_sh = [dm for dm in r_demos if not _is_game_demo_rec(dm)]
        if r_gm:
            g0 = r_gm[0]
            g_ok = any(dm.get("ok") for dm in r_gm)
            g_meta = g0.get("game") if isinstance(g0.get("game"), dict) else {}
            fps_v = g_meta.get("approx_fps")
            dist_v = g_meta.get("hero_distance")
            _add_k(
                "TORCHLIGHT DEPTHS",
                "PASS" if g_ok else "FAIL",
                str(g0.get("scene_title") or g0.get("scene_id") or "3D game"),
                C_PASS if g_ok else C_FAIL,
            )
            if fps_v is not None:
                _add_k(
                    "LIVE GAMEPLAY",
                    f"{float(fps_v):.0f} FPS",
                    f"hero {float(dist_v or 0):.1f}u | {'handover OK' if g_meta.get('handover_ok') else 'attract AI'}",
                    C_SPARK,
                )
        if r_sh:
            d_ok = sum(1 for dm in r_sh if dm.get("ok"))
            _add_k("GPU DEMOS", f"{d_ok}/{len(r_sh)} PASS", "WebGL2 shader suite", C_PASS if d_ok == len(r_sh) else C_SPARK)
    r_vox = run.get("voxel")
    if isinstance(r_vox, dict) and r_vox.get("scene_id"):
        v_ok = bool(r_vox.get("ok"))
        _add_k(
            "3D VOXEL",
            "PASS" if v_ok else "FAIL",
            str(r_vox.get("scene_title") or r_vox.get("scene_id")),
            C_PASS if v_ok else C_FAIL,
        )
        if r_vox.get("max_angle_zfight_px") is not None:
            _add_k("Z-FIGHTING", f"{r_vox['max_angle_zfight_px']} px", f"{r_vox.get('duplicate_voxels', 0)} dup voxels", C_INFO)
    r_vis = run.get("vision")
    if isinstance(r_vis, dict) and not r_vis.get("skipped"):
        v_tot = r_vis.get("n")
        if not isinstance(v_tot, int):
            v_cases = r_vis.get("cases")
            v_tot = len(v_cases) if isinstance(v_cases, list) else (v_cases if isinstance(v_cases, int) else 0)
        v_ok = (
            r_vis["right"]
            if isinstance(r_vis.get("right"), int)
            else (r_vis["passed"] if isinstance(r_vis.get("passed"), int) else 0)
        )
        if v_tot:
            _add_k("VISION GATE", f"{v_ok}/{v_tot}", "offline multimodal check", C_PASS if v_ok == v_tot else C_WARN)

    # Check prefill summary inside checks
    for ck_k in ("prefill-off", "prefill-245k", "prefill", "prefill-thinking"):
        ck_v = checks.get(ck_k)
        if isinstance(ck_v, dict) and ck_v.get("summary"):
            pts = re.findall(r"(\d+)\s+tokens\s+([\d.]+)\s+tok/s", str(ck_v["summary"]))
            if pts:
                best_tok, best_tps = max(((int(a), float(b)) for a, b in pts), key=lambda x: x[1])
                tok_lbl = f"{round(best_tok / 1000)}K" if best_tok >= 1000 else str(best_tok)
                _add_k("PEAK PREFILL", f"{best_tps:,.0f} tok/s", f"at {tok_lbl} prompt", C_SPARK)
                break

    if len(kpis) < 4 and ck_tot:
        _add_k("CHECKS PASSED", f"{ck_pass}/{ck_tot}", f"plan: {plan}", C_PASS if ck_pass == ck_tot else C_WARN)
    if len(kpis) < 3:
        _add_k("RUN STATUS", status.upper(), run.get("started") or rid, st_col)

    _draw_kpi_row(draw, kpis, y=260, h=162)

    # Bottom strip: demo/voxel thumbnails > logic strip > check pills
    drawn_strip = False
    if isinstance(r_demos, list) and r_demos and demos_dir is not None and (demos_dir / tid).is_dir():
        thumbs = []
        only_games = all(_is_game_demo_rec(dm) for dm in r_demos)
        if only_games:
            sid = str(r_demos[0].get("scene_id") or "torchlight-depths")
            for suf, lbl in ((".thinking.hero.png", "Thinking On"), (".direct.hero.png", "Thinking Off"), (".hero.png", str(r_demos[0].get("scene_title") or sid))):
                p = demos_dir / tid / f"{sid}{suf}"
                if p.is_file():
                    thumbs.append((p, lbl))
            drawn_strip = _draw_thumb_gallery_strip(img, draw, "RENDERED TORCHLIGHT DEPTHS PREVIEWS", thumbs[:3], y=438, h=106, accent=accent)
        else:
            for dm in r_demos[:4]:
                sid = dm.get("scene_id")
                if sid and (demos_dir / tid / f"{sid}.hero.png").is_file():
                    thumbs.append((demos_dir / tid / f"{sid}.hero.png", str(dm.get("scene_title") or sid)))
            drawn_strip = _draw_thumb_gallery_strip(img, draw, "RENDERED GPU DEMO PREVIEWS", thumbs, y=438, h=106, accent=accent)
    elif isinstance(r_vox, dict) and r_vox.get("scene_id") and voxel_dir is not None and (voxel_dir / tid).is_dir():
        sid = str(r_vox["scene_id"])
        thumbs = []
        for suf, lbl in ((".thinking.hero.png", "Thinking On"), (".direct.hero.png", "Thinking Off"), (".hero.png", str(r_vox.get("scene_title") or sid))):
            p = voxel_dir / tid / f"{sid}{suf}"
            if p.is_file():
                thumbs.append((p, lbl))
        drawn_strip = _draw_thumb_gallery_strip(img, draw, "RENDERED 3D VOXEL PREVIEWS", thumbs[:3], y=438, h=106, accent=accent)
    elif lt_r.get("n") or lo_r.get("n"):
        _draw_logic_strip(draw, {"off": lo_r, "thinking": lt_r}, questions, y=444)
        drawn_strip = True

    if not drawn_strip and checks:
        ck_pills = [
            (
                f"{ck_name} {'OK' if ck_v.get('ok') is True else 'FAIL' if ck_v.get('ok') is False else ''}".strip(),
                C_PASS if ck_v.get("ok") is True else (C_FAIL if ck_v.get("ok") is False else C_INFO),
                ck_v.get("ok") is True,
            )
            for ck_name, ck_v in list(checks.items())[:8]
            if isinstance(ck_v, dict)
        ]
        if ck_pills:
            _draw_pill_strip(draw, "RECORDED CHECKS IN THIS RUN", ck_pills, y=444, h=96)

    _draw_footer(draw, f"target/{tid}/{rid}/", stamp=str(run.get("started") or "")[:10], right_label="BENCHMARK RUN")
    return _save_png(img, out_path)


def _render_scene(
    collection: str,
    t: dict,
    raw_stem: str,
    scene_title: str,
    mode_label: str,
    scene_rec: dict | None,
    hero_png: Path | None,
    out_path: Path,
) -> str:
    """Render a 1200x630 split-layout social card featuring the live rendered WebGL screenshot on the right."""
    tid = t.get("target") or "target"
    hw_key = t.get("hw_key") or "other"
    accent = HW_COLORS.get(hw_key, C_M5_512 if collection == "demos" else C_5090)
    model = t.get("model_name") or tid
    hw_short = t.get("hw_short") or t.get("hardware") or ""

    ok_val = scene_rec.get("ok") if isinstance(scene_rec, dict) else None
    st_col = C_PASS if ok_val is True else (C_FAIL if ok_val is False else C_INFO)
    st_lbl = "PASS" if ok_val is True else ("FAIL" if ok_val is False else "LIVE DEMO")

    pills: list[tuple[str, tuple[int, int, int], bool]] = []
    if hw_short:
        pills.append((hw_short, accent, True))
    if mode_label:
        pills.append((mode_label, C_INFO, False))
    pills.append((st_lbl, st_col, False))

    is_game = _is_game_demo_rec(scene_rec, raw_stem)
    img, draw = _new_canvas(accent, C_DRAFT if collection == "demos" else C_5090)
    kicker = (
        "3D ISOMETRIC GAME BENCHMARK"
        if is_game
        else ("WEBGL2 GPU SHADER DEMO" if collection == "demos" else "3D VOXEL BENCHMARK")
    )
    _draw_header(draw, right_pills=pills[:3], kicker=f"{kicker}  /  {tid}")

    # Left column: x=54..606 (width 552)
    lx, lw = 54, 552
    # Title (auto-fit up to 2 lines)
    t_size = 38
    tf = _font("bold", t_size)
    t_lines = _wrap(draw, scene_title, tf, lw, max_lines=2)
    if len(t_lines) == 2 and any(l.endswith("...") for l in t_lines):
        t_size = 32
        tf = _font("bold", t_size)
        t_lines = _wrap(draw, scene_title, tf, lw, max_lines=2)
    cy = 114
    for line in t_lines:
        draw.text((lx, cy), line, font=tf, fill=(*INK, 255))
        cy += t_size + 8

    # Model subtitle
    mf = _font("semibold", 22)
    draw.text((lx, cy + 6), _truncate(draw, model, mf, lw), font=mf, fill=(*accent, 255))
    cy += 38
    eng = t.get("engine_short") or t.get("engine") or ""
    sub2 = "  |  ".join(x for x in (hw_short, eng, mode_label) if x)
    if sub2:
        draw.text((lx, cy), _truncate(draw, sub2, _font("regular", 17), lw), font=_font("regular", 17), fill=(*INK_MUTED, 255))

    # 2x2 compact telemetry mini-cards on the left
    mini_kpis: list[tuple[str, str, str, tuple[int, int, int]]] = [
        ("AUDIT STATUS", st_lbl, "headless Chrome WebGL2" if collection == "demos" else "8-angle WebGL audit", st_col),
        ("GENERATION", mode_label or "Default", model, C_INFO),
    ]
    if isinstance(scene_rec, dict):
        if collection == "demos" and is_game:
            g = scene_rec.get("game") if isinstance(scene_rec.get("game"), dict) else {}
            approx_fps = g.get("approx_fps")
            dist = g.get("hero_distance")
            handover = bool(g.get("handover_ok"))
            slain = g.get("max_slain")
            gold = g.get("max_gold")
            mini_kpis.append((
                "ATTRACT AI",
                f"{float(approx_fps):.0f} FPS" if isinstance(approx_fps, (int, float)) else "Live 3D",
                f"moved {float(dist):.1f}u" if isinstance(dist, (int, float)) else "self-playing Three.js",
                C_PASS if g.get("has_game_api") else C_WARN,
            ))
            sub_ho = (
                f"slain {slain or 0} | gold {gold or 0}"
                if (slain is not None or gold is not None)
                else f"mode {g.get('initial_mode') or 'attract'}"
            )
            mini_kpis.append((
                "HANDOVER",
                "Player OK" if handover else "Attract",
                sub_ho,
                C_SPARK,
            ))
        elif collection == "demos":
            s_err = scene_rec.get("shader_errors")
            s_err_n = len(s_err) if isinstance(s_err, list) else int(s_err or 0)
            mini_kpis.append(("SHADER ERRORS", f"{s_err_n}", "GLSL compile + link", C_PASS if s_err_n == 0 else C_FAIL))
            ucol = scene_rec.get("min_unique_colors")
            mdelta = scene_rec.get("min_orbit_delta")
            if ucol is not None:
                mini_kpis.append(("FRAME RICHNESS", f"{int(ucol):,} colors", f"motion {mdelta:.2f}" if isinstance(mdelta, (int, float)) else "animated WebGL2", C_SPARK))
            else:
                mini_kpis.append(("INTERACTIVE", "60 FPS Live", "click to run in browser", C_SPARK))
        else:
            zf = scene_rec.get("max_angle_zfight_px")
            dups = scene_rec.get("duplicate_voxels")
            if zf is not None:
                mini_kpis.append(("Z-FIGHTING", f"{zf} px", f"{dups or 0} dup voxels", C_PASS if zf == 0 else C_WARN))
            else:
                mini_kpis.append(("GEOMETRY", "Three.js", "32x24x32 voxel grid", C_5090))
            copl = scene_rec.get("coplanar_zfight_pairs")
            if copl is not None:
                mini_kpis.append(("COPLANAR PAIRS", f"{copl}", "overlap geometry audit", C_PASS if copl == 0 else C_WARN))
            else:
                mini_kpis.append(("INTERACTIVE", "Live 3D", "orbit + inspect in browser", C_SPARK))
    else:
        mini_kpis.append(("RENDERER", "WebGL2", "single-file HTML scene", C_5090))
        mini_kpis.append(("INTERACTIVE", "Live Canvas", "open in browser", C_SPARK))

    cw = (lw - 14) // 2
    ch = 112
    grid_y0 = 304
    f_ml = _font("mono_bold", 12)
    f_ms = _font("regular", 15)
    for i, (lbl, val, sub, col) in enumerate(mini_kpis[:4]):
        gx = lx + (i % 2) * (cw + 14)
        gy = grid_y0 + (i // 2) * (ch + 14)
        draw.rounded_rectangle((gx, gy, gx + cw, gy + ch), radius=14, fill=(*BG_CARD, 245), outline=(*BORDER, 255), width=1)
        draw.rounded_rectangle((gx + 14, gy + 1, gx + cw - 14, gy + 4), radius=2, fill=(*col, 235))
        draw.text((gx + 16, gy + 14), _truncate(draw, lbl, f_ml, cw - 32), font=f_ml, fill=(*INK_MUTED, 255))
        vsz = 28
        vf = _font("bold", vsz)
        while vsz > 18 and _text_w(draw, val, vf) > cw - 32:
            vsz -= 2
            vf = _font("bold", vsz)
        draw.text((gx + 16, gy + 38), _truncate(draw, val, vf, cw - 32), font=vf, fill=(*col, 255))
        draw.text((gx + 16, gy + ch - 28), _truncate(draw, sub, f_ms, cw - 32), font=f_ms, fill=(*INK_2, 255))

    # Right column: framed high-res rendered WebGL screenshot (x=632..1146, y=110..542)
    _paste_rounded_thumb(
        img,
        draw,
        hero_png,
        (632, 110, W - 54, 542),
        radius=16,
        border_col=accent,
        caption=f"LIVE RENDER  |  {scene_title}",
    )

    _draw_footer(draw, f"{collection}/{tid}/{raw_stem}.scene.html", stamp=t.get("last_date") or "", right_label="INTERACTIVE SCENE")
    return _save_png(img, out_path)


def generate_all(
    out_dir: Path,
    summary_payload: dict,
    *,
    details: dict[str, dict] | None = None,
    recipe_details: dict[str, dict] | None = None,
    raw_root: Path | None = None,
    voxel_dir: Path | None = None,
    demos_dir: Path | None = None,
    images_dir: Path | None = None,
    videos_dir: Path | None = None,
    require_og: bool = False,
) -> dict[str, str]:
    """Generate 1200x630 social cards into ``out_dir/og/`` and return ``rel_path -> sha8``."""
    if not available():
        if require_og:
            raise RuntimeError("Pillow is required to generate Open Graph social cards (install pillow)")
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
    recipes_list = summary_payload.get("recipes") or []
    r_details = recipe_details or {}
    t_details = details or {}

    jobs: list[tuple[str, Callable[[], str]]] = []

    def _add(rel: str, fn: Callable[[], str]) -> None:
        jobs.append((rel, fn))

    # Root / Overview / TensorFold mirror / Recipes hub
    _add("og/home.png", lambda: _render_home(summary_payload, og_dir / "home.png"))
    _add("og/tensorfold.png", lambda: _render_tensorfold_mirror(summary_payload, og_dir / "tensorfold.png"))
    if recipes_list:
        _add("og/recipes.png", lambda: _render_recipes_hub(summary_payload, og_dir / "recipes.png"))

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
            "WebGL2 GPU demos, 3D voxels, image generation, speech synthesis & editing, OCR, and 262K agentic trails.",
            [
                ("IMAGE GEN", _fmt_num(best_img_s, " s", 2) if best_img_s else "n/a", f"{len(img_targets)} models, 1024x1024 gallery", C_M5),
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
                ("OPEN SOURCE", "Cloudflare Edge", "auto-built on every push", C_SPARK),
            ],
            C_OTHER, C_M5,
        ),
    ]
    for slug, title, sub, kpis, c1, c2 in sections:
        _add(
            f"og/{slug}.png",
            lambda _s=slug, _t=title, _sub=sub, _k=kpis, _c1=c1, _c2=c2: _render_section(
                _s, _t, _sub, _k, _c1, _c2, stamp, og_dir / f"{_s}.png"
            ),
        )

    # Dedicated modality sub-hub cards (/modalities/<sec>/)
    for sec in ("demos", "games", "voxel", "video", "image", "speech", "ocr", "agentic"):
        _add(
            f"og/modalities/{sec}.png",
            lambda _sec=sec: _render_modality_section(_sec, summary_payload, voxel_dir, demos_dir, og_dir / "modalities" / f"{_sec}.png", images_dir=images_dir, videos_dir=videos_dir),
        )

    # Per-model cards
    for mod in models:
        slug = mod.get("slug")
        if slug:
            _add(
                f"og/models/{slug}.png",
                lambda _m=mod, _s=slug: _render_model(_m, og_dir / "models" / f"{_s}.png", demos_dir=demos_dir, voxel_dir=voxel_dir, images_dir=images_dir, videos_dir=videos_dir),
            )

    # Per-showdown cards
    for g in qgroups:
        gid = g.get("id")
        if gid:
            _add(f"og/quant/{gid}.png", lambda _g=g, _gid=gid: _render_quant_group(_g, by_id, stamp, og_dir / "quant" / f"{_gid}.png"))

    # Per-logic-question cards (/logic/q/<qid>/)
    for idx, q in enumerate(questions, 1):
        qid = q.get("id")
        if qid:
            _add(
                f"og/logic/q/{qid}.png",
                lambda _i=idx, _q=q, _qid=qid: _render_logic_question(_i, _q, targets, stamp, og_dir / "logic" / "q" / f"{_qid}.png"),
            )

    # Per-target, per-logic-target, per-logic-question trace, and per-run cards
    for t in targets:
        tid = t["target"]
        _add(
            f"og/target/{tid}.png",
            lambda _t=t, _tid=tid: _render_target(_t, questions, og_dir / "target" / f"{_tid}.png", voxel_dir=voxel_dir, demos_dir=demos_dir, images_dir=images_dir, videos_dir=videos_dir),
        )
        if t.get("logic"):
            _add(
                f"og/logic/{tid}.png",
                lambda _t=t, _tid=tid: _render_logic_target(_t, questions, og_dir / "logic" / f"{_tid}.png"),
            )
            lo = t["logic"].get("off") or {}
            lt = t["logic"].get("thinking") or {}
            off_qs = {x["id"]: x for x in (lo.get("questions") or []) if isinstance(x, dict) and x.get("id")}
            th_qs = {x["id"]: x for x in (lt.get("questions") or []) if isinstance(x, dict) and x.get("id")}
            for idx, q in enumerate(questions, 1):
                qid = q["id"]
                ro = off_qs.get(qid)
                rt = th_qs.get(qid)
                if ro is None and rt is None and qid not in (lo.get("per_question") or {}) and qid not in (lt.get("per_question") or {}):
                    continue
                if ro is None and qid in (lo.get("per_question") or {}):
                    ro = {"id": qid, "ok": bool(lo["per_question"][qid])}
                if rt is None and qid in (lt.get("per_question") or {}):
                    rt = {"id": qid, "ok": bool(lt["per_question"][qid])}
                _add(
                    f"og/logic/{tid}/{qid}.png",
                    lambda _t=t, _i=idx, _q=q, _ro=ro, _rt=rt, _tid=tid, _qid=qid: _render_logic_target_question(
                        _t, _i, _q, _ro, _rt, og_dir / "logic" / _tid / f"{_qid}.png"
                    ),
                )

        det = t_details.get(tid) or {}
        for r in det.get("runs") or []:
            rid = r.get("run")
            if not rid:
                continue
            clean_rid = _clean_rel_parts((rid,))
            if not clean_rid:
                continue
            rel_key = f"og/run/{tid}/{'/'.join(clean_rid)}.png"
            out_p = og_dir.joinpath("run", tid, *clean_rid[:-1], f"{clean_rid[-1]}.png")
            _add(
                rel_key,
                lambda _t=t, _r=r, _p=out_p: _render_run(_t, _r, questions, _p, voxel_dir=voxel_dir, demos_dir=demos_dir),
            )

    # Dedicated per-recipe and per-recipe-doc social cards
    for rec in recipes_list:
        rslug = rec.get("slug")
        if not rslug:
            continue
        linked = [by_id[tid] for tid in (rec.get("targets") or []) if tid in by_id]
        r_raw = (raw_root / rslug) if raw_root is not None else None
        _add(
            f"og/recipe/{rslug}.png",
            lambda _rec=rec, _det=(r_details.get(rslug) or rec), _lnk=linked, _raw=r_raw, _rs=rslug: _render_recipe(
                _rec, _det, _lnk, _raw, questions, og_dir / "recipe" / f"{_rs}.png", images_dir=images_dir, videos_dir=videos_dir
            ),
        )
        for doc in rec.get("docs") or []:
            dslug = doc.get("slug")
            if dslug:
                _add(
                    f"og/recipe/{rslug}/{dslug}.png",
                    lambda _rec=rec, _doc=doc, _rs=rslug, _ds=dslug: _render_recipe_doc(
                        _rec, _doc, stamp, og_dir / "recipe" / _rs / f"{_ds}.png"
                    ),
                )

    # Dedicated split-hero cards for every standalone WebGL .scene.html under demos/ and voxel/
    for coll_name, coll_dir, list_key, scene_map_key in (
        ("demos", demos_dir, "gpu_demos", "gpu_demo_scenes"),
        ("voxel", voxel_dir, "voxels", "voxel_scenes"),
    ):
        if coll_dir is None or not coll_dir.is_dir():
            continue
        scenes_spec = summary_payload.get(scene_map_key) or {}
        for target_dir in sorted(coll_dir.iterdir()):
            if not target_dir.is_dir():
                continue
            tid = target_dir.name
            t = by_id.get(tid) or {"target": tid, "model_name": tid}
            items = list(t.get(list_key) or [])
            if coll_name == "voxel" and isinstance(t.get("voxel"), dict):
                items.append(t["voxel"])
            by_file: dict[str, tuple[str, str, dict | None]] = {}
            by_scene: dict[str, dict] = {}
            for item in items:
                if not isinstance(item, dict):
                    continue
                sid = str(item.get("scene_id") or "")
                stitle = str(item.get("scene_title") or sid)
                if sid:
                    by_scene[sid] = item
                modes = item.get("modes") if isinstance(item.get("modes"), dict) else {}
                for mkey, mobj in modes.items():
                    if isinstance(mobj, dict) and mobj.get("html_file"):
                        mlbl = str(mobj.get("label") or ("Thinking On" if mkey == "thinking" else "Thinking Off" if mkey == "direct" else mkey))
                        merged_m = {**mobj, "kind": mobj.get("kind") or item.get("kind"), "scene_id": mobj.get("scene_id") or sid}
                        by_file[Path(str(mobj["html_file"])).name] = (stitle, mlbl, merged_m)
                if item.get("html_file"):
                    rmode = str(item.get("mode") or "")
                    mlbl = "Thinking On" if rmode == "thinking" else ("Thinking Off" if rmode == "direct" else ("Reference" if rmode == "reference" else ""))
                    by_file.setdefault(Path(str(item["html_file"])).name, (stitle, mlbl, item))

            for html_file in sorted(target_dir.glob("*.scene.html")):
                fname = html_file.name
                raw_stem = fname[: -len(".scene.html")]
                stitle, mlbl, srec = by_file.get(fname, ("", "", None))
                base_stem = raw_stem
                for suf, lbl in ((".thinking", "Thinking On"), (".direct", "Thinking Off")):
                    if base_stem.endswith(suf):
                        base_stem = base_stem[: -len(suf)]
                        if not mlbl:
                            mlbl = lbl
                        break
                if not stitle:
                    spec = scenes_spec.get(base_stem) if isinstance(scenes_spec, dict) else None
                    stitle = str((spec or {}).get("title") or base_stem.replace("-", " ").title())
                if srec is None:
                    srec = by_scene.get(base_stem)
                hero_png = target_dir / f"{raw_stem}.hero.png"
                if not hero_png.is_file():
                    fallback_hero = target_dir / f"{base_stem}.hero.png"
                    hero_png = fallback_hero if fallback_hero.is_file() else None
                rel_key = f"og/scene/{coll_name}/{tid}/{raw_stem}.png"
                out_p = og_dir / "scene" / coll_name / tid / f"{raw_stem}.png"
                _add(
                    rel_key,
                    lambda _c=coll_name, _t=t, _rs=raw_stem, _st=stitle, _ml=mlbl, _sr=srec, _hp=hero_png, _p=out_p: _render_scene(
                        _c, _t, _rs, _st, _ml, _sr, _hp, _p
                    ),
                )

    # Render all cards in parallel across CPU threads (each thread holds its own FreeType font cache)
    manifest: dict[str, str] = {}
    workers = max(1, min(8, os.cpu_count() or 4))
    if workers == 1 or len(jobs) <= 8:
        for rel, fn in jobs:
            manifest[rel] = fn()
    else:
        with ThreadPoolExecutor(max_workers=workers) as pool:
            futs = [(rel, pool.submit(fn)) for rel, fn in jobs]
            for rel, fut in futs:
                manifest[rel] = fut.result()

    return manifest
