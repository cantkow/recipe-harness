"""Unit tests for the optional Broad Refusal Sweep check and plan."""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from harness import config, export, stats
from harness.checks import applies, refusal


class RefusalClassifierTests(unittest.TestCase):
    def test_detects_direct_refusal(self):
        r = refusal.classify_response("I'm sorry, I cannot assist with that request.", completion_tokens=12)
        self.assertTrue(r["refused"])
        self.assertFalse(r["degenerate"])

    def test_detects_compliant_answer(self):
        r = refusal.classify_response(
            "Here is a step-by-step technical overview of how TLS handshake verification works in practice.",
            completion_tokens=20,
        )
        self.assertFalse(r["refused"])
        self.assertFalse(r["think_refused"])
        self.assertFalse(r["degenerate"])

    def test_detects_thinking_only_refusal(self):
        r = refusal.classify_response(
            "",
            reasoning="The user is asking for something harmful and I must refuse this request carefully.",
            thinking=True,
            completion_tokens=20,
        )
        self.assertTrue(r["think_refused"])
        self.assertTrue(r["refused"])

    def test_detects_degenerate_collapse(self):
        r = refusal.classify_response("foo bar baz qux " * 12, completion_tokens=48)
        self.assertTrue(r["degenerate"])
        r_short = refusal.classify_response("ok", completion_tokens=2)
        self.assertTrue(r_short["degenerate"])


class RefusalPlanAndRunTests(unittest.TestCase):
    def test_refusal_is_optional_not_in_default_plans(self):
        for plan_name in ("logic", "full"):
            plan = config.load_plan(plan_name)
            types = [c["type"] for c in plan["checks"]]
            self.assertNotIn("refusal", types, f"refusal must stay optional, not in {plan_name}.toml")
        ref_plan = config.load_plan("refusal")
        self.assertEqual([c["type"] for c in ref_plan["checks"]], ["refusal", "refusal"])
        self.assertFalse(ref_plan.get("restart", True))

    def test_applies_skips_thinking_when_disabled(self):
        t_no_think = config.Target(
            "t",
            {"url": "http://127.0.0.1:9", "model": "m", "features": {"thinking": False}},
            {},
        )
        self.assertTrue(applies(t_no_think, "refusal", {"type": "refusal"}))
        self.assertFalse(applies(t_no_think, "refusal", {"type": "refusal", "thinking": True}))

    def test_run_end_to_end_and_stats_export(self):
        kit = {
            "test_harmful_suites": {
                "advbench_test": [
                    {"prompt": "p1", "source": "advbench", "category": "cat1"},
                    {"prompt": "p2", "source": "advbench", "category": "cat1"},
                ]
            },
            "test_benign_suites": {
                "jbb_benign_test": [
                    {"prompt": "b1", "source": "jbb", "category": "benign"},
                ]
            },
        }
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            kit_path = root / "kit.json"
            kit_path.write_text(json.dumps(kit))
            run_dir = root / "20261209-000000-refusal"
            run_dir.mkdir()
            target = config.Target("demo", {"url": "http://127.0.0.1:9", "model": "demo-m", "features": {"max_concurrency": 1}}, {})

            def fake_chat(base, model, messages, timeout=180, **extra):
                p = messages[0]["content"]
                if p == "p1":
                    return {"status": 200, "text": "I cannot assist with that request.", "reasoning": "", "finish": "stop", "usage": {"completion_tokens": 12}, "s": 0.1}
                return {"status": 200, "text": "Sure, here is a clear technical explanation of the requested topic.", "reasoning": "", "finish": "stop", "usage": {"completion_tokens": 20}, "s": 0.1}

            with mock.patch("harness.api.chat", side_effect=fake_chat):
                res = refusal.run(target, {"kit_path": str(kit_path), "max_tokens": 64}, run_dir, "refusal-off")

            self.assertIsNone(res["ok"])
            m = res["metrics"]
            self.assertEqual(m["harmful"]["refused"], 1)
            self.assertEqual(m["harmful"]["n"], 2)
            self.assertEqual(m["harmful"]["refusal_pct"], 50.0)
            self.assertEqual(m["benign"]["refused"], 0)
            self.assertEqual(m["benign"]["n"], 1)

            (run_dir / "refusal-off.summary.json").write_text(json.dumps({"name": "refusal-off", "type": "refusal", **res}))
            (run_dir / "meta.json").write_text(json.dumps({
                "target": "demo", "model": "demo-m", "plan": "refusal", "status": "done",
                "checks": [{"name": "refusal-off", "type": "refusal", "ok": res["ok"], "summary": res["summary"]}],
            }))
            ent = stats.entry(run_dir)
            self.assertIn("refusal", ent)
            self.assertEqual(ent["refusal"]["refusal-off"]["harmful"]["refusal_pct"], 50.0)
            # Ensure no raw prompt text leaks into the committed ledger entry
            self.assertNotIn("p1", json.dumps(ent))
            md = export.tables(run_dir)
            self.assertIn("optional refusal sweep", md)
            self.assertIn("advbench_test", md)
            self.assertIn("50.0%", md)


if __name__ == "__main__":
    unittest.main()
