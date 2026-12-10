"""Unit tests for the music check, WAV helpers, and ledger/site integration."""

from __future__ import annotations

import unittest

from harness.checks import REGISTRY, music
from harness import stats


class TestMusicHarness(unittest.TestCase):
    def test_music_registered(self) -> None:
        self.assertIn("music", REGISTRY)

    def test_synth_chord_and_wav_stats(self) -> None:
        raw = music._synth_chord_wav(duration_s=0.5, rate=48000)
        st = music._wav_stats(raw)
        self.assertIsNotNone(st)
        self.assertEqual(st["channels"], 2)
        self.assertEqual(st["sample_rate"], 48000)
        self.assertEqual(st["samples"], 24000)
        self.assertAlmostEqual(st["audio_s"], 0.5, places=2)
        self.assertGreater(st["rms_l"], 0.05)
        self.assertGreater(st["stereo_diff"], 0.01)
        self.assertEqual(st["clips"], 0)

    def test_stats_measured_and_render_music(self) -> None:
        run = {
            "run": "20261210-000000-music",
            "target": "magenta-rt3-m5",
            "model": "mrt3_base",
            "plan": "music",
            "status": "pass",
            "started_utc": "2026-12-10T00:00:00Z",
            "checks": {"music": {"ok": True, "summary": "4/4 cases, peak 1.85x RT, best 21.6 ms/frame"}},
            "music": {
                "cases": {
                    "text-piano": {"status": 200, "audio_s": 4.0, "s": 2.3, "steady_ms": 21.6, "steady_rt": 1.85, "rms_l": 0.12, "rms_r": 0.13, "repeat_identical": True},
                },
                "ws": {"status": 200, "frames": 50, "audio_s": 2.0, "s": 2.01, "steady_ms": 21.8, "steady_rt": 1.83, "rms_l": 0.11, "rms_r": 0.11, "tokens_morphed": True},
                "refusals": {},
                "failures": [],
            },
        }
        self.assertTrue(stats._measured(run))
        lines = stats._run_lines(run, "###")
        text = "\n".join(lines)
        self.assertIn("### music", text)
        self.assertIn("text-piano", text)
        self.assertIn("1.85x", text)
        self.assertIn("ws_stream (50f)", text)


if __name__ == "__main__":
    unittest.main()
