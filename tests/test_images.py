"""Tests for image generation/editing checks, benchmark gallery persistence, site bundling, and OG cards."""

from __future__ import annotations

import io
import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import mock

from PIL import Image

from harness import og, site, stats
from harness.checks import images as images_check
from harness.config import Target


def _png_bytes(width: int, height: int, rgb: tuple[int, int, int]) -> bytes:
    buf = io.BytesIO()
    Image.new("RGB", (width, height), rgb).save(buf, format="PNG")
    return buf.getvalue()


class ImageGalleryTests(unittest.TestCase):
    def test_benchmark_prompts_well_formed(self) -> None:
        self.assertEqual(len(images_check.BENCHMARK_PROMPTS), 6)
        orders = [v["order"] for v in images_check.BENCHMARK_PROMPTS.values()]
        self.assertEqual(sorted(orders), [1, 2, 3, 4, 5, 6])
        for bid, bp in images_check.BENCHMARK_PROMPTS.items():
            self.assertEqual(bp["id"], bid)
            self.assertEqual(bp["size"], "1024x1024")
            self.assertTrue(len(bp["prompt"]) > 30)

    def test_images_check_generate_edit_and_gallery_build(self) -> None:
        fox_png = _png_bytes(1024, 1024, (220, 120, 40))
        edit_png = _png_bytes(1024, 1024, (190, 40, 40))
        fast_png = _png_bytes(512, 512, (240, 240, 236))

        target = Target(
            name="ideogram-test-m5",
            raw={
                "url": "http://127.0.0.1:8898",
                "model": "ideogram-4.6-dev",
                "model_name": "Ideogram-4.6-Dev",
                "hardware": "1x Apple M5 Ultra (256 GB), macOS",
                "engine": "TensorFold native, Metal",
                "description": "Test Ideogram 4.6 Dev target",
            },
        )
        spec = {
            "cases": [
                {"name": "bench-fox-sign", "benchmark_id": "bench-fox-sign", "steps": 12, "guidance": 1.0, "repeat": True},
                {
                    "name": "bench-fox-edit",
                    "edit_of": "bench-fox-sign",
                    "label": "Fox Scarf Edit",
                    "prompt": "Add a red scarf",
                    "size": "1024x1024",
                    "steps": 12,
                    "guidance": 1.0,
                    "seed": 42,
                    "expect_width": 1024,
                    "expect_height": 1024,
                },
                {
                    "name": "fast-512",
                    "label": "512 Fast",
                    "prompt": "Minimal poster",
                    "size": "512x512",
                    "steps": 12,
                    "guidance": 1.0,
                    "seed": 7,
                    "expect_width": 512,
                    "expect_height": 512,
                },
            ],
            "refusals": [
                {"name": "bad-size", "status": 400, "body": {"prompt": "a fox", "size": "1000x1000"}},
            ],
        }

        def fake_images(_url: str, body: dict, timeout: float = 600) -> dict:
            if body.get("size") == "1000x1000":
                return {"status": 400, "s": 0.01, "pngs": [], "seeds": [], "error": "bad size"}
            if body.get("size") == "512x512":
                return {"status": 200, "s": 2.95, "pngs": [fast_png], "seeds": [7]}
            return {"status": 200, "s": 18.23, "pngs": [fox_png], "seeds": [42]}

        def fake_edit(_url: str, body: dict, ref_bytes: bytes, timeout: float = 600) -> dict:
            self.assertEqual(ref_bytes, fox_png)
            self.assertEqual(body["prompt"], "Add a red scarf")
            return {"status": 200, "s": 26.5, "pngs": [edit_png], "seeds": [42]}

        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            run_dir = root / "runs" / "ideogram-test-m5" / "20261222-150000-images-ideogram46"
            run_dir.mkdir(parents=True)
            with (
                mock.patch("harness.api.images", side_effect=fake_images),
                mock.patch("harness.api.images_edit", side_effect=fake_edit),
            ):
                out = images_check.run(target, spec, run_dir, "images")

            self.assertTrue(out["ok"], out["summary"])
            self.assertIn("edits 1/1", out["summary"])
            self.assertIn("repeat identical 1/1", out["summary"])
            cases = out["metrics"]["cases"]
            self.assertEqual(cases["bench-fox-sign"]["benchmark_id"], "bench-fox-sign")
            self.assertEqual(cases["bench-fox-sign"]["prompt"], images_check.BENCHMARK_PROMPTS["bench-fox-sign"]["prompt"])
            self.assertEqual(cases["bench-fox-sign"]["image_png"], "images.bench-fox-sign.png")
            self.assertEqual(cases["bench-fox-edit"]["mode"], "edit")
            self.assertEqual(cases["bench-fox-edit"]["edit_of"], "bench-fox-sign")
            self.assertTrue((run_dir / "images.bench-fox-sign.png").is_file())
            self.assertTrue((run_dir / "images.bench-fox-edit.png").is_file())

            # Write minimal run metadata so stats.record() persists into temp stats/ ledger
            (run_dir / "meta.json").write_text(json.dumps({
                "target": target.name,
                "model": target.model,
                "plan": "images-ideogram46",
                "started": "20261222-150000",
                "started_utc": "2026-12-22T15:00:00Z",
                "finished": "20261222-150100",
                "status": "done",
                "identity": {"engine_commit": "193723adaa"},
                "checks": [
                    {"name": "images", "type": "images", "ok": out["ok"], "summary": out["summary"]},
                ],
            }))
            (run_dir / "images.summary.json").write_text(json.dumps({
                "name": "images",
                "type": "images",
                "ok": out["ok"],
                "summary": out["summary"],
                "metrics": out["metrics"],
            }))

            stats_dir = root / "stats"
            targets_dir = root / "targets"
            targets_dir.mkdir(parents=True)
            (targets_dir / "ideogram-test-m5.toml").write_text(
                'name = "ideogram-test-m5"\n'
                'model_name = "Ideogram-4.6-Dev"\n'
                'hardware = "1x Apple M5 Ultra (256 GB), macOS"\n'
                'engine = "TensorFold native, Metal"\n'
                'description = "Test Ideogram 4.6 Dev"\n'
                'url = "http://127.0.0.1:8898"\n'
                'model = "ideogram-4.6-dev"\n'
            )

            with (
                mock.patch.object(stats, "ROOT", root),
                mock.patch.object(stats, "LEDGER", stats_dir),
            ):
                ledger_path = stats.record(run_dir, render_after=True)
                self.assertIsNotNone(ledger_path)

            self.assertTrue((stats_dir / "images" / "ideogram-test-m5" / "bench-fox-sign.png").is_file())
            self.assertTrue((stats_dir / "images" / "ideogram-test-m5" / "bench-fox-sign.thumb.webp").is_file())
            self.assertTrue((stats_dir / "images" / "ideogram-test-m5" / "bench-fox-edit.png").is_file())
            md_txt = (stats_dir / "ideogram-test-m5.md").read_text()
            self.assertIn("### images", md_txt)
            self.assertIn("images/ideogram-test-m5/bench-fox-sign.png", md_txt)

            # Build full site with OG verification enabled
            site_out = root / "_site"
            site.build(site_out, root=root, fetch_recipes=False, include_mirror=False, require_og=True)
            self.assertTrue((site_out / "images" / "ideogram-test-m5" / "bench-fox-sign.png").is_file())
            self.assertTrue((site_out / "images" / "ideogram-test-m5" / "bench-fox-sign.thumb.webp").is_file())
            self.assertTrue((site_out / "og" / "modalities" / "image.png").is_file())
            self.assertTrue((site_out / "og" / "target" / "ideogram-test-m5.png").is_file())
            self.assertTrue((site_out / "og" / "models" / "ideogram-4-6-dev.png").is_file())

            summary = json.loads((site_out / "data" / "summary.json").read_text())
            self.assertEqual(len(summary["image_benchmarks"]), 6)
            t_sum = summary["targets"][0]
            self.assertEqual(t_sum["images"]["gallery_count"], 3)
            self.assertEqual(t_sum["images"]["benchmark_count"], 1)
            self.assertTrue(t_sum["images"]["edit_supported"])
            self.assertEqual(t_sum["images"]["base_steps"], 12)
            self.assertIn("12-step", t_sum["images"]["base_label"])

            t_det = json.loads((site_out / "data" / "targets" / "ideogram-test-m5.json").read_text())
            self.assertIsNotNone(t_det["runs"][0]["images"])

            cov = site.verify_og_coverage(site_out)
            self.assertTrue(cov["ok"], cov)
            self.assertTrue(og.available())


if __name__ == "__main__":
    unittest.main()
