"""Streaming and batch music generation on POST /v1/audio/music + WS /v1/stream (Magenta RealTime 3 et al.):
WAV validity, stereo RMS/peak/clipping, steady ms/frame and x RT real-time speed, deterministic repeat byte-identity,
full-duplex audio-to-audio conditioning, live WebSocket 25 Hz streaming with mid-stream prompt morphing, and refusals."""

from __future__ import annotations

import base64
import hashlib
import io
import json
import math
import struct
import wave
from pathlib import Path

from .. import api
from ..config import Target

OWN = ("name", "repeat", "differs_from", "synthetic_input_s", "min_rms", "min_rt", "expect_rate", "expect_channels")


def _synth_chord_wav(duration_s: float = 2.0, rate: int = 48000) -> bytes:
    """Deterministic 48 kHz stereo A-major chord WAV for reproducible full-duplex audio-to-audio checks."""
    n = int(round(duration_s * rate))
    buf = io.BytesIO()
    with wave.open(buf, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(rate)
        frames = bytearray(n * 4)
        for i in range(n):
            t = i / rate
            env = 0.35 * (0.7 + 0.3 * math.sin(2.0 * math.pi * 2.0 * t))
            vl = env * (0.5 * math.sin(2.0 * math.pi * 220.0 * t) + 0.3 * math.sin(2.0 * math.pi * 440.0 * t) + 0.2 * math.sin(2.0 * math.pi * 659.25 * t))
            vr = env * (0.5 * math.sin(2.0 * math.pi * 220.0 * t) + 0.3 * math.sin(2.0 * math.pi * 554.37 * t) + 0.2 * math.sin(2.0 * math.pi * 659.25 * t))
            l16 = max(-32767, min(32767, int(round(vl * 32767.0))))
            r16 = max(-32767, min(32767, int(round(vr * 32767.0))))
            struct.pack_into("<hh", frames, i * 4, l16, r16)
        w.writeframes(bytes(frames))
    return buf.getvalue()


def _wav_stats(raw: bytes) -> dict | None:
    """Parse WAV header and compute stereo RMS, peak, stereo width, and clipping stats."""
    if len(raw) < 44 or not raw.startswith(b"RIFF") or raw[8:12] != b"WAVE":
        return None
    try:
        with wave.open(io.BytesIO(raw), "rb") as w:
            ch = w.getnchannels()
            rate = w.getframerate()
            sw = w.getsampwidth()
            n = w.getnframes()
            pcm = w.readframes(n)
    except Exception:
        return None
    if sw != 2 or n == 0 or ch not in (1, 2):
        return None
    vals = struct.unpack(f"<{n * ch}h", pcm)
    if ch == 2:
        ls = [vals[2 * i] / 32768.0 for i in range(n)]
        rs = [vals[2 * i + 1] / 32768.0 for i in range(n)]
        rms_l = math.sqrt(sum(x * x for x in ls) / n)
        rms_r = math.sqrt(sum(x * x for x in rs) / n)
        stereo_diff = math.sqrt(sum((a - b) ** 2 for a, b in zip(ls, rs)) / n)
        peak = max(max(abs(x) for x in ls), max(abs(x) for x in rs))
    else:
        ls = [x / 32768.0 for x in vals]
        rms_l = rms_r = math.sqrt(sum(x * x for x in ls) / n)
        stereo_diff = 0.0
        peak = max(abs(x) for x in ls)
    clips = sum(1 for x in vals if abs(x) >= 32767)
    return {
        "channels": ch,
        "sample_rate": rate,
        "samples": n,
        "audio_s": round(n / rate, 2),
        "rms_l": round(rms_l, 4),
        "rms_r": round(rms_r, 4),
        "stereo_diff": round(stereo_diff, 4),
        "peak": round(peak, 4),
        "clips": clips,
    }


def _pcm_to_wav(pcm: bytes, rate: int = 48000, channels: int = 2) -> bytes:
    buf = io.BytesIO()
    with wave.open(buf, "wb") as w:
        w.setnchannels(channels)
        w.setsampwidth(2)
        w.setframerate(rate)
        w.writeframes(pcm)
    return buf.getvalue()


def _body(case: dict) -> dict:
    body = {k: v for k, v in case.items() if k not in OWN}
    if case.get("synthetic_input_s"):
        wav_bytes = _synth_chord_wav(float(case["synthetic_input_s"]))
        body["input_audio_b64"] = base64.b64encode(wav_bytes).decode()
    return body


def run(target: Target, spec: dict, run_dir: Path, name: str) -> dict:
    res: dict = {"cases": {}, "ws": None, "refusals": {}}
    wav_map: dict[str, bytes] = {}
    bad: list[str] = []

    for case in spec.get("cases", []):
        cname = case["name"]
        body = _body(case)
        r = api.music(target.url, body, timeout=600)
        entry: dict = {"status": r["status"], "s": r["s"]}
        for k in ("prompt", "caption", "role", "use_mapper", "duration_s", "duration", "bpm", "keyscale", "sampler", "abc", "steps", "loop_depth", "frames", "seed"):
            if k in body:
                entry[k] = body[k]
        hdrs = r.get("headers") or {}
        if "x-mrt3-frames" in hdrs:
            try:
                entry["frames_served"] = int(hdrs["x-mrt3-frames"])
            except ValueError:
                pass
        if "x-acemusic-frames" in hdrs:
            try:
                entry["frames_served"] = int(hdrs["x-acemusic-frames"])
            except ValueError:
                pass
        for hk, ek in (("x-acemusic-bpm", "bpm_out"), ("x-acemusic-keyscale", "keyscale_out"), ("x-acemusic-timing", "timing")):
            if hk in hdrs:
                entry[ek] = hdrs[hk]
        if "x-mrt3-steady-ms" in hdrs:
            try:
                ms = float(hdrs["x-mrt3-steady-ms"])
                entry["steady_ms"] = round(ms, 2)
                if ms > 0:
                    entry["steady_rt"] = round(40.0 / ms, 2)
            except ValueError:
                pass
        if r["status"] != 200 or not r["audio"]:
            entry["error"] = r.get("error", "")[:200]
            bad.append(f"{cname}: status {r['status']} {entry['error'][:100]}")
            res["cases"][cname] = entry
            continue
        raw = r["audio"]
        st = _wav_stats(raw)
        entry["bytes"] = len(raw)
        entry["sha256"] = hashlib.sha256(raw).hexdigest()[:16]
        if st is None:
            bad.append(f"{cname}: reply is not a valid PCM16 WAV")
            res["cases"][cname] = entry
            continue
        entry.update(st)
        entry["times_real_time"] = round(st["audio_s"] / max(r["s"], 1e-3), 2)
        want_rate = int(case.get("expect_rate", 48000))
        want_ch = int(case.get("expect_channels", 2))
        if st["sample_rate"] != want_rate or st["channels"] != want_ch:
            bad.append(f"{cname}: got {st['sample_rate']}Hz {st['channels']}ch, expected {want_rate}Hz {want_ch}ch")
        min_rms = float(case.get("min_rms", 0.005))
        if max(st["rms_l"], st["rms_r"]) < min_rms:
            bad.append(f"{cname}: near-silent audio rms=({st['rms_l']}, {st['rms_r']}) < {min_rms}")
        if "min_rt" in case:
            rt_val = entry.get("steady_rt") or entry["times_real_time"]
            if rt_val < float(case["min_rt"]):
                bad.append(f"{cname}: {rt_val}x RT below {case['min_rt']}x RT")
        wav_map[cname] = raw
        (run_dir / f"{name}.{cname}.wav").write_bytes(raw)

        if case.get("repeat"):
            r2 = api.music(target.url, body, timeout=600)
            entry["repeat_s"] = r2["s"]
            entry["repeat_identical"] = r2["status"] == 200 and r2["audio"] == raw
            if not entry["repeat_identical"]:
                bad.append(f"{cname}: repeated request with same seed was not byte-identical")

        other = case.get("differs_from")
        if other and other in wav_map:
            entry["differs_from"] = other
            entry["differs"] = wav_map[other] != raw
            if not entry["differs"]:
                bad.append(f"{cname}: output was identical to {other}")

        res["cases"][cname] = entry

    ws_spec = spec.get("ws_stream")
    if isinstance(ws_spec, dict):
        n_frames = int(ws_spec.get("frames", 50))
        ctrl = ws_spec.get("ctrl") or {"type": "config", "playing": True, "prompt": "warm jazz piano", "role": "masked"}
        mid_ctrl = ws_spec.get("mid_ctrl")
        wr = api.music_ws(target.url, ctrl, frames=n_frames, mid_ctrl=mid_ctrl, timeout=180)
        ws_entry: dict = {"status": wr["status"], "s": wr["s"], "first_s": wr.get("first"), "frames": wr.get("frames", 0)}
        if wr["status"] == 200 and wr.get("pcm"):
            wav_bytes = _pcm_to_wav(wr["pcm"], rate=48000, channels=2)
            st = _wav_stats(wav_bytes)
            if st:
                ws_entry.update(st)
                ws_entry["times_real_time"] = round(st["audio_s"] / max(wr["s"], 1e-3), 2)
                (run_dir / f"{name}.ws_stream.wav").write_bytes(wav_bytes)
            ms_vals = [float(x["ms"]) for x in (wr.get("stats") or []) if isinstance(x, dict) and x.get("ms") is not None]
            tok_seq = [x.get("tokens") for x in (wr.get("stats") or []) if isinstance(x, dict) and x.get("tokens")]
            if ms_vals:
                steady_ms = sorted(ms_vals)[len(ms_vals) // 2]
                ws_entry["steady_ms"] = round(steady_ms, 2)
                ws_entry["steady_rt"] = round(40.0 / max(steady_ms, 0.01), 2)
            if tok_seq:
                ws_entry["tokens_start"] = tok_seq[0]
                ws_entry["tokens_end"] = tok_seq[-1]
                if mid_ctrl is not None:
                    ws_entry["tokens_morphed"] = tok_seq[0] != tok_seq[-1]
                    if not ws_entry["tokens_morphed"]:
                        bad.append("ws_stream: mid-stream prompt change did not update style tokens")
            if wr["frames"] != n_frames:
                bad.append(f"ws_stream: got {wr['frames']}/{n_frames} frames")
            if st and max(st["rms_l"], st["rms_r"]) < 0.005:
                bad.append(f"ws_stream: near-silent audio rms=({st['rms_l']}, {st['rms_r']})")
        else:
            ws_entry["error"] = wr.get("error", "")[:200]
            bad.append(f"ws_stream: status {wr['status']} {ws_entry['error'][:100]}")
        res["ws"] = ws_entry

    ui_path = spec.get("ui_path")
    if isinstance(ui_path, str) and ui_path.startswith("/"):
        import urllib.request as _ur

        try:
            with _ur.urlopen(f"{target.url}{ui_path}", timeout=30) as resp:
                body_bytes = resp.read()
                ctype = (resp.headers.get("Content-Type") or "").lower()
                ok_ui = resp.status == 200 and "text/html" in ctype and len(body_bytes) > 1000
                res["ui"] = {"path": ui_path, "status": resp.status, "bytes": len(body_bytes), "content_type": ctype, "ok": ok_ui}
                if not ok_ui:
                    bad.append(f"ui {ui_path}: status={resp.status} bytes={len(body_bytes)} ctype={ctype}")
        except Exception as e:
            res["ui"] = {"path": ui_path, "status": -1, "error": repr(e)[:200], "ok": False}
            bad.append(f"ui {ui_path}: {repr(e)[:100]}")

    for ref in spec.get("refusals", []):
        got = api.music(target.url, ref["body"], timeout=60)
        want = int(ref.get("status", 400))
        res["refusals"][ref["name"]] = {"status": got["status"], "expected": want, "message": got.get("error", "")[:200]}
        if got["status"] != want:
            bad.append(f"refusal {ref['name']}: status {got['status']}, expected {want}")

    res["failures"] = bad
    (run_dir / f"{name}.json").write_text(json.dumps(res, indent=2) + "\n")

    rts = [v.get("steady_rt") or v.get("times_real_time") for v in res["cases"].values() if v.get("status") == 200]
    mss = [v["steady_ms"] for v in res["cases"].values() if v.get("steady_ms")]
    if res["ws"] and res["ws"].get("steady_rt"):
        rts.append(res["ws"]["steady_rt"])
    if res["ws"] and res["ws"].get("steady_ms"):
        mss.append(res["ws"]["steady_ms"])
    n_ok = sum(1 for v in res["cases"].values() if v.get("status") == 200 and v.get("audio_s"))
    bits = [f"{n_ok}/{len(res['cases'])} cases"]
    if rts:
        bits.append(f"peak {max(rts):.2f}x RT")
    if mss:
        bits.append(f"best {min(mss):.1f} ms/frame")
    if res["ws"]:
        ws_s = f"WS {res['ws'].get('frames', 0)}f"
        if res["ws"].get("steady_rt"):
            ws_s += f" ({res['ws']['steady_rt']:.2f}x RT)"
        bits.append(ws_s)
    if res.get("ui"):
        bits.append(f"UI {'ok' if res['ui'].get('ok') else 'FAIL'}")
    if res["refusals"]:
        ref_ok = sum(1 for v in res["refusals"].values() if v["status"] == v["expected"])
        bits.append(f"{ref_ok}/{len(res['refusals'])} refusals")
    summary = ", ".join(bits) + (f"; {'; '.join(bad[:3])}" if bad else "")
    return {"ok": not bad, "summary": summary, "metrics": res}
