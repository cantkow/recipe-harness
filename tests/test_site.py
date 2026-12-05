"""Tests for the static GitHub Pages telemetry site builder (harness/site.py)."""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from harness import site


class SiteBuildTest(unittest.TestCase):
    def test_compile_and_build_real_ledger(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            out = site.build(Path(tmp) / "pages")
            self.assertTrue((out / "index.html").is_file())
            self.assertTrue((out / "styles.css").is_file())
            self.assertTrue((out / "charts.js").is_file())
            self.assertTrue((out / "app.js").is_file())
            self.assertTrue((out / ".nojekyll").is_file())

            summary_path = out / "data" / "summary.json"
            self.assertTrue(summary_path.is_file())
            summary = json.loads(summary_path.read_text())

            self.assertGreaterEqual(summary["meta"]["total_targets"], 75)
            self.assertGreaterEqual(summary["meta"]["total_runs"], 750)
            self.assertGreater(len(summary["activity"]), 10)
            self.assertGreaterEqual(len(summary["quant_groups"]), 6)
            self.assertGreaterEqual(len(summary["notes_sections"]), 3)

            by_id = {t["target"]: t for t in summary["targets"]}

            # Verify LLM, OCR, Speech, and Agentic modalities are all extracted
            self.assertIn("cyber-frost-35b-nvfp4-5090", by_id)
            self.assertEqual(by_id["cyber-frost-35b-nvfp4-5090"]["modality"], "llm")
            self.assertGreater(by_id["cyber-frost-35b-nvfp4-5090"]["ruler"]["c1"]["code"], 300)

            self.assertIn("unlimited-ocr-2-5090", by_id)
            self.assertEqual(by_id["unlimited-ocr-2-5090"]["modality"], "ocr")
            self.assertGreater(by_id["unlimited-ocr-2-5090"]["ocr"]["decode_max"], 500)

            self.assertIn("zonos3-mini-5090", by_id)
            self.assertEqual(by_id["zonos3-mini-5090"]["modality"], "speech")
            self.assertGreater(by_id["zonos3-mini-5090"]["speech"]["peak_conc_rt"], 50)
            self.assertEqual(by_id["zonos3-mini-5090"]["speech"]["plans_passed"], 7)

            self.assertIn("qwen38-27b-m5", by_id)
            self.assertEqual(by_id["qwen38-27b-m5"]["modality"], "agentic")
            self.assertTrue(any(a["peak_prompt"] > 200000 for a in by_id["qwen38-27b-m5"]["agentic"]))

            # Verify 10-question logic battery metadata and evaluated endpoints are exported
            self.assertEqual(len(summary["logic_questions"]), 10)
            for tid in ("cyber-frost-35b-nvfp4-5090", "ornith-15-122b-native-m5", "inkling-2-small-derisked-gb10", "dsv41-1017-gb10-sparks"):
                self.assertIn(tid, by_id)
                self.assertIsNotNone(by_id[tid]["logic"])
                self.assertTrue(by_id[tid]["has_logic_transcripts"])
                self.assertIn("off", by_id[tid]["logic"])
                self.assertIn("thinking", by_id[tid]["logic"])
                lp = out / "data" / "logic" / f"{tid}.json"
                self.assertTrue(lp.is_file(), f"missing logic transcript bundle for {tid}")
                lt = json.loads(lp.read_text())
                self.assertEqual(len(lt["off"]["questions"]), 10)
                self.assertEqual(len(lt["thinking"]["questions"]), 10)
                self.assertTrue(all(q["reasoning"] for q in lt["thinking"]["questions"].values()))

            # Verify per-target detail bundle exists for every target
            for tid in by_id:
                dp = out / "data" / "targets" / f"{tid}.json"
                self.assertTrue(dp.is_file(), f"missing detail bundle for {tid}")

    def test_no_em_dashes_in_site_sources(self) -> None:
        files = [
            Path(site.__file__),
            *sorted(site.ASSETS.iterdir()),
        ]
        for p in files:
            if p.is_file():
                text = p.read_text()
                self.assertNotIn("\u2014", text, f"em-dash found in {p}")
                self.assertNotIn("\u2013", text, f"en-dash found in {p}")


if __name__ == "__main__":
    unittest.main()
