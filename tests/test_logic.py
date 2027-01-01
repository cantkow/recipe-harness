"""Tests for the 10-question logic assessment (harness/checks/logic.py and plans/logic.toml):
independent mathematical verification of every ground-truth answer, strict minimality of the
deduction puzzles, answer parser edge cases, and end-to-end execution against a fake OpenAI server."""

from __future__ import annotations

import itertools
import json
import re
import tempfile
import threading
import unittest
from collections import deque
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from harness import __main__ as cli
from harness import checks, config, stats
from harness.checks import logic


class GroundTruthVerificationTest(unittest.TestCase):
    """Independently solve every question in logic.QUESTIONS to guarantee zero faulty ground truth."""

    def setUp(self) -> None:
        self.by_id = {q["id"]: q for q in logic.QUESTIONS}

    def test_ten_unique_questions_with_no_em_dashes(self) -> None:
        self.assertEqual(len(logic.QUESTIONS), 10)
        self.assertEqual(len(self.by_id), 10)
        for q in logic.QUESTIONS:
            for field in ("id", "category", "prompt", "format_hint", "reason"):
                self.assertNotIn("\u2014", q[field])
                self.assertNotIn("\u2013", q[field])

    def test_q1_river_capacity(self) -> None:
        start, goal = (0, 0, 0, 0), (1, 1, 1, 1)

        def safe(st: tuple[int, int, int, int]) -> bool:
            f, fx, g, gr = st
            return not ((fx == g and f != fx) or (g == gr and f != g))

        q = deque([(start, 0)])
        seen = {start}
        best = None
        while q:
            st, d = q.popleft()
            if st == goal:
                best = d
                break
            f = st[0]
            items = [i for i in (1, 2, 3) if st[i] == f]
            for k in (0, 1, 2):
                for take in itertools.combinations(items, k):
                    nxt = list(st)
                    nxt[0] = 1 - f
                    for i in take:
                        nxt[i] = 1 - f
                    t = tuple(nxt)
                    if safe(t) and t not in seen:
                        seen.add(t)
                        q.append((t, d + 1))
        self.assertEqual(best, self.by_id["river-capacity"]["answer"])

    def test_q2_syllogism_exhaustive_models(self) -> None:
        types = list(itertools.product([0, 1], repeat=4))  # (RackA, Linux, ECC, Offline)
        opts = {
            "A": lambda M: any(r and e for r, l, e, o in M),
            "B": lambda M: all((not r) or (not o) for r, l, e, o in M),
            "C": lambda M: any(l and (not o) for r, l, e, o in M),
            "D": lambda M: all(o or l for r, l, e, o in M),
        }
        holds_always = {k: True for k in opts}
        for sz in range(1, 5):
            for M in itertools.combinations_with_replacement(types, sz):
                if (
                    all((not r) or l for r, l, e, o in M)
                    and any(l and e for r, l, e, o in M)
                    and all((not e) or (not o) for r, l, e, o in M)
                    and any(r for r, l, e, o in M)
                ):
                    for k, fn in opts.items():
                        if not fn(M):
                            holds_always[k] = False
        necessary = [k for k, ok in holds_always.items() if ok]
        self.assertEqual(necessary, [self.by_id["syllogism"]["answer"]])

    def test_q3_knights_knaves_unique_and_minimal(self) -> None:
        fa = lambda A, B, C: B == C
        fb = lambda A, B, C: not C
        fc = lambda A, B, C: (A + B + C) >= 2
        sols = [
            (A, B, C)
            for A, B, C in itertools.product([0, 1], repeat=3)
            if A == int(fa(A, B, C)) and B == int(fb(A, B, C)) and C == int(fc(A, B, C))
        ]
        self.assertEqual(sols, [(0, 1, 0)])
        names = ["Alice", "Bob", "Carol"]
        knights = [names[i] for i, v in enumerate(sols[0]) if v]
        self.assertEqual(knights, [self.by_id["knights-knaves"]["answer"]])
        # Every single statement is strictly necessary
        for drop in range(3):
            sub = [
                (A, B, C)
                for A, B, C in itertools.product([0, 1], repeat=3)
                if (drop == 0 or A == int(fa(A, B, C)))
                and (drop == 1 or B == int(fb(A, B, C)))
                and (drop == 2 or C == int(fc(A, B, C)))
            ]
            self.assertGreaterEqual(len(sub), 2)

    def test_q4_scheduling_csp_unique_and_minimal(self) -> None:
        tasks = ["Alpha", "Beta", "Gamma", "Delta", "Epsilon"]
        rules = [
            lambda p: p["Beta"] == p["Alpha"] + 1,
            lambda p: p["Gamma"] >= p["Beta"] + 2,
            lambda p: p["Epsilon"] < p["Delta"],
            lambda p: p["Alpha"] != 1,
        ]
        sols = [
            perm
            for perm in itertools.permutations(tasks)
            if all(r({t: i + 1 for i, t in enumerate(perm)}) for r in rules)
        ]
        self.assertEqual(len(sols), 1)
        self.assertEqual(sols[0][3], self.by_id["scheduling-csp"]["answer"])
        for drop in range(len(rules)):
            sub = [
                perm
                for perm in itertools.permutations(tasks)
                if all(r({t: i + 1 for i, t in enumerate(perm)}) for j, r in enumerate(rules) if j != drop)
            ]
            self.assertGreaterEqual(len(sub), 2)

    def test_q5_bayes_base_rate(self) -> None:
        p = (0.10 * 0.12) / (0.10 * 0.12 + 0.90 * 0.04) * 100
        self.assertAlmostEqual(p, self.by_id["bayes-base-rate"]["answer"])

    def test_q6_state_tracking(self) -> None:
        a, b, c = 24, 18, 12
        d = a // 2; a -= d; b += d
        d = b // 3; b -= d; c += d
        a, c = c, a
        a -= 5; b += 5; c *= 2
        d = c // 4; c -= d; a += d
        self.assertEqual(a, self.by_id["state-tracking"]["answer"])

    def test_q7_code_trace_executes_prompt_snippet(self) -> None:
        m = re.search(r"```python\n(.*?)```", self.by_id["code-trace"]["prompt"], re.S)
        self.assertIsNotNone(m)
        ns: dict = {}
        exec(m.group(1), ns)
        self.assertEqual(ns["compute"](10), self.by_id["code-trace"]["answer"])

    def test_q8_adversarial_pigeonhole(self) -> None:
        first_guaranteed = None
        for k in range(1, 29):
            ok = True
            for r in range(min(10, k) + 1):
                for b in range(min(8, k - r) + 1):
                    for g in range(min(6, k - r - b) + 1):
                        w = k - r - b - g
                        if 0 <= w <= 4 and not (max(r, b, g, w) >= 3 and b >= 1):
                            ok = False
                            break
                    if not ok:
                        break
                if not ok:
                    break
            if ok:
                first_guaranteed = k
                break
        self.assertEqual(first_guaranteed, self.by_id["adversarial-pigeonhole"]["answer"])

    def test_q9_modular_crt(self) -> None:
        h = next(x for x in range(200) if x % 4 == 2 and x % 5 == 3 and x % 3 == 1)
        self.assertEqual(h, self.by_id["modular-crt"]["answer"])

    def test_q10_dedup_invariant(self) -> None:
        unique = 200 * 0.02
        self.assertAlmostEqual(unique / 0.04, self.by_id["dedup-invariant"]["answer"])


class ParserAndGraderTest(unittest.TestCase):
    def setUp(self) -> None:
        self.by_id = {q["id"]: q for q in logic.QUESTIONS}

    def test_int_formats(self) -> None:
        q = self.by_id["bayes-base-rate"]
        for reply in ("Step by step...\nAnswer: 25%", "Answer: **25**", r"Therefore $\boxed{25}$%", "Final probability is 25%"):
            self.assertEqual(logic.extract_answer(reply, q), 25, reply)
            self.assertTrue(logic.grade(logic.extract_answer(reply, q), q))
        q10 = self.by_id["dedup-invariant"]
        self.assertEqual(logic.extract_answer("Answer: **100 GB**", q10), 100)

    def test_choice_formats(self) -> None:
        q = self.by_id["syllogism"]
        for reply in ("Answer: C", "Answer: (C)", "**Answer:** c", r"\boxed{\text{C}}", "Thus option (C) must hold."):
            self.assertEqual(logic.extract_answer(reply, q), "C", reply)
            self.assertTrue(logic.grade(logic.extract_answer(reply, q), q))
        self.assertFalse(logic.grade(logic.extract_answer("Answer: A", q), q))

    def test_word_formats(self) -> None:
        q = self.by_id["scheduling-csp"]
        for reply in ("Answer: Delta", "Answer: **delta**.", r"Therefore \boxed{\text{Delta}}.", "Slot 4 must be Delta."):
            self.assertEqual(logic.extract_answer(reply, q), "Delta", reply)
            self.assertTrue(logic.grade(logic.extract_answer(reply, q), q))
        self.assertIsNone(logic.extract_answer("No matching name here.", q))


class FakeLogicServer(BaseHTTPRequestHandler):
    mode = "perfect"  # perfect | wrong_one | off_misses_think_fixes | truncated | leak | no_reasoning
    context_length = 196608
    last_max_tokens: list[int] = []

    def log_message(self, *a):
        pass

    def do_GET(self):
        raw = json.dumps({
            "data": [{
                "id": "m",
                "context_length": self.context_length,
                "capabilities": {
                    "thinking_switch": True,
                    "reasoning": True,
                    "limits": {"context_window": self.context_length, "max_output_tokens": self.context_length - 1},
                },
            }]
        }).encode()
        self.send_response(200)
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        FakeLogicServer.last_max_tokens.append(body.get("max_tokens"))
        prompt = body["messages"][-1]["content"]
        thinking = bool((body.get("chat_template_kwargs") or {}).get("enable_thinking"))
        item = next(q for q in logic.QUESTIONS if q["prompt"][:40] in prompt)

        ans = item["answer"]
        finish = "stop"
        if self.mode == "wrong_one" and item["id"] == "adversarial-pigeonhole":
            ans = 9
        if self.mode == "off_misses_think_fixes" and (not thinking) and item["id"] == "adversarial-pigeonhole":
            ans = 9
        if self.mode == "truncated" and item["id"] == "code-trace":
            finish = "length"

        content = f"Reasoning summary.\nAnswer: {ans}"
        if self.mode == "leak" and item["id"] == "river-capacity":
            content = f"<think>oops</think>\nAnswer: {ans}"
        reasoning = ""
        if thinking and self.mode != "no_reasoning":
            reasoning = f"Chain of thought for {item['id']}:\nStep 1: verify constraints.\nStep 2: conclude {ans}."

        raw = json.dumps({
            "choices": [{"message": {"role": "assistant", "content": content, "reasoning_content": reasoning}, "finish_reason": finish}],
            "usage": {"prompt_tokens": 80, "completion_tokens": 120 if thinking else 42},
        }).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)


class LogicCheckEndToEndTest(unittest.TestCase):
    def setUp(self) -> None:
        FakeLogicServer.mode = "perfect"
        FakeLogicServer.context_length = 196608
        FakeLogicServer.last_max_tokens = []
        self.http = ThreadingHTTPServer(("127.0.0.1", 0), FakeLogicServer)
        threading.Thread(target=self.http.serve_forever, daemon=True).start()
        self.dir = tempfile.TemporaryDirectory()
        self.target = config.Target("t", {"url": f"http://127.0.0.1:{self.http.server_address[1]}", "model": "m"})

    def tearDown(self) -> None:
        self.http.shutdown()
        self.http.server_close()
        self.dir.cleanup()
        FakeLogicServer.mode = "perfect"
        FakeLogicServer.context_length = 196608
        FakeLogicServer.last_max_tokens = []

    def test_plan_loads_and_applies_respects_thinking_feature(self) -> None:
        plan = config.load_plan("logic")
        logic_checks = [c for c in plan["checks"] if c["type"] == "logic"]
        self.assertEqual(len(logic_checks), 2)
        t_no_think = config.Target("t", {"url": "http://127.0.0.1:1", "model": "m", "features": {"thinking": False}})
        self.assertTrue(checks.applies(t_no_think, "logic", logic_checks[0]))
        self.assertFalse(checks.applies(t_no_think, "logic", logic_checks[1]))
        self.assertTrue(checks.applies(self.target, "logic", logic_checks[1]))

    def test_perfect_thinking_off(self) -> None:
        r = checks.run("logic", self.target, {}, Path(self.dir.name), "logic-off")
        self.assertTrue(r["ok"], r["summary"])
        self.assertEqual(r["metrics"]["right"], 10)
        self.assertEqual(r["metrics"]["pct"], 100.0)
        saved = json.loads((Path(self.dir.name) / "logic-off.json").read_text())
        self.assertEqual(len(saved), 10)

    def test_wrong_answer_reports_missed_id(self) -> None:
        FakeLogicServer.mode = "wrong_one"
        r = checks.run("logic", self.target, {}, Path(self.dir.name), "logic-off")
        self.assertFalse(r["ok"])
        self.assertEqual(r["metrics"]["right"], 9)
        self.assertEqual(r["metrics"]["missed"], ["adversarial-pigeonhole"])
        self.assertIn("adversarial-pigeonhole", r["summary"])

    def test_truncated_reply_fails(self) -> None:
        FakeLogicServer.mode = "truncated"
        r = checks.run("logic", self.target, {}, Path(self.dir.name), "logic-off")
        self.assertFalse(r["ok"])
        self.assertEqual(r["metrics"]["cut"], 1)
        self.assertEqual(r["metrics"]["missed"], ["code-trace"])

    def test_thinking_on_pass_and_leak_detection(self) -> None:
        r = checks.run("logic", self.target, {"thinking": True}, Path(self.dir.name), "logic-thinking")
        self.assertTrue(r["ok"], r["summary"])
        self.assertEqual(r["metrics"]["reasoned"], 10)
        self.assertEqual(r["metrics"]["leaks"], 0)

        FakeLogicServer.mode = "leak"
        r2 = checks.run("logic", self.target, {"thinking": True}, Path(self.dir.name), "logic-leak")
        self.assertFalse(r2["ok"])
        self.assertEqual(r2["metrics"]["leaks"], 1)

    def test_budget_uses_50176_on_large_context_and_caps_on_32k(self) -> None:
        r_off = checks.run("logic", self.target, {"thinking": False, "ids": ["river-capacity"]}, Path(self.dir.name), "lo-big")
        self.assertEqual(r_off["metrics"]["max_tokens"], 16384)
        self.assertEqual(FakeLogicServer.last_max_tokens[-1], 16384)

        r_big = checks.run("logic", self.target, {"thinking": True, "ids": ["river-capacity"]}, Path(self.dir.name), "lt-big")
        self.assertEqual(r_big["metrics"]["max_tokens"], 50176)
        self.assertEqual(FakeLogicServer.last_max_tokens[-1], 50176)

        FakeLogicServer.context_length = 32768
        r_32k = checks.run("logic", self.target, {"thinking": True, "ids": ["river-capacity"]}, Path(self.dir.name), "lt-32k")
        self.assertEqual(r_32k["metrics"]["max_tokens"], 31744)
        self.assertEqual(FakeLogicServer.last_max_tokens[-1], 31744)

    def test_quick_run_both_modes_logs_thinking_and_writes_findings_and_stats(self) -> None:
        FakeLogicServer.mode = "off_misses_think_fixes"
        out_dir = Path(self.dir.name) / "quick-both"
        run_dir, meta, report = logic.quick_run(self.target, mode="both", workers=2, out_dir=out_dir)

        self.assertEqual(meta["status"], "done")
        self.assertEqual([c["name"] for c in meta["checks"]], ["logic-off", "logic-thinking"])
        self.assertFalse(meta["checks"][0]["ok"])
        self.assertTrue(meta["checks"][1]["ok"])

        # Full thinking trace recorded in run.log, transcript markdown, and JSON
        run_log = (run_dir / "run.log").read_text()
        self.assertIn("[logic-thinking][think:adversarial-pigeonhole]", run_log)
        self.assertIn("Chain of thought for adversarial-pigeonhole:", run_log)

        transcript = (run_dir / "logic-thinking.transcript.md").read_text()
        self.assertIn("### Thinking (`reasoning_content`)", transcript)
        self.assertIn("Step 2: conclude 21.", transcript)

        think_json = json.loads((run_dir / "logic-thinking.json").read_text())
        self.assertEqual(len(think_json), 10)
        self.assertTrue(all(x["reasoning"] for x in think_json))

        # Side-by-side findings report captures Thinking Off vs Thinking On delta
        self.assertIn("9/10", report)
        self.assertIn("10/10", report)
        self.assertIn("+thinking fixed", report)

        # Stats ledger ingests structured logic results and renders markdown table
        e = stats.entry(run_dir)
        self.assertIsNotNone(e)
        self.assertEqual(e["logic"]["logic-off"]["right"], 9)
        self.assertEqual(e["logic"]["logic-thinking"]["right"], 10)
        self.assertEqual(e["logic"]["logic-thinking"]["max_tokens"], 50176)
        md_lines = "\n".join(stats._run_lines(e, "###"))
        self.assertIn("### logic", md_lines)
        self.assertIn("thinking on", md_lines)

    def test_default_plan_is_logic_only_and_optional_plans_parse(self) -> None:
        # Verify CLI `harness run <target>` defaults --plan to "logic"
        import io
        from contextlib import redirect_stdout
        from unittest import mock
        buf = io.StringIO()
        with mock.patch.object(cli, "load_target", return_value=self.target), redirect_stdout(buf):
            rc = cli.main(["run", "t", "--dry-run"])
        self.assertEqual(rc, 0)
        out = buf.getvalue()
        self.assertIn("plan logic: restart False", out)
        self.assertIn("logic      {'label': 'off'", out)
        self.assertIn("logic      {'label': 'thinking'", out)

        # Default logic plan runs 10-Q logic (off + thinking) + MMLU-57 + GSM8K-50 + prefill + agentic + structured + tools + vision + speculative
        logic_plan = config.load_plan("logic")
        self.assertFalse(logic_plan.get("restart", True))
        self.assertEqual(
            [(c["type"], c.get("label"), bool(c.get("thinking"))) for c in logic_plan["checks"]],
            [
                ("logic", "off", False),
                ("logic", "thinking", True),
                ("mmlu", None, False),
                ("gsm8k", None, False),
                ("prefill", None, False),
                ("agentic", "hermes", False),
                ("structured", None, False),
                ("tools", None, False),
                ("vision", None, False),
                ("speculative", None, False),
            ],
        )

        # logic-only plan keeps strictly the 10 logic questions (off + thinking)
        only_plan = config.load_plan("logic-only")
        self.assertEqual(
            [(c["type"], c.get("label"), bool(c.get("thinking"))) for c in only_plan["checks"]],
            [("logic", "off", False), ("logic", "thinking", True)],
        )

        # Standalone and optional deeper plans parse cleanly
        for pname in ("structured", "tools", "vision-check", "speculative", "mmlu", "gsm8k", "voxel-aqueduct", "voxel-coral", "voxel-demo94", "quick", "quick-soak", "quality-off", "thinking", "full"):
            p = config.load_plan(pname)
            self.assertTrue(p.get("checks"), f"{pname} has no checks")
        quick_types = [c["type"] for c in config.load_plan("quick")["checks"]]
        self.assertIn("logic", quick_types)
        self.assertIn("mmlu", quick_types)
        self.assertIn("gsm8k", quick_types)
        self.assertIn("vision", quick_types)
        self.assertIn("speculative", quick_types)
        self.assertNotIn("voxel", quick_types)
        self.assertNotIn("suite", quick_types)
        soak_args = [c.get("args", "") for c in config.load_plan("quick-soak")["checks"] if c["type"] == "suite"]
        self.assertTrue(any("soak" in a for a in soak_args))

    def test_cli_logic_direct_url_no_record(self) -> None:
        out_dir = Path(self.dir.name) / "cli-url"
        rc = cli.main([
            "logic", f"{self.target.url}/v1",
            "--ids", "river-capacity,syllogism",
            "--workers", "2",
            "--out", str(out_dir),
            "--no-record",
        ])
        self.assertEqual(rc, 0)
        self.assertEqual(json.loads((out_dir / "meta.json").read_text())["model"], "m")
        self.assertTrue((out_dir / "logic-report.md").is_file())
        self.assertTrue((out_dir / "logic-thinking.transcript.md").is_file())
        self.assertIn("[logic-thinking][think:river-capacity]", (out_dir / "run.log").read_text())

        # Verify README-ready logic table and scrubbed export helper
        from harness.export import export as export_run, tables
        md = tables(out_dir)
        self.assertIn("10-question logic gate", md)
        self.assertIn("Before/After", md)
        self.assertIn("/logic/", md)
        recipe_tmp = Path(self.dir.name) / "recipe"
        dest = export_run(out_dir, recipe_tmp, "2026-12-05-logic")
        self.assertTrue((dest / "logic-report.md").is_file())
        self.assertNotIn("- Endpoint:", (dest / "logic-report.md").read_text())
        self.assertNotIn("- Endpoint:", (dest / "logic-thinking.transcript.md").read_text())


if __name__ == "__main__":
    unittest.main()
