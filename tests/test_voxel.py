"""Unit and live headless-Chrome WebGL tests for harness/checks/voxel.py."""

from __future__ import annotations

import http.server
import json
import tempfile
import threading
import unittest
from pathlib import Path

from harness import __main__ as cli
from harness.checks import REGISTRY, voxel
from harness.config import Target, load_plan


def _build_sunken_coral_metro_html(*, bug_mode: str = "clean") -> str:
    """Generate a compact, real Three.js 'Sunken Coral Metro Station' scene with optional z-fighting bugs."""
    bug_js = ""
    if bug_mode == "flush-safety-stripe":
        # Classic decal/stripe z-fighting: thin yellow safety stripe flush at y = 2.0 over floor top y = 2.0
        bug_js = """
        const badStripe = new THREE.Mesh(
          new THREE.PlaneGeometry(10, 1.2),
          new THREE.MeshStandardMaterial({ map: stripeTex, roughness: 0.5 })
        );
        badStripe.name = "flush_yellow_stripe_bug";
        badStripe.rotation.x = -Math.PI / 2;
        badStripe.position.set(0, 2.0, 2.0);
        scene.add(badStripe);
        """
    elif bug_mode == "duplicate-voxel":
        # Classic duplicate-voxel z-fighting: two different textured cubes occupying the exact same cells
        bug_js = """
        const dupMat = new THREE.MeshStandardMaterial({ map: coralTex, roughness: 0.7 });
        for (let dx = -3; dx <= 2; dx++) {
          const dup = new THREE.Mesh(new THREE.BoxGeometry(1, 1, 1), dupMat);
          dup.name = "dup_voxel_" + dx;
          dup.position.set(dx + 0.5, 1.5, 2.5);
          scene.add(dup);
        }
        """
    elif bug_mode == "doubleside-water-wall":
        # Classic DoubleSide transparent water flush against concrete canal wall (opposing coplanar faces)
        bug_js = """
        const badWater = new THREE.Mesh(
          new THREE.BoxGeometry(10, 1.5, 4),
          new THREE.MeshStandardMaterial({
            map: waterTex,
            transparent: true,
            opacity: 0.65,
            side: THREE.DoubleSide
          })
        );
        badWater.name = "doubleside_water_bug";
        // Trench wall sits at z = 0.0 (platform side at z in [0, 6]), so water z in [-4, 0] shares plane z = 0
        badWater.position.set(0, 0.75, -2.0);
        scene.add(badWater);
        """

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <title>The Sunken Coral Metro Station</title>
  <style>html, body {{ margin: 0; overflow: hidden; background: #07131c; }}</style>
  <script type="importmap">
  {{
    "imports": {{
      "three": "https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.js",
      "three/addons/": "https://cdn.jsdelivr.net/npm/three@0.170.0/examples/jsm/"
    }}
  }}
  </script>
</head>
<body>
<script type="module">
  import * as THREE from 'three';
  import {{ OrbitControls }} from 'three/addons/controls/OrbitControls.js';

  function makePixelTex(drawFn) {{
    const c = document.createElement('canvas');
    c.width = 16; c.height = 16;
    const ctx = c.getContext('2d');
    drawFn(ctx);
    const tex = new THREE.CanvasTexture(c);
    tex.magFilter = THREE.NearestFilter;
    tex.minFilter = THREE.NearestFilter;
    tex.colorSpace = THREE.SRGBColorSpace;
    return tex;
  }}

  const tileTex = makePixelTex((ctx) => {{
    ctx.fillStyle = '#d9e3df'; ctx.fillRect(0, 0, 16, 16);
    ctx.fillStyle = '#2d6a6e'; ctx.fillRect(0, 0, 8, 8); ctx.fillRect(8, 8, 8, 8);
    ctx.fillStyle = '#1b4044'; ctx.fillRect(0, 7, 16, 1); ctx.fillRect(7, 0, 1, 16);
  }});
  const stripeTex = makePixelTex((ctx) => {{
    ctx.fillStyle = '#f2c12e'; ctx.fillRect(0, 0, 16, 16);
    ctx.fillStyle = '#2b261d';
    for (let i = 0; i < 16; i += 4) ctx.fillRect(i, 0, 2, 16);
  }});
  const concreteTex = makePixelTex((ctx) => {{
    ctx.fillStyle = '#3c4d57'; ctx.fillRect(0, 0, 16, 16);
    ctx.fillStyle = '#2c3942'; ctx.fillRect(0, 8, 16, 2); ctx.fillRect(8, 0, 2, 8);
  }});
  const waterTex = makePixelTex((ctx) => {{
    ctx.fillStyle = '#14b8b8'; ctx.fillRect(0, 0, 16, 16);
    ctx.fillStyle = '#5eead4'; ctx.fillRect(2, 4, 8, 2); ctx.fillRect(6, 11, 7, 2);
  }});
  const coralTex = makePixelTex((ctx) => {{
    ctx.fillStyle = '#f25f5c'; ctx.fillRect(0, 0, 16, 16);
    ctx.fillStyle = '#ff9f68'; ctx.fillRect(2, 2, 5, 5); ctx.fillRect(9, 8, 5, 6);
  }});
  const neonTex = makePixelTex((ctx) => {{
    ctx.fillStyle = '#0f172a'; ctx.fillRect(0, 0, 16, 16);
    ctx.fillStyle = '#ff3ea5'; ctx.fillRect(2, 5, 12, 6);
  }});
  const tramTex = makePixelTex((ctx) => {{
    ctx.fillStyle = '#c85a32'; ctx.fillRect(0, 0, 16, 16);
    ctx.fillStyle = '#f6d365'; ctx.fillRect(2, 4, 12, 6);
  }});

  const scene = new THREE.Scene();
  scene.background = new THREE.Color('#07131c');

  const camera = new THREE.PerspectiveCamera(42, window.innerWidth / window.innerHeight, 0.5, 180);
  const renderer = new THREE.WebGLRenderer({{ antialias: false, preserveDrawingBuffer: true }});
  renderer.setSize(window.innerWidth, window.innerHeight);
  renderer.shadowMap.enabled = true;
  document.body.appendChild(renderer.domElement);

  const controls = new OrbitControls(camera, renderer.domElement);
  controls.target.set(0, 2.0, 0);
  controls.enableDamping = false;

  scene.add(new THREE.HemisphereLight('#7dd3fc', '#0f2933', 0.9));
  const sun = new THREE.DirectionalLight('#ffd7a8', 1.5);
  sun.position.set(14, 20, 12);
  sun.castShadow = true;
  scene.add(sun);

  const lanternLight = new THREE.PointLight('#ffb74d', 2.4, 18);
  lanternLight.position.set(-2, 4.5, -2.2);
  scene.add(lanternLight);

  // Clean voxel occupancy builder so zero cells ever overlap in clean mode
  const cellGeo = new THREE.BoxGeometry(1, 1, 1);
  const byMat = new Map();
  const occupied = new Set();
  function setVoxel(x, y, z, mat) {{
    const k = `${{x}},${{y}},${{z}}`;
    if (occupied.has(k)) return;
    occupied.add(k);
    if (!byMat.has(mat)) byMat.set(mat, []);
    byMat.get(mat).push([x + 0.5, y + 0.5, z + 0.5]);
  }}

  const tileMat = new THREE.MeshStandardMaterial({{ name: "ceramic_tile", map: tileTex, roughness: 0.45 }});
  const stripeMat = new THREE.MeshStandardMaterial({{ name: "safety_stripe", map: stripeTex, roughness: 0.5 }});
  const concreteMat = new THREE.MeshStandardMaterial({{ name: "seabed_concrete", map: concreteTex, roughness: 0.85 }});
  const coralMat = new THREE.MeshStandardMaterial({{ name: "coral_cluster", map: coralTex, roughness: 0.7 }});
  const tramMat = new THREE.MeshStandardMaterial({{ name: "voxel_tram", map: tramTex, roughness: 0.4 }});
  const neonMat = new THREE.MeshStandardMaterial({{
    name: "neon_sign", map: neonTex, emissive: new THREE.Color('#ff3ea5'), emissiveIntensity: 1.2
  }});
  const glassMat = new THREE.MeshStandardMaterial({{
    name: "glass_tunnel", color: '#67e8f9', transparent: true, opacity: 0.42, roughness: 0.15
  }});
  const waterMat = new THREE.MeshStandardMaterial({{
    name: "tidepool_water", map: waterTex, transparent: true, opacity: 0.58, roughness: 0.2
  }});

  // Cutaway base + flooded track trench (z in [-6,-1]) + raised subway platform (z in [0,5])
  for (let x = -6; x < 6; x++) {{
    for (let z = -6; z < 6; z++) {{
      setVoxel(x, 0, z, concreteMat);
      if (z >= 0) {{
        // Yellow painted safety stripe replaces front platform row cleanly (no coplanar overlay!)
        setVoxel(x, 1, z, z === 0 ? stripeMat : tileMat);
      }}
    }}
  }}
  // Tiled metro back wall + proud neon station sign (z = 4, wall at z = 5)
  for (let x = -6; x < 6; x++) {{
    for (let y = 2; y < 7; y++) {{
      setVoxel(x, y, 5, concreteMat);
    }}
  }}
  for (let x = -2; x <= 2; x++) {{
    setVoxel(x, 5, 4, neonMat);
  }}
  // Recessed underwater glass tunnel arch at x = 3..5, z = -5..-1
  for (let x = 3; x <= 5; x++) {{
    setVoxel(x, 2, -5, concreteMat);
    setVoxel(x, 3, -5, glassMat);
    setVoxel(x, 4, -4, glassMat);
    setVoxel(x, 4, -3, glassMat);
    setVoxel(x, 4, -2, glassMat);
    setVoxel(x, 3, -1, glassMat);
    setVoxel(x, 2, -1, concreteMat);
  }}
  // Lantern-lit voxel tram car on rails in the trench (x = -5..-1, z = -4..-2)
  for (let x = -5; x <= -1; x++) {{
    for (let y = 2; y <= 3; y++) {{
      for (let z = -4; z <= -2; z++) {{
        setVoxel(x, y, z, tramMat);
      }}
    }}
  }}
  // Coral clusters in tidepool
  setVoxel(0, 1, -4, coralMat);
  setVoxel(1, 1, -3, coralMat);
  setVoxel(1, 2, -3, coralMat);

  // Build InstancedMeshes per material
  const dummy = new THREE.Object3D();
  for (const [mat, coords] of byMat.entries()) {{
    const im = new THREE.InstancedMesh(cellGeo, mat, coords.length);
    im.name = mat.name || "voxels";
    im.castShadow = !mat.transparent;
    im.receiveShadow = true;
    coords.forEach(([x, y, z], i) => {{
      dummy.position.set(x, y, z);
      dummy.updateMatrix();
      im.setMatrixAt(i, dummy.matrix);
    }});
    im.instanceMatrix.needsUpdate = true;
    scene.add(im);
  }}

  // Clean turquoise tidepool water slightly inset inside the trench (zero coplanar wall contact)
  if ("{bug_mode}" !== "doubleside-water-wall") {{
    const waterMesh = new THREE.Mesh(new THREE.BoxGeometry(11.8, 0.72, 5.8), waterMat);
    waterMesh.name = "tidepool_surface";
    waterMesh.position.set(0, 1.42, -3.0);
    scene.add(waterMesh);
  }}

  {bug_js}

  let paused = false;
  let orbitAngle = 0.6;
  const radius = 21.0;

  function setOrbitAngle(rad) {{
    orbitAngle = rad;
    camera.position.set(Math.cos(rad) * radius, 11.5, Math.sin(rad) * radius);
    camera.lookAt(0, 2.0, 0);
    controls.update();
    renderer.render(scene, camera);
  }}

  function setPaused(flag) {{
    paused = Boolean(flag);
  }}

  setOrbitAngle(orbitAngle);
  window.__VOXEL_HARNESS = {{ scene, camera, renderer, controls, setOrbitAngle, setPaused }};

  function animate() {{
    requestAnimationFrame(animate);
    if (!paused) {{
      orbitAngle += 0.004;
      setOrbitAngle(orbitAngle);
    }}
  }}
  animate();
</script>
</body>
</html>
"""


class VoxelUnitTests(unittest.TestCase):
    def test_plan_and_registry_wired(self) -> None:
        self.assertIn("voxel", REGISTRY)
        self.assertIn("terraced-aqueduct-glasshouse", voxel.SCENES)
        self.assertIn("sunken-coral-metro", voxel.SCENES)
        plan = load_plan("voxel")
        self.assertEqual(plan["checks"][0]["type"], "voxel")
        self.assertEqual(plan["checks"][0]["scene"], "terraced-aqueduct-glasshouse")
        self.assertFalse(plan.get("restart", True))
        coral_plan = load_plan("voxel-coral")
        self.assertEqual(coral_plan["checks"][0]["type"], "voxel")
        self.assertEqual(coral_plan["checks"][0]["scene"], "sunken-coral-metro")
        self.assertFalse(coral_plan.get("restart", True))
        logic_plan = load_plan("logic")
        self.assertFalse(
            any(c.get("type") == "voxel" for c in logic_plan["checks"]),
            "plans/logic.toml must not run voxel by default (opt-in benchmark mode only)",
        )
        quick_plan = load_plan("quick")
        self.assertFalse(
            any(c.get("type") == "voxel" for c in quick_plan["checks"]),
            "plans/quick.toml must not run voxel by default (opt-in benchmark mode only)",
        )

    def test_extract_and_validate_html(self) -> None:
        html = _build_sunken_coral_metro_html(bug_mode="clean")
        fenced = f"Here is the scene:\n\n```html\n{html}\n```\n"
        self.assertEqual(voxel.extract_html(fenced), html.strip())

        st = voxel.validate_html(html, scene_id="sunken-coral-metro")
        self.assertTrue(st["ok"], st["errors"])
        self.assertTrue(st["has_textures"])
        self.assertTrue(st["has_orbit"])
        self.assertTrue(st["has_harness_hook"])
        self.assertEqual(st["theme_score"], st["theme_total"])
        self.assertEqual(st["static_frustum"]["near"], 0.5)

        bad_frustum = html.replace("0.5, 180", "0.001, 50000")
        st_bad = voxel.validate_html(bad_frustum)
        self.assertFalse(st_bad["ok"])
        self.assertTrue(any("near" in e for e in st_bad["errors"]))

    def test_png_roundtrip_and_connected_zfight_diff(self) -> None:
        w, h = 64, 48
        rgb_a = bytearray([20, 40, 60] * (w * h))
        png = voxel.encode_png_rgb(w, h, rgb_a)
        dw, dh, dec = voxel.decode_png_rgb(png)
        self.assertEqual((dw, dh), (w, h))
        self.assertEqual(dec, rgb_a)

        # Identical frames -> zero z-fighting
        d0 = voxel.diff_zfight_frames(rgb_a, bytearray(rgb_a), w, h)
        self.assertEqual(d0["zfight_px"], 0)
        self.assertEqual(d0["zfight_patches"], 0)

        # Two isolated 1-pixel edge ties -> ignored by min_patch_px=8
        rgb_edge = bytearray(rgb_a)
        for px in (10, 500):
            rgb_edge[px * 3] = 240
        d1 = voxel.diff_zfight_frames(rgb_a, rgb_edge, w, h)
        self.assertEqual(d1["raw_diff_px"], 2)
        self.assertEqual(d1["zfight_px"], 0)

        # Contiguous 8x5 (=40 px) fighting stripe -> caught cleanly
        rgb_fight = bytearray(rgb_a)
        for y in range(10, 15):
            for x in range(12, 20):
                o = (y * w + x) * 3
                rgb_fight[o] = 245
                rgb_fight[o + 1] = 200
                rgb_fight[o + 2] = 30
        d2 = voxel.diff_zfight_frames(rgb_a, rgb_fight, w, h)
        self.assertEqual(d2["zfight_px"], 40)
        self.assertEqual(d2["zfight_patches"], 1)
        self.assertEqual(d2["max_patch_px"], 40)

        hm = voxel.render_zfight_heatmap(rgb_a, d2["mask"], w, h, 45, d2["zfight_px"])
        hw, hh, _ = voxel.decode_png_rgb(hm)
        self.assertEqual((hw, hh), (w * 2 + 6, h))

        sheet = voxel.render_turntable_sheet([(0, w, h, rgb_a), (90, w, h, rgb_a), (180, w, h, rgb_a), (270, w, h, rgb_a)])
        sw, sh, _ = voxel.decode_png_rgb(sheet)
        self.assertEqual(sw, 4 * 320 + 5 * 4)
        self.assertEqual(sh, 240 + 2 * 4)

    def test_open_html_in_browser_uses_file_uri_and_new_window(self) -> None:
        from unittest import mock

        with tempfile.TemporaryDirectory() as td:
            scene = Path(td) / "scene.html"
            scene.write_text("<html></html>", encoding="utf-8")
            with mock.patch("harness.checks.voxel.subprocess.Popen") as popen:
                ok, url = voxel.open_html_in_browser(scene, chrome_bin="/usr/bin/chrome")
                self.assertTrue(ok)
                self.assertTrue(url.startswith("file://"))
                self.assertNotIn("127.0.0.1", url)
                popen.assert_called_once()
                cmd = popen.call_args.args[0]
                self.assertEqual(cmd, ["/usr/bin/chrome", "--new-window", url])

    def test_mock_endpoint_run_without_render(self) -> None:
        html = _build_sunken_coral_metro_html(bug_mode="clean")
        reply = f"```html\n{html}\n```"

        class Handler(http.server.BaseHTTPRequestHandler):
            def log_message(self, *args):
                return

            def do_POST(self):
                _ = self.rfile.read(int(self.headers.get("Content-Length", "0")))
                self.send_response(200)
                self.send_header("Content-Type", "text/event-stream")
                self.end_headers()
                chunk = {
                    "choices": [{"delta": {"content": reply}, "finish_reason": None}],
                }
                end_chunk = {
                    "choices": [{"delta": {}, "finish_reason": "stop"}],
                    "usage": {"completion_tokens": 640},
                }
                self.wfile.write(f"data: {json.dumps(chunk)}\n\n".encode("utf-8"))
                self.wfile.write(f"data: {json.dumps(end_chunk)}\n\n".encode("utf-8"))
                self.wfile.write(b"data: [DONE]\n\n")

        srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        port = srv.server_address[1]
        t = threading.Thread(target=srv.serve_forever, daemon=True)
        t.start()
        try:
            target = Target("mock-voxel", {"url": f"http://127.0.0.1:{port}", "model": "mock-model", "features": {"thinking": True}})
            with tempfile.TemporaryDirectory() as td:
                run_dir = Path(td)
                res = voxel.run(target, {"scene": "sunken-coral-metro", "mode": "both", "render": False}, run_dir, "voxel-test")
                self.assertTrue(res["ok"], res["summary"])
                self.assertEqual(res["metrics"]["mode"], "both")
                self.assertIn("direct", res["metrics"]["modes"])
                self.assertIn("thinking", res["metrics"]["modes"])
                self.assertEqual(res["metrics"]["modes"]["direct"]["label"], "Thinking Off")
                self.assertEqual(res["metrics"]["modes"]["thinking"]["label"], "Thinking On")
                self.assertTrue((run_dir / "voxel-test.direct.scene.html").is_file())
                self.assertTrue((run_dir / "voxel-test.thinking.scene.html").is_file())
                self.assertTrue((run_dir / "voxel-test.json").is_file())
                self.assertTrue((run_dir / "voxel-test.transcript.md").is_file())
        finally:
            srv.shutdown()
            srv.server_close()


class VoxelLiveChromeWebGLTests(unittest.TestCase):
    """End-to-end live headless Chrome + Three.js WebGL z-fighting verification."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.chrome = voxel.find_chrome()
        if not cls.chrome:
            raise unittest.SkipTest("Chrome/Chromium not available")

    def _run_case(self, bug_mode: str, *, angles: int = 4) -> tuple[dict, Path]:
        td = tempfile.TemporaryDirectory(prefix=f"voxel-test-{bug_mode}-")
        self.addCleanup(td.cleanup)
        out = Path(td.name)
        scene_path = out / f"{bug_mode}.html"
        scene_path.write_text(_build_sunken_coral_metro_html(bug_mode=bug_mode), encoding="utf-8")
        res = voxel.evaluate_html_file(
            scene_path,
            scene_id="sunken-coral-metro",
            render=True,
            angles=angles,
            viewport=(480, 360),
            out_dir=out,
            stem=bug_mode,
            chrome_bin=self.chrome,
        )
        # If offline (CDN unreachable), skip cleanly rather than failing offline CI
        live = res.get("live") or {}
        if not live.get("has_harness") and any("ERR_NAME_NOT_RESOLVED" in e or "Failed to fetch" in e for e in (live.get("console_errors") or []) + (live.get("page_exceptions") or [])):
            raise unittest.SkipTest("Three.js CDN unreachable offline")
        return res, out

    def test_clean_sunken_coral_metro_passes_with_zero_zfighting(self) -> None:
        res, out = self._run_case("clean", angles=4)
        self.assertTrue(res["ok"], f"clean scene unexpectedly failed: {res['reasons']}")
        live = res["live"]
        geom = live["geometry"]
        self.assertEqual(geom["duplicate_voxels"], 0)
        self.assertEqual(geom["coplanar_zfight_pairs"], 0)
        self.assertEqual(live["max_angle_zfight_px"], 0)
        self.assertGreater(live["min_orbit_delta"], 3.0)
        self.assertGreaterEqual(live["min_unique_colors"], 16)
        self.assertTrue((out / "clean.hero.png").is_file())
        self.assertTrue((out / "clean.turntable.png").is_file())
        self.assertFalse((out / "clean.zfight-heatmap.png").is_file())

    def test_flush_yellow_safety_stripe_triggers_zfighting(self) -> None:
        res, out = self._run_case("flush-safety-stripe", angles=4)
        self.assertFalse(res["ok"])
        live = res["live"]
        geom = live["geometry"]
        self.assertGreater(geom["same_normal_coplanar_pairs"], 0)
        self.assertGreaterEqual(live["max_angle_zfight_px"], 32)
        self.assertTrue((out / "flush-safety-stripe.zfight-heatmap.png").is_file())

    def test_duplicate_overlapping_voxels_trigger_zfighting(self) -> None:
        res, out = self._run_case("duplicate-voxel", angles=4)
        self.assertFalse(res["ok"])
        live = res["live"]
        geom = live["geometry"]
        self.assertGreater(geom["duplicate_voxels"], 0)
        self.assertGreater(geom["same_normal_coplanar_pairs"], 0)
        self.assertGreaterEqual(live["max_angle_zfight_px"], 32)
        self.assertTrue((out / "duplicate-voxel.zfight-heatmap.png").is_file())

    def test_doubleside_water_wall_triggers_coplanar_zfighting(self) -> None:
        res, _ = self._run_case("doubleside-water-wall", angles=4)
        self.assertFalse(res["ok"])
        geom = res["live"]["geometry"]
        self.assertGreater(geom["doubleside_opposing_pairs"], 0)

    def test_cli_direct_html_file_audit(self) -> None:
        with tempfile.TemporaryDirectory(prefix="voxel-cli-") as td:
            p = Path(td) / "clean-metro.html"
            p.write_text(_build_sunken_coral_metro_html(bug_mode="clean"), encoding="utf-8")
            rc = cli.main(["voxel", str(p), "--scene", "sunken-coral-metro", "--angles", "4", "--out", td])
            self.assertEqual(rc, 0)
            self.assertTrue((Path(td) / "clean-metro.hero.png").is_file())
            self.assertTrue((Path(td) / "clean-metro.turntable.png").is_file())
            self.assertTrue((Path(td) / "clean-metro.voxel-audit.json").is_file())


class VoxelThinkingBudgetDefaultsTest(unittest.TestCase):
    def test_defaults_and_capability_detection(self) -> None:
        self.assertEqual(voxel.DEFAULT_THINKING_BUDGET, 24576)
        self.assertEqual(voxel.DEFAULT_THINKING_TOKENS, 65536)
        tf_info = {
            "ok": True,
            "raw": json.dumps({
                "data": [{"id": "qwen38", "capabilities": {"thinking_budget": True}}],
            }),
        }
        vllm_info = {
            "ok": True,
            "raw": json.dumps({"data": [{"id": "qwen38"}]}),
        }
        self.assertTrue(voxel._supports_thinking_budget(tf_info, "qwen38"))
        self.assertFalse(voxel._supports_thinking_budget(vllm_info, "qwen38"))
        self.assertFalse(voxel._supports_thinking_budget({}, "qwen38"))


if __name__ == "__main__":
    unittest.main()
