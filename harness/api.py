"""The served model, as an OpenAI-compatible client sees it (stdlib urllib)."""

from __future__ import annotations

import json
import os
import time
import urllib.error
import urllib.request


def _headers(extra: dict[str, str] | None = None) -> dict[str, str]:
    hdrs = dict(extra) if extra else {}
    key = (os.environ.get("HARNESS_API_KEY") or os.environ.get("TENSORFOLD_API_KEY") or os.environ.get("OPENAI_API_KEY") or "").strip()
    if key and "Authorization" not in hdrs:
        hdrs["Authorization"] = f"Bearer {key}"
    return hdrs


def request(url: str, body: dict | None = None, timeout: float = 600) -> tuple[int, dict | str]:
    """(status, parsed JSON or error text); status -1 when the server could not be reached or dropped the request."""
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data, _headers({"Content-Type": "application/json"} if data else None))
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            raw = r.read()
            try:
                return r.status, json.loads(raw)
            except ValueError:
                return r.status, raw.decode(errors="replace")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode(errors="replace")[:2000]
    except Exception as e:  # refused, reset, timed out
        return -1, repr(e)[:500]


def healthy(base: str, timeout: float = 10) -> bool:
    s1, _ = request(f"{base}/health", timeout=timeout)
    s2, _ = request(f"{base}/v1/models", timeout=timeout)
    return s1 == 200 and s2 == 200


_switch: dict[str, bool | None] = {}


def thinking_switch(base: str, model: str) -> bool | None:
    """The served model's `thinking_switch` capability (TensorFold's /v1/models), None when the server doesn't say."""
    key = f"{base} {model}"
    if key not in _switch:
        status, d = request(f"{base}/v1/models", timeout=10)
        caps = {}
        if status == 200 and isinstance(d, dict):
            for m in d.get("data") or []:
                if m.get("id") == model:
                    caps = m.get("capabilities") or {}
        _switch[key] = caps.get("thinking_switch")
    return _switch[key]


def honoured(base: str, model: str, extra: dict) -> dict:
    """`extra` without an `enable_thinking: false` the served template has no switch for: TensorFold refuses that
    request (its reasoning cannot be turned off), and without the flag the model reasons as it always does."""
    kw = extra.get("chat_template_kwargs")
    if not kw or kw.get("enable_thinking") is not False or thinking_switch(base, model) is not False:
        return extra
    kw = {k: v for k, v in kw.items() if k != "enable_thinking"}
    extra = {k: v for k, v in extra.items() if k != "chat_template_kwargs"}
    return {**extra, "chat_template_kwargs": kw} if kw else extra


def chat(base: str, model: str, messages: list, timeout: float = 600, **extra) -> dict:
    """One non-streamed completion: status, text, reasoning, finish, usage, seconds (and error when not 200)."""
    body = {"model": model, "messages": messages, **honoured(base, model, extra)}
    t0 = time.time()
    status, d = request(f"{base}/v1/chat/completions", body, timeout)
    out = {"status": status, "s": round(time.time() - t0, 3)}
    if status == 200 and isinstance(d, dict):
        c = d["choices"][0]
        m = c.get("message") or {}
        out.update(id=d.get("id"), text=m.get("content") or "", reasoning=m.get("reasoning_content") or "",
                   finish=c.get("finish_reason"), usage=d.get("usage") or {}, tool_calls=m.get("tool_calls"),
                   logprobs=c.get("logprobs"))
    else:
        out["error"] = d if isinstance(d, str) else json.dumps(d)[:2000]
    return out


def context_length(base: str, model: str) -> int | None:
    """Served model context_length from /v1/models, or None if unavailable."""
    status, d = request(f"{base}/v1/models", timeout=10)
    if status == 200 and isinstance(d, dict):
        for m in d.get("data") or []:
            if m.get("id") == model:
                val = m.get("context_length") or m.get("max_model_len")
                if isinstance(val, int) and val > 0:
                    return val
    return None


def stream(base: str, model: str, messages: list, timeout: float = 600, **extra) -> dict:
    """One streamed completion: text, reasoning, time to the first content token (and to the first token of any kind),
    usage, finish, and tool calls joined from their deltas."""
    body = {"model": model, "messages": messages, "stream": True, "stream_options": {"include_usage": True}, **honoured(base, model, extra)}
    req = urllib.request.Request(f"{base}/v1/chat/completions", json.dumps(body).encode(), _headers({"Content-Type": "application/json"}))
    t0, first, first_any, text, reasoning, usage, finish, calls, resp_id = time.time(), None, None, "", "", {}, None, {}, None
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            for line in r:
                line = line.decode().strip()
                if not line.startswith("data: ") or line == "data: [DONE]":
                    continue
                d = json.loads(line[6:])
                if resp_id is None and d.get("id"):
                    resp_id = d["id"]
                if d.get("usage"):
                    usage = d["usage"]
                for c in d.get("choices", []):
                    delta = c.get("delta") or {}
                    if first_any is None and (delta.get("content") or delta.get("reasoning_content") or delta.get("tool_calls")):
                        first_any = time.time() - t0
                    if delta.get("reasoning_content"):
                        reasoning += delta["reasoning_content"]
                    piece = delta.get("content")
                    if piece:
                        first = first if first is not None else time.time() - t0
                        text += piece
                    for tc in delta.get("tool_calls") or []:
                        call = calls.setdefault(tc.get("index", 0), {"type": "function", "function": {"name": "", "arguments": ""}})
                        call["id"] = tc.get("id") or call.get("id")
                        f = tc.get("function") or {}
                        call["function"]["name"] += f.get("name") or ""
                        call["function"]["arguments"] += f.get("arguments") or ""
                    finish = c.get("finish_reason") or finish
    except urllib.error.HTTPError as e:
        return {"status": e.code, "error": e.read().decode(errors="replace")[:2000]}
    except Exception as e:
        return {"status": -1, "error": repr(e)[:500]}
    return {"status": 200, "id": resp_id, "text": text, "reasoning": reasoning, "ttft": round(first, 3) if first is not None else None,
            "ttft_any": round(first_any, 3) if first_any is not None else None, "usage": usage,
            "s": round(time.time() - t0, 3), "finish": finish, "tool_calls": [calls[i] for i in sorted(calls)] or None}


def speech(base: str, body: dict, timeout: float = 600) -> dict:
    """One /v1/audio/speech request: status, the reply's bytes, seconds to its first byte and to its end."""
    req = urllib.request.Request(f"{base}/v1/audio/speech", json.dumps(body).encode(), _headers({"Content-Type": "application/json"}))
    t0, first, parts = time.time(), None, []
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            while chunk := r.read1(65536):
                first = first if first is not None else time.time() - t0
                parts.append(chunk)
    except urllib.error.HTTPError as e:
        return {"status": e.code, "audio": b"", "s": round(time.time() - t0, 3), "error": e.read().decode(errors="replace")[:2000]}
    except Exception as e:
        return {"status": -1, "audio": b"", "s": round(time.time() - t0, 3), "error": repr(e)[:500]}
    return {"status": 200, "audio": b"".join(parts), "first": round(first, 3) if first is not None else None, "s": round(time.time() - t0, 3)}


def images(base: str, body: dict, timeout: float = 600) -> dict:
    """One non-streamed POST /v1/images/generations request: status, list of decoded PNG bytes, seconds, error."""
    import base64 as _b64
    t0 = time.time()
    status, d = request(f"{base}/v1/images/generations", body, timeout)
    out = {"status": status, "s": round(time.time() - t0, 3), "pngs": [], "seeds": []}
    if status == 200 and isinstance(d, dict):
        for item in d.get("data") or []:
            b64 = item.get("b64_json") or ""
            try:
                out["pngs"].append(_b64.b64decode(b64))
            except Exception:
                out["pngs"].append(b"")
            out["seeds"].append(item.get("seed"))
    else:
        out["error"] = d if isinstance(d, str) else json.dumps(d)[:2000]
    return out


def images_edit(base: str, body: dict, image_bytes: bytes, timeout: float = 600) -> dict:
    """One non-streamed POST /v1/images/edits JSON request with a base64-encoded reference PNG."""
    import base64 as _b64
    t0 = time.time()
    payload = {**body, "image": _b64.b64encode(image_bytes).decode("ascii")}
    status, d = request(f"{base}/v1/images/edits", payload, timeout)
    out = {"status": status, "s": round(time.time() - t0, 3), "pngs": [], "seeds": []}
    if status == 200 and isinstance(d, dict):
        for item in d.get("data") or []:
            b64 = item.get("b64_json") or ""
            try:
                out["pngs"].append(_b64.b64decode(b64))
            except Exception:
                out["pngs"].append(b"")
            out["seeds"].append(item.get("seed"))
    else:
        out["error"] = d if isinstance(d, str) else json.dumps(d)[:2000]
    return out


def images_stream(base: str, body: dict, timeout: float = 600) -> dict:
    """One streamed POST /v1/images/generations SSE request: progress count, previews, final PNGs, seconds."""
    import base64 as _b64
    req = urllib.request.Request(f"{base}/v1/images/generations", json.dumps({**body, "stream": True}).encode(), _headers({"Content-Type": "application/json"}))
    t0, first, progress, previews, pngs = time.time(), None, 0, [], []
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            for raw in r:
                line = raw.decode(errors="replace").strip()
                if not line.startswith("data: ") or line == "data: [DONE]":
                    continue
                if first is None:
                    first = time.time() - t0
                ev = json.loads(line[6:])
                kind = ev.get("type") or ""
                if kind == "image_generation.progress":
                    progress += 1
                elif kind == "image_generation.partial_image":
                    b64 = ev.get("b64_json") or ""
                    previews.append(_b64.b64decode(b64) if b64 else b"")
                elif kind == "image_generation.completed":
                    b64 = ev.get("b64_json") or ""
                    pngs.append(_b64.b64decode(b64) if b64 else b"")
    except urllib.error.HTTPError as e:
        return {"status": e.code, "s": round(time.time() - t0, 3), "error": e.read().decode(errors="replace")[:2000], "progress": progress, "previews": previews, "pngs": pngs}
    except Exception as e:
        return {"status": -1, "s": round(time.time() - t0, 3), "error": repr(e)[:500], "progress": progress, "previews": previews, "pngs": pngs}
    return {"status": 200, "s": round(time.time() - t0, 3), "first": round(first, 3) if first is not None else None,
            "progress": progress, "previews": previews, "pngs": pngs}


def music(base: str, body: dict, timeout: float = 600) -> dict:
    """One POST /v1/audio/music call: returns WAV bytes, elapsed seconds, and X-MRT3-* server headers."""
    req = urllib.request.Request(f"{base}/v1/audio/music", json.dumps(body).encode(), _headers({"Content-Type": "application/json"}))
    t0 = time.time()
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            raw = r.read()
            hdrs = {k.lower(): v for k, v in r.headers.items()}
            return {"status": r.status, "audio": raw, "s": round(time.time() - t0, 3), "headers": hdrs}
    except urllib.error.HTTPError as e:
        return {"status": e.code, "audio": b"", "s": round(time.time() - t0, 3), "error": e.read().decode(errors="replace")[:2000], "headers": {}}
    except Exception as e:
        return {"status": -1, "audio": b"", "s": round(time.time() - t0, 3), "error": repr(e)[:500], "headers": {}}


def videos(base: str, body: dict, timeout: float = 900, poll_s: float = 0.5) -> dict:
    """Async POST /v1/videos -> poll GET /v1/videos/{id} -> download GET /v1/videos/{id}/content."""
    t0 = time.time()
    status, d = request(f"{base}/v1/videos", body, min(timeout, 60))
    if status not in (200, 202) or not isinstance(d, dict) or not d.get("id"):
        err = d if isinstance(d, str) else json.dumps(d)[:2000]
        return {"status": status, "s": round(time.time() - t0, 3), "mp4": b"", "error": err}
    vid = str(d["id"])
    deadline = t0 + timeout
    meta = d
    conn_fails = 0
    while time.time() < deadline:
        st, info = request(f"{base}/v1/videos/{vid}", timeout=30)
        if st == -1:
            conn_fails += 1
            if conn_fails >= 10:
                return {"status": -1, "create_status": status, "id": vid, "s": round(time.time() - t0, 3), "mp4": b"", "meta": meta, "error": f"server unreachable during poll: {str(info)[:200]}"}
        else:
            conn_fails = 0
        if st == 200 and isinstance(info, dict):
            meta = info
            state = str(info.get("status") or "")
            if state == "completed":
                break
            if state in ("failed", "cancelled"):
                err = str((info.get("error") or {}).get("message") if isinstance(info.get("error"), dict) else info.get("error") or state)
                return {"status": 500, "create_status": status, "id": vid, "s": round(time.time() - t0, 3), "mp4": b"", "meta": meta, "error": err[:2000]}
        time.sleep(poll_s)
    else:
        return {"status": -1, "create_status": status, "id": vid, "s": round(time.time() - t0, 3), "mp4": b"", "meta": meta, "error": f"timed out after {timeout}s"}

    req = urllib.request.Request(f"{base}/v1/videos/{vid}/content", headers=_headers())
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            raw = r.read()
            return {"status": r.status, "create_status": status, "id": vid, "s": round(time.time() - t0, 3), "mp4": raw, "meta": meta}
    except urllib.error.HTTPError as e:
        return {"status": e.code, "create_status": status, "id": vid, "s": round(time.time() - t0, 3), "mp4": b"", "meta": meta, "error": e.read().decode(errors="replace")[:2000]}
    except Exception as e:
        return {"status": -1, "create_status": status, "id": vid, "s": round(time.time() - t0, 3), "mp4": b"", "meta": meta, "error": repr(e)[:500]}


def music_ws(
    base: str,
    ctrl: dict,
    frames: int = 25,
    mid_ctrl: dict | None = None,
    input_frames: list[bytes] | None = None,
    timeout: float = 120,
) -> dict:
    """One RFC 6455 WebSocket session on /v1/stream (stdlib sockets): sends config + optional PCM16 frames, reads N PCM16 frames."""
    import base64 as _b64
    import os as _os
    import socket as _socket
    import struct as _struct
    from urllib.parse import urlparse as _urlparse

    u = _urlparse(base)
    host = u.hostname or "127.0.0.1"
    port = u.port or (443 if u.scheme == "https" else 80)
    t0 = time.time()
    sock = None
    try:
        sock = _socket.create_connection((host, port), timeout=timeout)
        sock.settimeout(timeout)
        key = _b64.b64encode(_os.urandom(16)).decode()
        hs = (
            f"GET /v1/stream HTTP/1.1\r\nHost: {host}:{port}\r\nUpgrade: websocket\r\n"
            f"Connection: Upgrade\r\nSec-WebSocket-Key: {key}\r\nSec-WebSocket-Version: 13\r\n\r\n"
        )
        sock.sendall(hs.encode())
        resp = b""
        while b"\r\n\r\n" not in resp:
            chunk = sock.recv(4096)
            if not chunk:
                return {"status": -1, "error": "EOF during WS handshake", "s": round(time.time() - t0, 3)}
            resp += chunk
        if b"101 " not in resp.split(b"\r\n", 1)[0]:
            return {"status": 400, "error": resp.decode(errors="replace")[:200], "s": round(time.time() - t0, 3)}

        def send_frame(op: int, payload: bytes) -> None:
            mask = _os.urandom(4)
            hdr = bytearray([0x80 | op])
            n = len(payload)
            if n < 126:
                hdr.append(0x80 | n)
            elif n <= 0xFFFF:
                hdr.extend([0x80 | 126, (n >> 8) & 0xFF, n & 0xFF])
            else:
                hdr.append(0x80 | 127)
                hdr.extend(_struct.pack("!Q", n))
            hdr.extend(mask)
            masked = bytes(b ^ mask[i & 3] for i, b in enumerate(payload))
            sock.sendall(bytes(hdr) + masked)

        def recv_exact(n: int) -> bytes:
            buf = bytearray()
            while len(buf) < n:
                c = sock.recv(n - len(buf))
                if not c:
                    raise EOFError("WS stream closed early")
                buf.extend(c)
            return bytes(buf)

        def recv_frame() -> tuple[int, bytes]:
            b2 = recv_exact(2)
            op = b2[0] & 0x0F
            n = b2[1] & 0x7F
            if n == 126:
                n = _struct.unpack("!H", recv_exact(2))[0]
            elif n == 127:
                n = _struct.unpack("!Q", recv_exact(8))[0]
            return op, recv_exact(n)

        t_req = time.time()
        send_frame(1, json.dumps(ctrl).encode())
        pcm_chunks: list[bytes] = []
        stats_msgs: list[dict] = []
        first_s: float | None = None
        mid_sent = False
        while len(pcm_chunks) < frames:
            if input_frames and len(pcm_chunks) < len(input_frames):
                send_frame(2, input_frames[len(pcm_chunks)])
            op, pay = recv_frame()
            if op == 2:
                if first_s is None:
                    first_s = time.time() - t_req
                pcm_chunks.append(pay)
                if mid_ctrl and not mid_sent and len(pcm_chunks) == max(1, frames // 2):
                    send_frame(1, json.dumps(mid_ctrl).encode())
                    mid_sent = True
            elif op == 1:
                try:
                    stats_msgs.append(json.loads(pay.decode()))
                except ValueError:
                    pass
            elif op == 8:
                break
            elif op == 9:
                send_frame(10, pay)
        send_frame(8, b"")
        elapsed = time.time() - t_req
        return {
            "status": 200,
            "s": round(elapsed, 3),
            "first": round(first_s, 3) if first_s is not None else None,
            "frames": len(pcm_chunks),
            "pcm": b"".join(pcm_chunks),
            "stats": stats_msgs,
        }
    except Exception as e:
        return {"status": -1, "s": round(time.time() - t0, 3), "error": repr(e)[:500], "frames": 0, "pcm": b"", "stats": []}
    finally:
        if sock is not None:
            try:
                sock.close()
            except Exception:
                pass
