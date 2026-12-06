"""Tests for harness.recipes GitHub recipe recognition and URL normalization."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from harness import pdf, recipes, stats
from harness.checks import logic as logic_check
from harness.config import Target


class RecipeRecognitionTest(unittest.TestCase):
    def test_normalize_recipe_url_variants(self):
        cases = [
            "https://github.com/BobClawblaw/qwen4-35b-obliterated-exl3-5090",
            "github.com/BobClawblaw/qwen4-35b-obliterated-exl3-5090/evidence/2026-12-06",
            "BobClawblaw/qwen4-35b-obliterated-exl3-5090",
            "git@github.com:BobClawblaw/qwen4-35b-obliterated-exl3-5090.git",
            "qwen4-35b-obliterated-exl3-5090",
        ]
        for raw in cases:
            info = recipes.normalize_recipe_url(raw)
            self.assertIsNotNone(info, raw)
            self.assertEqual(info["url"], "https://github.com/BobClawblaw/qwen4-35b-obliterated-exl3-5090")
            self.assertEqual(info["repo"], "BobClawblaw/qwen4-35b-obliterated-exl3-5090")

    def test_non_recipe_repos_excluded(self):
        for bad in (
            "https://github.com/BobClawblaw/TensorFold",
            "https://github.com/BobClawblaw/TensorFold.git",
            "https://github.com/BobClawblaw/recipe-harness",
            "BobClawblaw/noctyx",
        ):
            self.assertIsNone(recipes.normalize_recipe_url(bad), bad)

    def test_known_target_resolution(self):
        expected = {
            "qwen4-35b-obliterated-exl3-5090": "BobClawblaw/qwen4-35b-obliterated-exl3-5090",
            "cyber-frost-35b-nvfp4-5090": "BobClawblaw/cyber-frost-35b-nvfp4-5090",
            "cyber-frost-35b-nvfp4-5090-dflash2": "BobClawblaw/cyber-frost-35b-nvfp4-5090-dflash2",
            "ergo-exl3-2x-m5-ultra": "BobClawblaw/ergo-exl3-2x-m5-ultra",
            "glm53-derisked-exl3-m5": "BobClawblaw/glm53-derisked-exl3-m5-ultra",
            "dsv41-1017-gb10-sparks": "BobClawblaw/deepseek-v41-flash-1017-2x-dgx-sparks",
            "glm53-exl3-gb10-dflash2": "BobClawblaw/glm53-flash-exl3-2x-dgx-sparks",
            "qwen38-27b-5090-mlx4": "BobClawblaw/qwen38-27b-vision-rtx-5090",
            "zonos3-mini-5090": "BobClawblaw/zonos3-mini-rtx-5090",
            "unlimited-ocr-2-4080": "BobClawblaw/unlimited-ocr-2-rtx-4080",
        }
        for tid, repo in expected.items():
            info = recipes.resolve_recipe(tid)
            self.assertIsNotNone(info, tid)
            self.assertEqual(info["repo"], repo)

    def test_unlinked_targets_return_none(self):
        for tid in (
            "inkling-2-small-derisked-gb10",
            "gemma4-12b-m5",
            "step5-m5",
            "dsv41-1017-ablit",
            "ripple-65b-m5",
        ):
            self.assertIsNone(recipes.resolve_recipe(tid), tid)

    def test_future_toml_comment_auto_recognition(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            tdir = root / "targets"
            tdir.mkdir()
            (tdir / "future-model-5090.toml").write_text(
                "# Future Model on 5090 (github.com/BobClawblaw/TensorFold branch main)\n"
                "# Recipe: https://github.com/BobClawblaw/future-model-exl3-5090\n"
                'name = "future-model-5090"\n'
            )
            info = recipes.resolve_recipe("future-model-5090", root=root)
            self.assertIsNotNone(info)
            self.assertEqual(info["repo"], "BobClawblaw/future-model-exl3-5090")

    def test_adhoc_url_model_hardware_fallback(self):
        info = recipes.resolve_recipe(
            "127.0.0.1_30000",
            served_model="Qwen4-35B-A3B-OBLITERATED-EXL3-4bpw",
            hardware="1x NVIDIA RTX 5090 (32 GB)",
        )
        self.assertIsNotNone(info)
        self.assertEqual(info["repo"], "BobClawblaw/qwen4-35b-obliterated-exl3-5090")

    def test_markdown_link_unwrapping_in_text_and_pdf(self):
        md = "| [My Model](https://github.com/BobClawblaw/my-recipe) | 5090 |\nRecipe: [github.com/BobClawblaw/my-recipe](https://github.com/BobClawblaw/my-recipe).\n"
        plain_txt = stats.text(md)
        self.assertNotIn("https://", plain_txt)
        self.assertIn("My Model", plain_txt)
        self.assertIn("Recipe: github.com/BobClawblaw/my-recipe.", plain_txt)
        self.assertEqual(pdf._plain("[My Model](https://github.com/BobClawblaw/my-recipe)"), "My Model")

    def test_logic_report_includes_recognized_recipe(self):
        t = Target(
            "qwen4-35b-obliterated-exl3-5090",
            {"url": "http://127.0.0.1:30000", "model": "Qwen4-35B-A3B-OBLITERATED-EXL3-4bpw"},
        )
        rep = logic_check.format_report(t, [], [], off_budget=4096, think_budget=50176)
        self.assertIn("https://github.com/BobClawblaw/qwen4-35b-obliterated-exl3-5090", rep)


if __name__ == "__main__":
    unittest.main()
