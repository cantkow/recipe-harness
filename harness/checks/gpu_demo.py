"""Real-time WebGL2 GPU shader & simulation benchmark suite (separate from 3D voxel checks).

Includes 5 opt-in single-file WebGL2 graphics benchmarks:
- ``black-hole-lensing``: Event Horizon (relativistic null-geodesic black hole & Doppler accretion disk)
- ``fractal-golden-cathedral``: Aurelia (infinite smooth SDF KIFS/Menger architectural fractal cathedral)
- ``gpu-curl-particles``: Aether Drift (100K GPGPU transform-feedback curl-noise morphing particle field)
- ``chrome-glass-kinetics``: Mercuria '94 (liquid-chrome metaballs & true RGB Snell chromatic dispersion glass)
- ``navier-stokes-cymatics``: Chroma Fluid (real-time GPU incompressible Navier-Stokes solver + Chladni cymatics)

Reuses the headless-Chrome WebGL2 CDP auditor, storyboard sheet renderer, and mandatory always-visible
generating-model attribution badge (``stamp_model_badge``) from ``harness.checks.voxel``.
"""

from __future__ import annotations

import json
from pathlib import Path

from ..config import Target
from . import voxel as voxel_check

DEFAULT_SCENE = "black-hole-lensing"

SCENES: dict[str, dict] = {
    "black-hole-lensing": {
        "id": "black-hole-lensing",
        "title": "Event Horizon: Relativistic Black Hole",
        "kind": "demoscene",
        "category": "Relativistic Raytracing",
        "duration": 32.0,
        "hero_time": 4.5,
        "storyboard_times": [1.5, 4.5, 8.5, 12.5, 16.5, 20.5, 24.5, 28.5],
        "storyboard_labels": ["T 02S", "T 05S", "T 09S", "T 13S", "T 17S", "T 21S", "T 25S", "T 29S"],
        "prompt": (
            'Build a complete, self-contained, single-file HTML/JavaScript real-time WebGL2 GPU demo titled '
            '"Event Horizon: Relativistic Black Hole" with ZERO external dependencies.\n\n'
            "Visual and physics requirements (feature-film Interstellar Gargantua quality, smooth real-time GLSL):\n"
            "- Render a Schwarzschild/Kerr-inspired supermassive black hole in a WebGL2 GLSL 300 es fragment shader using "
            "iterative null-geodesic gravitational ray-bending (bending light rays cleanly around the photon sphere so the "
            "far side of the accretion disk visibly warps OVER and UNDER the pitch-black event horizon shadow).\n"
            "- Render a razor-thin blazing photon ring right around the shadow edge plus a multi-layered volumetric "
            "turbulent plasma accretion disk driven by rotating 3D/polar FBM filament noise, hot inner ISCO edge, cooler "
            "outer dust lanes, and physical relativistic Doppler beaming (brighter blue-white shifted approaching side, "
            "deeper ember-crimson receding side) mapped through a realistic blackbody emission palette.\n"
            "- Render a crisp deep-space starfield, subtle Milky Way dust nebula band, and distant background galaxies "
            "physically warped into an Einstein ring as rays graze the photon sphere.\n"
            "- Post-process with multi-pass separable HDR bloom on float FBOs (with safe RGBA8 fallback), subtle "
            "anamorphic horizontal lens streak on the brightest core highlights, and ACES Filmic tone mapping so blacks "
            "stay ink-deep and highlights glow cleanly without washing out.\n"
            "- Keep the top-left corner uncluttered for the harness generating-model attribution badge.\n"
            "- Smooth cinematic orbital camera (slowly rising over the disk inclination and sweeping closer to the "
            "Doppler-boosted edge across a 32-second loop), plus interactive mouse drag orbit, scroll zoom, pause/resume "
            "(Space), and minimal corner HUD that hides immediately on setHudVisible(false).\n"
            "- Expose window.__VOXEL_HARNESS = { kind: 'demoscene', engine: 'webgl2-blackhole', canvas, gl, duration: 32.0, "
            "setTime(sec), setPaused(paused), setOrbitAngle(rad), setHudVisible(visible), setSize(w, h), getMetrics() }.\n"
            "- Output only one complete, runnable HTML document inside a single fenced ```html code block."
        ),
        "themes": {
            "geodesic_lensing": ("geodesic", "lensing", "photon", "schwarzschild", "horizon", "gravity"),
            "accretion_disk": ("accretion", "disk", "plasma", "fbm", "turbulen", "spiral"),
            "doppler_blackbody": ("doppler", "blackbody", "redshift", "beaming", "kelvin", "ember"),
            "einstein_starfield": ("star", "nebula", "milky", "einstein", "galaxy"),
            "hdr_bloom_aces": ("bloom", "aces", "tonemap", "framebuffer", "anamorphic"),
            "interactive_camera": ("orbit", "settime", "setsize", "pointerdown", "__voxel_harness"),
        },
    },
    "fractal-golden-cathedral": {
        "id": "fractal-golden-cathedral",
        "title": "Aurelia: Infinite Fractal Cathedral",
        "kind": "demoscene",
        "category": "SDF Fractal Raymarching",
        "duration": 32.0,
        "hero_time": 6.0,
        "storyboard_times": [2.0, 6.0, 10.0, 14.0, 18.0, 22.0, 26.0, 30.0],
        "storyboard_labels": ["T 02S", "T 06S", "T 10S", "T 14S", "T 18S", "T 22S", "T 26S", "T 30S"],
        "prompt": (
            'Build a complete, self-contained, single-file HTML/JavaScript real-time WebGL2 64KB-intro-style demo titled '
            '"Aurelia: Infinite Fractal Cathedral" with ZERO external dependencies.\n\n'
            "Visual and mathematical requirements (Farbrausch / Inigo Quilez cinematic architectural fractal quality):\n"
            "- Raymarch an infinitely detailed, smooth architectural fractal megastructure (KIFS / Menger-sponge + "
            "Apollonian / Mandelbox domain-folded gothic cathedral vaults, soaring columns, recursive golden filigree "
            "ribs, and monumental bridges) using sphere-tracing SDFs with crisp sub-pixel detail (zero blocky voxels).\n"
            "- Shade materials with physically-based metallic gold inlay, dark volcanic obsidian marble, and brushed "
            "titanium driven by fractal orbit-trap coloring, analytical multi-step SDF ambient occlusion, soft penumbra "
            "shadows, and crisp Fresnel specular reflections.\n"
            "- Add dramatic volumetric god-ray sunbeams / light shafts slicing through dusty cathedral atmospheric haze "
            "plus glowing recessed warm-amber and ice-cyan ceremonial energy channels.\n"
            "- Post-process with multi-pass separable HDR bloom and ACES Filmic tone mapping with deep sculptural contrast.\n"
            "- Keep the top-left corner uncluttered for the harness generating-model attribution badge.\n"
            "- Smooth collision-free zero-G camera gliding continuously along a curved cathedral nave path (with gentle "
            "banking turns across a 32-second loop), interactive mouse look/orbit override, scroll zoom, Space to pause, "
            "and minimal HUD hidden immediately on setHudVisible(false).\n"
            "- Expose window.__VOXEL_HARNESS = { kind: 'demoscene', engine: 'webgl2-fractal', canvas, gl, duration: 32.0, "
            "setTime(sec), setPaused(paused), setOrbitAngle(rad), setHudVisible(visible), setSize(w, h), getMetrics() }.\n"
            "- Output only one complete, runnable HTML document inside a single fenced ```html code block."
        ),
        "themes": {
            "fractal_sdf": ("menger", "mandelbox", "kifs", "apollonian", "fold", "orbittrap", "trap"),
            "pbr_gold_obsidian": ("gold", "obsidian", "fresnel", "specular", "metallic", "marble"),
            "soft_shadows_ao": ("ao", "occlusion", "shadow", "penumbra", "normal"),
            "volumetric_godrays": ("volumetric", "godray", "shaft", "fog", "haze", "scatter"),
            "hdr_bloom_aces": ("bloom", "aces", "framebuffer", "blur"),
            "camera_choreography": ("settime", "setsize", "orbit", "pointerdown", "__voxel_harness"),
        },
    },
    "gpu-curl-particles": {
        "id": "gpu-curl-particles",
        "title": "Aether Drift: 100K GPU Curl-Noise Particles",
        "kind": "demoscene",
        "category": "GPGPU Particle Simulation",
        "duration": 32.0,
        "hero_time": 21.5,
        "storyboard_times": [2.0, 6.0, 10.0, 14.0, 18.0, 21.5, 26.0, 30.0],
        "storyboard_labels": ["T 02S", "T 06S", "T 10S", "T 14S", "T 18S", "T 22S", "T 26S", "T 30S"],
        "prompt": (
            'Build a complete, self-contained, single-file HTML/JavaScript real-time WebGL2 GPGPU demo titled '
            '"Aether Drift: 100K GPU Curl-Noise Particles" with ZERO external dependencies.\n\n'
            "Visual and GPGPU simulation requirements (Fairlight + CNCD / Mercury silky luminous particle sculpture):\n"
            "- Simulate 80,000 to 131,072 particles directly on the GPU (via WebGL2 Transform Feedback OR ping-pong float "
            "position/velocity FBO textures) at 60 FPS, driven by smooth 3D divergence-free curl-noise turbulence blended "
            "with mathematical attractors.\n"
            "- Smoothly morph the particle swarm across a 32-second choreography between 4 iconic organic forms: "
            "(1) a sweeping luminous spiral galaxy disk, (2) a twisting 3D trefoil torus-knot silk nebula, "
            "(3) a pulsating bioluminescent deep-sea jellyfish dome with trailing curl tendrils, and "
            "(4) a swirling Thomas/Lorenz strange-attractor vortex.\n"
            "- Render particles with soft glowing point sprites / stretched velocity ribbons, velocity-and-energy-mapped "
            "iridescent sapphire/cyan/magenta/warm-gold HDR colors, subtle reflective dark obsidian floor plane beneath "
            "the swarm, persistent silky fade-trail accumulation or multi-pass HDR bloom, and ACES Filmic tone mapping.\n"
            "- Keep the top-left corner uncluttered for the harness generating-model attribution badge.\n"
            "- Support interactive mouse 3D gravity/vortex well (pointer drags pull and swirl particles live), scroll zoom, "
            "form jump keys (1-4), Space to pause, and deterministic fast-forward warm-up inside setTime(sec) so any "
            "timestamp renders a rich, fully evolved formation immediately.\n"
            "- Expose window.__VOXEL_HARNESS = { kind: 'demoscene', engine: 'webgl2-gpgpu-particles', canvas, gl, "
            "duration: 32.0, setTime(sec), setPaused(paused), setOrbitAngle(rad), setHudVisible(visible), setSize(w, h), "
            "getMetrics() }.\n"
            "- Output only one complete, runnable HTML document inside a single fenced ```html code block."
        ),
        "themes": {
            "gpgpu_sim": ("transformfeedback", "begintransformfeedback", "ping", "velocity", "particles", "100000", "65536", "98304", "131072"),
            "curl_noise_attractor": ("curl", "attractor", "lorenz", "thomas", "vortex", "turbulen"),
            "morph_formations": ("galaxy", "torus", "jellyfish", "nebula", "morph", "knot"),
            "trails_and_bloom": ("bloom", "trail", "additive", "aces", "blendfunc"),
            "interactive_gravity": ("pointermove", "pointerdown", "gravity", "orbit"),
            "harness_contract": ("settime", "setsize", "sethudvisible", "__voxel_harness"),
        },
    },
    "chrome-glass-kinetics": {
        "id": "chrome-glass-kinetics",
        "title": "Mercuria '94: Liquid Chrome & Prismatic Glass",
        "kind": "demoscene",
        "category": "PBR Raytraced Reflections & Dispersion",
        "duration": 32.0,
        "hero_time": 6.5,
        "storyboard_times": [2.0, 6.5, 10.5, 14.5, 18.5, 22.5, 26.5, 30.0],
        "storyboard_labels": ["T 02S", "T 07S", "T 11S", "T 15S", "T 19S", "T 23S", "T 27S", "T 30S"],
        "prompt": (
            'Build a complete, self-contained, single-file HTML/JavaScript real-time WebGL2 raytracing demo titled '
            '"Mercuria \'94: Liquid Chrome & Prismatic Glass" with ZERO external dependencies.\n\n'
            "Visual and optical physics requirements (90s Amiga/SGI chrome & glass demoscene reimagined in modern PBR):\n"
            "- Raymarch a sleek dark twilight architectural studio / reflective water basin whose centerpiece combines "
            "(1) a smoothly morphing cluster of T2-style liquid-mercury chrome metaballs merging and pulling apart in "
            "zero-G via smooth-minimum SDFs, and (2) a suspended rotating faceted crystal prism / refractive glass torus "
            "exhibiting genuine RGB chromatic dispersion (separate refracted red, green, and blue Snell rays with "
            "distinct indices of refraction producing vivid prismatic rainbow edges and internal reflections).\n"
            "- Render a glossy dark architectural obsidian-and-silver checkered/grooved studio mirror floor with subtle "
            "animated concentric water ripples, crisp multi-bounce reflections of the floating sculpture and studio "
            "softbox light panels, and shimmering projected rainbow caustic light patterns dancing across the basin.\n"
            "- Light the scene with realistic studio softbox area-light panels (warm amber-gold + cool electric-cyan + "
            "subtle magenta rim strip) so every curved chrome surface carries razor-sharp studio reflection bands.\n"
            "- Post-process with crisp HDR bloom and ACES Filmic tone mapping.\n"
            "- Keep the top-left corner uncluttered for the harness generating-model attribution badge.\n"
            "- Smooth orbiting studio showcase camera across a 32-second loop, interactive drag orbit + scroll zoom, "
            "Space to pause, and minimal HUD hidden immediately on setHudVisible(false).\n"
            "- Expose window.__VOXEL_HARNESS = { kind: 'demoscene', engine: 'webgl2-chrome-glass', canvas, gl, "
            "duration: 32.0, setTime(sec), setPaused(paused), setOrbitAngle(rad), setHudVisible(visible), setSize(w, h), "
            "getMetrics() }.\n"
            "- Output only one complete, runnable HTML document inside a single fenced ```html code block."
        ),
        "themes": {
            "liquid_chrome": ("metaball", "smin", "chrome", "mercury", "reflect", "fresnel"),
            "chromatic_dispersion": ("refract", "dispersion", "ior", "snell", "prism", "glass"),
            "floor_caustics": ("caustic", "ripple", "checker", "mirror", "water", "obsidian"),
            "studio_softbox": ("softbox", "env", "specular", "studio", "rim"),
            "hdr_bloom_aces": ("bloom", "aces", "framebuffer", "tonemap"),
            "harness_contract": ("settime", "setsize", "sethudvisible", "__voxel_harness"),
        },
    },
    "navier-stokes-cymatics": {
        "id": "navier-stokes-cymatics",
        "title": "Chroma Fluid: GPU Navier-Stokes & Cymatics",
        "kind": "demoscene",
        "category": "GPU PDE Fluid Dynamics",
        "duration": 32.0,
        "hero_time": 8.0,
        "storyboard_times": [2.0, 6.0, 10.0, 14.0, 18.0, 22.0, 26.0, 30.0],
        "storyboard_labels": ["T 02S", "T 06S", "T 10S", "T 14S", "T 18S", "T 22S", "T 26S", "T 30S"],
        "prompt": (
            'Build a complete, self-contained, single-file HTML/JavaScript real-time WebGL2 GPU fluid simulation titled '
            '"Chroma Fluid: GPU Navier-Stokes & Cymatics" with ZERO external dependencies.\n\n'
            "Visual and fluid-solver requirements (60 FPS multi-pass Eulerian Navier-Stokes + 3D liquid metallic sheen):\n"
            "- Implement a real multi-pass GPU 2D incompressible Navier-Stokes fluid solver on ping-pong float FBOs "
            "(with safe half-float/RGBA8 fallback): semi-Lagrangian velocity & dye advection, curl calculation + "
            "vorticity confinement for crisp swirling Karman eddies, divergence pass, 20+ iteration Jacobi pressure "
            "projection solver, and pressure-gradient subtraction.\n"
            "- Continuously drive the fluid with choreographed harmonic multi-jet swirl emitters AND standing acoustic "
            "Chladni / cymatic nodal force fields (smoothly shifting harmonic modes (m, n) across the 32-second loop so "
            "the liquid organically weaves intricate symmetric interference mandalas and turbulent iridescent plumes).\n"
            "- Shade the final display pass as a lush 3D normal-mapped glossy metallic liquid surface: compute surface "
            "height normals from dye density gradients, apply crisp studio specular reflections, iridescent "
            "thin-film oil-slick / bioluminescent color grading, selective HDR bloom, and ACES Filmic tone mapping.\n"
            "- Keep the top-left corner uncluttered for the harness generating-model attribution badge.\n"
            "- Support live interactive mouse/pointer fluid splashing (dragging injects velocity vortices and glowing dye "
            "plumes immediately), Space to pause, C to burst a cymatic shockwave, and deterministic warm-up simulation "
            "stepping inside setTime(sec) so any timestamp immediately renders rich, swirling turbulent ink & cymatics.\n"
            "- Expose window.__VOXEL_HARNESS = { kind: 'demoscene', engine: 'webgl2-navier-stokes', canvas, gl, "
            "duration: 32.0, setTime(sec), setPaused(paused), setOrbitAngle(rad), setHudVisible(visible), setSize(w, h), "
            "getMetrics() }.\n"
            "- Output only one complete, runnable HTML document inside a single fenced ```html code block."
        ),
        "themes": {
            "navier_stokes_pde": ("advect", "divergence", "pressure", "jacobi", "gradient", "velocity"),
            "vorticity_curl": ("vorticity", "curl", "swirl", "eddy", "splat"),
            "cymatics_chladni": ("cymatic", "chladni", "harmonic", "standing", "nodal", "mode"),
            "normal_metallic_sheen": ("specular", "normal", "iridescen", "sheen", "metallic", "fresnel"),
            "hdr_bloom_aces": ("bloom", "aces", "framebuffer", "tonemap"),
            "interactive_harness": ("pointermove", "settime", "setsize", "sethudvisible", "__voxel_harness"),
        },
    },
}


def get_scene(scene_id: str) -> dict:
    if scene_id not in SCENES:
        raise KeyError(f"unknown gpu-demo scene {scene_id!r}; known: {', '.join(SCENES)}")
    return SCENES[scene_id]


def evaluate_html_file(
    html_path: Path,
    *,
    scene_id: str = DEFAULT_SCENE,
    render: bool = True,
    angles: int = voxel_check.DEFAULT_ANGLES,
    viewport: tuple[int, int] = voxel_check.DEFAULT_VIEWPORT,
    load_timeout: float = 18.0,
    out_dir: Path | None = None,
    stem: str | None = None,
    chrome_bin: str | None = None,
) -> dict:
    """Audit a single-file WebGL2 GPU demo HTML against SCENES[scene_id]."""
    scene = get_scene(scene_id)
    res = voxel_check.evaluate_html_file(
        html_path,
        scene_id=scene_id,
        scene_spec=scene,
        render=render,
        angles=angles,
        viewport=viewport,
        load_timeout=load_timeout,
        out_dir=out_dir,
        stem=stem,
        chrome_bin=chrome_bin,
    )
    res["suite"] = "gpu-demo"
    res["category"] = scene.get("category")
    return res


def run(target: Target, spec: dict, run_dir: Path, name: str) -> dict:
    """Run one GPU demo benchmark against an OpenAI-compatible target."""
    scene_id = str(spec.get("scene", DEFAULT_SCENE))
    scene = get_scene(scene_id)
    res = voxel_check.run(target, spec, run_dir, name, scene_catalog=SCENES)
    m = res.get("metrics") or {}
    m["suite"] = "gpu-demo"
    m["category"] = scene.get("category")
    # Re-write summary prefix cleanly as gpu-demo rather than voxel
    if isinstance(res.get("summary"), str) and " voxel '" in res["summary"]:
        res["summary"] = res["summary"].replace(" voxel '", " gpu-demo '", 1)
    # Persist updated summary in the check JSON artifact
    jpath = run_dir / f"{name}.json"
    if jpath.is_file():
        try:
            payload = json.loads(jpath.read_text(encoding="utf-8"))
            payload["suite"] = "gpu-demo"
            payload["category"] = scene.get("category")
            payload["summary"] = res["summary"]
            jpath.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
        except Exception:  # noqa: BLE001
            pass
    return res
