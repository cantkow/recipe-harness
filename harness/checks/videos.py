"""Audio-video generation on POST /v1/videos (LTX-2.5 et al.): standardized reference qual & showcase demo clips,
MP4/ffprobe validation (video dimensions, frame count, codec + 48 kHz stereo AAC audio), non-silent audio volume check,
poster frame extraction, browser-compatible H.264 playback sibling when needed, repeat determinism, and API refusals."""

from __future__ import annotations

import hashlib
import json
import math
import re
import shutil
import subprocess
from pathlib import Path

from .. import api
from ..config import Target

OWN = (
    "name",
    "benchmark_id",
    "label",
    "category",
    "kind",
    "expect_width",
    "expect_height",
    "expect_frames",
    "expect_audio",
    "expect_sample_rate",
    "expect_channels",
    "min_peak_db",
    "repeat",
    "timeout",
)

BENCHMARK_VIDEO_PROMPTS: dict[str, dict] = {
    "bench-golden-beach": {
        "id": "bench-golden-beach",
        "order": 1,
        "kind": "qual",
        "title": "Golden Retriever on Sunny Beach",
        "category": "Natural Motion + Ocean Audio",
        "width": 512,
        "height": 320,
        "frames": 25,
        "fps": 24,
        "seed": 42,
        "focus": "Fluid animal locomotion, sunlit beach sand, breaking ocean surf, and synchronized wave audio.",
        "prompt": "A golden retriever running on a sunny beach with waves crashing",
    },
    "bench-neon-rain": {
        "id": "bench-neon-rain",
        "order": 2,
        "kind": "qual",
        "title": "Rainy Neon Tokyo Street",
        "category": "Night Lighting + Rain Audio",
        "width": 512,
        "height": 320,
        "frames": 25,
        "fps": 24,
        "seed": 101,
        "focus": "Wet asphalt neon reflections, rainfall streaks, temporal stability, and steady rain ambiance.",
        "prompt": (
            "Cinematic wide shot of a neon-lit Tokyo street at night in steady rain, glowing red and cyan "
            "reflections on wet asphalt, steady rainfall and distant city ambiance"
        ),
    },
    "bench-alpine-steam": {
        "id": "bench-alpine-steam",
        "order": 3,
        "kind": "qual",
        "title": "Alpine Steam Viaduct",
        "category": "Atmospheric Steam + Mechanical Audio",
        "width": 512,
        "height": 320,
        "frames": 25,
        "fps": 24,
        "seed": 202,
        "focus": "Volumetric billowing steam plumes, crisp snowy alpine ridges, and rhythmic steam locomotive audio.",
        "prompt": (
            "A vintage black steam locomotive crossing a stone viaduct in snowy alpine mountains, billowing "
            "white steam rising into crisp air, rhythmic chugging and echoing mountain wind"
        ),
    },
    "demo-campfire-dusk": {
        "id": "demo-campfire-dusk",
        "order": 4,
        "kind": "demo",
        "title": "Twilight Campfire & Acoustic Guitar",
        "category": "High-Res 2s Showcase Demo",
        "width": 768,
        "height": 512,
        "frames": 49,
        "fps": 24,
        "seed": 303,
        "focus": "768x512 49-frame two-stage showcase with glowing embers, twilight lake reflection, fire crackle, and guitar.",
        "prompt": (
            "Close-up of a crackling campfire at dusk beside a calm pine forest lake, warm orange embers "
            "drifting into the twilight sky, gentle fire crackle and soft acoustic guitar chords"
        ),
    },
}


def _resolve_case(case: dict) -> dict:
    bid = case.get("benchmark_id")
    if not bid or bid not in BENCHMARK_VIDEO_PROMPTS:
        return dict(case)
    bp = BENCHMARK_VIDEO_PROMPTS[bid]
    merged = {
        "prompt": bp["prompt"],
        "width": bp["width"],
        "height": bp["height"],
        "frames": bp["frames"],
        "fps": bp["fps"],
        "seed": bp["seed"],
        "label": bp["title"],
        "category": bp["category"],
        "kind": bp["kind"],
        **case,
    }
    merged.setdefault("expect_width", merged["width"])
    merged.setdefault("expect_height", merged["height"])
    merged.setdefault("expect_frames", merged["frames"])
    merged.setdefault("expect_audio", True)
    merged.setdefault("expect_sample_rate", 48000)
    merged.setdefault("expect_channels", 2)
    return merged


def _body(target: Target, case: dict) -> dict:
    return {"model": target.model, **{k: v for k, v in case.items() if k not in OWN}}


def _probe_mp4(path: Path) -> dict | None:
    if not shutil.which("ffprobe"):
        return None
    try:
        out = subprocess.check_output(
            [
                "ffprobe",
                "-v",
                "error",
                "-show_entries",
                "stream=codec_type,codec_name,width,height,nb_frames,sample_rate,channels,bit_rate",
                "-show_entries",
                "format=duration,size",
                "-of",
                "json",
                str(path),
            ],
            stderr=subprocess.DEVNULL,
            timeout=30,
        )
        info = json.loads(out.decode("utf-8"))
    except Exception:
        return None
    v_stream = next((s for s in info.get("streams") or [] if s.get("codec_type") == "video"), None)
    a_stream = next((s for s in info.get("streams") or [] if s.get("codec_type") == "audio"), None)
    fmt = info.get("format") or {}
    if not v_stream:
        return None
    res: dict = {
        "video_codec": str(v_stream.get("codec_name") or ""),
        "width": int(v_stream.get("width") or 0),
        "height": int(v_stream.get("height") or 0),
        "nb_frames": int(v_stream.get("nb_frames") or 0),
        "duration_s": round(float(fmt.get("duration") or 0.0), 3),
        "has_audio": a_stream is not None,
    }
    if a_stream:
        res["audio_codec"] = str(a_stream.get("codec_name") or "")
        res["sample_rate"] = int(a_stream.get("sample_rate") or 0)
        res["channels"] = int(a_stream.get("channels") or 0)
    return res


def _audio_volume_db(path: Path) -> tuple[float | None, float | None]:
    if not shutil.which("ffmpeg"):
        return None, None
    try:
        proc = subprocess.run(
            ["ffmpeg", "-v", "info", "-i", str(path), "-af", "volumedetect", "-f", "null", "-"],
            capture_output=True,
            text=True,
            timeout=30,
        )
        txt = proc.stderr or ""
        m_mean = re.search(r"mean_volume:\s*(-?\d+(?:\.\d+)?)\s*dB", txt)
        m_max = re.search(r"max_volume:\s*(-?\d+(?:\.\d+)?)\s*dB", txt)
        return (float(m_mean.group(1)) if m_mean else None, float(m_max.group(1)) if m_max else None)
    except Exception:
        return None, None


def _extract_poster(mp4_path: Path, poster_path: Path, frame_idx: int) -> bool:
    if not shutil.which("ffmpeg"):
        return False
    try:
        subprocess.run(
            [
                "ffmpeg",
                "-y",
                "-v",
                "error",
                "-i",
                str(mp4_path),
                "-vf",
                f"select=eq(n\\,{max(0, frame_idx)})",
                "-vframes",
                "1",
                str(poster_path),
            ],
            check=True,
            timeout=30,
        )
        return poster_path.is_file() and poster_path.stat().st_size > 100
    except Exception:
        return False


def _transcode_h264_sibling(mp4_path: Path, out_path: Path) -> bool:
    """Build a universal browser-playable H.264+AAC faststart sibling when the served MP4 uses AV1."""
    if not shutil.which("ffmpeg"):
        return False
    try:
        subprocess.run(
            [
                "ffmpeg",
                "-y",
                "-v",
                "error",
                "-i",
                str(mp4_path),
                "-c:v",
                "libx264",
                "-preset",
                "medium",
                "-crf",
                "18",
                "-pix_fmt",
                "yuv420p",
                "-c:a",
                "copy",
                "-movflags",
                "+faststart",
                str(out_path),
            ],
            check=True,
            timeout=60,
        )
        return out_path.is_file() and out_path.stat().st_size > 500
    except Exception:
        return False


def _frame_psnr(mp4_a: Path, mp4_b: Path, frame_idx: int) -> float | None:
    try:
        import numpy as np
        from PIL import Image
    except ImportError:
        return None
    pa = mp4_a.with_suffix(".cmp_a.png")
    pb = mp4_b.with_suffix(".cmp_b.png")
    try:
        if not (_extract_poster(mp4_a, pa, frame_idx) and _extract_poster(mp4_b, pb, frame_idx)):
            return None
        ia = np.asarray(Image.open(pa).convert("RGB"), dtype=np.float32)
        ib = np.asarray(Image.open(pb).convert("RGB"), dtype=np.float32)
        if ia.shape != ib.shape:
            return None
        mse = float(np.mean((ia - ib) ** 2))
        return 99.0 if mse <= 1e-12 else round(20.0 * math.log10(255.0 / math.sqrt(mse)), 2)
    finally:
        pa.unlink(missing_ok=True)
        pb.unlink(missing_ok=True)


def run(target: Target, spec: dict, run_dir: Path, name: str) -> dict:
    res: dict = {"cases": {}, "refusals": {}}
    bad: list[str] = []

    for raw_case in spec.get("cases", []):
        case = _resolve_case(raw_case)
        cname = case["name"]
        body = _body(target, case)
        entry: dict = {"kind": str(case.get("kind") or "qual")}
        for k in ("benchmark_id", "label", "category"):
            if case.get(k):
                entry[k] = str(case[k])
        for k in ("prompt", "width", "height", "frames", "fps", "seed"):
            if k in body:
                entry[k] = body[k]

        case_timeout = float(case.get("timeout", spec.get("timeout", 900)))
        r = api.videos(target.url, body, timeout=case_timeout)
        entry["status"] = r["status"]
        entry["s"] = r["s"]
        if r.get("id"):
            entry["video_id"] = r["id"]

        if r["status"] != 200 or not r["mp4"]:
            entry["error"] = r.get("error", "")[:200]
            bad.append(f"{cname}: status {r['status']} {entry['error'][:100]}")
            res["cases"][cname] = entry
            continue

        raw = r["mp4"]
        mp4_name = f"{name}.{cname}.mp4"
        mp4_path = run_dir / mp4_name
        mp4_path.write_bytes(raw)
        entry["bytes"] = len(raw)
        entry["sha256"] = hashlib.sha256(raw).hexdigest()[:16]
        entry["video_mp4"] = mp4_name

        probe = _probe_mp4(mp4_path)
        if probe is None:
            bad.append(f"{cname}: reply is not a valid MP4 video")
            res["cases"][cname] = entry
            continue

        entry.update(probe)
        if probe["width"] and probe["height"]:
            entry["size"] = f"{probe['width']}x{probe['height']}"
        if probe.get("nb_frames") and r["s"] > 0:
            entry["gen_fps"] = round(probe["nb_frames"] / r["s"], 2)
        if probe.get("duration_s") and r["s"] > 0:
            entry["x_rt"] = round(probe["duration_s"] / r["s"], 3)

        want_w = case.get("expect_width")
        want_h = case.get("expect_height")
        want_f = case.get("expect_frames")
        if (want_w and probe["width"] != int(want_w)) or (want_h and probe["height"] != int(want_h)):
            bad.append(f"{cname}: dims {probe['width']}x{probe['height']}, expected {want_w}x{want_h}")
        if want_f and probe["nb_frames"] != int(want_f):
            bad.append(f"{cname}: frames {probe['nb_frames']}, expected {want_f}")

        if case.get("expect_audio", True):
            if not probe.get("has_audio"):
                bad.append(f"{cname}: missing audio stream")
            else:
                want_sr = int(case.get("expect_sample_rate", 48000))
                want_ch = int(case.get("expect_channels", 2))
                if probe.get("sample_rate") != want_sr or probe.get("channels") != want_ch:
                    bad.append(
                        f"{cname}: audio {probe.get('sample_rate')}Hz {probe.get('channels')}ch, "
                        f"expected {want_sr}Hz {want_ch}ch"
                    )
                mean_db, max_db = _audio_volume_db(mp4_path)
                if mean_db is not None:
                    entry["mean_volume_db"] = mean_db
                if max_db is not None:
                    entry["max_volume_db"] = max_db
                    min_peak = float(case.get("min_peak_db", -60.0))
                    if max_db < min_peak:
                        bad.append(f"{cname}: near-silent audio max_volume={max_db} dB < {min_peak} dB")

        mid_frame = max(0, (probe.get("nb_frames") or 1) // 2)
        poster_name = f"{name}.{cname}.poster.png"
        if _extract_poster(mp4_path, run_dir / poster_name, mid_frame):
            entry["poster_png"] = poster_name

        if probe.get("video_codec") and probe["video_codec"] != "h264":
            h264_name = f"{name}.{cname}.h264.mp4"
            if _transcode_h264_sibling(mp4_path, run_dir / h264_name):
                entry["web_mp4"] = h264_name

        if case.get("repeat"):
            r2 = api.videos(target.url, body, timeout=case_timeout)
            entry["repeat_s"] = r2["s"]
            entry["repeat_identical"] = r2["status"] == 200 and bool(r2["mp4"]) and r2["mp4"] == raw
            if r2["status"] == 200 and r2["mp4"] and not entry["repeat_identical"]:
                rep_path = run_dir / f"{name}.{cname}.repeat.mp4"
                rep_path.write_bytes(r2["mp4"])
                psnr = _frame_psnr(mp4_path, rep_path, mid_frame)
                rep_path.unlink(missing_ok=True)
                if psnr is not None:
                    entry["repeat_psnr_db"] = psnr
                if psnr is None or psnr < 45.0:
                    bad.append(f"{cname}: repeat output diverged (identical=False, psnr={psnr})")
            elif r2["status"] != 200 or not r2["mp4"]:
                bad.append(f"{cname}: repeat request failed (status {r2['status']})")

        res["cases"][cname] = entry

    for ref in spec.get("refusals", []):
        got = api.videos(target.url, {"model": target.model, **ref["body"]}, timeout=60)
        want = int(ref.get("status", 400))
        res["refusals"][ref["name"]] = {
            "status": got["status"],
            "expected": want,
            "message": got.get("error", "")[:200],
        }
        if got["status"] != want:
            bad.append(f"refusal {ref['name']}: status {got['status']}, expected {want}")

    (run_dir / f"{name}.json").write_text(json.dumps(res, indent=1) + "\n")

    ok_cases = [v for v in res["cases"].values() if v.get("status") == 200 and v.get("nb_frames")]
    parts = [f"{len(ok_cases)}/{len(res['cases'])} videos generated"]
    base = res["cases"].get("bench-golden-beach") or (next(iter(res["cases"].values())) if res["cases"] else None)
    if base and base.get("s"):
        parts.append(f"{base.get('size', '')} {base.get('nb_frames', '')}f {base['s']:.2f} s")
    demo = res["cases"].get("demo-campfire-dusk")
    if demo and demo.get("s"):
        parts.append(f"demo {demo.get('size', '')} {demo.get('nb_frames', '')}f {demo['s']:.2f} s")
    rep_cases = [v for v in res["cases"].values() if "repeat_identical" in v]
    if rep_cases:
        exact_n = sum(1 for v in rep_cases if v["repeat_identical"])
        parts.append(f"repeat exact {exact_n}/{len(rep_cases)}")
    if res["refusals"]:
        ref_ok = sum(1 for v in res["refusals"].values() if v["status"] == v["expected"])
        parts.append(f"refusals {ref_ok}/{len(res['refusals'])}")
    if bad:
        parts.append("failed: " + "; ".join(bad))
    return {
        "ok": not bad and len(ok_cases) == len(res["cases"]),
        "summary": "; ".join(parts),
        "metrics": {"cases": res["cases"], "refusals": res["refusals"], "failures": bad},
    }
