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
            self.assertGreaterEqual(len(summary["recent_runs"]), 10)
            # Verify recent_runs is strictly newest-first
            stamps = [r["started_raw"] for r in summary["recent_runs"]]
            self.assertEqual(stamps, sorted(stamps, reverse=True))
            # Verify latest_per_target deduplicates targets while preserving newest-first order
            lpt = summary["latest_per_target"]
            self.assertGreaterEqual(len(lpt), 10)
            self.assertEqual(len({r["target"] for r in lpt}), len(lpt))
            # Verify models catalog is populated with unique slugs and rich Amazon Ergo + Qwen4 details
            models = summary["models"]
            self.assertGreaterEqual(len(models), 18)
            slugs = [m["slug"] for m in models]
            self.assertEqual(len(set(slugs)), len(slugs))
            models_by_slug = {m["slug"]: m for m in models}
            self.assertIn("amazon-ergo-1-1t", models_by_slug)
            ergo_m = models_by_slug["amazon-ergo-1-1t"]
            self.assertGreaterEqual(ergo_m["best_speed"]["value"], 22.2)
            self.assertGreater(ergo_m["best_speculative"]["speedup"], 1.1)
            self.assertEqual(ergo_m["best_logic"]["think_right"], 10)
            self.assertGreaterEqual(ergo_m["runs_count"], 10)
            self.assertIn("qwen4-35b-a3b", models_by_slug)
            self.assertGreaterEqual(models_by_slug["qwen4-35b-a3b"]["target_count"], 5)
            self.assertGreaterEqual(len(summary["quant_groups"]), 6)
            self.assertGreaterEqual(len(summary["notes_sections"]), 3)

            by_id = {t["target"]: t for t in summary["targets"]}

            # Verify LLM, OCR, Speech, and Agentic modalities are all extracted
            self.assertIn("cyber-frost-35b-nvfp4-5090", by_id)
            self.assertEqual(by_id["cyber-frost-35b-nvfp4-5090"]["modality"], "llm")
            self.assertGreater(by_id["cyber-frost-35b-nvfp4-5090"]["ruler"]["c1"]["code"], 300)
            self.assertEqual(
                by_id["cyber-frost-35b-nvfp4-5090"]["recipe_url"],
                "https://github.com/BobClawblaw/cyber-frost-35b-nvfp4-5090",
            )
            self.assertEqual(
                by_id["qwen4-35b-obliterated-exl3-5090"]["recipe_url"],
                "https://github.com/BobClawblaw/qwen4-35b-obliterated-exl3-5090",
            )
            self.assertEqual(
                by_id["ergo-exl3-2x-m5-ultra"]["recipe_url"],
                "https://github.com/BobClawblaw/ergo-exl3-2x-m5-ultra",
            )
            self.assertGreaterEqual(len(by_id["ergo-exl3-2x-m5-ultra"]["trend"]), 8)
            self.assertIsNone(by_id["inkling-2-small-derisked-gb10"]["recipe_url"])
            self.assertTrue(any(r.get("recipe_url") for r in summary["recent_runs"]))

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
                self.assertGreater(by_id[tid]["logic"]["off"]["avg_tps"], 10)
                self.assertGreater(by_id[tid]["logic"]["thinking"]["avg_tps"], 10)
                self.assertTrue(all(q["tps"] > 0 for q in by_id[tid]["logic"]["thinking"]["questions"]))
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

            # Verify clean static external permalinks (HTTP 200 full SPA shells with per-test Open Graph metadata and zero #/ redirects)
            self.assertTrue((out / "404.html").is_file())
            logic_html = (out / "logic" / "index.html").read_text()
            self.assertIn('window.__INITIAL_ROUTE__="logic"', logic_html)
            self.assertIn('href="../styles.css"', logic_html)
            self.assertNotIn('http-equiv="refresh"', logic_html)

            q_stub = out / "logic" / "q" / "adversarial-pigeonhole" / "index.html"
            self.assertTrue(q_stub.is_file())
            q_html = q_stub.read_text()
            self.assertIn('window.__INITIAL_ROUTE__="logic/q/adversarial-pigeonhole"', q_html)
            self.assertIn('href="../../../styles.css"', q_html)
            self.assertIn("Ground truth: 21", q_html)

            test_stub = out / "logic" / "ornith-15-122b-native-m5" / "adversarial-pigeonhole" / "index.html"
            self.assertTrue(test_stub.is_file())
            test_html = test_stub.read_text()
            self.assertIn('window.__INITIAL_ROUTE__="logic/ornith-15-122b-native-m5/adversarial-pigeonhole"', test_html)
            self.assertIn("Thinking Off: FAIL (got 9)", test_html)
            self.assertIn("Thinking On: PASS (got 21", test_html)
            self.assertIn('src="../../../app.js"', test_html)

            t_stub = out / "target" / "cyber-frost-35b-nvfp4-5090" / "index.html"
            self.assertTrue(t_stub.is_file())
            self.assertIn('window.__INITIAL_ROUTE__="target/cyber-frost-35b-nvfp4-5090"', t_stub.read_text())

            # Verify nested evidence/<name> run permalink calculates exact 4-level relative prefix
            ev_stub = out / "target" / "glm53-exl3-sparks" / "evidence" / "2026-10-12" / "index.html"
            self.assertTrue(ev_stub.is_file())
            ev_html = ev_stub.read_text()
            self.assertIn('window.__INITIAL_ROUTE__="target/glm53-exl3-sparks/evidence/2026-10-12"', ev_html)
            self.assertIn('href="../../../../styles.css"', ev_html)

            # Verify quant showdown, model directory, and modality permalinks
            self.assertTrue((out / "models" / "index.html").is_file())
            self.assertIn('window.__INITIAL_ROUTE__="models"', (out / "models" / "index.html").read_text())
            ergo_stub = out / "models" / "amazon-ergo-1-1t" / "index.html"
            self.assertTrue(ergo_stub.is_file())
            ergo_html = ergo_stub.read_text()
            self.assertIn('window.__INITIAL_ROUTE__="models/amazon-ergo-1-1t"', ergo_html)
            self.assertIn("Amazon Ergo 1.1T", ergo_html)
            self.assertTrue((out / "models" / "qwen4-35b-a3b" / "index.html").is_file())
            self.assertTrue((out / "quant" / "qwen38-27b-5090-quants" / "index.html").is_file())
            self.assertTrue((out / "modalities" / "speech" / "index.html").is_file())
            self.assertTrue((out / "modalities" / "image" / "index.html").is_file())

            # Verify 1200x630 Open Graph / Twitter Card social graphics & meta tags
            idx_html = (out / "index.html").read_text()
            self.assertNotIn("__OG_IMAGE_URL__", idx_html)
            self.assertIn('name="twitter:card" content="summary_large_image"', idx_html)
            self.assertIn("https://recipes.c21r.com/og/home.png?v=", idx_html)
            self.assertTrue((out / "og" / "home.png").is_file())
            self.assertTrue((out / "og" / "target" / "moss-image-sft-m5.png").is_file())
            self.assertTrue((out / "og" / "target" / "qwen4-35b-abliterated-v1-exl3-m5.png").is_file())
            self.assertTrue((out / "og" / "logic" / "ornith-15-122b-native-m5.png").is_file())
            self.assertTrue((out / "og" / "models" / "qwen4-35b-a3b.png").is_file())
            self.assertTrue((out / "og" / "quant" / "qwen38-27b-5090-quants.png").is_file())
            t_stub_html = t_stub.read_text()
            self.assertIn('name="twitter:card" content="summary_large_image"', t_stub_html)
            self.assertIn("og/target/cyber-frost-35b-nvfp4-5090.png?v=", t_stub_html)
            self.assertIn('property="og:image:width" content="1200"', t_stub_html)
            self.assertIn('property="og:image:height" content="630"', t_stub_html)

            # Verify dedicated per-recipe OG banners and recipe-specific Open Graph tags
            if summary.get("recipes"):
                self.assertTrue((out / "og" / "recipes.png").is_file())
                recipes_idx = (out / "recipes" / "index.html").read_text()
                self.assertIn("og/recipes.png?v=", recipes_idx)
                for rec in summary["recipes"][:5]:
                    rslug = rec["slug"]
                    self.assertTrue((out / "og" / "recipe" / f"{rslug}.png").is_file(), f"missing og/recipe/{rslug}.png")
                    rstub_html = (out / "recipe" / rslug / "index.html").read_text()
                    self.assertIn(f"og/recipe/{rslug}.png?v=", rstub_html)
                    self.assertIn('property="og:site_name" content="recipes.c21r.com"', rstub_html)

                # Verify model-unfiltering links both supported serving recipes and publishes its research log
                mu_path = out / "data" / "recipes" / "model-unfiltering.json"
                self.assertTrue(mu_path.is_file())
                mu = json.loads(mu_path.read_text())
                self.assertEqual(
                    mu.get("related_recipes"),
                    ["qwen4-35b-unfiltered-exl3-metal", "qwen4-35b-unfiltered-exl3-5090"],
                )
                mu_docs = {d["slug"]: d for d in (mu.get("docs") or [])}
                self.assertIn("research-log", mu_docs)
                self.assertGreaterEqual(mu_docs["research-log"]["entries"], 25)
                self.assertIn("Entry 28", mu_docs["research-log"]["markdown"])
                rl_stub = out / "recipe" / "model-unfiltering" / "research-log" / "index.html"
                self.assertTrue(rl_stub.is_file())
                rl_html = rl_stub.read_text()
                self.assertIn('window.__INITIAL_ROUTE__="recipe/model-unfiltering/research-log"', rl_html)
                self.assertIn('href="../../../styles.css"', rl_html)

    def test_utc_chronological_order(self) -> None:
        self.assertEqual(
            site._run_stamp({"started": "20261209-145126", "started_utc": "2026-12-09T20:51:26Z"}),
            "20261209-205126",
        )
        self.assertEqual(
            site._run_stamp({"started": "20261209-180240"}),
            "20261209-180240",
        )
        self.assertGreater(
            site._run_stamp({"started": "20261209-145126", "started_utc": "2026-12-09T20:51:26Z"}),
            site._run_stamp({"started": "20261209-180240", "started_utc": "2026-12-09T18:02:40Z"}),
        )

    def test_no_em_dashes_in_site_sources(self) -> None:
        from harness import mirror as mirror_mod
        from harness import og as og_mod

        files = [
            Path(site.__file__),
            Path(og_mod.__file__),
            Path(mirror_mod.__file__),
            site.ROOT / "worker.js",
            *sorted(site.ASSETS.iterdir()),
        ]
        for p in files:
            if p.is_file():
                text = p.read_text()
                self.assertNotIn("\u2014", text, f"em-dash found in {p}")
                self.assertNotIn("\u2013", text, f"en-dash found in {p}")


if __name__ == "__main__":
    unittest.main()
