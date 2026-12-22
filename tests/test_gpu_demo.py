"""Unit and live headless-Chrome WebGL2 tests for the separate 5-demo GPU graphics suite (harness/checks/gpu_demo.py)."""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from harness import __main__ as cli
from harness import stats
from harness.checks import REGISTRY, gpu_demo, voxel
from harness.config import load_plan


def _build_minimal_webgl2_demo(*, break_shader: bool = False) -> str:
    """Compact self-contained WebGL2 animated demo satisfying the gpu-demo harness contract."""
    frag_body = (
        "fragColor = vec4(undefined_symbol, 1.0);"
        if break_shader
        else (
            "vec2 uv = gl_FragCoord.xy / uRes;\n"
            "  float r = length(uv - 0.5);\n"
            "  float a = atan(uv.y - 0.5, uv.x - 0.5) + uTime * 1.4;\n"
            "  vec3 col = 0.5 + 0.5 * cos(a * 3.0 + vec3(0.0, 2.0, 4.0) + r * 8.0 - uTime * 2.0);\n"
            "  col *= smoothstep(0.65, 0.08, r);\n"
            "  fragColor = vec4(col, 1.0);"
        )
    )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <title>Event Horizon: Relativistic Black Hole</title>
  <style>html, body, canvas {{ margin: 0; width: 100%; height: 100%; overflow: hidden; background: #000; display: block; }}</style>
</head>
<body>
  <canvas id="c"></canvas>
  <script>
    // geodesic lensing photon schwarzschild horizon accretion disk plasma fbm doppler blackbody
    // star nebula einstein bloom aces framebuffer anamorphic orbit pointerdown
    const canvas = document.getElementById('c');
    const gl = canvas.getContext('webgl2', {{ preserveDrawingBuffer: true }});
    const shaderErrors = [];
    const vs = gl.createShader(gl.VERTEX_SHADER);
    gl.shaderSource(vs, `#version 300 es
      const vec2 P[3] = vec2[3](vec2(-1.0,-1.0), vec2(3.0,-1.0), vec2(-1.0,3.0));
      void main() {{ gl_Position = vec4(P[gl_VertexID], 0.0, 1.0); }}`);
    gl.compileShader(vs);
    if (!gl.getShaderParameter(vs, gl.COMPILE_STATUS)) shaderErrors.push(gl.getShaderInfoLog(vs) || 'vs error');
    const fs = gl.createShader(gl.FRAGMENT_SHADER);
    gl.shaderSource(fs, `#version 300 es
      precision highp float;
      uniform vec2 uRes;
      uniform float uTime;
      out vec4 fragColor;
      void main() {{ {frag_body} }}`);
    gl.compileShader(fs);
    if (!gl.getShaderParameter(fs, gl.COMPILE_STATUS)) shaderErrors.push(gl.getShaderInfoLog(fs) || 'fs error');
    const prog = gl.createProgram();
    gl.attachShader(prog, vs);
    gl.attachShader(prog, fs);
    gl.linkProgram(prog);
    if (!gl.getProgramParameter(prog, gl.LINK_STATUS)) shaderErrors.push(gl.getProgramInfoLog(prog) || 'link error');
    const uRes = gl.getUniformLocation(prog, 'uRes');
    const uTime = gl.getUniformLocation(prog, 'uTime');
    let curT = 0.0;
    let paused = false;
    function render(t) {{
      curT = t;
      gl.viewport(0, 0, canvas.width, canvas.height);
      if (!shaderErrors.length) {{
        gl.useProgram(prog);
        gl.uniform2f(uRes, canvas.width, canvas.height);
        gl.uniform1f(uTime, curT);
        gl.drawArrays(gl.TRIANGLES, 0, 3);
      }}
    }}
    function setSize(w, h) {{
      canvas.width = w;
      canvas.height = h;
      render(curT);
    }}
    setSize(window.innerWidth || 640, window.innerHeight || 400);
    window.__VOXEL_HARNESS = {{
      kind: 'demoscene',
      engine: 'webgl2-blackhole',
      canvas,
      gl,
      duration: 32.0,
      setTime(sec) {{ render(sec); }},
      setPaused(p) {{ paused = Boolean(p); }},
      setOrbitAngle(rad) {{ render(rad * 4.0); }},
      setHudVisible() {{}},
      setSize,
      getMetrics() {{ return {{ time: curT, shader_errors: shaderErrors }}; }},
    }};
  </script>
</body>
</html>
"""


class GpuDemoUnitTests(unittest.TestCase):
    def test_registry_scenes_and_opt_in_plans(self) -> None:
        self.assertIn("gpu-demo", REGISTRY)
        expected = {
            "black-hole-lensing",
            "fractal-golden-cathedral",
            "gpu-curl-particles",
            "chrome-glass-kinetics",
            "navier-stokes-cymatics",
        }
        self.assertEqual(set(gpu_demo.SCENES.keys()), expected)
        for sid, spec in gpu_demo.SCENES.items():
            self.assertEqual(spec["kind"], "demoscene")
            self.assertTrue(spec.get("category"))
            self.assertNotIn(sid, voxel.SCENES, f"{sid} must stay separate from voxel.SCENES")

        plan_map = {
            "demo-blackhole": "black-hole-lensing",
            "demo-fractal": "fractal-golden-cathedral",
            "demo-particles": "gpu-curl-particles",
            "demo-chrome": "chrome-glass-kinetics",
            "demo-fluid": "navier-stokes-cymatics",
        }
        for pname, sid in plan_map.items():
            p = load_plan(pname)
            self.assertFalse(p.get("restart", True))
            self.assertEqual(len(p["checks"]), 1)
            self.assertEqual(p["checks"][0]["type"], "gpu-demo")
            self.assertEqual(p["checks"][0]["scene"], sid)

        suite_p = load_plan("demo-suite")
        self.assertFalse(suite_p.get("restart", True))
        self.assertEqual([c["scene"] for c in suite_p["checks"]], list(gpu_demo.SCENES.keys()))
        self.assertTrue(all(c["type"] == "gpu-demo" for c in suite_p["checks"]))

        # Strictly opt-in: never in default logic or quick plans
        for default_plan in ("logic", "quick"):
            p = load_plan(default_plan)
            self.assertFalse(
                any(c.get("type") == "gpu-demo" for c in p["checks"]),
                f"plans/{default_plan}.toml must not run gpu-demo by default",
            )

    def test_cli_demo_and_record_gpu_demo_audit(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            html_path = root / "black-hole-lensing.scene.html"
            html_path.write_text(_build_minimal_webgl2_demo(), encoding="utf-8")
            fake_ledger = root / "stats"
            fake_ledger.mkdir()

            with mock.patch.object(stats, "LEDGER", fake_ledger), mock.patch.object(stats, "render", return_value=[]):
                rc = cli.main([
                    "demo",
                    str(html_path),
                    "--scene",
                    "black-hole-lensing",
                    "--no-render",
                    "--record",
                    "--target",
                    "test-neon",
                    "--model-name",
                    "Gemini Neon",
                ])
            self.assertEqual(rc, 0)
            # Local HTML and recorded HTML both contain exactly one model badge
            self.assertEqual(html_path.read_text(encoding="utf-8").count('id="rh-voxel-model-badge"'), 1)
            recorded_html = fake_ledger / "demos" / "test-neon" / "black-hole-lensing.scene.html"
            self.assertTrue(recorded_html.is_file())
            self.assertEqual(recorded_html.read_text(encoding="utf-8").count('id="rh-voxel-model-badge"'), 1)
            self.assertIn("Gemini Neon", recorded_html.read_text(encoding="utf-8"))

            book = json.loads((fake_ledger / "test-neon.json").read_text(encoding="utf-8"))
            self.assertEqual(len(book["runs"]), 1)
            r0 = book["runs"][0]
            self.assertEqual(r0["plan"], "gpu-demo")
            self.assertEqual(len(r0["gpu_demos"]), 1)
            dm = r0["gpu_demos"][0]
            self.assertEqual(dm["scene_id"], "black-hole-lensing")
            self.assertEqual(dm["html_file"], "demos/test-neon/black-hole-lensing.scene.html")
            self.assertTrue(dm["badge_in_hero"])

    def test_live_chrome_webgl2_pass_and_shader_error_fail(self) -> None:
        chrome = voxel.find_chrome()
        if not chrome:
            self.skipTest("headless Chrome not installed")
        with tempfile.TemporaryDirectory() as td:
            rd = Path(td)
            good = rd / "good.scene.html"
            good.write_text(
                voxel.stamp_model_badge(_build_minimal_webgl2_demo(break_shader=False), model_label="Gemini Neon"),
                encoding="utf-8",
            )
            res_ok = gpu_demo.evaluate_html_file(
                good,
                scene_id="black-hole-lensing",
                render=True,
                angles=4,
                viewport=(480, 300),
                out_dir=rd,
                stem="good",
                chrome_bin=chrome,
            )
            self.assertTrue(res_ok["ok"], f"expected PASS, got reasons={res_ok['reasons']}")
            self.assertTrue(res_ok["static"]["has_model_badge"])
            self.assertEqual(len(res_ok["live"]["shader_errors"]), 0)
            self.assertGreater(res_ok["live"]["min_orbit_delta"], 2.0)
            self.assertTrue((rd / "good.hero.png").is_file())
            self.assertTrue((rd / "good.turntable.png").is_file())

            bad = rd / "bad.scene.html"
            bad.write_text(_build_minimal_webgl2_demo(break_shader=True), encoding="utf-8")
            res_bad = gpu_demo.evaluate_html_file(
                bad,
                scene_id="black-hole-lensing",
                render=True,
                angles=4,
                viewport=(480, 300),
                out_dir=rd,
                stem="bad",
                chrome_bin=chrome,
            )
            self.assertFalse(res_bad["ok"])
            self.assertGreater(len(res_bad["live"]["shader_errors"]), 0)


if __name__ == "__main__":
    unittest.main()
