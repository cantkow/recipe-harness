"""Tests for the built-in offline vision check (harness/checks/vision.py) and PNG generator."""

from __future__ import annotations

import json
import struct
import tempfile
import threading
import unittest
import zlib
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from harness import checks, config, export, stats
from harness.checks import vision


class SyntheticPngTest(unittest.TestCase):
    def test_all_six_vision_cases_generate_valid_rgb_pngs(self) -> None:
        self.assertEqual(len(vision.VISION_CASES), 6)
        seen_ids = set()
        for case in vision.VISION_CASES:
            self.assertNotIn(case["id"], seen_ids)
            seen_ids.add(case["id"])
            for field in ("id", "category", "prompt"):
                self.assertNotIn("\u2014", case[field])
                self.assertNotIn("\u2013", case[field])
            for fname, builder in case["images"]:
                raw = builder()
                self.assertTrue(raw.startswith(b"\x89PNG\r\n\x1a\n"), fname)
                # Parse IHDR + IDAT chunks
                pos = 8
                ihdr = None
                idat = bytearray()
                while pos < len(raw):
                    length = struct.unpack(">I", raw[pos : pos + 4])[0]
                    tag = raw[pos + 4 : pos + 8]
                    payload = raw[pos + 8 : pos + 8 + length]
                    crc_got = struct.unpack(">I", raw[pos + 8 + length : pos + 12 + length])[0]
                    crc_want = zlib.crc32(tag + payload) & 0xFFFFFFFF
                    self.assertEqual(crc_got, crc_want, f"{fname} bad CRC in {tag!r}")
                    if tag == b"IHDR":
                        ihdr = struct.unpack(">IIBBBBB", payload)
                    elif tag == b"IDAT":
                        idat.extend(payload)
                    pos += 12 + length
                self.assertIsNotNone(ihdr, fname)
                w, h, depth, ctype, comp, flt, inter = ihdr
                self.assertGreaterEqual(w, 300)
                self.assertGreaterEqual(h, 150)
                self.assertEqual((depth, ctype, comp, flt, inter), (8, 2, 0, 0, 0))
                scanlines = zlib.decompress(bytes(idat))
                self.assertEqual(len(scanlines), h * (1 + w * 3), fname)


class VisionParserTest(unittest.TestCase):
    def setUp(self) -> None:
        self.by_id = {c["id"]: c for c in vision.VISION_CASES}

    def test_extract_and_grade_all_kinds(self) -> None:
        self.assertTrue(vision._grade_vision(vision._extract_vision_answer("It shows a red circle.\nAnswer: red circle", self.by_id["color-shape"]), self.by_id["color-shape"]))
        self.assertFalse(vision._grade_vision(vision._extract_vision_answer("Answer: blue square", self.by_id["color-shape"]), self.by_id["color-shape"]))

        self.assertEqual(vision._extract_vision_answer("Answer: **CODE-4829**", self.by_id["ocr-code"]), "CODE-4829")
        self.assertTrue(vision._grade_vision(vision._extract_vision_answer("The code is code-4829.", self.by_id["ocr-code"]), self.by_id["ocr-code"]))

        self.assertEqual(vision._extract_vision_answer("There are five squares.\nAnswer: 5", self.by_id["object-count"]), 5)
        self.assertEqual(vision._extract_vision_answer("Answer: triangle", self.by_id["spatial-layout"]), "triangle")
        self.assertEqual(vision._extract_vision_answer("73 + 91 = 164\nAnswer: 164", self.by_id["multi-image-compare"]), 164)
        self.assertEqual(vision._extract_vision_answer("Answer: (B)", self.by_id["chart-bar-max"]), "B")


class FakeVisionServer(BaseHTTPRequestHandler):
    mode = "perfect"  # perfect | wrong_one | text_only
    posts = 0
    seen_image_counts: list[int] = []

    def log_message(self, *a):
        pass

    def _send(self, code: int, obj: dict) -> None:
        raw = json.dumps(obj).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self):
        if self.mode == "text_only":
            return self._send(200, {"data": [{"id": "m", "capabilities": {"vision": False}, "input_types": ["text"]}]})
        return self._send(200, {"data": [{"id": "m", "capabilities": {"vision": True}, "input_types": ["text", "image"]}]})

    def do_POST(self):
        FakeVisionServer.posts += 1
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        parts = body["messages"][-1]["content"]
        imgs = [p for p in parts if isinstance(p, dict) and p.get("type") == "image_url"]
        FakeVisionServer.seen_image_counts.append(len(imgs))
        prompt = next(p["text"] for p in parts if isinstance(p, dict) and p.get("type") == "text")
        case = next(c for c in vision.VISION_CASES if c["prompt"][:30] in prompt)
        ans = case["answer"]
        if self.mode == "wrong_one" and case["id"] == "object-count":
            ans = 4
        self._send(200, {
            "choices": [{"message": {"role": "assistant", "content": f"Answer: {ans}"}, "finish_reason": "stop"}],
            "usage": {"prompt_tokens": 250, "completion_tokens": 12},
        })


class VisionEndToEndTest(unittest.TestCase):
    def setUp(self) -> None:
        FakeVisionServer.mode = "perfect"
        FakeVisionServer.posts = 0
        FakeVisionServer.seen_image_counts = []
        self.http = ThreadingHTTPServer(("127.0.0.1", 0), FakeVisionServer)
        threading.Thread(target=self.http.serve_forever, daemon=True).start()
        self.dir = tempfile.TemporaryDirectory()
        self.target = config.Target("t", {"url": f"http://127.0.0.1:{self.http.server_address[1]}", "model": "m"})

    def tearDown(self) -> None:
        self.http.shutdown()
        self.http.server_close()
        self.dir.cleanup()

    def test_perfect_run_records_stats_and_export_table(self) -> None:
        run_dir = Path(self.dir.name)
        res = checks.run("vision", self.target, {}, run_dir, "vision")
        self.assertTrue(res["ok"], res["summary"])
        self.assertEqual(res["metrics"]["right"], 6)
        self.assertEqual(res["metrics"]["n"], 6)
        self.assertEqual(FakeVisionServer.seen_image_counts, [1, 1, 1, 1, 2, 1])
        self.assertTrue((run_dir / "vision.json").is_file())
        self.assertTrue((run_dir / "vision.transcript.md").is_file())
        self.assertTrue((run_dir / "vision_images" / "ocr-code.png").is_file())

        # Verify stats ledger ingestion and README export table
        (run_dir / "vision.summary.json").write_text(json.dumps({**res, "name": "vision", "type": "vision"}))
        (run_dir / "meta.json").write_text(json.dumps({
            "target": "t", "model": "m", "plan": "vision-check", "started": "20261205-180000", "status": "done",
            "checks": [{"name": "vision", "type": "vision", "ok": True, "summary": res["summary"]}],
        }))
        e = stats.entry(run_dir)
        self.assertIsNotNone(e)
        self.assertEqual(e["vision"]["right"], 6)
        self.assertEqual(len(e["vision"]["cases"]), 6)
        self.assertIn("### vision", "\n".join(stats._run_lines(e, "###")))
        md = export.tables(run_dir)
        self.assertIn("Built-in Vision Check", md)
        self.assertIn("CODE-4829", md)

    def test_wrong_answer_fails_with_missed_id(self) -> None:
        FakeVisionServer.mode = "wrong_one"
        res = checks.run("vision", self.target, {}, Path(self.dir.name), "vision")
        self.assertFalse(res["ok"])
        self.assertEqual(res["metrics"]["right"], 5)
        self.assertEqual(res["metrics"]["missed"], ["object-count"])

    def test_text_only_model_auto_skips_without_posting(self) -> None:
        FakeVisionServer.mode = "text_only"
        res = checks.run("vision", self.target, {}, Path(self.dir.name), "vision")
        self.assertIsNone(res["ok"])
        self.assertTrue(res["metrics"]["skipped"])
        self.assertEqual(FakeVisionServer.posts, 0)

    def test_feature_flag_skips_in_applies(self) -> None:
        t_no_vis = config.Target("t", {"url": "http://127.0.0.1:1", "model": "m", "features": {"vision": False}})
        self.assertFalse(checks.applies(t_no_vis, "vision", {}))
        self.assertTrue(checks.applies(self.target, "vision", {}))


if __name__ == "__main__":
    unittest.main()
