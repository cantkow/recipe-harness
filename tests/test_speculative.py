"""Tests for the built-in speculative decoding check (harness/checks/speculative.py)."""

from __future__ import annotations

import json
import tempfile
import threading
import time
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from harness import checks, config, export, stats
from harness.checks import speculative


class FakeSpeculativeServer(BaseHTTPRequestHandler):
    mode = "good"  # good | diverge_code | diverge_code_logprobs | no_draft_param | with_ids
    seq = 0

    def log_message(self, *a):
        pass

    def do_GET(self):
        raw = json.dumps({"data": [{"id": "m", "owned_by": "tensorfold"}]}).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        is_plain = body.get("draft") is False
        if self.mode == "no_draft_param" and is_plain:
            raw = json.dumps({"error": {"message": "unknown field: draft"}}).encode()
            self.send_response(400)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(raw)))
            self.end_headers()
            self.wfile.write(raw)
            return

        prompt = body["messages"][-1]["content"]
        phase = next(p for p, txt in speculative.SPEC_PROMPTS if txt[:25] in prompt)
        text = f"Deterministic reply for {phase} phase with clean tokens."
        if self.mode in ("diverge_code", "diverge_code_logprobs") and phase == "code" and is_plain:
            text = f"Deterministic reply for {phase} phase with DIFFERENT tokens."

        if not body.get("stream"):
            if self.mode != "diverge_code_logprobs" or not body.get("logprobs"):
                raw = json.dumps({"error": {"message": "logprobs unsupported"}}).encode()
                self.send_response(400)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(raw)))
                self.end_headers()
                self.wfile.write(raw)
                return
            prefix = f"Deterministic reply for {phase} phase with "
            lp_content = [
                {"token": prefix, "logprob": -0.01, "top_logprobs": [{"token": prefix, "logprob": -0.01}]},
                {
                    "token": "DIFFERENT",
                    "logprob": -0.6800,
                    "top_logprobs": [
                        {"token": "DIFFERENT", "logprob": -0.6800},
                        {"token": "clean", "logprob": -0.6925},
                    ],
                },
                {"token": " tokens.", "logprob": -0.02, "top_logprobs": [{"token": " tokens.", "logprob": -0.02}]},
            ]
            raw = json.dumps({
                "id": "chatcmpl-probe",
                "choices": [{"message": {"content": text}, "finish_reason": "stop", "logprobs": {"content": lp_content}}],
                "usage": {"prompt_tokens": 30, "completion_tokens": 64},
            }).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(raw)))
            self.end_headers()
            self.wfile.write(raw)
            return

        FakeSpeculativeServer.seq += 1
        chunk_id = f"chatcmpl-req-{phase}" if self.mode == "with_ids" and not is_plain else None
        extra_id = {"id": chunk_id} if chunk_id else {}

        self.send_response(200)
        self.send_header("Content-Type", "text/event-stream")
        self.end_headers()
        # First chunk immediately, second chunk slower for undrafted so speedup > 1.5x is measurable
        mid = len(text) // 2
        self.wfile.write(f"data: {json.dumps({**extra_id, 'choices': [{'delta': {'content': text[:mid]}, 'finish_reason': None}]})}\n\n".encode())
        self.wfile.flush()
        time.sleep(0.06 if is_plain else 0.02)
        self.wfile.write(f"data: {json.dumps({**extra_id, 'choices': [{'delta': {'content': text[mid:]}, 'finish_reason': 'stop'}]})}\n\n".encode())
        self.wfile.write(f"data: {json.dumps({**extra_id, 'choices': [], 'usage': {'prompt_tokens': 30, 'completion_tokens': 64}})}\n\n".encode())
        self.wfile.write(b"data: [DONE]\n\n")
        self.wfile.flush()


class SpeculativeCheckTest(unittest.TestCase):
    def setUp(self) -> None:
        FakeSpeculativeServer.mode = "good"
        self.http = ThreadingHTTPServer(("127.0.0.1", 0), FakeSpeculativeServer)
        threading.Thread(target=self.http.serve_forever, daemon=True).start()
        self.dir = tempfile.TemporaryDirectory()
        self.url = f"http://127.0.0.1:{self.http.server_address[1]}"

    def tearDown(self) -> None:
        self.http.shutdown()
        self.http.server_close()
        self.dir.cleanup()

    def test_drafted_vs_undrafted_speedup_parity_engine_and_export(self) -> None:
        fake_log = (
            "echo 'done chatcmpl-1 prompt=30 cached=0 tokens=64 rounds=24 accepted=40/60'"
        )
        target = config.Target("t", {"url": self.url, "model": "m", "commands": {"server_log": fake_log}})
        run_dir = Path(self.dir.name)
        res = checks.run("speculative", target, {}, run_dir, "speculative")

        self.assertTrue(res["ok"], res["summary"])
        m = res["metrics"]
        self.assertEqual(m["parity_passed"], 4)
        self.assertEqual(m["parity_total"], 4)
        self.assertGreater(m["drafted_tps"], m["plain_tps"])
        self.assertGreater(m["speedup"], 1.3)
        self.assertTrue(m["drafting_active"])
        self.assertIsNotNone(m["engine"])
        self.assertAlmostEqual(m["engine"]["tokens_a_round"], 64 / 24, places=2)
        self.assertAlmostEqual(m["engine"]["accept_rate"], 40 / 60, places=3)
        self.assertTrue((run_dir / "speculative.json").is_file())
        self.assertTrue((run_dir / "speculative.transcript.md").is_file())

        # Verify stats ledger ingestion and README export table
        (run_dir / "speculative.summary.json").write_text(json.dumps({**res, "name": "speculative", "type": "speculative"}))
        (run_dir / "meta.json").write_text(json.dumps({
            "target": "t", "model": "m", "plan": "speculative", "started": "20261205-180500", "status": "done",
            "checks": [{"name": "speculative", "type": "speculative", "ok": True, "summary": res["summary"]}],
        }))
        e = stats.entry(run_dir)
        self.assertIsNotNone(e)
        self.assertEqual(e["speculative"]["parity_passed"], 4)
        self.assertIn("### speculative", "\n".join(stats._run_lines(e, "###")))
        md = export.tables(run_dir)
        self.assertIn("Speculative Decoding", md)
        self.assertIn("EXACT", md)

    def test_parity_divergence_fails_and_records_diff_pos(self) -> None:
        FakeSpeculativeServer.mode = "diverge_code"
        target = config.Target("t", {"url": self.url, "model": "m"})
        run_dir = Path(self.dir.name)
        res = checks.run("speculative", target, {"phases": ["prose", "code"]}, run_dir, "speculative")
        self.assertFalse(res["ok"])
        self.assertEqual(res["metrics"]["parity_passed"], 1)
        self.assertEqual(res["metrics"]["parity_failed"], ["code"])
        saved = json.loads((run_dir / "speculative.json").read_text())
        code_case = next(c for c in saved["cases"] if c["phase"] == "code")
        self.assertFalse(code_case["exact"])
        self.assertIsNotNone(code_case["diff_pos"])
        self.assertIn("phase with ", code_case["diff_context"])
        self.assertTrue(code_case["drafted_diff"].startswith("clean"))
        self.assertTrue(code_case["plain_diff"].startswith("DIFFERENT"))
        self.assertNotIn("top2_margin", code_case)
        transcript = (run_dir / "speculative.transcript.md").read_text()
        self.assertIn("## Parity Divergences", transcript)
        self.assertIn(f"DIFF (@{code_case['diff_pos']})", transcript)
        self.assertIn("DIFFERENT", transcript)

    def test_parity_divergence_probes_logprob_tie_margin(self) -> None:
        FakeSpeculativeServer.mode = "diverge_code_logprobs"
        target = config.Target("t", {"url": self.url, "model": "m"})
        run_dir = Path(self.dir.name)
        res = checks.run("speculative", target, {"phases": ["code"]}, run_dir, "speculative")
        self.assertFalse(res["ok"])
        saved = json.loads((run_dir / "speculative.json").read_text())
        code_case = saved["cases"][0]
        self.assertEqual(code_case["diff_token_idx"], 1)
        self.assertAlmostEqual(code_case["top2_margin"], 0.0125, places=4)
        self.assertEqual(code_case["top_candidates"][0]["token"], "DIFFERENT")
        self.assertEqual(code_case["top_candidates"][1]["token"], "clean")
        self.assertAlmostEqual(res["metrics"]["by_phase"]["code"]["top2_margin"], 0.0125, places=4)
        transcript = (run_dir / "speculative.transcript.md").read_text()
        self.assertIn("margin 0.0125", transcript)
        self.assertIn("Plain top logprobs at divergence:", transcript)

    def test_server_log_filters_by_request_id_to_prevent_cross_check_bleed(self) -> None:
        FakeSpeculativeServer.mode = "with_ids"
        fake_log = (
            "printf '%s\\n' "
            "'done chatcmpl-stale-prefill prompt=203008 cached=0 tokens=50 rounds=25 accepted=25/50' "
            "'done chatcmpl-req-prose prompt=30 cached=0 tokens=64 rounds=24 accepted=40/60'"
        )
        target = config.Target("t", {"url": self.url, "model": "m", "commands": {"server_log": fake_log}})
        run_dir = Path(self.dir.name)
        res = checks.run("speculative", target, {"phases": ["prose"]}, run_dir, "speculative")
        self.assertTrue(res["ok"], res["summary"])
        eng = res["metrics"]["engine"]
        self.assertEqual(eng["requests"], 1)
        self.assertEqual(eng["prompt"], 30)
        self.assertEqual(eng["tokens"], 64)
        self.assertAlmostEqual(eng["tokens_a_round"], 64 / 24, places=2)

    def test_third_party_server_rejecting_draft_flag_measures_gracefully(self) -> None:
        FakeSpeculativeServer.mode = "no_draft_param"
        target = config.Target("t", {"url": self.url, "model": "m"})
        res = checks.run("speculative", target, {"phases": ["prose"]}, Path(self.dir.name), "speculative")
        self.assertIsNone(res["ok"])
        self.assertFalse(res["metrics"]["undrafted_supported"])
        self.assertGreater(res["metrics"]["drafted_tps"], 0)

    def test_feature_flag_skips_non_drafting_targets(self) -> None:
        t_no_draft = config.Target("t", {"url": self.url, "model": "m", "features": {"drafts": False}})
        t_yes = config.Target("t", {"url": self.url, "model": "m"})
        self.assertFalse(checks.applies(t_no_draft, "speculative", {}))
        self.assertTrue(checks.applies(t_yes, "speculative", {}))


if __name__ == "__main__":
    unittest.main()
