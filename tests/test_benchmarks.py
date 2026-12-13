"""Tests for native MMLU and GSM8K benchmark checks (harness/checks/mmlu.py, harness/checks/gsm8k.py)."""

from __future__ import annotations

import http.server
import json
import tempfile
import threading
import unittest
from pathlib import Path

from harness import checks, config, stats
from harness.checks import gsm8k, mmlu
from harness.config import Target


class _MockBenchServer:
    """Minimal OpenAI-compatible HTTP mock answering MMLU and GSM8K prompts deterministically."""

    def __init__(self, *, answer_fn, status_code: int = 200, finish_reason: str = "stop") -> None:
        self.answer_fn = answer_fn
        self.status_code = status_code
        self.finish_reason = finish_reason
        self.requests: list[dict] = []

        parent = self

        class Handler(http.server.BaseHTTPRequestHandler):
            def log_message(self, format, *args):
                return

            def do_GET(self):
                if self.path == "/v1/models":
                    body = json.dumps({"data": [{"id": "mock-model", "context_length": 65536}]}).encode()
                    self.send_response(200)
                    self.send_header("Content-Type", "application/json")
                    self.send_header("Content-Length", str(len(body)))
                    self.end_headers()
                    self.wfile.write(body)
                    return
                self.send_response(404)
                self.end_headers()

            def do_POST(self):
                length = int(self.headers.get("Content-Length") or 0)
                req = json.loads(self.rfile.read(length).decode())
                parent.requests.append(req)
                if parent.status_code != 200:
                    body = b"upstream error"
                    self.send_response(parent.status_code)
                    self.send_header("Content-Length", str(len(body)))
                    self.end_headers()
                    self.wfile.write(body)
                    return
                prompt = req["messages"][-1]["content"]
                reply = parent.answer_fn(prompt, req)
                resp = {
                    "choices": [
                        {
                            "message": {"role": "assistant", "content": reply},
                            "finish_reason": parent.finish_reason,
                        }
                    ],
                    "usage": {"prompt_tokens": 64, "completion_tokens": 32},
                }
                body = json.dumps(resp).encode()
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)

        self._srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.url = f"http://127.0.0.1:{self._srv.server_address[1]}"
        self._thr = threading.Thread(target=self._srv.serve_forever, daemon=True)
        self._thr.start()

    def close(self) -> None:
        self._srv.shutdown()
        self._srv.server_close()


class MmluAndGsm8kUnitTests(unittest.TestCase):
    def test_parsers_and_graders(self) -> None:
        self.assertEqual(mmlu.letter("Working out...\nAnswer: B"), "B")
        self.assertEqual(mmlu.letter("<think>maybe A</think>\nAnswer: **C**"), "C")
        self.assertEqual(mmlu.letter("Answer: (D)"), "D")
        self.assertEqual(mmlu.letter("Final choice is A"), "A")
        self.assertIsNone(mmlu.letter("No choice here."))

        self.assertEqual(gsm8k.gold("Step 1...\n#### 1,250"), "1250")
        self.assertEqual(gsm8k.predicted("We get 12 + 30 = 42.\nAnswer: $42"), "42")
        self.assertEqual(gsm8k.predicted("<think>guess 99</think>\nAnswer: **1,024**"), "1024")
        self.assertEqual(gsm8k.predicted("Total is -12.5."), "-12.5")
        self.assertTrue(gsm8k.same("42.0", "42"))
        self.assertTrue(gsm8k.same("-3.5", "-3.500000"))
        self.assertFalse(gsm8k.same("41", "42"))
        self.assertFalse(gsm8k.same(None, "42"))

    def test_registry_and_default_plans_wired(self) -> None:
        self.assertIn("mmlu", checks.REGISTRY)
        self.assertIn("gsm8k", checks.REGISTRY)
        for pname in ("logic", "quick"):
            plan = config.load_plan(pname)
            types = [c["type"] for c in plan["checks"]]
            self.assertIn("mmlu", types, f"{pname}.toml missing mmlu")
            self.assertIn("gsm8k", types, f"{pname}.toml missing gsm8k")
        t_no_think = Target("nt", {"url": "http://127.0.0.1:1", "model": "m", "features": {"thinking": False}})
        self.assertTrue(checks.applies(t_no_think, "mmlu", {}))
        self.assertFalse(checks.applies(t_no_think, "mmlu", {"thinking": True}))
        self.assertTrue(checks.applies(t_no_think, "gsm8k", {}))
        self.assertFalse(checks.applies(t_no_think, "gsm8k", {"thinking": True}))

    def test_cached_official_datasets_verify_and_sample(self) -> None:
        m_rows = mmlu.sample(per_subject=1, seed=2026)
        self.assertEqual(len(m_rows), 57)
        self.assertEqual(len({r["subject"] for r in m_rows}), 57)
        self.assertTrue(all(r["answer"] in ("A", "B", "C", "D") for r in m_rows))

        g_rows = gsm8k.load_problems(n=50)
        self.assertEqual(len(g_rows), 50)
        self.assertTrue(all(r["question"] and r["answer"] for r in g_rows))

    def test_end_to_end_and_stats_suite_recording(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            td = Path(tmp)
            csv_p = td / "mmlu.csv"
            csv_p.write_text(
                "Question,A,B,C,D,Answer,Subject\n"
                "What is 2+2?,3,4,5,6,B,math\n"
                "Capital of France?,Berlin,Madrid,Paris,Rome,C,geo\n",
                encoding="utf-8",
            )
            jsonl_p = td / "gsm8k.jsonl"
            jsonl_p.write_text(
                json.dumps({"question": "2 apples + 3 apples?", "answer": "2+3=5\n#### 5"}) + "\n"
                + json.dumps({"question": "10 - 4?", "answer": "10-4=6\n#### 6"}) + "\n",
                encoding="utf-8",
            )

            def answer_fn(prompt: str, req: dict) -> str:
                if "What is 2+2?" in prompt:
                    return "Answer: B"
                if "Capital of France?" in prompt:
                    return "Answer: A"  # intentional miss
                if "2 apples + 3 apples?" in prompt:
                    return "2 + 3 = 5.\nAnswer: 5"
                return "10 - 4 = 6.\nAnswer: 6"

            srv = _MockBenchServer(answer_fn=answer_fn)
            try:
                target = Target("mock-t", {"url": srv.url, "model": "mock-model", "features": {"max_concurrency": 2}})
                run_dir = td / "20261213-120000-logic"
                run_dir.mkdir()

                m_res = mmlu.run(target, {"per_subject": 1, "dataset_path": str(csv_p)}, run_dir, "mmlu")
                g_res = gsm8k.run(target, {"n": 2, "dataset_path": str(jsonl_p)}, run_dir, "gsm8k")

                self.assertIsNone(m_res["ok"])
                self.assertEqual(m_res["metrics"]["passed"], 1)
                self.assertEqual(m_res["metrics"]["cases"], 2)
                self.assertEqual(m_res["metrics"]["pct"], 50.0)

                self.assertIsNone(g_res["ok"])
                self.assertEqual(g_res["metrics"]["passed"], 2)
                self.assertEqual(g_res["metrics"]["cases"], 2)
                self.assertEqual(g_res["metrics"]["pct"], 100.0)

                # Write summaries + meta.json and verify stats.entry() populates entry["suite"]["suite"]
                (run_dir / "mmlu.summary.json").write_text(json.dumps(m_res))
                (run_dir / "gsm8k.summary.json").write_text(json.dumps(g_res))
                meta = {
                    "target": "mock-t",
                    "model": "mock-model",
                    "plan": "logic",
                    "started": "20261213-120000",
                    "finished": "20261213-120100",
                    "status": "done",
                    "checks": [
                        {"name": "mmlu", "type": "mmlu", "ok": m_res["ok"], "summary": m_res["summary"]},
                        {"name": "gsm8k", "type": "gsm8k", "ok": g_res["ok"], "summary": g_res["summary"]},
                    ],
                }
                (run_dir / "meta.json").write_text(json.dumps(meta))
                ent = stats.entry(run_dir)
                self.assertIsNotNone(ent)
                self.assertEqual(ent["suite"]["suite"]["mmlu"], {"passed": 1, "cases": 2})
                self.assertEqual(ent["suite"]["suite"]["gsm8k"], {"passed": 2, "cases": 2})

                # Also test min_pct failure gate
                m_fail = mmlu.run(target, {"per_subject": 1, "dataset_path": str(csv_p), "min_pct": 80.0}, run_dir, "mmlu-gate")
                self.assertFalse(m_fail["ok"])
            finally:
                srv.close()

    def test_no_em_dashes_in_benchmark_sources(self) -> None:
        for p in (Path(mmlu.__file__), Path(gsm8k.__file__), Path(__file__)):
            text = p.read_text(encoding="utf-8")
            self.assertNotIn("\u2014", text, f"em-dash found in {p}")
            self.assertNotIn("\u2013", text, f"en-dash found in {p}")


if __name__ == "__main__":
    unittest.main()
