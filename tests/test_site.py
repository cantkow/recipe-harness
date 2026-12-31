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
            out = site.build(Path(tmp) / "pages", require_og=True)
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
                "https://github.com/cantkow/cyber-frost-35b-nvfp4-5090",
            )
            self.assertEqual(
                by_id["qwen4-35b-obliterated-exl3-5090"]["recipe_url"],
                "https://github.com/cantkow/qwen4-35b-obliterated-exl3-5090",
            )
            self.assertEqual(
                by_id["ergo-exl3-2x-m5-ultra"]["recipe_url"],
                "https://github.com/cantkow/ergo-exl3-2x-m5-ultra",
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

            # Verify 4x DGX Spark targets are classified as dgx-spark-x4 (never 1x GB10)
            for tid4 in (
                "hy41-flash-bf16-4x-dgx-spark-roce",
                "ling-33-flash-exl3-2p5bpw-dspark-4x-dgx-spark-roce",
                "ling-33-flash-fitq2-2p5bpw-dspark-4x-dgx-spark-roce",
            ):
                if tid4 in by_id:
                    self.assertEqual(by_id[tid4]["hw_key"], "dgx-spark-x4", tid4)
                    self.assertEqual(by_id[tid4]["hw_short"], "4x DGX Spark", tid4)
            hy41_run_stub = out / "target" / "hy41-flash-bf16-4x-dgx-spark-roce" / "20261230-231350-logic" / "index.html"
            if hy41_run_stub.is_file():
                hy41_run_html = hy41_run_stub.read_text(encoding="utf-8")
                self.assertIn("(4x DGX Spark)", hy41_run_html)
                self.assertNotIn("1x GB10", hy41_run_html)

            # Verify modern LLM targets with agentic-hermes are NOT misclassified as agentic
            if "nemochonk-flash-422b-exl3-3bpw-pruned-2xspark" in by_id:
                self.assertEqual(by_id["nemochonk-flash-422b-exl3-3bpw-pruned-2xspark"]["modality"], "llm")

            # Verify peak_agg headline record selects multi-stream concurrency (>1)
            peak_agg_rec = summary["meta"]["records"]["peak_agg"]
            self.assertIsNotNone(peak_agg_rec)
            self.assertGreater(peak_agg_rec["streams"], 1)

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
            self.assertTrue((out / "modalities" / "voxel" / "index.html").is_file())
            self.assertTrue((out / "modalities" / "demos" / "index.html").is_file())
            self.assertIn('window.__INITIAL_ROUTE__="modalities/demos"', (out / "modalities" / "demos" / "index.html").read_text())

            # Verify Gemini Neon voxel demoscene + 5-demo GPU graphics suite + Torchlight Depths game are published with model badges
            self.assertIn("gemini-4-neon", by_id)
            gn = by_id["gemini-4-neon"]
            self.assertEqual(gn["model_name"], "Gemini Neon")
            voxel_ids = {v["scene_id"] for v in gn.get("voxels") or []}
            self.assertTrue({"terraced-aqueduct-glasshouse", "sunken-coral-metro", "second-voxelity-94"} <= voxel_ids)
            demo_ids = [dm["scene_id"] for dm in gn.get("gpu_demos") or []]
            self.assertEqual(
                demo_ids,
                [
                    "black-hole-lensing",
                    "fractal-golden-cathedral",
                    "gpu-curl-particles",
                    "chrome-glass-kinetics",
                    "navier-stokes-cymatics",
                    "torchlight-depths",
                ],
            )
            demo_scenes = summary.get("gpu_demo_scenes") or {}
            self.assertEqual(len(demo_scenes), 6)
            self.assertIn("torchlight-depths", demo_scenes)
            self.assertEqual(demo_scenes["torchlight-depths"].get("kind"), "game")
            self.assertEqual(
                demo_scenes["torchlight-depths"].get("credit"),
                "https://x.com/loktar00/status/2135188103421657434",
            )
            # Verify weight size, type, and disk storage metadata across targets, models, recent runs, and quant groups
            models_by_slug = {m["slug"]: m for m in summary["models"]}
            self.assertIn("hy4-1-flash", models_by_slug)
            hy41 = models_by_slug["hy4-1-flash"]
            self.assertGreaterEqual(hy41["target_count"], 10)
            self.assertEqual(hy41["weights"]["params"], "220.3B")
            self.assertAlmostEqual(hy41["weights"]["weight_min_gib"], 86.75, places=1)
            self.assertAlmostEqual(hy41["weights"]["weight_max_gib"], 292.3, places=1)
            self.assertAlmostEqual(hy41["weights"]["disk_max_gib"], 410.29, places=1)

            hy41_bf16 = by_id["hy41-flash-bf16-4x-dgx-spark-roce"]
            self.assertEqual(hy41_bf16["weights"]["type_short"], "BF16")
            self.assertEqual(hy41_bf16["weights"]["kind"], "official")
            self.assertAlmostEqual(hy41_bf16["weights"]["weight_gib"], 292.3, places=1)
            self.assertAlmostEqual(hy41_bf16["weights"]["disk_gib"], 410.29, places=1)

            q4_fitq = by_id["qwen4-35b-a3b-fitq2-3bpw-mixed-m5"]
            self.assertEqual(q4_fitq["weights"]["kind"], "fitq2")
            self.assertAlmostEqual(q4_fitq["weights"]["weight_gib"], 13.72, places=2)
            self.assertAlmostEqual(q4_fitq["weights"]["disk_gib"], 55.06, places=2)

            qids = {g["id"] for g in summary["quant_groups"]}
            self.assertIn("hy41-flash-quants", qids)
            self.assertIn("glm54-quants", qids)
            self.assertTrue(all(r.get("weights") for r in summary["recent_runs"][:10]))

            # Verify quant showdown OG cards include non-empty speed + weight bars even for speculative-only groups
            from harness import og as og_mod
            q_by_id = {g["id"]: g for g in summary["quant_groups"]}
            for qid in ("hy41-flash-quants", "glm54-quants", "ling33-flash-quants"):
                qrows = og_mod._quant_group_rows(q_by_id[qid], by_id)
                self.assertEqual(len(qrows), 5, f"{qid} should render 5 comparison bars")
                self.assertTrue(all("GiB" in r[4] for r in qrows), f"{qid} bars should include GiB weight/disk sizes")
                base_id = q_by_id[qid].get("baseline")
                if base_id:
                    self.assertIn(base_id, [r[0] for r in qrows], f"{qid} should retain baseline {base_id}")

            hy41_tgt_html = (out / "target" / "hy41-flash-bf16-4x-dgx-spark-roce" / "index.html").read_text(encoding="utf-8")
            self.assertIn("292.3 GiB weights", hy41_tgt_html)
            self.assertIn("410.3 GiB disk", hy41_tgt_html)

            hy41_mod_html = (out / "models" / "hy4-1-flash" / "index.html").read_text(encoding="utf-8")
            self.assertIn("220.3B", hy41_mod_html)
            self.assertIn("disk", hy41_mod_html)
            self.assertEqual(demo_scenes["torchlight-depths"].get("credit_label"), "@loktar00")
            for sid in demo_ids:
                dh = out / "demos" / "gemini-4-neon" / f"{sid}.scene.html"
                self.assertTrue(dh.is_file(), f"missing published GPU demo HTML: {dh}")
                dh_txt = dh.read_text(encoding="utf-8")
                self.assertEqual(dh_txt.count('id="rh-voxel-model-badge"'), 1)
                self.assertIn("Gemini Neon", dh_txt)
                self.assertTrue((out / "demos" / "gemini-4-neon" / f"{sid}.hero.png").is_file())
                self.assertTrue((out / "demos" / "gemini-4-neon" / f"{sid}.turntable.png").is_file())
            v94 = out / "voxel" / "gemini-4-neon" / "second-voxelity-94.scene.html"
            self.assertTrue(v94.is_file())
            self.assertEqual(v94.read_text(encoding="utf-8").count('id="rh-voxel-model-badge"'), 1)

            # Verify 1200x630 Open Graph / Twitter Card social graphics & 100% per-page coverage
            idx_html = (out / "index.html").read_text()
            self.assertNotIn("__OG_IMAGE_URL__", idx_html)
            self.assertIn('name="twitter:card" content="summary_large_image"', idx_html)
            self.assertIn("https://recipes.c21r.com/og/home.png?v=", idx_html)
            self.assertTrue((out / "og" / "home.png").is_file())
            self.assertTrue((out / "og" / "tensorfold.png").is_file())
            self.assertTrue((out / "og" / "manifest.json").is_file())
            self.assertTrue((out / "og" / "target" / "moss-image-sft-m5.png").is_file())
            self.assertTrue((out / "og" / "target" / "qwen4-35b-abliterated-v1-exl3-m5.png").is_file())
            self.assertTrue((out / "og" / "logic" / "ornith-15-122b-native-m5.png").is_file())
            self.assertTrue((out / "og" / "logic" / "q" / "adversarial-pigeonhole.png").is_file())
            self.assertTrue((out / "og" / "logic" / "ornith-15-122b-native-m5" / "adversarial-pigeonhole.png").is_file())
            self.assertTrue((out / "og" / "run" / "glm53-exl3-sparks" / "evidence" / "2026-10-12.png").is_file())
            self.assertTrue((out / "og" / "modalities" / "demos.png").is_file())
            self.assertTrue((out / "og" / "modalities" / "voxel.png").is_file())
            self.assertTrue((out / "og" / "scene" / "demos" / "gemini-4-neon" / "black-hole-lensing.png").is_file())
            self.assertTrue((out / "og" / "scene" / "voxel" / "gemini-4-neon" / "second-voxelity-94.png").is_file())
            self.assertTrue((out / "og" / "models" / "qwen4-35b-a3b.png").is_file())
            self.assertTrue((out / "og" / "quant" / "qwen38-27b-5090-quants.png").is_file())
            t_stub_html = t_stub.read_text()
            self.assertIn('name="twitter:card" content="summary_large_image"', t_stub_html)
            self.assertIn("og/target/cyber-frost-35b-nvfp4-5090.png?v=", t_stub_html)
            self.assertIn('property="og:image:width" content="1200"', t_stub_html)
            self.assertIn('property="og:image:height" content="630"', t_stub_html)
            self.assertIn("og/logic/q/adversarial-pigeonhole.png?v=", q_html)
            self.assertIn("og/logic/ornith-15-122b-native-m5/adversarial-pigeonhole.png?v=", test_html)
            self.assertIn("og/run/glm53-exl3-sparks/evidence/2026-10-12.png?v=", ev_html)
            self.assertIn("og/modalities/demos.png?v=", (out / "modalities" / "demos" / "index.html").read_text())
            self.assertIn("og/tensorfold.png?v=", (out / "cantkow" / "TensorFold" / "index.html").read_text())
            self.assertIn(
                "og/scene/demos/gemini-4-neon/black-hole-lensing.png?v=",
                (out / "demos" / "gemini-4-neon" / "black-hole-lensing.scene.html").read_text(encoding="utf-8"),
            )
            self.assertIn(
                "og/scene/voxel/gemini-4-neon/second-voxelity-94.png?v=",
                v94.read_text(encoding="utf-8"),
            )

            cov = site.verify_og_coverage(out)
            self.assertTrue(cov["ok"], f"OG coverage failed: {cov}")
            self.assertGreater(cov["html_checked"], 1000)
            self.assertEqual(cov["missing_meta"], [])
            self.assertEqual(cov["broken_images"], [])

            # Verify coverage gate catches a missing OG image
            victim = out / "og" / "modalities" / "demos.png"
            victim.unlink()
            cov_broken = site.verify_og_coverage(out)
            self.assertFalse(cov_broken["ok"])
            self.assertTrue(any("modalities/demos/index.html" in b for b in cov_broken["broken_images"]))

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
        from harness import weights as weights_mod

        files = [
            Path(site.__file__),
            Path(og_mod.__file__),
            Path(mirror_mod.__file__),
            Path(weights_mod.__file__),
            site.ROOT / "worker.js",
            *sorted(site.ASSETS.iterdir()),
        ]
        for p in files:
            if p.is_file():
                text = p.read_text()
                self.assertNotIn("\u2014", text, f"em-dash found in {p}")
                self.assertNotIn("\u2013", text, f"en-dash found in {p}")

    def test_gpu_demos_and_voxel_demoscene_offline_site_build(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            out = site.build(Path(tmp) / "pages", fetch_recipes=False)
            summary = json.loads((out / "data" / "summary.json").read_text())
            by_id = {t["target"]: t for t in summary["targets"]}
            self.assertIn("gemini-4-neon", by_id)
            gn = by_id["gemini-4-neon"]
            self.assertEqual(gn["model_name"], "Gemini Neon")
            self.assertEqual(
                [dm["scene_id"] for dm in gn.get("gpu_demos") or []],
                [
                    "black-hole-lensing",
                    "fractal-golden-cathedral",
                    "gpu-curl-particles",
                    "chrome-glass-kinetics",
                    "navier-stokes-cymatics",
                    "torchlight-depths",
                ],
            )
            self.assertIn("second-voxelity-94", {v["scene_id"] for v in gn.get("voxels") or []})
            demo_scenes = summary.get("gpu_demo_scenes") or {}
            self.assertEqual(len(demo_scenes), 6)
            self.assertIn("torchlight-depths", demo_scenes)
            self.assertEqual(demo_scenes["torchlight-depths"].get("kind"), "game")
            self.assertEqual(
                demo_scenes["torchlight-depths"].get("credit"),
                "https://x.com/loktar00/status/2135188103421657434",
            )
            # Verify weight size, type, and disk storage metadata across targets, models, recent runs, and quant groups
            models_by_slug = {m["slug"]: m for m in summary["models"]}
            self.assertIn("hy4-1-flash", models_by_slug)
            hy41 = models_by_slug["hy4-1-flash"]
            self.assertGreaterEqual(hy41["target_count"], 10)
            self.assertEqual(hy41["weights"]["params"], "220.3B")
            self.assertAlmostEqual(hy41["weights"]["weight_min_gib"], 86.75, places=1)
            self.assertAlmostEqual(hy41["weights"]["weight_max_gib"], 292.3, places=1)
            self.assertAlmostEqual(hy41["weights"]["disk_max_gib"], 410.29, places=1)

            hy41_bf16 = by_id["hy41-flash-bf16-4x-dgx-spark-roce"]
            self.assertEqual(hy41_bf16["weights"]["type_short"], "BF16")
            self.assertEqual(hy41_bf16["weights"]["kind"], "official")
            self.assertAlmostEqual(hy41_bf16["weights"]["weight_gib"], 292.3, places=1)
            self.assertAlmostEqual(hy41_bf16["weights"]["disk_gib"], 410.29, places=1)

            q4_fitq = by_id["qwen4-35b-a3b-fitq2-3bpw-mixed-m5"]
            self.assertEqual(q4_fitq["weights"]["kind"], "fitq2")
            self.assertAlmostEqual(q4_fitq["weights"]["weight_gib"], 13.72, places=2)
            self.assertAlmostEqual(q4_fitq["weights"]["disk_gib"], 55.06, places=2)

            qids = {g["id"] for g in summary["quant_groups"]}
            self.assertIn("hy41-flash-quants", qids)
            self.assertIn("glm54-quants", qids)
            self.assertTrue(all(r.get("weights") for r in summary["recent_runs"][:10]))

            # Verify quant showdown OG cards include non-empty speed + weight bars even for speculative-only groups
            from harness import og as og_mod
            q_by_id = {g["id"]: g for g in summary["quant_groups"]}
            for qid in ("hy41-flash-quants", "glm54-quants", "ling33-flash-quants"):
                qrows = og_mod._quant_group_rows(q_by_id[qid], by_id)
                self.assertEqual(len(qrows), 5, f"{qid} should render 5 comparison bars")
                self.assertTrue(all("GiB" in r[4] for r in qrows), f"{qid} bars should include GiB weight/disk sizes")
                base_id = q_by_id[qid].get("baseline")
                if base_id:
                    self.assertIn(base_id, [r[0] for r in qrows], f"{qid} should retain baseline {base_id}")

            hy41_tgt_html = (out / "target" / "hy41-flash-bf16-4x-dgx-spark-roce" / "index.html").read_text(encoding="utf-8")
            self.assertIn("292.3 GiB weights", hy41_tgt_html)
            self.assertIn("410.3 GiB disk", hy41_tgt_html)

            hy41_mod_html = (out / "models" / "hy4-1-flash" / "index.html").read_text(encoding="utf-8")
            self.assertIn("220.3B", hy41_mod_html)
            self.assertIn("disk", hy41_mod_html)
            self.assertEqual(demo_scenes["torchlight-depths"].get("credit_label"), "@loktar00")
            self.assertTrue((out / "modalities" / "demos" / "index.html").is_file())
            self.assertTrue((out / "modalities" / "games" / "index.html").is_file())
            self.assertTrue((out / "og" / "modalities" / "games.png").is_file())
            self.assertTrue((out / "modalities" / "voxel" / "index.html").is_file())
            for sid in (
                "black-hole-lensing",
                "fractal-golden-cathedral",
                "gpu-curl-particles",
                "chrome-glass-kinetics",
                "navier-stokes-cymatics",
                "torchlight-depths",
            ):
                p = out / "demos" / "gemini-4-neon" / f"{sid}.scene.html"
                self.assertTrue(p.is_file())
                txt = p.read_text(encoding="utf-8")
                self.assertEqual(txt.count('id="rh-voxel-model-badge"'), 1)
                self.assertIn("Gemini Neon", txt)
            v94 = out / "voxel" / "gemini-4-neon" / "second-voxelity-94.scene.html"
            self.assertTrue(v94.is_file())
            self.assertEqual(v94.read_text(encoding="utf-8").count('id="rh-voxel-model-badge"'), 1)

    def test_shell_links_and_spa_nav_normalization(self) -> None:
        app_js = (site.ASSETS / "app.js").read_text(encoding="utf-8")
        self.assertIn("function normalizeShellLinks()", app_js)
        self.assertIn("normalizeShellLinks();", app_js)
        self.assertIn('a.dataset && a.dataset.route', app_js)
        with tempfile.TemporaryDirectory() as tmp:
            out = site.build(Path(tmp) / "pages", fetch_recipes=False)
            recipes_html = (out / "recipes" / "index.html").read_text(encoding="utf-8")
            self.assertIn('href="../data/summary.json"', recipes_html)
            self.assertIn('href="../raw/recipe-harness/STATS.md"', recipes_html)
            self.assertIn('href="../raw/recipe-harness/STATS.pdf"', recipes_html)
            self.assertIn('data-route="modalities/demos"', recipes_html)
            self.assertIn("function mountDemoSuiteExplorer(", app_js)
            self.assertIn("function renderDemoScoreboardMatrix(", app_js)
            self.assertIn("function evalDemoEntry(", app_js)
            self.assertIn("function renderPromptCreditBanner(", app_js)
            self.assertIn("function renderPromptCreditPill(", app_js)
            self.assertIn("View Original X Post", app_js)
            styles_css = (site.ASSETS / "styles.css").read_text(encoding="utf-8")
            self.assertIn(".prompt-credit-banner", styles_css)
            self.assertIn(".prompt-credit-pill", styles_css)
            self.assertIn("function renderGameDemoCard(", app_js)
            self.assertIn("function getTargetGames(", app_js)
            self.assertIn("function getTargetGpuShaders(", app_js)
            self.assertIn("model-torchlight-section", app_js)
            self.assertIn("modalities/games", app_js)

    def test_torchlight_depths_end_to_end_publishing_pipeline(self) -> None:
        from unittest import mock
        from harness import export as export_mod
        from harness import stats as stats_mod
        from harness.checks import voxel as voxel_mod

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            ledger = root / "stats"
            targets_dir = root / "targets"
            runs_dir = root / "runs" / "acme-95b-mxfp4-m5" / "20261222-080000-torchlight-depths"
            ledger.mkdir(parents=True)
            targets_dir.mkdir(parents=True)
            runs_dir.mkdir(parents=True)

            (targets_dir / "acme-95b-mxfp4-m5.toml").write_text(
                'model_name = "Acme-95B MXFP4"\n'
                'hardware = "Apple M5 Ultra (256 GB)"\n'
                'engine = "TensorFold native, Metal 4"\n'
                'description = "Synthetic test target for Torchlight Depths publishing."\n',
                encoding="utf-8",
            )

            # Minimal valid PNG bytes via voxel's pure-Python encoder
            png_bytes = voxel_mod.encode_png_rgb(64, 48, bytes([40, 28, 18] * (64 * 48)))
            sample_html = (
                "<!doctype html><html><head><title>TORCHLIGHT DEPTHS</title></head>"
                "<body><canvas></canvas><script>window.__game={state:()=>({mode:'attract'}),act:()=>{}};</script></body></html>"
            )
            for fname in (
                "demo-torchlight-depths.direct.html",
                "demo-torchlight-depths.thinking.html",
            ):
                (runs_dir / fname).write_text(sample_html, encoding="utf-8")
            for pname in (
                "demo-torchlight-depths.direct.hero.png",
                "demo-torchlight-depths.direct.turntable.png",
                "demo-torchlight-depths.thinking.hero.png",
                "demo-torchlight-depths.thinking.turntable.png",
            ):
                (runs_dir / pname).write_bytes(png_bytes)

            game_metrics = {
                "has_game_api": True,
                "has_game_state": True,
                "has_game_act": True,
                "approx_fps": 58.2,
                "initial_mode": "attract",
                "handover_mode": "player",
                "handover_ok": True,
                "hero_distance": 14.6,
                "max_slain": 3,
                "max_gold": 45,
            }
            check_payload = {
                "ok": True,
                "scene_id": "torchlight-depths",
                "scene_title": "Torchlight Depths: Self-Playing 3D Isometric Dungeon Action Game",
                "summary": "2/2 gpu-demo 'torchlight-depths' clean; game live fps=58.2, hero_dist=14.6",
                "passed": 2,
                "total": 2,
                "avg_tps": 92.4,
                "cases": [
                    {
                        "mode": "direct",
                        "thinking": False,
                        "ok": True,
                        "rendered": True,
                        "decode_tps": 95.0,
                        "static": {"theme_score": 8, "theme_total": 8},
                        "live": {
                            "ok": True,
                            "skipped": False,
                            "min_orbit_delta": 16.4,
                            "game": {**game_metrics, "approx_fps": 54.0},
                        },
                    },
                    {
                        "mode": "thinking",
                        "thinking": True,
                        "ok": True,
                        "rendered": True,
                        "decode_tps": 89.8,
                        "static": {"theme_score": 8, "theme_total": 8},
                        "live": {
                            "ok": True,
                            "skipped": False,
                            "min_orbit_delta": 19.2,
                            "game": game_metrics,
                        },
                    },
                ],
            }
            (runs_dir / "demo-torchlight-depths.json").write_text(
                json.dumps(check_payload, indent=2) + "\n",
                encoding="utf-8",
            )
            summary_obj = {
                "name": "demo-torchlight-depths",
                "type": "gpu-demo",
                "ok": True,
                "summary": check_payload["summary"],
                "metrics": {
                    "scene_id": "torchlight-depths",
                    "scene_title": check_payload["scene_title"],
                    "kind": "game",
                    "category": "3D Isometric Action Game (Three.js)",
                    "credit": "https://x.com/loktar00/status/2135188103421657434",
                    "credit_label": "@loktar00",
                    "mode": "both",
                    "passed": 2,
                    "total": 2,
                    "avg_tps": 92.4,
                    "completion_tokens": 11200,
                    "elapsed_s": 121.2,
                    "theme_score": 8,
                    "theme_total": 8,
                    "rendered": True,
                    "first_shot_ok": True,
                    "repaired": False,
                    "attempts": 1,
                    "shader_errors": 0,
                    "game": game_metrics,
                    "min_orbit_delta": 19.2,
                    "min_unique_colors": 420,
                    "badge_in_hero": True,
                    "html_file": "demo-torchlight-depths.thinking.html",
                    "hero_png": "demo-torchlight-depths.thinking.hero.png",
                    "turntable_png": "demo-torchlight-depths.thinking.turntable.png",
                    "modes": {
                        "direct": {
                            "mode": "direct",
                            "label": "Thinking Off",
                            "ok": True,
                            "rendered": True,
                            "decode_tps": 95.0,
                            "theme_score": 8,
                            "theme_total": 8,
                            "min_orbit_delta": 16.4,
                            "game": {**game_metrics, "approx_fps": 54.0},
                            "html_file": "demo-torchlight-depths.direct.html",
                            "hero_png": "demo-torchlight-depths.direct.hero.png",
                            "turntable_png": "demo-torchlight-depths.direct.turntable.png",
                        },
                        "thinking": {
                            "mode": "thinking",
                            "label": "Thinking On",
                            "ok": True,
                            "rendered": True,
                            "decode_tps": 89.8,
                            "theme_score": 8,
                            "theme_total": 8,
                            "min_orbit_delta": 19.2,
                            "game": game_metrics,
                            "html_file": "demo-torchlight-depths.thinking.html",
                            "hero_png": "demo-torchlight-depths.thinking.hero.png",
                            "turntable_png": "demo-torchlight-depths.thinking.turntable.png",
                        },
                    },
                    "failures": [],
                },
            }
            (runs_dir / "demo-torchlight-depths.summary.json").write_text(
                json.dumps(summary_obj, indent=2) + "\n",
                encoding="utf-8",
            )
            (runs_dir / "meta.json").write_text(
                json.dumps({
                    "target": "acme-95b-mxfp4-m5",
                    "model": "Acme-95B-MXFP4",
                    "plan": "torchlight-depths",
                    "started": "20261222-080000",
                    "started_utc": "2026-12-22T14:00:00Z",
                    "finished": "20261222-080300",
                    "status": "done",
                    "identity": {},
                    "checks": [{
                        "name": "demo-torchlight-depths",
                        "type": "gpu-demo",
                        "ok": True,
                        "summary": check_payload["summary"],
                    }],
                }, indent=2) + "\n",
                encoding="utf-8",
            )

            # 1. Verify export.tables renders Torchlight Depths markdown with live links
            tbl = export_mod.tables(runs_dir)
            self.assertIn("Torchlight Depths", tbl)
            self.assertIn("https://recipes.c21r.com/demos/acme-95b-mxfp4-m5/torchlight-depths.scene.html", tbl)
            self.assertIn("https://recipes.c21r.com/modalities/games/", tbl)
            self.assertIn("@loktar00", tbl)
            self.assertIn("| `thinking` | **PASS** | 8/8 | 58.2 | 14.6 | OK |", tbl)

            # 2. Record run into isolated temp ledger & render target markdown
            with mock.patch.object(stats_mod, "ROOT", root), mock.patch.object(stats_mod, "LEDGER", ledger):
                recorded = stats_mod.record(runs_dir, render_after=False)
                self.assertEqual(recorded, ledger / "acme-95b-mxfp4-m5.json")
                book = json.loads(recorded.read_text(encoding="utf-8"))
                t_md = stats_mod.target_markdown(book)
                self.assertIn("### 3d game benchmarks", t_md)
                self.assertIn("[play live game](https://recipes.c21r.com/demos/acme-95b-mxfp4-m5/torchlight-depths.scene.html)", t_md)
                self.assertIn("@loktar00", t_md)

            # 3. Build static site with 100% OG verification and assert model + target + games hub + scene HTML
            out = site.build(root / "_site", root=root, fetch_recipes=False, require_og=True)
            summary = json.loads((out / "data" / "summary.json").read_text(encoding="utf-8"))
            self.assertEqual(len(summary["models"]), 1)
            mod = summary["models"][0]
            self.assertTrue(mod["capabilities"].get("torchlight"))
            self.assertEqual(len(mod.get("games") or []), 1)
            gm = mod["games"][0]
            self.assertEqual(gm["scene_id"], "torchlight-depths")
            self.assertTrue(gm["ok"])
            self.assertTrue(gm["rendered"])
            self.assertAlmostEqual(gm["approx_fps"], 58.2, places=1)
            self.assertTrue(gm["handover_ok"])
            self.assertEqual(gm["html_file"], "demos/acme-95b-mxfp4-m5/torchlight-depths.thinking.scene.html")

            # Verify model page, target page, run page, and games hub permalinks & OG cards
            mod_slug = mod["slug"]
            mod_html = (out / "models" / mod_slug / "index.html").read_text(encoding="utf-8")
            self.assertIn("Torchlight Depths", mod_html)
            self.assertIn(f"og/models/{mod_slug}.png?v=", mod_html)
            self.assertTrue((out / "og" / "models" / f"{mod_slug}.png").is_file())

            tgt_html = (out / "target" / "acme-95b-mxfp4-m5" / "index.html").read_text(encoding="utf-8")
            self.assertIn("Torchlight Depths: PASS", tgt_html)
            self.assertNotIn("GPU Demos:", tgt_html)

            games_html = (out / "modalities" / "games" / "index.html").read_text(encoding="utf-8")
            self.assertIn("Torchlight Depths", games_html)
            self.assertIn("og/modalities/games.png?v=", games_html)
            self.assertTrue((out / "og" / "modalities" / "games.png").is_file())

            for stem in ("torchlight-depths", "torchlight-depths.direct", "torchlight-depths.thinking"):
                scene_p = out / "demos" / "acme-95b-mxfp4-m5" / f"{stem}.scene.html"
                self.assertTrue(scene_p.is_file(), f"missing {scene_p}")
                stxt = scene_p.read_text(encoding="utf-8")
                self.assertEqual(stxt.count('id="rh-voxel-model-badge"'), 1)
                self.assertIn("Acme-95B MXFP4", stxt)
                self.assertIn("Self-Playing 3D Isometric Game Benchmark", stxt)
                self.assertIn("@loktar00", stxt)
                self.assertIn(f"og/scene/demos/acme-95b-mxfp4-m5/{stem}.png?v=", stxt)
                self.assertTrue((out / "og" / "scene" / "demos" / "acme-95b-mxfp4-m5" / f"{stem}.png").is_file())

            cov = site.verify_og_coverage(out)
            self.assertTrue(cov["ok"], f"OG coverage failed: {cov}")
            self.assertEqual(cov["missing_meta"], [])
            self.assertEqual(cov["broken_images"], [])

    def test_infer_hardware_multi_node_dgx_spark(self) -> None:
        cases = [
            (
                "hy41-flash-bf16-4x-dgx-spark-roce",
                "4x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), TP=4 over dual-rail 200 GbE RoCE RDMA, Ubuntu Linux",
                "dgx-spark-x4",
                "4x DGX Spark",
            ),
            (
                "ling-33-flash-exl3-2p5bpw-dspark-4x-dgx-spark-roce",
                "4x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), TP=4/EP=4 over dual-rail 200 GbE RoCE RDMA, Ubuntu Linux",
                "dgx-spark-x4",
                "4x DGX Spark",
            ),
            (
                "hy41-flash-exl3-3bpw-2x-dgx-spark-roce",
                "2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), TP=2 over dual-rail 200 GbE RoCE RDMA, Ubuntu Linux",
                "dgx-spark-x2",
                "2x DGX Spark",
            ),
            (
                "hy41-flash-exl3-2p5bpw-dense4bpw-1x-dgx-spark",
                "1x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified), Ubuntu Linux",
                "gb10-1x",
                "1x GB10 128 GB",
            ),
            (
                "future-8x-dgx-spark",
                "8x NVIDIA DGX Spark (GB10 SM12.1, 128 GB unified each), TP=8 RoCE",
                "dgx-spark-x8",
                "8x DGX Spark",
            ),
            (
                "unlabeled-4x-dgx-spark",
                "",
                "dgx-spark-x4",
                "4x DGX Spark",
            ),
            (
                "ergo-exl3-2x-m5-ultra",
                "2x Apple M5 Ultra (512 GB unified each), Thunderbolt 5 RDMA (MCDMA), macOS",
                "m5-512-x2",
                "2x M5 Ultra",
            ),
        ]
        for tid, hw, want_key, want_short in cases:
            _, hk, hs = site._infer_hardware(tid, hw, [])
            self.assertEqual(hk, want_key, f"{tid}: got {hk}")
            self.assertEqual(hs, want_short, f"{tid}: got {hs}")
            if want_key.startswith("dgx-spark") or want_key == "gb10-1x":
                self.assertEqual(site._engine_short("", hk), "TensorFold CUDA")

    def test_weights_resolution_and_measurement(self) -> None:
        from harness import stats as stats_mod
        from harness import weights as weights_mod

        # Explicit target TOML overrides take highest priority
        w_exp = weights_mod.resolve_weights(
            "custom-future-target",
            model_name="Future-70B",
            explicit={
                "weight_type": "EXL3 3.25bpw",
                "weight_size_gib": 28.4,
                "disk_storage_gib": 31.9,
                "params": "70B",
                "storage_note": "28.4 GiB weights + 3.5 GiB drafter",
            },
        )
        self.assertEqual(w_exp["type"], "EXL3 3.25bpw")
        self.assertEqual(w_exp["type_short"], "EXL3 3.25bpw")
        self.assertEqual(w_exp["kind"], "exl3")
        self.assertEqual(w_exp["weight_gib"], 28.4)
        self.assertEqual(w_exp["disk_gib"], 31.9)
        self.assertEqual(w_exp["params"], "70B")

        # Fallback description parsing for brand-new targets without explicit fields
        w_desc = weights_mod.resolve_weights(
            "brand-new-fitq2-target",
            model_name="NewModel-35B-A3B FITQ 2.0 3.0bpw",
            description="NewModel-35B-A3B FITQ 2.0 (55.06 GiB on disk, 13.72 GiB active GPU weights)",
        )
        self.assertEqual(w_desc["kind"], "fitq2")
        self.assertEqual(w_desc["weight_gib"], 13.72)
        self.assertEqual(w_desc["disk_gib"], 55.06)

        # Local directory byte measurement helper (sparse files for instant GiB-scale test)
        with tempfile.TemporaryDirectory() as tmp:
            import os
            p = Path(tmp)
            f1 = p / "model-00001.safetensors"
            f2 = p / "engram-00001.safetensors"
            f1.touch()
            f2.touch()
            os.truncate(f1, int(12.5 * 1024**3))
            os.truncate(f2, int(4.25 * 1024**3))
            (p / "config.json").write_text("{}", encoding="utf-8")
            m = weights_mod.measure_checkpoint_dir(p)
            self.assertEqual(m["files"], 3)
            self.assertAlmostEqual(m["disk_storage_gib"], 16.75, places=2)
            self.assertAlmostEqual(m["weight_size_gib"], 16.75, places=2)
            self.assertAlmostEqual(m["engram_gib"], 4.25, places=2)

        # STATS.md overview table includes type, weights, and disk columns
        md = stats_mod.markdown()
        self.assertIn("| model | type | weights | disk | hardware |", md)
        self.assertIn("292.3 GiB", md)
        self.assertIn("410.3 GiB", md)


if __name__ == "__main__":
    unittest.main()
