"""Creative 3D voxel scene qualifier and automated texture/surface z-fighting detector.

Default qualifier scene: ``terraced-aqueduct-glasshouse`` ("The Terraced Aqueduct & Botanical Glasshouse"),
a 32 x 24 x 32 voxel diorama with layered geological cutaway strata, a two-tier stone aqueduct and canal lock,
a turning brass-and-timber waterwheel, a ribbed verdigris-copper botanical glasshouse with recessed tinted
glass and an inlaid terracotta-and-cream mosaic floor, and an arched lower cobblestone footbridge. Also
supports ``sunken-coral-metro`` ("The Sunken Coral Metro Station").

Verification runs in three layers (Python 3.11+ standard library only, with optional Pillow/numpy
acceleration when installed and local headless Chrome/Chromium CDP when available):

1. Static HTML/JS & contract check: valid self-contained HTML5, Three.js/WebGL setup, procedural
   pixel-art canvas textures, slow 3D rotation, depth-buffer frustum sanity, thematic coverage,
   repetition-loop guard, and ``<think>`` leak guard.
2. Scene-graph geometry audit (via headless Chrome CDP): inspects live ``THREE.Scene`` meshes and
   ``InstancedMesh`` objects in world space for duplicate/overlapping voxel cells, same-normal
   coplanar faces lacking ``polygonOffset``, opposing-normal coplanar ``DoubleSide`` faces, and
   depth-crushing camera frustums (``near < 0.05`` or ``far / near > 5000``).
3. Frozen-frame z-fighting perturbation sweep across a slow 360-degree orbital rotation: at each
   turntable angle, captures Frame A normally and Frame B with ``camera.near *= 1.004`` plus
   reversed opaque draw/instance order (leaving screen-space ``(x, y)`` projection bit-for-bit
   identical and valid alpha blending untouched). Connected patches of changed pixels catch both
   exact vertex-aligned overlaps and precision/decal z-fighting with near-zero false positives,
   emitting a 1200x750 hero screenshot PNG for the recipe page, a 4x2 turntable contact sheet PNG,
   and a side-by-side z-fighting heatmap PNG when needed.
"""

from __future__ import annotations

import base64
import html as html_lib
import json
import math
import os
import re
import shutil
import socket
import struct
import subprocess
import tempfile
import time
import urllib.request
import webbrowser
import zlib
from collections import deque
from pathlib import Path

from .. import api
from ..config import Target
from ..log import log
from . import asm as asm_check, logic as logic_check

DEFAULT_SCENE = "terraced-aqueduct-glasshouse"
DEFAULT_DIRECT_TOKENS = 32768
DEFAULT_THINKING_TOKENS = 65536  # bounded thinking total output when thinking_budget is enforced (32K thinking + 32K HTML headroom)
DEFAULT_UNCAPPED_THINKING_TOKENS = 131072  # fallback total output when the server cannot enforce thinking_budget
DEFAULT_THINKING_BUDGET = 32768  # reasoning-only cap sent when endpoint advertises capabilities.thinking_budget
DEFAULT_REASONING_EFFORT = "auto"  # resolves to medium if supported, else high (budgeted) / low (uncapped); none in direct mode
DEFAULT_MAX_REPAIRS = 2  # bounded render-only repair turns when a scene fails to finish or throws in Chrome
DEFAULT_REPAIR_THINKING_BUDGET = 8192
DEFAULT_REPAIR_MAX_TOKENS = 32768
DEFAULT_LOAD_TIMEOUT = 30.0
VOXEL_PROMPT_HEADROOM = 4096
VOXEL_HTML_HEADROOM = 24576  # minimum post-thinking tokens kept available for the complete HTML/JS document
GLSL_ES300_HYGIENE_RULE = (
    "- Follow strict WebGL2 GLSL ES 3.00 syntax: never use GLSL ES 3.00 reserved keywords as variable, "
    "parameter, or function names (including half, fixed, sample, filter, input, output, active, common, "
    "partition, patch, resource, superp, sizeof, cast, namespace, using), and declare explicit "
    "layout(location = N) qualifiers on every fragment shader out variable when using multiple render targets.\n"
)
DEFAULT_VIEWPORT = (640, 480)
DEFAULT_HERO_VIEWPORT = (1200, 750)
DEFAULT_ANGLES = 8
DEFAULT_DELTA_THRESHOLD = 14
DEFAULT_MIN_PATCH_PX = 8
DEFAULT_MAX_ZFIGHT_PX = 32
DEFAULT_MAX_DUPLICATE_VOXELS = 0
DEFAULT_MAX_COPLANAR_PAIRS = 0

SCENES: dict[str, dict] = {
    "second-voxelity-94": {
        "id": "second-voxelity-94",
        "title": "Second Voxelity '94 (90s Voxel Demoscene)",
        "kind": "demoscene",
        "category": "90s 3D DDA Voxel Demoscene",
        "duration": 60.0,
        "hero_time": 49.8,
        "storyboard_times": [3.2, 10.8, 18.8, 25.8, 33.6, 41.2, 49.8, 56.2],
        "storyboard_labels": ["ACT 1 03S", "ACT 1 11S", "ACT 2 19S", "ACT 2 26S", "ACT 3 34S", "ACT 3 41S", "ACT 4 50S", "ACT 4 56S"],
        "prompt": (
            'Build a complete, self-contained, single-file HTML/JavaScript real-time 3D voxel demoscene production titled '
            '"Second Voxelity \'94" - a tribute to 1990s PC/Amiga coder demos (Future Crew\'s Second Reality, '
            "Comanche's Voxel Space, Triton's Crystal Dream II, and Farbrausch 64KB intros) rendered live in WebGL2 with "
            "beat-synced procedural Web Audio tracker music.\n\n"
            "Architecture, visual density, and zero-dependency rules:\n"
            "- Prefer ZERO external CDN dependencies (pure WebGL2 GLSL 300 es + Web Audio API in one self-contained HTML "
            "file so it loads instantly offline like a true 64KB intro), OR optionally Three.js r170 via CDN importmap with "
            "custom GLSL shaders and EffectComposer bloom.\n"
            "- Deliver high-density micro-voxel fidelity using EITHER: "
            "(A) a pure GPU WebGL2 Amanatides & Woo 3D DDA voxel raytracing shader with analytical 4-neighbor MagicaVoxel-style "
            "voxel corner ambient occlusion, raytraced voxel shadows, raytraced secondary reflections on glossy mirror/water "
            "surfaces, procedural 8x8 pixel-art surface detail, and multi-pass separable HDR bloom + ACES filmic tone mapping; OR "
            "(B) face-culled/greedy-meshed micro-voxel chunks (>= 64x48x64) with baked vertex corner AO, planar reflections, "
            "and UnrealBloomPass.\n"
            + GLSL_ES300_HYGIENE_RULE
            + "- Keep the top-left corner uncluttered for the harness generating-model attribution badge.\n"
            "- Include a toggleable 1994 CRT display pass plus a sleek non-intrusive retro demoscene HUD (current Act title, "
            "128 BPM, timer, FPS, 8-bar spectrum visualizer, Act 1-4 buttons, Audio toggle, CRT toggle, Pause, Reset Cam) "
            "that hides immediately when setHudVisible(false) is called.\n\n"
            "Required 4-Act synchronized 60-second demo choreography (15 seconds per act, seamless looping with beat-synced "
            "transition flashes, plus interactive mouse drag/zoom free-cam offset):\n"
            "- ACT I (0..15s) 'VOXEL SPACE OVERDRIVE' (Comanche '92 Cyber-Canyon): Supersonic low-altitude banking flight through "
            "an infinite procedural stratified voxel canyon with a reflective turquoise-cyan plasma river, glowing magma veins, "
            "colossal arched neon-trimmed titanium viaducts, cliff-rim brutalist voxel monolith towers, floating signal obelisks, "
            "sweeping volumetric searchlight beams, and classic Amiga raster copperbars pulsing in the twilight sky.\n"
            "- ACT II (15..30s) 'THE PLASMA WORMHOLE' (Infinite Voxel Tunnel + Vector Bobs): High-speed corkscrew plunge down an "
            "infinite twisting octagonal/cylindrical 3D voxel tunnel whose wall tiles dynamically protrude and retract in 3D via "
            "sinusoidal plasma interference, framed by ribbed titanium bulkhead rings and a spiraling ribbon of 12+ luminous 3D "
            "vector-bobs casting dynamic RGB point lights onto the tunnel walls.\n"
            "- ACT III (30..45s) 'GLENZ MONOLITH & MIRROR HALL' (Second Reality Tribute): Sweeping low-angle orbit inside a dark "
            "cyber-gothic voxel cathedral with fluted neon-lit columns, vaulted skylight shafts, and a wet obsidian-and-silver "
            "checkerboard mirror floor with real-time reflections. Suspended at center stage is a morphing 3D voxel sculpture "
            "dissolving and re-crystallizing on the beat between a twisted 3D voxel torus knot, a faceted hollow iridescent "
            "'Glenz' crystal with reactor core, and a pulsing 3D voxel metaball plasma swarm inside counter-rotating gyro-rings.\n"
            "- ACT IV (45..60s) 'COPPERBAR FINALE & 3D VOXEL SINE-SCROLLER': Panoramic twilight ocean vista with a reflective "
            "mirror sea, blazing Amiga rainbow copperbars + retro striped synthwave horizon sun, distant jagged voxel mountain "
            "islands and a stepped cyber-ziggurat citadel with twin sky beams, and a prominent foreground 3D extruded voxel "
            "bitmap sine-wave scrolltext spelling a 90s greetz message starting with \"VOXELITY '94\".\n\n"
            "Procedural 128 BPM 90s Web Audio tracker synth & deterministic harness contract:\n"
            "- Synthesize a live 128 BPM Amiga/ScreamTracker-style chiptune soundtrack in pure Web Audio API (kick, noise snare/"
            "hi-hats, resonant acid saw bassline, fast 16th-note chiptune chord arpeggios, and detuned lead melody) toggled via "
            "button or 'M', with beat/kick envelopes computed analytically from t so visual pulses remain 100% deterministic.\n"
            "- Expose window.__VOXEL_HARNESS = { kind: 'demoscene', canvas, gl, duration: 60.0, acts, setTime(sec), setAct(idx), "
            "setPaused(paused), setOrbitAngle(rad), setHudVisible(visible), setSize(w, h), getMetrics() }.\n"
            "- Output only one complete, runnable HTML document inside a single fenced ```html code block."
        ),
        "themes": {
            "voxel_dda_or_ao": ("dda", "raymarch", "voxelao", "ambient occlusion", "instancedmesh", "greedy"),
            "voxel_space_canyon": ("canyon", "viaduct", "copperbar", "copper", "horizon"),
            "plasma_wormhole": ("tunnel", "wormhole", "plasma", "vectorbob", "vector-bob", "bob"),
            "glenz_mirror_hall": ("glenz", "checker", "torus", "metaball", "mirror", "reflect"),
            "sine_scroller": ("scroller", "scroll", "glyph", "bitmap", "greetz", "sine"),
            "bloom_and_synth": ("bloom", "audiocontext", "oscillator", "synth", "crt", "aces"),
        },
    },
    "terraced-aqueduct-glasshouse": {
        "id": "terraced-aqueduct-glasshouse",
        "title": "The Terraced Aqueduct & Botanical Glasshouse",
        "prompt": (
            'Build a complete, self-contained single-file HTML/JavaScript 3D voxel art diorama using Three.js titled '
            '"The Terraced Aqueduct & Botanical Glasshouse".\n\n'
            "Voxel grid, scale, and art style (strictly required for cross-model consistency):\n"
            "- Build on a discrete MagicaVoxel-style 32 x 24 x 32 integer unit voxel grid centered at "
            "x in [-16, 15], z in [-16, 15], y in [0, 23], resting on a slim dark bevelled display plinth at y = -1.\n"
            "- Fill the full 32 x 32 diorama footprint densely with terraced architecture, masonry, plazas, canals, "
            "and foliage (avoid leaving large bare flat grass sheets). Construct terrain, strata, walls, bridges, "
            "water, plants, and props from blocky 1x1x1 unit voxels (with small quantized voxel sub-blocks only for "
            "fine details like railings, bollards, lanterns, plaques, and rotating wheel paddles). Do NOT use smooth "
            "spheres, cylinders, or organic curves.\n"
            "- Zero duplicate voxels and zero z-fighting (STRICTLY AUDITED - automatic FAIL if violated): "
            "(1) Route EVERY integer 1x1x1 voxel through a single occupancy Map keyed by 'x,y,z' (setVoxel(x, y, z, matKey)) "
            "before emitting THREE.InstancedMesh batches so ZERO integer cells ever contain duplicate or overlapping cubes. "
            "In setVoxel, overwrite or skip duplicate keys and ignore out-of-bounds coordinates (never throw an exception on duplicates or bounds). "
            "(2) Never place any sub-voxel plaque, sign, glass pane, stair trim, bridge runner, or frame with a face "
            "coplanar (dist < 0.02) to any adjacent voxel or box face: either replace the underlying integer voxel in the "
            "Map instead of overlaying a slab, or offset thin decorative boxes by at least 0.06 units away from the "
            "backing surface. "
            "(3) Inset any continuous translucent water box by 0.06 units horizontally from every surrounding wall and "
            "keep its top/bottom strictly between integer Y planes (e.g. +0.08 / -0.08) so water faces never touch "
            "masonry faces. "
            "(4) Use THREE.FrontSide (never THREE.DoubleSide) on all box geometry, keep camera near=0.5 and far=220 "
            "for full depth-buffer precision, and include a lightweight geometry self-check in your builder that skips "
            "(returns early) or shifts any non-unit box that intersects an occupied voxel or sits coplanar with another face "
            "(never throw a fatal exception from a geometry check).\n\n"
            "Spatial layout and required scene elements:\n"
            "- Geological cutaway base (y = 0..5, full 32 x 32 footprint): Visible layered strata along all four outer "
            "cutaway walls: dark basalt bedrock (y = 0..2), warm stratified sandstone (y = 3..4), and mossy cobble "
            "plaza with grassy outer border strips (y = 5).\n"
            "- Upper stone terrace & retaining wall (back half z = -15..-2, y = 6..11): Masonry stone retaining wall "
            "facing +Z with 3 recessed arched niches holding hanging framed guild plaques, a stepped stone staircase "
            "on the right (x = 9..13) climbing from the lower plaza to the upper terrace, and brass/timber terrace "
            "railings with potted plants.\n"
            "- Two-tier stone aqueduct, sluice gate & cascade (back-left x = -13..-3): Upper stone reservoir "
            "(y = 12..14) feeding through a framed timber sluice gate down a stepped voxel waterfall into a recessed "
            "lower canal basin (z = 2..12) with translucent rippled water and a downstream timber canal lock gate.\n"
            "- Turning brass-and-timber waterwheel (beside the waterfall, x approx. -9): Slowly rotating wooden spokes, "
            "brass hub, and voxel paddles positioned with clean clearance so it never clips or scrapes adjacent stone.\n"
            "- Botanical glasshouse (back-right upper terrace x = 0..13, z = -13..-3): Stepped vaulted ribs of "
            "verdigris-copper framing, recessed translucent tinted glass panes, an inlaid checkered terracotta-and-cream "
            "mosaic floor clearly visible inside, miniature voxel ferns and citrus trees, and warm glowing lanterns.\n"
            "- Arched lower footbridge & plaza details: A stepped cobblestone footbridge spanning the lower canal "
            "(x = -2..4, z = 4..10) with an inlaid terracotta-and-cream tile runner, brass bollards, bridge lanterns, "
            "a timber bench/crates on the plaza, and subtle drifting voxel mist/fireflies.\n\n"
            "Lighting, camera, and technical requirements:\n"
            "- Load Three.js via this ES module importmap:\n"
            '  <script type="importmap">{"imports":{"three":"https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.js",'
            '"three/addons/":"https://cdn.jsdelivr.net/npm/three@0.170.0/examples/jsm/"}}</script>\n'
            "- Generate crisp 16x16 procedural pixel-art canvas textures (THREE.NearestFilter, THREE.SRGBColorSpace) "
            "for weathered stone brick, mossy cobble, basalt, sandstone strata, wood grain, riveted verdigris copper, "
            "terracotta mosaic, and rippled water.\n"
            "- Background & lighting: Use a rich twilight dusk gradient sky (not flat #000000), warm golden-hour "
            "directional sunlight casting crisp PCFSoftShadowMap shadows, cool twilight hemisphere/ambient fill so "
            "dark masonry stays readable from all 360 degrees, and warm point lights inside the glasshouse and "
            "bridge lanterns.\n"
            "- Camera & framing: Use PerspectiveCamera(36, window.innerWidth / window.innerHeight, 0.5, 220) orbiting "
            "at radius ~44 and elevation y ~26 looking at the diorama center (0, 6.5, 0) so the cutaway fills ~75% "
            "of the viewport cleanly at all angles. Slowly orbit 360 degrees (~28 seconds per revolution) with "
            "interactive OrbitControls drag/zoom enabled and only a minimal corner title caption.\n"
            "- Expose window.__VOXEL_HARNESS = { scene, camera, renderer, controls, setOrbitAngle(rad), "
            "setPaused(paused) } where setOrbitAngle(rad) immediately positions the camera at azimuth rad looking at "
            "the diorama center, updates controls, and calls renderer.render(scene, camera), and setPaused(true) "
            "freezes all animations.\n"
            "- Output only one complete, runnable HTML document inside a single fenced ```html code block."
        ),
        "themes": {
            "geological_cutaway": ("basalt", "sandstone", "topsoil", "strata", "cutaway"),
            "aqueduct_lock": ("aqueduct", "sluice", "canal", "reservoir", "waterfall", "lock"),
            "waterwheel": ("waterwheel", "wheel", "paddle", "brass"),
            "botanical_glasshouse": ("glasshouse", "verdigris", "copper", "terracotta", "mosaic", "fern", "citrus"),
            "footbridge_details": ("footbridge", "bridge", "bollard", "plaque", "firefl", "mist"),
            "golden_lighting": ("golden", "twilight", "lantern", "shadow", "pointlight"),
        },
    },
    "sunken-coral-metro": {
        "id": "sunken-coral-metro",
        "title": "The Sunken Coral Metro Station",
        "prompt": (
            'Build a complete, self-contained single-file HTML/JavaScript 3D voxel art diorama using Three.js titled '
            '"The Sunken Coral Metro Station" (high-contrast sci-fi/retro).\n\n'
            "Voxel grid, scale, and art style (strictly required for cross-model consistency):\n"
            "- Construct the entire scene strictly as a MagicaVoxel-style discrete 3D voxel diorama on a "
            "32 x 24 x 32 integer unit voxel grid centered at x in [-16, 15], z in [-16, 15], y in [0, 23], "
            "resting on a dark bevelled display plinth at y = -1 with a subtle glowing cyan rim accent.\n"
            "- Build EVERY element (architecture, terrain, water, tunnel arches, tram car, coral, kelp, lanterns, "
            "signage, benches, and bubbles) from crisp, blocky 1x1x1 unit voxel cubes (or small quantized voxel "
            "sub-blocks for thin rails, signage, bollards, and roof pantograph) textured with 16x16 procedural "
            "pixel-art canvas textures (THREE.NearestFilter, THREE.SRGBColorSpace). Do NOT use smooth spheres, "
            "cylinders, organic curves, or giant flat plane sheets in place of voxel blocks.\n"
            "- Zero duplicate voxels and zero z-fighting (STRICTLY AUDITED - automatic FAIL if violated): "
            "(1) Route EVERY integer 1x1x1 voxel through a single occupancy Map keyed by 'x,y,z' (setVoxel(x, y, z, matKey)) "
            "before emitting THREE.InstancedMesh batches so ZERO integer cells ever contain duplicate or overlapping cubes. "
            "In setVoxel, overwrite or skip duplicate keys and ignore out-of-bounds coordinates (never throw an exception on duplicates or bounds). "
            "(2) Never place any neon sign, route plaque, glass pane, steel rail, safety stripe, or trim box with a face "
            "coplanar (dist < 0.02) to any wall, floor, or tram face: either replace the integer voxel in the Map instead "
            "of overlaying a slab, or offset thin panels/rails cleanly by at least 0.06 units away from the backing "
            "surface. "
            "(3) Inset any continuous translucent water box by 0.06 units horizontally from every surrounding trench wall "
            "and keep its top/bottom strictly between integer Y planes (e.g. +0.08 / -0.08) so water faces never touch "
            "concrete or tram faces. "
            "(4) Use THREE.FrontSide (never THREE.DoubleSide) on all box geometry, keep camera near=0.5 and far=220 "
            "for full depth-buffer precision, and include a lightweight geometry self-check in your builder that skips "
            "(returns early) or shifts any non-unit box that intersects an occupied voxel or sits coplanar with another face "
            "(never throw a fatal exception from a geometry check).\n\n"
            "Spatial layout and required scene elements:\n"
            "- Cutaway seabed plinth (y = 0..4, full 32 x 32 footprint): Visible layered strata along all four outer "
            "cutaway walls: dark bedrock (y = 0..1), wet concrete/stone masonry (y = 2..3), and sandy seabed rim "
            "(y = 4).\n"
            "- Half-submerged tiled subway platform & back wall (back half z = -15..-2, platform deck y = 6): "
            "Blocky checkered ceramic floor tile voxels (dark teal and cream) bordered along the entire platform "
            "drop-off edge (z = -2) by high-contrast painted black-and-yellow diagonal safety-stripe voxels. Along "
            "z = -15 (y = 6..16), build a tiled voxel station back wall divided into 4 structural bays by stepped "
            "dark riveted-steel pilasters and overhead lintels, furnished with hanging warm voxel platform lanterns, "
            "brass bollards, and a timber station bench.\n"
            "- Flickering retro neon wall signs: Mount 4 readable crisp pixel-art glowing neon metro signs (such as "
            "'METRO 04', 'CORAL BAY', 'TIDE LINE', 'SUB-04') plus small subway route map plaques cleanly offset on "
            "the 4 tiled station wall bays (never clipped into or coplanar with the wall).\n"
            "- Flooded turquoise tidepool track trench (front half z = -1..13, seabed floor y = 3, water level y = 5): "
            "Carved voxel concrete channel with recessed twin steel rail tracks running along the x axis, translucent "
            "turquoise water allowing underwater rails and coral to show through, glowing branching voxel coral "
            "clusters (coral-pink, orange, violet, mint), vertical stacked voxel kelp stalks, and rising tiny voxel "
            "cube bubbles.\n"
            "- Recessed underwater ribbed voxel glass tunnel (right end x = 8..15, z = -1..13): 3 to 4 stepped arch "
            "ribs of dark riveted-steel voxels spanning over the flooded track trench framing recessed translucent "
            "cyan voxel glass panes so the tunnel arches and submerged tracks stay clearly visible.\n"
            "- Lantern-lit vintage voxel tram car (centered in the flooded trench x = -8..6, z = 1..8): Resting "
            "half-submerged on the rails beside the platform, built from weathered crimson-red lower hull voxels, "
            "cream window framing with translucent voxel windows revealing warm amber glowing interior cabin "
            "lanterns and seats, dark steel bogies, and a dark teal/steel roof with voxel vents and a brass roof "
            "pantograph.\n\n"
            "Lighting, camera, and technical requirements:\n"
            "- High-contrast retro sci-fi twilight lighting: Use a deep midnight-to-indigo gradient sky (not flat "
            "#000000), cool bioluminescent turquoise underwater fill, warm amber point lights inside the tram cabin "
            "and platform lanterns, emissive flickering neon signs, hemisphere fill so dark steel ribs and tram roof "
            "details remain readable from all 360 degrees, and directional rim sunlight casting crisp "
            "PCFSoftShadowMap shadows.\n"
            "- Load Three.js via this ES module importmap:\n"
            '  <script type="importmap">{"imports":{"three":"https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.js",'
            '"three/addons/":"https://cdn.jsdelivr.net/npm/three@0.170.0/examples/jsm/"}}</script>\n'
            "- Camera & framing: Use PerspectiveCamera(36, window.innerWidth / window.innerHeight, 0.5, 220) orbiting "
            "at radius ~44 and elevation y ~26 looking at the diorama center (0, 6.5, 0) so the cutaway fills ~75% "
            "of the viewport cleanly at all angles. Slowly orbit 360 degrees (~28 seconds per revolution) with "
            "interactive OrbitControls drag/zoom enabled and only a minimal corner title caption.\n"
            "- Expose window.__VOXEL_HARNESS = { scene, camera, renderer, controls, setOrbitAngle(rad), "
            "setPaused(paused) } where setOrbitAngle(rad) immediately positions the camera at azimuth rad looking at "
            "the diorama center, updates controls, and calls renderer.render(scene, camera), and setPaused(true) "
            "freezes all animations.\n"
            "- Output only one complete, runnable HTML document inside a single fenced ```html code block."
        ),
        "themes": {
            "coral_tidepool": ("coral", "tidepool", "water", "turquoise", "kelp"),
            "checkered_tiles": ("checker", "tile", "ceramic", "platform"),
            "safety_stripes": ("stripe", "safety", "hazard", "yellow"),
            "glass_tunnel": ("tunnel", "glass", "arch", "rib"),
            "neon_signs": ("neon", "sign", "flicker", "metro", "station"),
            "voxel_tram": ("tram", "rail", "lantern", "cabin", "train"),
        },
    },
}

_HTML_FENCE_RE = re.compile(r"```(?:html|htm)?\s*\n(.*?)```", re.DOTALL | re.IGNORECASE)
_OPEN_HTML_FENCE_RE = re.compile(r"```(?:html|htm)?\s*\n(.*)\Z", re.DOTALL | re.IGNORECASE)
_PERSP_CAM_RE = re.compile(
    r"PerspectiveCamera\s*\(\s*([^,]+),\s*([^,]+),\s*([0-9.eE+-]+)\s*,\s*([0-9.eE+-]+)\s*\)"
)

# Minimal 5x7 uppercase + digit + symbol bitmap font for contact sheet labels.
_FONT_5X7: dict[str, tuple[str, ...]] = {
    "0": ("01110", "10011", "10101", "10101", "11001", "10001", "01110"),
    "1": ("00100", "01100", "00100", "00100", "00100", "00100", "01110"),
    "2": ("01110", "10001", "00001", "00110", "01000", "10000", "11111"),
    "3": ("01110", "10001", "00001", "00110", "00001", "10001", "01110"),
    "4": ("00010", "00110", "01010", "10010", "11111", "00010", "00010"),
    "5": ("11111", "10000", "11110", "00001", "00001", "10001", "01110"),
    "6": ("01110", "10000", "11110", "10001", "10001", "10001", "01110"),
    "7": ("11111", "00001", "00010", "00100", "01000", "01000", "01000"),
    "8": ("01110", "10001", "10001", "01110", "10001", "10001", "01110"),
    "9": ("01110", "10001", "10001", "01111", "00001", "00010", "01100"),
    "A": ("01110", "10001", "10001", "11111", "10001", "10001", "10001"),
    "B": ("11110", "10001", "10001", "11110", "10001", "10001", "11110"),
    "C": ("01110", "10001", "10000", "10000", "10000", "10001", "01110"),
    "D": ("11110", "10001", "10001", "10001", "10001", "10001", "11110"),
    "E": ("11111", "10000", "10000", "11110", "10000", "10000", "11111"),
    "F": ("11111", "10000", "10000", "11110", "10000", "10000", "10000"),
    "G": ("01110", "10000", "10000", "10111", "10001", "10001", "01110"),
    "H": ("10001", "10001", "10001", "11111", "10001", "10001", "10001"),
    "I": ("01110", "00100", "00100", "00100", "00100", "00100", "01110"),
    "J": ("00111", "00010", "00010", "00010", "10010", "10010", "01100"),
    "K": ("10001", "10010", "10100", "11000", "10100", "10010", "10001"),
    "L": ("10000", "10000", "10000", "10000", "10000", "10000", "11111"),
    "M": ("10001", "11011", "10101", "10101", "10001", "10001", "10001"),
    "N": ("10001", "11001", "10101", "10011", "10001", "10001", "10001"),
    "O": ("01110", "10001", "10001", "10001", "10001", "10001", "01110"),
    "P": ("11110", "10001", "10001", "11110", "10000", "10000", "10000"),
    "Q": ("01110", "10001", "10001", "10001", "10101", "10010", "01101"),
    "R": ("11110", "10001", "10001", "11110", "10100", "10010", "10001"),
    "S": ("01111", "10000", "10000", "01110", "00001", "00001", "11110"),
    "T": ("11111", "00100", "00100", "00100", "00100", "00100", "00100"),
    "U": ("10001", "10001", "10001", "10001", "10001", "10001", "01110"),
    "V": ("10001", "10001", "10001", "10001", "10001", "01010", "00100"),
    "W": ("10001", "10001", "10001", "10101", "10101", "11011", "10001"),
    "X": ("10001", "10001", "01010", "00100", "01010", "10001", "10001"),
    "Y": ("10001", "10001", "01010", "00100", "00100", "00100", "00100"),
    "Z": ("11111", "00001", "00010", "00100", "01000", "10000", "11111"),
    ".": ("00000", "00000", "00000", "00000", "00000", "01100", "01100"),
    "-": ("00000", "00000", "00000", "11111", "00000", "00000", "00000"),
    ":": ("00000", "00100", "00100", "00000", "00100", "00100", "00000"),
    " ": ("00000", "00000", "00000", "00000", "00000", "00000", "00000"),
}


# ---------------------------------------------------------------------------
# Layer 1: HTML extraction and static audit (100% pure Python stdlib)
# ---------------------------------------------------------------------------

_BADGE_RE = re.compile(
    r"\s*<!--\s*rh-model-badge:start\s*-->.*?<!--\s*rh-model-badge:end\s*-->\s*",
    re.DOTALL | re.IGNORECASE,
)


def stamp_model_badge(
    html_src: str,
    *,
    model_label: str,
    mode_label: str | None = None,
    scene_title: str | None = None,
    hardware: str | None = None,
    target_href: str | None = None,
) -> str:
    """Inject (or update idempotently) an always-visible generating-model badge in a live HTML demo."""
    if not html_src or not model_label:
        return html_src
    cleaned = _BADGE_RE.sub("\n", html_src)
    # Also strip any legacy un-delimited site badge before re-stamping cleanly
    cleaned = re.sub(
        r'\s*<div id="(?:rh-voxel-model-badge|__rh-model-badge)"[^>]*>.*?</div>\s*</div>\s*',
        "\n",
        cleaned,
        flags=re.DOTALL | re.IGNORECASE,
    )
    m_esc = html_lib.escape(str(model_label).strip())
    mode_pill = (
        f'<span style="display:inline-block;padding:1px 7px;border-radius:999px;'
        f'background:rgba(125,211,252,0.18);border:1px solid rgba(125,211,252,0.45);'
        f'color:#bae6fd;font-size:10px;font-weight:700;letter-spacing:0.04em;text-transform:uppercase;">'
        f'{html_lib.escape(str(mode_label).strip())}</span>'
        if mode_label and str(mode_label).strip()
        else ""
    )
    sub_parts = [html_lib.escape(str(p).strip()) for p in (scene_title, hardware) if p and str(p).strip()]
    if target_href:
        sub_parts.append(
            f'<a href="{html_lib.escape(target_href, quote=True)}" '
            f'style="color:#7dd3fc;text-decoration:none;font-weight:600;pointer-events:auto;">recipes.c21r.com</a>'
        )
    sub_html = (
        f'<div style="margin-top:2px;font-size:10.5px;color:#cbd5e1;">{" &middot; ".join(sub_parts)}</div>'
        if sub_parts
        else ""
    )
    snippet = (
        "\n<!-- rh-model-badge:start -->\n"
        '<div id="rh-voxel-model-badge" aria-label="Generating model" style="'
        "position:fixed!important;top:14px!important;left:14px!important;z-index:2147483647!important;"
        "max-width:min(460px,calc(100vw - 28px));padding:8px 13px;border-radius:10px;"
        "background:rgba(8,12,24,0.78);backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);"
        "border:1px solid rgba(255,255,255,0.16);box-shadow:0 8px 24px rgba(0,0,0,0.45);"
        "color:#f1f5f9;font:12px/1.3 -apple-system,BlinkMacSystemFont,'Inter','Segoe UI',sans-serif;"
        'pointer-events:none;user-select:none;opacity:1!important;visibility:visible!important;">'
        '<div style="display:flex;align-items:center;gap:7px;flex-wrap:wrap;margin-bottom:2px;">'
        '<span style="width:7px;height:7px;border-radius:50%;background:#38bdf8;box-shadow:0 0 8px rgba(56,189,248,0.9);"></span>'
        '<span style="font-size:9.5px;font-weight:700;letter-spacing:0.10em;text-transform:uppercase;color:#94a3b8;">Generated by</span>'
        f"{mode_pill}"
        "</div>"
        f'<div style="font-size:13.5px;font-weight:700;color:#ffffff;letter-spacing:-0.01em;">{m_esc}</div>'
        f"{sub_html}"
        "</div>\n"
        "<!-- rh-model-badge:end -->\n"
    )
    low = cleaned.lower()
    idx = low.rfind("</body>")
    if idx >= 0:
        return cleaned[:idx] + snippet + cleaned[idx:]
    idx_h = low.rfind("</html>")
    if idx_h >= 0:
        return cleaned[:idx_h] + snippet + cleaned[idx_h:]
    return cleaned + snippet


def extract_html(text: str) -> str:
    """Extract the largest runnable HTML document from fenced markdown or raw HTML."""
    blocks = [m.group(1).strip() for m in _HTML_FENCE_RE.finditer(text) if m.group(1).strip()]
    html_blocks = [b for b in blocks if "<html" in b.lower() or "<!doctype html" in b.lower() or "<script" in b.lower()]
    if html_blocks:
        return max(html_blocks, key=len)
    if blocks:
        return max(blocks, key=len)
    stripped = text.strip()
    low = stripped.lower()
    if "<!doctype html" in low or "<html" in low:
        start = low.find("<!doctype html")
        if start < 0:
            start = low.find("<html")
        end = low.rfind("</html>")
        chunk = stripped[start : end + 7] if end > start else stripped[start:]
        return re.sub(r"\n?```\s*\Z", "", chunk).strip()
    m_open = _OPEN_HTML_FENCE_RE.search(stripped)
    if m_open:
        cand = m_open.group(1).strip()
        clow = cand.lower()
        if "<script" in clow or "<html" in clow or "<!doctype html" in clow:
            return cand
    return ""


def validate_html(html: str, scene_id: str = DEFAULT_SCENE, *, scene_spec: dict | None = None) -> dict:
    """Static verification of a single-file 3D voxel diorama, WebGL2 demoscene, or 3D HTML5 game."""
    low = html.lower()
    lines = [ln for ln in html.splitlines() if ln.strip()]
    errors: list[str] = []
    warnings: list[str] = []
    spec = scene_spec if scene_spec is not None else (SCENES.get(scene_id) or {})
    kind = str(spec.get("kind") or "diorama")
    is_demoscene = kind == "demoscene"
    is_game = kind == "game"

    if len(lines) < 35:
        errors.append(f"HTML scene too short ({len(lines)} non-empty lines)")
    if "<html" not in low and "<!doctype html" not in low:
        errors.append("missing <html> / <!DOCTYPE html> wrapper")
    if "<script" not in low:
        errors.append("missing <script> block")
    has_3d = any(tok in low for tok in ("webglrenderer", "three", "webgl2", "getcontext('webgl", 'getcontext("webgl'))
    if not has_3d:
        errors.append("missing Three.js or WebGL renderer setup")
    has_shaders = any(tok in low for tok in ("createshader", "gl_fragcoord", "shadermaterial", "#version 300 es"))
    has_geometry = any(
        tok in low
        for tok in (
            "boxgeometry",
            "instancedmesh",
            "buffergeometry",
            "mesh",
            "planegeometry",
            "cylindergeometry",
            "spheregeometry",
            "conegeometry",
        )
    ) or ((is_demoscene or is_game) and has_shaders)
    if not has_geometry:
        errors.append("missing 3D voxel/mesh geometry or WebGL shader renderer")

    has_textures = any(
        tok in low
        for tok in (
            "canvastexture",
            "datatexture",
            "createelement('canvas')",
            'createelement("canvas")',
            "nearestfilter",
            "webglrendertarget",
        )
    ) or ((is_demoscene or is_game) and has_shaders)
    if not has_textures:
        if is_game:
            warnings.append("missing procedural textures or render target post-process")
        else:
            errors.append("missing procedural pixel/canvas textures")

    if is_game:
        has_orbit = any(tok in low for tok in ("requestanimationframe", "setanimationloop"))
        if not has_orbit:
            errors.append("missing real-time game loop (requestAnimationFrame / setAnimationLoop)")
    else:
        has_orbit = any(
            tok in low
            for tok in ("orbitcontrols", "setorbitangle", "settime", "math.cos", "math.sin", "rotation.y")
        )
        if not has_orbit:
            errors.append("missing 3D orbital rotation or timeline choreography logic")

    has_audio = any(tok in low for tok in ("audiocontext", "webkitaudiocontext", "createoscillator"))
    if is_game and not has_audio:
        warnings.append("missing Web Audio sound synthesizer")
    has_game_api = "__game" in low
    has_harness_hook = has_game_api if is_game else ("__voxel_harness" in low)
    if not has_harness_hook:
        warnings.append(
            "missing window.__game test API hook"
            if is_game
            else "missing window.__VOXEL_HARNESS inspection hook"
        )

    frustum_info: dict | None = None
    m_cam = _PERSP_CAM_RE.search(html)
    if m_cam:
        try:
            near_v = float(m_cam.group(3))
            far_v = float(m_cam.group(4))
            ratio = (far_v / near_v) if near_v > 0 else float("inf")
            frustum_info = {"near": near_v, "far": far_v, "ratio": round(ratio, 2) if math.isfinite(ratio) else None}
            if is_game:
                if near_v <= 0 or near_v < 0.01:
                    warnings.append(f"camera near plane very small ({near_v} < 0.01)")
                elif ratio > 20000:
                    warnings.append(f"camera far/near ratio very large ({ratio:.0f} > 20000)")
            else:
                if near_v <= 0 or near_v < 0.05:
                    errors.append(f"depth-crushing camera near plane ({near_v} < 0.05)")
                elif ratio > 5000:
                    errors.append(f"depth-crushing camera far/near ratio ({ratio:.0f} > 5000)")
        except ValueError:
            pass

    theme_hits: dict[str, bool] = {}
    for tname, kws in (spec.get("themes") or {}).items():
        theme_hits[tname] = any(kw in low for kw in kws)
    theme_score = sum(1 for v in theme_hits.values() if v)
    theme_total = len(theme_hits)

    return {
        "ok": not errors,
        "kind": kind if kind in ("demoscene", "game") else "diorama",
        "errors": errors,
        "warnings": warnings,
        "lines": len(lines),
        "bytes": len(html.encode("utf-8", errors="ignore")),
        "has_textures": has_textures,
        "has_shaders": has_shaders,
        "has_audio": has_audio,
        "has_orbit": has_orbit,
        "has_game_api": has_game_api,
        "has_harness_hook": has_harness_hook,
        "has_model_badge": ('id="rh-voxel-model-badge"' in low),
        "static_frustum": frustum_info,
        "themes": theme_hits,
        "theme_score": theme_score,
        "theme_total": theme_total,
    }


# ---------------------------------------------------------------------------
# Pure-Python PNG codec + connected-component z-fighting pixel analysis
# ---------------------------------------------------------------------------

def _paeth(a: int, b: int, c: int) -> int:
    p = a + b - c
    pa = abs(p - a)
    pb = abs(p - b)
    pc = abs(p - c)
    if pa <= pb and pa <= pc:
        return a
    return b if pb <= pc else c


def decode_png_rgb(data: bytes) -> tuple[int, int, bytearray]:
    """Decode an 8-bit RGB or RGBA PNG into ``(width, height, rgb_bytearray)``.

    Uses Pillow when installed for speed, with a full Python stdlib fallback.
    """
    try:
        import io
        from PIL import Image

        im = Image.open(io.BytesIO(data)).convert("RGB")
        return im.width, im.height, bytearray(im.tobytes())
    except ImportError:
        pass

    if len(data) < 33 or data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a valid PNG")
    pos = 8
    width = height = bit_depth = color_type = 0
    idat_parts: list[bytes] = []
    while pos + 8 <= len(data):
        length, ctype = struct.unpack(">I4s", data[pos : pos + 8])
        chunk = data[pos + 8 : pos + 8 + length]
        pos += 12 + length
        if ctype == b"IHDR":
            width, height, bit_depth, color_type, comp, flt, interlace = struct.unpack(">IIBBBBB", chunk)
            if bit_depth != 8 or comp != 0 or flt != 0 or interlace != 0:
                raise ValueError(f"unsupported PNG format: depth={bit_depth}, interlace={interlace}")
            if color_type not in (2, 6):
                raise ValueError(f"unsupported PNG color_type={color_type}")
        elif ctype == b"IDAT":
            idat_parts.append(chunk)
        elif ctype == b"IEND":
            break

    bpp = 3 if color_type == 2 else 4
    stride = width * bpp
    raw = zlib.decompress(b"".join(idat_parts))
    prev = bytearray(stride)
    out = bytearray(width * height * 3)
    src_i = 0
    dst_i = 0
    for _ in range(height):
        ftype = raw[src_i]
        src_i += 1
        row = bytearray(raw[src_i : src_i + stride])
        src_i += stride
        if ftype == 1:
            for i in range(bpp, stride):
                row[i] = (row[i] + row[i - bpp]) & 0xFF
        elif ftype == 2:
            for i in range(stride):
                row[i] = (row[i] + prev[i]) & 0xFF
        elif ftype == 3:
            for i in range(stride):
                left = row[i - bpp] if i >= bpp else 0
                row[i] = (row[i] + ((left + prev[i]) >> 1)) & 0xFF
        elif ftype == 4:
            for i in range(stride):
                left = row[i - bpp] if i >= bpp else 0
                up = prev[i]
                up_left = prev[i - bpp] if i >= bpp else 0
                row[i] = (row[i] + _paeth(left, up, up_left)) & 0xFF
        elif ftype != 0:
            raise ValueError(f"unknown PNG filter {ftype}")
        if bpp == 3:
            out[dst_i : dst_i + stride] = row
            dst_i += stride
        else:
            for x in range(0, stride, 4):
                out[dst_i] = row[x]
                out[dst_i + 1] = row[x + 1]
                out[dst_i + 2] = row[x + 2]
                dst_i += 3
        prev = row
    return width, height, out


def encode_png_rgb(width: int, height: int, rgb: bytes | bytearray) -> bytes:
    """Encode an 8-bit RGB buffer into a valid PNG using Python stdlib only."""
    def _chunk(ctype: bytes, payload: bytes) -> bytes:
        crc = zlib.crc32(ctype + payload) & 0xFFFFFFFF
        return struct.pack(">I", len(payload)) + ctype + payload + struct.pack(">I", crc)

    stride = width * 3
    rows = bytearray()
    for y in range(height):
        rows.append(0)
        rows.extend(rgb[y * stride : (y + 1) * stride])
    ihdr = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
    return b"\x89PNG\r\n\x1a\n" + _chunk(b"IHDR", ihdr) + _chunk(b"IDAT", zlib.compress(bytes(rows), 6)) + _chunk(b"IEND", b"")


def diff_zfight_frames(
    rgb_a: bytes | bytearray,
    rgb_b: bytes | bytearray,
    width: int,
    height: int,
    *,
    delta_threshold: int = DEFAULT_DELTA_THRESHOLD,
    min_patch_px: int = DEFAULT_MIN_PATCH_PX,
) -> dict:
    """Compare frozen Frame A vs perturbed Frame B and extract connected z-fighting patches."""
    n_px = width * height
    if len(rgb_a) != n_px * 3 or len(rgb_b) != n_px * 3:
        raise ValueError("frame buffer size mismatch")

    raw_mask = bytearray(n_px)
    raw_diff_px = 0
    try:
        import numpy as np

        a = np.frombuffer(rgb_a, dtype=np.uint8).reshape((n_px, 3)).astype(np.int16)
        b = np.frombuffer(rgb_b, dtype=np.uint8).reshape((n_px, 3)).astype(np.int16)
        dm = np.max(np.abs(a - b), axis=1) > delta_threshold
        raw_diff_px = int(np.count_nonzero(dm))
        if raw_diff_px:
            raw_mask[:] = dm.astype(np.uint8).tobytes()
    except ImportError:
        for i in range(n_px):
            o = i * 3
            dr = abs(rgb_a[o] - rgb_b[o])
            dg = abs(rgb_a[o + 1] - rgb_b[o + 1])
            db = abs(rgb_a[o + 2] - rgb_b[o + 2])
            if dr > delta_threshold or dg > delta_threshold or db > delta_threshold:
                raw_mask[i] = 1
                raw_diff_px += 1

    if raw_diff_px == 0:
        return {
            "raw_diff_px": 0,
            "zfight_px": 0,
            "zfight_patches": 0,
            "max_patch_px": 0,
            "zfight_pct": 0.0,
            "mask": bytearray(n_px),
        }

    # 4-connected components: filters isolated 1-3 px anti-aliased edge ties while preserving
    # genuine coplanar/surface fighting patches (stripes, tiles, decals, overlapping faces).
    visited = bytearray(n_px)
    patch_mask = bytearray(n_px)
    zfight_px = 0
    zfight_patches = 0
    max_patch_px = 0
    q: deque[int] = deque()

    for idx in range(n_px):
        if not raw_mask[idx] or visited[idx]:
            continue
        visited[idx] = 1
        q.append(idx)
        comp: list[int] = []
        while q:
            cur = q.popleft()
            comp.append(cur)
            x = cur % width
            y = cur // width
            if x > 0:
                nb = cur - 1
                if raw_mask[nb] and not visited[nb]:
                    visited[nb] = 1
                    q.append(nb)
            if x + 1 < width:
                nb = cur + 1
                if raw_mask[nb] and not visited[nb]:
                    visited[nb] = 1
                    q.append(nb)
            if y > 0:
                nb = cur - width
                if raw_mask[nb] and not visited[nb]:
                    visited[nb] = 1
                    q.append(nb)
            if y + 1 < height:
                nb = cur + width
                if raw_mask[nb] and not visited[nb]:
                    visited[nb] = 1
                    q.append(nb)
        sz = len(comp)
        if sz >= min_patch_px:
            zfight_patches += 1
            zfight_px += sz
            if sz > max_patch_px:
                max_patch_px = sz
            for p in comp:
                patch_mask[p] = 1

    return {
        "raw_diff_px": raw_diff_px,
        "zfight_px": zfight_px,
        "zfight_patches": zfight_patches,
        "max_patch_px": max_patch_px,
        "zfight_pct": round(100.0 * zfight_px / max(n_px, 1), 4),
        "mask": patch_mask,
    }


def frame_richness(rgb: bytes | bytearray, width: int, height: int) -> dict:
    """Measure color diversity and luminance spread to catch blank or flat renders (excluding top-left badge)."""
    n_px = width * height
    if n_px <= 0:
        return {"unique_colors": 0, "luma_std": 0.0}
    mask_badge = width >= 320 and height >= 200
    badge_x = int(width * 0.46) if mask_badge else 0
    badge_y = int(height * 0.19) if mask_badge else 0
    step = max(1, n_px // 20000)
    colors: set[int] = set()
    lumas: list[float] = []
    for i in range(0, n_px, step):
        if mask_badge:
            y = i // width
            x = i - y * width
            if y < badge_y and x < badge_x:
                continue
        o = i * 3
        r, g, b = rgb[o], rgb[o + 1], rgb[o + 2]
        colors.add(((r >> 3) << 10) | ((g >> 3) << 5) | (b >> 3))
        lumas.append(0.299 * r + 0.587 * g + 0.114 * b)
    mean = sum(lumas) / max(len(lumas), 1)
    var = sum((v - mean) * (v - mean) for v in lumas) / max(len(lumas), 1)
    return {"unique_colors": len(colors), "luma_std": round(math.sqrt(var), 2)}


def mean_abs_diff(rgb_a: bytes | bytearray, rgb_b: bytes | bytearray) -> float:
    """Mean absolute RGB difference in [0, 255] between two equal-sized frames."""
    n = min(len(rgb_a), len(rgb_b))
    if n == 0:
        return 0.0
    try:
        import numpy as np

        a = np.frombuffer(rgb_a, dtype=np.uint8).astype(np.float32)
        b = np.frombuffer(rgb_b, dtype=np.uint8).astype(np.float32)
        return round(float(np.mean(np.abs(a - b))), 2)
    except ImportError:
        step = max(3, (n // 30000) * 3)
        tot = 0
        cnt = 0
        for i in range(0, n, step):
            tot += abs(rgb_a[i] - rgb_b[i])
            cnt += 1
        return round(tot / max(cnt, 1), 2)


def _draw_label(canvas: bytearray, cw: int, ch: int, x0: int, y0: int, text: str, scale: int = 2) -> None:
    """Stamp an ASCII label on a dark badge using the built-in 5x7 bitmap font."""
    text = text.upper()
    pad = 4
    tw = len(text) * (6 * scale) + pad * 2
    th = 7 * scale + pad * 2
    for y in range(max(0, y0), min(ch, y0 + th)):
        for x in range(max(0, x0), min(cw, x0 + tw)):
            o = (y * cw + x) * 3
            canvas[o] = 16
            canvas[o + 1] = 20
            canvas[o + 2] = 28
    cx = x0 + pad
    cy = y0 + pad
    for ch_c in text:
        glyph = _FONT_5X7.get(ch_c, _FONT_5X7[" "])
        for gy, row in enumerate(glyph):
            for gx, bit in enumerate(row):
                if bit != "1":
                    continue
                for sy in range(scale):
                    for sx in range(scale):
                        px = cx + gx * scale + sx
                        py = cy + gy * scale + sy
                        if 0 <= px < cw and 0 <= py < ch:
                            o = (py * cw + px) * 3
                            canvas[o] = 240
                            canvas[o + 1] = 246
                            canvas[o + 2] = 252
        cx += 6 * scale


def render_turntable_sheet(frames: list[tuple[int | str, int, int, bytearray]]) -> bytes:
    """Build a 4x2 (or Nx1) contact sheet PNG from captured ``(deg_or_label, w, h, rgb)`` frames."""
    if not frames:
        return b""
    cols = 4 if len(frames) >= 4 else len(frames)
    rows = (len(frames) + cols - 1) // cols
    tw, th = 320, 240
    gap = 4
    cw = cols * tw + (cols + 1) * gap
    ch = rows * th + (rows + 1) * gap
    canvas = bytearray([18, 22, 30] * (cw * ch))

    for idx, (tag, fw, fh, rgb) in enumerate(frames):
        r = idx // cols
        c = idx % cols
        ox = gap + c * (tw + gap)
        oy = gap + r * (th + gap)
        for y in range(th):
            sy = (y * fh) // th
            src_row = sy * fw * 3
            dst_row = (oy + y) * cw * 3 + ox * 3
            for x in range(tw):
                sx = (x * fw) // tw
                so = src_row + sx * 3
                do = dst_row + x * 3
                canvas[do] = rgb[so]
                canvas[do + 1] = rgb[so + 1]
                canvas[do + 2] = rgb[so + 2]
        lbl = tag if isinstance(tag, str) else f"{tag} DEG"
        lw = len(lbl) * 12 + 8
        _draw_label(canvas, cw, ch, max(ox + 6, ox + tw - lw - 6), oy + 6, lbl, scale=2)
    return encode_png_rgb(cw, ch, canvas)


def render_zfight_heatmap(
    rgb_a: bytes | bytearray,
    mask: bytes | bytearray,
    width: int,
    height: int,
    deg: int,
    zfight_px: int,
) -> bytes:
    """Build a side-by-side PNG: Original frame on the left, red/magenta z-fighting heatmap on the right."""
    gap = 6
    cw = width * 2 + gap
    ch = height
    canvas = bytearray([18, 22, 30] * (cw * ch))
    for y in range(height):
        for x in range(width):
            i = y * width + x
            so = i * 3
            r, g, b = rgb_a[so], rgb_a[so + 1], rgb_a[so + 2]
            lo = (y * cw + x) * 3
            canvas[lo] = r
            canvas[lo + 1] = g
            canvas[lo + 2] = b
            ro = (y * cw + width + gap + x) * 3
            if mask[i]:
                canvas[ro] = 255
                canvas[ro + 1] = 24
                canvas[ro + 2] = 96
            else:
                canvas[ro] = r // 2
                canvas[ro + 1] = g // 2
                canvas[ro + 2] = b // 2
    lbl_l = f"ORIG {deg} DEG"
    lbl_r = f"ZFIGHT {zfight_px} PX"
    _draw_label(canvas, cw, ch, width - (len(lbl_l) * 12 + 8) - 8, 8, lbl_l, scale=2)
    _draw_label(canvas, cw, ch, width + gap + width - (len(lbl_r) * 12 + 8) - 8, 8, lbl_r, scale=2)
    return encode_png_rgb(cw, ch, canvas)


# ---------------------------------------------------------------------------
# Minimal pure-Python Chrome DevTools Protocol (CDP) client over stdlib socket
# ---------------------------------------------------------------------------

def find_chrome() -> str | None:
    """Locate a local Google Chrome or Chromium binary, or None if unavailable."""
    env_bin = os.environ.get("CHROME_BIN")
    if env_bin and Path(env_bin).is_file():
        return env_bin
    candidates = [
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Chromium.app/Contents/MacOS/Chromium",
        "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser",
    ]
    for path in candidates:
        if Path(path).is_file():
            return path
    for name in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser"):
        found = shutil.which(name)
        if found:
            return found
    return None


class _CDPClient:
    """Tiny RFC 6455 WebSocket + CDP JSON-RPC client using Python stdlib only."""

    def __init__(self, ws_url: str, timeout: float = 20.0) -> None:
        m = re.match(r"^ws://([^:/]+):(\d+)(/.*)$", ws_url)
        if not m:
            raise ValueError(f"unsupported WebSocket URL: {ws_url}")
        host, port_s, path = m.group(1), m.group(2), m.group(3)
        self._sock = socket.create_connection((host, int(port_s)), timeout=timeout)
        self._sock.settimeout(timeout)
        key = base64.b64encode(os.urandom(16)).decode("ascii")
        req = (
            f"GET {path} HTTP/1.1\r\n"
            f"Host: {host}:{port_s}\r\n"
            "Upgrade: websocket\r\n"
            "Connection: Upgrade\r\n"
            f"Sec-WebSocket-Key: {key}\r\n"
            "Sec-WebSocket-Version: 13\r\n\r\n"
        )
        self._sock.sendall(req.encode("ascii"))
        buf = bytearray()
        while b"\r\n\r\n" not in buf:
            chunk = self._sock.recv(4096)
            if not chunk:
                raise ConnectionError("WebSocket handshake closed unexpectedly")
            buf.extend(chunk)
        head, _, tail = bytes(buf).partition(b"\r\n\r\n")
        if b" 101 " not in head.splitlines()[0]:
            raise ConnectionError(f"WebSocket upgrade failed: {head[:200]!r}")
        self._rx = bytearray(tail)
        self._msg_id = 0
        self.events: list[dict] = []

    def close(self) -> None:
        try:
            self._sock.close()
        except OSError:
            pass

    def _read_exact(self, n: int) -> bytes:
        while len(self._rx) < n:
            chunk = self._sock.recv(max(4096, n - len(self._rx)))
            if not chunk:
                raise ConnectionError("CDP WebSocket closed")
            self._rx.extend(chunk)
        out = bytes(self._rx[:n])
        del self._rx[:n]
        return out

    def _send_frame(self, payload: bytes, opcode: int = 0x1) -> None:
        mask = os.urandom(4)
        n = len(payload)
        header = bytearray([0x80 | opcode])
        if n < 126:
            header.append(0x80 | n)
        elif n < 65536:
            header.append(0x80 | 126)
            header.extend(struct.pack("!H", n))
        else:
            header.append(0x80 | 127)
            header.extend(struct.pack("!Q", n))
        header.extend(mask)
        masked = bytes(b ^ mask[i & 3] for i, b in enumerate(payload))
        self._sock.sendall(bytes(header) + masked)

    def _recv_message(self) -> str:
        fragments: list[bytes] = []
        while True:
            b1, b2 = self._read_exact(2)
            fin = bool(b1 & 0x80)
            opcode = b1 & 0x0F
            masked = bool(b2 & 0x80)
            length = b2 & 0x7F
            if length == 126:
                length = struct.unpack("!H", self._read_exact(2))[0]
            elif length == 127:
                length = struct.unpack("!Q", self._read_exact(8))[0]
            mask = self._read_exact(4) if masked else None
            data = self._read_exact(length)
            if mask:
                data = bytes(b ^ mask[i & 3] for i, b in enumerate(data))
            if opcode == 0x8:
                raise ConnectionError("CDP WebSocket closed by browser")
            if opcode == 0x9:
                self._send_frame(data, opcode=0xA)
                continue
            if opcode == 0xA:
                continue
            fragments.append(data)
            if fin:
                return b"".join(fragments).decode("utf-8", errors="replace")

    def call(self, method: str, params: dict | None = None) -> dict:
        self._msg_id += 1
        cid = self._msg_id
        body = {"id": cid, "method": method}
        if params:
            body["params"] = params
        self._send_frame(json.dumps(body).encode("utf-8"))
        while True:
            msg = json.loads(self._recv_message())
            if msg.get("id") == cid:
                if "error" in msg:
                    raise RuntimeError(f"CDP {method} failed: {msg['error']}")
                return msg.get("result") or {}
            if "method" in msg:
                self.events.append(msg)

    def eval_json(self, expression: str, *, await_promise: bool = False) -> object:
        res = self.call(
            "Runtime.evaluate",
            {
                "expression": expression,
                "returnByValue": True,
                "awaitPromise": await_promise,
            },
        )
        if "exceptionDetails" in res:
            desc = (res["exceptionDetails"].get("exception") or {}).get("description") or res["exceptionDetails"].get("text")
            raise RuntimeError(f"JS exception: {desc}")
        return (res.get("result") or {}).get("value")


# ---------------------------------------------------------------------------
# Injected JS: Scene-Graph Coplanar/Duplicate Audit + Turntable Perturbation
# ---------------------------------------------------------------------------

_JS_GEOM_AUDIT = r"""
(() => {
  const h = window.__VOXEL_HARNESS;
  if (!h || !h.scene || !h.camera || !h.renderer) {
    return { ok: false, error: "window.__VOXEL_HARNESS missing {scene, camera, renderer}" };
  }
  const { scene, camera, renderer } = h;
  scene.updateMatrixWorld(true);

  const camNear = Number(camera.near || 0);
  const camFar = Number(camera.far || 0);
  const camRatio = camNear > 0 ? camFar / camNear : 1e9;
  const isPersp = Boolean(camera.isPerspectiveCamera);

  // Gather visible meshes & instanced meshes (skip huge skyboxes > 250 units).
  const boxes = [];
  const faces = [];
  let meshCount = 0;
  let instancedMeshCount = 0;
  let instanceCount = 0;
  let triCount = 0;
  let texturedMatCount = 0;
  let canvasTexCount = 0;
  let transparentMatCount = 0;
  const seenMats = new Set();

  let minX = Infinity, minY = Infinity, minZ = Infinity;
  let maxX = -Infinity, maxY = -Infinity, maxZ = -Infinity;

  function expandSceneBounds(x, y, z) {
    if (x < minX) minX = x; if (x > maxX) maxX = x;
    if (y < minY) minY = y; if (y > maxY) maxY = y;
    if (z < minZ) minZ = z; if (z > maxZ) maxZ = z;
  }

  function applyMat4(m, x, y, z) {
    return [
      m[0]*x + m[4]*y + m[8]*z + m[12],
      m[1]*x + m[5]*y + m[9]*z + m[13],
      m[2]*x + m[6]*y + m[10]*z + m[14],
    ];
  }

  function mulMat4(a, b) {
    const out = new Array(16);
    for (let col = 0; col < 4; col++) {
      const b0 = b[col*4], b1 = b[col*4+1], b2 = b[col*4+2], b3 = b[col*4+3];
      out[col*4]   = a[0]*b0 + a[4]*b1 + a[8]*b2  + a[12]*b3;
      out[col*4+1] = a[1]*b0 + a[5]*b1 + a[9]*b2  + a[13]*b3;
      out[col*4+2] = a[2]*b0 + a[6]*b1 + a[10]*b2 + a[14]*b3;
      out[col*4+3] = a[3]*b0 + a[7]*b1 + a[11]*b2 + a[15]*b3;
    }
    return out;
  }

  function matProps(mat) {
    if (!mat) return { id: -1, side: 0, transparent: false, opacity: 1, po: false, pof: 0, name: "" };
    if (!seenMats.has(mat)) {
      seenMats.add(mat);
      if (mat.map) {
        texturedMatCount++;
        if (mat.isCanvasTexture || (mat.map.image && mat.map.image.tagName === "CANVAS") || mat.map.isCanvasTexture) {
          canvasTexCount++;
        }
      }
      if (mat.transparent && (mat.opacity === undefined || mat.opacity < 0.99)) transparentMatCount++;
    }
    return {
      id: mat.id || 0,
      side: mat.side || 0,
      transparent: Boolean(mat.transparent && (mat.opacity === undefined || mat.opacity < 0.99)),
      opacity: mat.opacity === undefined ? 1 : Number(mat.opacity),
      po: Boolean(mat.polygonOffset),
      pof: Number(mat.polygonOffsetFactor || 0),
      name: mat.name || (mat.color && mat.color.getHexString ? "#" + mat.color.getHexString() : ""),
    };
  }

  function pushFace(ownerId, label, mp, p0, p1, p2, p3) {
    const ax = p1[0] - p0[0], ay = p1[1] - p0[1], az = p1[2] - p0[2];
    const bx = p2[0] - p0[0], by = p2[1] - p0[1], bz = p2[2] - p0[2];
    const cx = ay*bz - az*by, cy = az*bx - ax*bz, cz = ax*by - ay*bx;
    const len = Math.hypot(cx, cy, cz);
    if (len < 1e-6) return;
    const nx = cx / len, ny = cy / len, nz = cz / len;
    const d = nx*p0[0] + ny*p0[1] + nz*p0[2];
    const pts = p3 ? [p0, p1, p2, p3] : [p0, p1, p2];
    // Dominant axis for 2D projection
    const axAbs = Math.abs(nx), ayAbs = Math.abs(ny), azAbs = Math.abs(nz);
    const axis = (axAbs >= ayAbs && axAbs >= azAbs) ? 0 : (ayAbs >= azAbs ? 1 : 2);
    const uIdx = axis === 0 ? 1 : 0;
    const vIdx = axis === 2 ? 1 : 2;
    let u0 = Infinity, u1 = -Infinity, v0 = Infinity, v1 = -Infinity;
    for (const p of pts) {
      if (p[uIdx] < u0) u0 = p[uIdx]; if (p[uIdx] > u1) u1 = p[uIdx];
      if (p[vIdx] < v0) v0 = p[vIdx]; if (p[vIdx] > v1) v1 = p[vIdx];
    }
    if ((u1 - u0) * (v1 - v0) < 1e-5) return;
    faces.push({
      ownerId, label, matId: mp.id, side: mp.side, transparent: mp.transparent,
      po: mp.po, pof: mp.pof,
      nx, ny, nz, d, axis, u0, u1, v0, v1,
    });
  }

  const MAX_TRIS_AUDIT = 80000;
  let ownerSeq = 0;

  scene.traverse((obj) => {
    if (!obj || !obj.visible || !obj.isMesh || !obj.geometry) return;
    const geom = obj.geometry;
    const pos = geom.attributes && geom.attributes.position;
    if (!pos || pos.count < 3) return;
    if (!geom.boundingBox) geom.computeBoundingBox();
    const bb = geom.boundingBox;
    if (bb) {
      const szX = bb.max.x - bb.min.x, szY = bb.max.y - bb.min.y, szZ = bb.max.z - bb.min.z;
      if (Math.max(szX, szY, szZ) > 250) return;
    }

    meshCount++;
    const isInst = Boolean(obj.isInstancedMesh);
    if (isInst) instancedMeshCount++;
    const count = isInst ? (obj.count || 0) : 1;
    const wm = obj.matrixWorld.elements;
    const isBox = geom.type === "BoxGeometry" && bb;
    const mats = Array.isArray(obj.material) ? obj.material : [obj.material];
    const groups = (geom.groups && geom.groups.length && Array.isArray(obj.material)) ? geom.groups : null;
    const idxAttr = geom.index;
    const meshLabel = obj.name || geom.type || "mesh";

    for (let inst = 0; inst < count; inst++) {
      instanceCount++;
      const ownerId = ++ownerSeq;
      let m = wm;
      if (isInst) {
        const im = obj.instanceMatrix.array.subarray(inst * 16, inst * 16 + 16);
        m = mulMat4(wm, im);
      }

      if (isBox) {
        const x0 = bb.min.x, x1 = bb.max.x, y0 = bb.min.y, y1 = bb.max.y, z0 = bb.min.z, z1 = bb.max.z;
        const c000 = applyMat4(m, x0, y0, z0), c100 = applyMat4(m, x1, y0, z0);
        const c010 = applyMat4(m, x0, y1, z0), c110 = applyMat4(m, x1, y1, z0);
        const c001 = applyMat4(m, x0, y0, z1), c101 = applyMat4(m, x1, y0, z1);
        const c011 = applyMat4(m, x0, y1, z1), c111 = applyMat4(m, x1, y1, z1);
        const corners = [c000, c100, c010, c110, c001, c101, c011, c111];
        let bx0 = Infinity, by0 = Infinity, bz0 = Infinity;
        let bx1 = -Infinity, by1 = -Infinity, bz1 = -Infinity;
        for (const c of corners) {
          if (c[0] < bx0) bx0 = c[0]; if (c[0] > bx1) bx1 = c[0];
          if (c[1] < by0) by0 = c[1]; if (c[1] > by1) by1 = c[1];
          if (c[2] < bz0) bz0 = c[2]; if (c[2] > bz1) bz1 = c[2];
          expandSceneBounds(c[0], c[1], c[2]);
        }
        const m0 = matProps(mats[0]);
        // Only treat axis-aligned boxes (orthogonal basis) for AABB duplicate check
        const axisAligned = (
          Math.abs(m[1]) + Math.abs(m[2]) + Math.abs(m[4]) + Math.abs(m[6]) + Math.abs(m[8]) + Math.abs(m[9]) < 1e-3
        );
        if (axisAligned) {
          boxes.push({ ownerId, label: `${meshLabel}#${inst}`, bx0, bx1, by0, by1, bz0, bz1, transparent: m0.transparent, po: m0.po });
        }
        // BoxGeometry face order: +X, -X, +Y, -Y, +Z, -Z
        const faceMats = mats.length === 6 ? mats.map(matProps) : [m0, m0, m0, m0, m0, m0];
        if (faces.length < MAX_TRIS_AUDIT) {
          pushFace(ownerId, `${meshLabel}#${inst}:+X`, faceMats[0], c101, c100, c110, c111);
          pushFace(ownerId, `${meshLabel}#${inst}:-X`, faceMats[1], c000, c001, c011, c010);
          pushFace(ownerId, `${meshLabel}#${inst}:+Y`, faceMats[2], c011, c111, c110, c010);
          pushFace(ownerId, `${meshLabel}#${inst}:-Y`, faceMats[3], c000, c100, c101, c001);
          pushFace(ownerId, `${meshLabel}#${inst}:+Z`, faceMats[4], c001, c101, c111, c011);
          pushFace(ownerId, `${meshLabel}#${inst}:-Z`, faceMats[5], c100, c000, c010, c110);
        }
        triCount += 12;
      } else {
        const nIdx = idxAttr ? idxAttr.count : pos.count;
        const nTris = Math.floor(nIdx / 3);
        triCount += nTris;
        const stepLimit = Math.min(nTris, Math.max(0, MAX_TRIS_AUDIT - faces.length));
        const defaultMp = matProps(mats[0]);
        for (let t = 0; t < stepLimit; t++) {
          const vBase = t * 3;
          let mp = defaultMp;
          if (groups) {
            for (const g of groups) {
              if (vBase >= g.start && vBase < g.start + g.count) {
                mp = matProps(mats[g.materialIndex] || mats[0]);
                break;
              }
            }
          }
          const i0 = idxAttr ? idxAttr.getX(vBase) : vBase;
          const i1 = idxAttr ? idxAttr.getX(vBase + 1) : vBase + 1;
          const i2 = idxAttr ? idxAttr.getX(vBase + 2) : vBase + 2;
          const p0 = applyMat4(m, pos.getX(i0), pos.getY(i0), pos.getZ(i0));
          const p1 = applyMat4(m, pos.getX(i1), pos.getY(i1), pos.getZ(i1));
          const p2 = applyMat4(m, pos.getX(i2), pos.getY(i2), pos.getZ(i2));
          expandSceneBounds(p0[0], p0[1], p0[2]);
          expandSceneBounds(p1[0], p1[1], p1[2]);
          expandSceneBounds(p2[0], p2[1], p2[2]);
          pushFace(ownerId, `${meshLabel}#${inst}:t${t}`, mp, p0, p1, p2, null);
        }
      }
    }
  });

  // 1. Duplicate / overlapping voxel cell audit
  let duplicateVoxels = 0;
  const dupSamples = [];
  const cellMap = new Map();
  const largeBoxes = [];
  for (const b of boxes) {
    const sx = b.bx1 - b.bx0, sy = b.by1 - b.by0, sz = b.bz1 - b.bz0;
    if (sx < 1e-4 || sy < 1e-4 || sz < 1e-4) continue;
    if (sx <= 4.05 && sy <= 4.05 && sz <= 4.05) {
      const ix0 = Math.floor(b.bx0 + 1e-3), ix1 = Math.floor(b.bx1 - 1e-3);
      const iy0 = Math.floor(b.by0 + 1e-3), iy1 = Math.floor(b.by1 - 1e-3);
      const iz0 = Math.floor(b.bz0 + 1e-3), iz1 = Math.floor(b.bz1 - 1e-3);
      const seenPartners = new Set();
      for (let ix = ix0; ix <= ix1; ix++) {
        for (let iy = iy0; iy <= iy1; iy++) {
          for (let iz = iz0; iz <= iz1; iz++) {
            const k = `${ix},${iy},${iz}`;
            let list = cellMap.get(k);
            if (!list) { list = []; cellMap.set(k, list); }
            for (const other of list) {
              if (seenPartners.has(other.ownerId)) continue;
              const ox = Math.min(b.bx1, other.bx1) - Math.max(b.bx0, other.bx0);
              const oy = Math.min(b.by1, other.by1) - Math.max(b.by0, other.by0);
              const oz = Math.min(b.bz1, other.bz1) - Math.max(b.bz0, other.bz0);
              if (ox > 0.02 && oy > 0.02 && oz > 0.02) {
                const sharesFace = (
                  Math.abs(b.bx0 - other.bx0) < 0.003 || Math.abs(b.bx1 - other.bx1) < 0.003 ||
                  Math.abs(b.by0 - other.by0) < 0.003 || Math.abs(b.by1 - other.by1) < 0.003 ||
                  Math.abs(b.bz0 - other.bz0) < 0.003 || Math.abs(b.bz1 - other.bz1) < 0.003
                );
                if (sharesFace && !b.po && !other.po) {
                  seenPartners.add(other.ownerId);
                  duplicateVoxels++;
                  if (dupSamples.length < 8) {
                    dupSamples.push({ a: b.label, b: other.label, cell: k });
                  }
                }
              }
            }
            list.push(b);
          }
        }
      }
    } else {
      largeBoxes.push(b);
    }
  }
  // Check large slabs against all boxes (catches base slab intersecting stacked voxels)
  for (let i = 0; i < largeBoxes.length; i++) {
    const a = largeBoxes[i];
    for (const b of boxes) {
      if (b.ownerId <= a.ownerId && largeBoxes.includes(b)) continue;
      if (b.ownerId === a.ownerId) continue;
      const ox = Math.min(a.bx1, b.bx1) - Math.max(a.bx0, b.bx0);
      const oy = Math.min(a.by1, b.by1) - Math.max(a.by0, b.by0);
      const oz = Math.min(a.bz1, b.bz1) - Math.max(a.bz0, b.bz0);
      if (ox > 0.02 && oy > 0.02 && oz > 0.02) {
        const sharesFace = (
          Math.abs(a.bx0 - b.bx0) < 0.003 || Math.abs(a.bx1 - b.bx1) < 0.003 ||
          Math.abs(a.by0 - b.by0) < 0.003 || Math.abs(a.by1 - b.by1) < 0.003 ||
          Math.abs(a.bz0 - b.bz0) < 0.003 || Math.abs(a.bz1 - b.bz1) < 0.003
        );
        if (sharesFace && !a.po && !b.po) {
          duplicateVoxels++;
          if (dupSamples.length < 8) dupSamples.push({ a: a.label, b: b.label, slab: true });
        }
      }
    }
  }

  // 2. Coplanar face collision audit (plane spatial hash)
  let sameNormalPairs = 0;
  let doubleSideOpposingPairs = 0;
  const coplanarSamples = [];
  const planeBuckets = new Map();

  function addToBucket(key, idx) {
    let arr = planeBuckets.get(key);
    if (!arr) { arr = []; planeBuckets.set(key, arr); }
    arr.push(idx);
  }

  for (let i = 0; i < faces.length; i++) {
    const f = faces[i];
    // Canonical undirected plane orientation so both same-normal and opposing-normal meet in one bucket
    let sign = 1;
    if (f.nx < -1e-4 || (Math.abs(f.nx) <= 1e-4 && (f.ny < -1e-4 || (Math.abs(f.ny) <= 1e-4 && f.nz < 0)))) {
      sign = -1;
    }
    const cnx = Math.round(f.nx * sign * 50);
    const cny = Math.round(f.ny * sign * 50);
    const cnz = Math.round(f.nz * sign * 50);
    const cd = Math.round(f.d * sign * 400); // 0.0025 unit buckets
    addToBucket(`${cnx},${cny},${cnz},${cd}`, i);
  }

  const countedFacePairs = new Set();
  for (const [bKey, idxs] of planeBuckets.entries()) {
    const parts = bKey.split(",");
    const baseD = Number(parts[3]);
    const neighKey = `${parts[0]},${parts[1]},${parts[2]},${baseD + 1}`;
    const neigh = planeBuckets.get(neighKey) || [];
    const combined = neigh.length ? idxs.concat(neigh) : idxs;
    if (combined.length < 2 || combined.length > 4000) continue;

    // Sort by u0 for fast sweep-line 2D AABB overlap
    combined.sort((ia, ib) => faces[ia].u0 - faces[ib].u0);
    for (let i = 0; i < combined.length; i++) {
      const ia = combined[i];
      const a = faces[ia];
      for (let j = i + 1; j < combined.length; j++) {
        const ib = combined[j];
        const b = faces[ib];
        if (b.u0 >= a.u1 - 0.005) break;
        if (a.ownerId === b.ownerId) continue;
        const ovU = Math.min(a.u1, b.u1) - Math.max(a.u0, b.u0);
        if (ovU <= 0.005) continue;
        const ovV = Math.min(a.v1, b.v1) - Math.max(a.v0, b.v0);
        if (ovV <= 0.005) continue;
        if (ovU * ovV <= 0.002) continue;

        const dot = a.nx*b.nx + a.ny*b.ny + a.nz*b.nz;
        const dist = dot > 0 ? Math.abs(a.d - b.d) : Math.abs(a.d + b.d);
        if (dist > 0.003) continue;

        // PolygonOffset separation check
        const separatedByOffset = (a.po && a.pof < 0) !== (b.po && b.pof < 0);
        if (separatedByOffset) continue;

        const pairId = ia < ib ? `${ia}:${ib}` : `${ib}:${ia}`;
        if (countedFacePairs.has(pairId)) continue;

        if (dot > 0.99) {
          countedFacePairs.add(pairId);
          sameNormalPairs++;
          if (coplanarSamples.length < 8) {
            coplanarSamples.push({
              kind: "same-normal",
              a: a.label,
              b: b.label,
              dist: Number(dist.toFixed(5)),
              area: Number((ovU * ovV).toFixed(3)),
            });
          }
        } else if (dot < -0.99 && (a.side === 2 || b.side === 2)) {
          countedFacePairs.add(pairId);
          doubleSideOpposingPairs++;
          if (coplanarSamples.length < 8) {
            coplanarSamples.push({
              kind: "doubleside-opposing",
              a: a.label,
              b: b.label,
              dist: Number(dist.toFixed(5)),
              area: Number((ovU * ovV).toFixed(3)),
            });
          }
        }
      }
    }
  }

  const hasBounds = Number.isFinite(minX);
  const center = hasBounds ? [(minX+maxX)/2, (minY+maxY)/2, (minZ+maxZ)/2] : [0, 0, 0];
  const size = hasBounds ? [maxX-minX, maxY-minY, maxZ-minZ] : [0, 0, 0];

  return {
    ok: true,
    camera: {
      type: camera.type || "unknown",
      is_perspective: isPersp,
      near: Number(camNear.toFixed(4)),
      far: Number(camFar.toFixed(2)),
      far_near_ratio: Number(camRatio.toFixed(2)),
    },
    counts: {
      meshes: meshCount,
      instanced_meshes: instancedMeshCount,
      instances: instanceCount,
      triangles: triCount,
      faces_audited: faces.length,
      textured_materials: texturedMatCount,
      canvas_textures: canvasTexCount,
      transparent_materials: transparentMatCount,
    },
    bounds: {
      center: center.map((v) => Number(v.toFixed(2))),
      size: size.map((v) => Number(v.toFixed(2))),
    },
    duplicate_voxels: duplicateVoxels,
    same_normal_coplanar_pairs: sameNormalPairs,
    doubleside_opposing_pairs: doubleSideOpposingPairs,
    coplanar_zfight_pairs: sameNormalPairs + doubleSideOpposingPairs,
    duplicate_samples: dupSamples,
    coplanar_samples: coplanarSamples,
  };
})()
"""

_JS_PRELOAD_RAF_HOOK = r"""
(() => {
  if (window.__VH_RAF_HOOKED) return;
  window.__VH_RAF_HOOKED = true;
  const origRaf = window.requestAnimationFrame.bind(window);
  window.__VH_ORIG_RAF = origRaf;
  window.__VH_RAF_FROZEN = false;
  window.__VH_RAF_COUNT = 0;
  window.__VH_RAF_QUEUE = [];
  window.__VH_LAST_RAF_CB = null;
  window.requestAnimationFrame = (cb) => {
    if (typeof cb === "function") window.__VH_LAST_RAF_CB = cb;
    if (window.__VH_RAF_FROZEN) {
      if (typeof cb === "function" && window.__VH_RAF_QUEUE.indexOf(cb) === -1) {
        window.__VH_RAF_QUEUE.push(cb);
      }
      return 0;
    }
    window.__VH_RAF_COUNT = (window.__VH_RAF_COUNT || 0) + 1;
    return origRaf(cb);
  };
  window.__VH_PUMP_RAF = (tsMs) => {
    const q = window.__VH_RAF_QUEUE.splice(0, window.__VH_RAF_QUEUE.length);
    const cbs = q.length ? q : (window.__VH_LAST_RAF_CB ? [window.__VH_LAST_RAF_CB] : []);
    const t = Number.isFinite(tsMs) ? tsMs : performance.now();
    for (const cb of cbs) {
      try { cb(t); } catch (e) {}
    }
  };
})();
"""

_JS_GAME_POLL = r"""
(() => {
  const c = document.querySelector("canvas");
  const g = window.__game;
  const hasGame = Boolean(g && typeof g === "object");
  const hasState = Boolean(hasGame && typeof g.state === "function");
  const hasAct = Boolean(hasGame && typeof g.act === "function");
  let stateObj = null;
  let stateErr = null;
  if (hasState) {
    try {
      const raw = g.state();
      if (raw && typeof raw === "object") {
        stateObj = JSON.parse(JSON.stringify(raw));
      }
    } catch (e) {
      stateErr = String(e).slice(0, 200);
    }
  }
  const cw = c ? (c.width || c.clientWidth || 0) : 0;
  const ch = c ? (c.height || c.clientHeight || 0) : 0;
  return {
    ready: document.readyState,
    hasCanvas: Boolean(c && cw >= 64 && ch >= 64),
    canvasW: cw,
    canvasH: ch,
    hasGame,
    hasState,
    hasAct,
    state: stateObj,
    stateErr,
    rafCount: Number(window.__VH_RAF_COUNT || 0),
  };
})()
"""

_JS_GAME_HANDOVER_KEY = r"""
(() => {
  const evDown = new KeyboardEvent("keydown", { key: "ArrowRight", code: "ArrowRight", keyCode: 39, which: 39, bubbles: true, cancelable: true });
  const evUp = new KeyboardEvent("keyup", { key: "ArrowRight", code: "ArrowRight", keyCode: 39, which: 39, bubbles: true, cancelable: true });
  window.dispatchEvent(evDown);
  document.dispatchEvent(evDown);
  setTimeout(() => {
    window.dispatchEvent(evUp);
    document.dispatchEvent(evUp);
  }, 80);
  return true;
})()
"""


def _extract_game_snapshot(st: dict | None) -> dict:
    """Normalize common field layouts returned by ``window.__game.state()``."""
    if not isinstance(st, dict):
        return {"pos": None, "health": None, "depth": None, "gold": None, "slain": None, "goal": None, "mode": None}

    def _num(v) -> float | None:
        if isinstance(v, bool):
            return None
        if isinstance(v, (int, float)) and math.isfinite(float(v)):
            return float(v)
        return None

    def _pos_from(obj) -> tuple[float, float, float] | None:
        if isinstance(obj, (list, tuple)) and len(obj) >= 2:
            a, b = _num(obj[0]), _num(obj[1])
            c = _num(obj[2]) if len(obj) >= 3 else 0.0
            if a is not None and b is not None and c is not None:
                return (a, b, c)
        if isinstance(obj, dict):
            x = _num(obj.get("x"))
            z = _num(obj.get("z"))
            y = _num(obj.get("y"))
            if x is not None and z is not None:
                return (x, y if y is not None else 0.0, z)
            if x is not None and y is not None:
                return (x, y, 0.0)
        return None

    hero = st.get("hero") if isinstance(st.get("hero"), dict) else None
    player = st.get("player") if isinstance(st.get("player"), dict) else None
    ai_obj = st.get("ai") if isinstance(st.get("ai"), dict) else None

    pos = None
    for cand in (
        hero.get("position") if hero else None,
        hero.get("pos") if hero else None,
        hero,
        player.get("position") if player else None,
        player.get("pos") if player else None,
        player,
        st.get("heroPosition"),
        st.get("hero_position"),
        st.get("heroPos"),
        st.get("hero_pos"),
        st.get("position"),
        st.get("pos"),
        st,
    ):
        pos = _pos_from(cand)
        if pos is not None:
            break

    def _first_num(*vals) -> float | None:
        for v in vals:
            n = _num(v)
            if n is not None:
                return n
        return None

    health = _first_num(
        st.get("health"),
        st.get("hp"),
        st.get("hearts"),
        st.get("heroHealth"),
        st.get("hero_health"),
        hero.get("health") if hero else None,
        hero.get("hp") if hero else None,
        hero.get("hearts") if hero else None,
        player.get("health") if player else None,
        player.get("hp") if player else None,
    )
    depth = _first_num(st.get("depth"), st.get("floor"), st.get("level"), st.get("dungeonDepth"))
    gold = _first_num(
        st.get("gold"),
        st.get("coins"),
        hero.get("gold") if hero else None,
        player.get("gold") if player else None,
    )
    slain = _first_num(
        st.get("slain"),
        st.get("kills"),
        st.get("monstersSlain"),
        st.get("monsters_slain"),
        st.get("enemiesSlain"),
        st.get("enemies_slain"),
    )

    goal = None
    for cand in (
        st.get("goal"),
        st.get("aiGoal"),
        st.get("ai_goal"),
        st.get("currentGoal"),
        st.get("current_goal"),
        st.get("currentAiGoal"),
        st.get("current_ai_goal"),
        ai_obj.get("goal") if ai_obj else None,
        hero.get("goal") if hero else None,
    ):
        if isinstance(cand, str) and cand.strip():
            goal = cand.strip()[:80]
            break

    mode = None
    for cand in (st.get("mode"), st.get("controlMode"), st.get("control_mode"), ai_obj.get("mode") if ai_obj else None):
        if isinstance(cand, str) and cand.strip():
            mode = cand.strip().lower()[:40]
            break

    return {
        "pos": pos,
        "health": health,
        "depth": depth,
        "gold": gold,
        "slain": slain,
        "goal": goal,
        "mode": mode,
    }

_JS_FREEZE_AND_INIT = r"""
(() => {
  const h = window.__VOXEL_HARNESS;
  if (!h) return { ok: false };
  const hasThree = Boolean(h.scene && h.camera && h.renderer);
  const hasDemo = Boolean(h.canvas && typeof h.setTime === "function");
  if (!hasThree && !hasDemo) return { ok: false };
  if (typeof h.setPaused === "function") {
    try { h.setPaused(true); } catch (e) {}
  }
  if (window.__VH_RAF_HOOKED) {
    window.__VH_RAF_FROZEN = true;
  } else if (!window.__VH_RAF_FROZEN) {
    window.__VH_ORIG_RAF = window.requestAnimationFrame;
    window.requestAnimationFrame = () => 0;
    window.__VH_RAF_FROZEN = true;
  }
  if (hasThree) {
    if (h.controls && "enableDamping" in h.controls) {
      h.controls.enableDamping = false;
    }
    if (h.renderer.shadowMap && h.renderer.shadowMap.enabled) {
      h.renderer.render(h.scene, h.camera);
      h.renderer.shadowMap.autoUpdate = false;
    }
    const p = h.camera.position;
    const target = (h.controls && h.controls.target) ? h.controls.target : { x: 0, y: 0, z: 0 };
    const dx = p.x - target.x, dz = p.z - target.z;
    window.__VH_ORBIT = {
      tx: target.x, ty: target.y, tz: target.z,
      radius: Math.max(10, Math.hypot(dx, dz)),
      y: p.y,
    };
  }
  return {
    ok: true,
    hasThree,
    hasDemo,
    kind: h.kind || (hasDemo && !hasThree ? "demoscene" : "diorama"),
    hasSetOrbit: typeof h.setOrbitAngle === "function",
    hasSetTime: typeof h.setTime === "function",
    hasSetSize: typeof h.setSize === "function",
  };
})()
"""


_JS_DEMO_AUDIT = r"""
(() => {
  const h = window.__VOXEL_HARNESS;
  if (!h) return { ok: false, error: "window.__VOXEL_HARNESS missing" };
  let metrics = {};
  if (typeof h.getMetrics === "function") {
    try { metrics = h.getMetrics() || {}; } catch (e) { metrics = { error: String(e) }; }
  }
  const c = h.canvas || (h.renderer && h.renderer.domElement) || document.querySelector("canvas");
  const w = c ? (c.width || 0) : 0;
  const hPx = c ? (c.height || 0) : 0;
  const shaderErrors = Array.isArray(metrics.shader_errors) ? metrics.shader_errors : [];
  return {
    ok: true,
    engine: h.engine || "webgl2-demoscene",
    camera: { type: "ShaderRaymarch", is_perspective: false, near: 0.5, far: 220, far_near_ratio: 440 },
    counts: {
      meshes: 0, instanced_meshes: 0, instances: 0, triangles: 2,
      faces_audited: 0, textured_materials: 0, canvas_textures: 0, transparent_materials: 0,
    },
    bounds: { center: [0, 0, 0], size: [0, 0, 0] },
    duplicate_voxels: 0,
    same_normal_coplanar_pairs: 0,
    doubleside_opposing_pairs: 0,
    coplanar_zfight_pairs: 0,
    duplicate_samples: [],
    coplanar_samples: [],
    demoscene: {
      width: w,
      height: hPx,
      duration: Number(h.duration || metrics.duration || 32.0),
      acts: Array.isArray(h.acts) ? h.acts.length : 1,
      float_fbo: Boolean(metrics.float_fbo),
      audio_supported: Boolean(metrics.audio_supported),
      shader_errors: shaderErrors,
    },
  };
})()
"""


def _js_step_time(sec: float) -> str:
    return f"""
(() => {{
  const h = window.__VOXEL_HARNESS;
  if (!h) return false;
  if (typeof h.setHudVisible === "function") {{
    try {{ h.setHudVisible(false); }} catch (e) {{}}
  }}
  if (typeof h.setTime === "function") {{
    h.setTime({sec:.4f});
  }} else if (typeof h.setOrbitAngle === "function") {{
    h.setOrbitAngle({sec:.4f} * 0.2);
  }}
  if (typeof window.__VH_PUMP_RAF === "function" && !(h.scene && h.camera && h.renderer)) {{
    window.__VH_PUMP_RAF(performance.now());
  }}
  const gl = h.gl || (h.renderer && h.renderer.getContext && h.renderer.getContext());
  if (gl && gl.finish) gl.finish();
  return true;
}})()
"""


def _js_step_angle(rad: float) -> str:
    return f"""
(() => {{
  const h = window.__VOXEL_HARNESS;
  if (!h) return false;
  const rad = {rad:.8f};
  if (typeof h.setOrbitAngle === "function") {{
    h.setOrbitAngle(rad);
  }} else if (window.__VH_ORBIT) {{
    const o = window.__VH_ORBIT;
    h.camera.position.set(o.tx + Math.cos(rad) * o.radius, o.y, o.tz + Math.sin(rad) * o.radius);
    h.camera.lookAt(o.tx, o.ty, o.tz);
  }}
  h.camera.updateMatrixWorld(true);
  h.renderer.render(h.scene, h.camera);
  const gl = h.renderer.getContext && h.renderer.getContext();
  if (gl && gl.finish) gl.finish();
  return true;
}})()
"""


_JS_PERTURB_ON = r"""
(() => {
  const h = window.__VOXEL_HARNESS;
  if (!h) return false;
  const { scene, camera, renderer } = h;
  const saved = {
    near: camera.near,
    sortObjects: renderer.sortObjects,
    orders: [],
    instanced: [],
  };
  camera.near = camera.near * 1.004;
  camera.updateProjectionMatrix();

  const opaque = [];
  scene.traverse((obj) => {
    if (!obj || !obj.visible || !obj.isMesh) return;
    const mats = Array.isArray(obj.material) ? obj.material : [obj.material];
    const isOpaque = mats.every((m) => m && !m.transparent && (m.opacity === undefined || m.opacity >= 0.99));
    if (isOpaque) opaque.push(obj);
  });

  // Reverse opaque mesh draw order (transparent meshes stay untouched so alpha blending stays exact)
  const n = opaque.length;
  for (let i = 0; i < n; i++) {
    const obj = opaque[i];
    saved.orders.push([obj, obj.renderOrder]);
    obj.renderOrder = n - i;
    if (obj.isInstancedMesh && obj.count > 1 && obj.instanceMatrix && obj.instanceMatrix.array) {
      const cnt = obj.count;
      const matCopy = new Float32Array(obj.instanceMatrix.array);
      const colCopy = (obj.instanceColor && obj.instanceColor.array) ? new Float32Array(obj.instanceColor.array) : null;
      saved.instanced.push([obj, matCopy, colCopy]);
      const ma = obj.instanceMatrix.array;
      for (let k = 0; k < cnt; k++) {
        const src = (cnt - 1 - k) * 16;
        const dst = k * 16;
        for (let e = 0; e < 16; e++) ma[dst + e] = matCopy[src + e];
      }
      obj.instanceMatrix.needsUpdate = true;
      if (colCopy) {
        const ca = obj.instanceColor.array;
        for (let k = 0; k < cnt; k++) {
          const src = (cnt - 1 - k) * 3;
          const dst = k * 3;
          ca[dst] = colCopy[src]; ca[dst + 1] = colCopy[src + 1]; ca[dst + 2] = colCopy[src + 2];
        }
        obj.instanceColor.needsUpdate = true;
      }
    }
  }

  window.__VH_PERTURB_SAVED = saved;
  renderer.sortObjects = true;
  renderer.render(scene, camera);
  const gl = renderer.getContext && renderer.getContext();
  if (gl && gl.finish) gl.finish();
  return { opaque_meshes: n, instanced_reversed: saved.instanced.length };
})()
"""

_JS_PERTURB_OFF = r"""
(() => {
  const h = window.__VOXEL_HARNESS;
  const saved = window.__VH_PERTURB_SAVED;
  if (!h || !saved) return false;
  h.camera.near = saved.near;
  h.camera.updateProjectionMatrix();
  h.renderer.sortObjects = saved.sortObjects;
  for (const [obj, order] of saved.orders) {
    obj.renderOrder = order;
  }
  for (const [obj, matCopy, colCopy] of saved.instanced) {
    obj.instanceMatrix.array.set(matCopy);
    obj.instanceMatrix.needsUpdate = true;
    if (colCopy && obj.instanceColor) {
      obj.instanceColor.array.set(colCopy);
      obj.instanceColor.needsUpdate = true;
    }
  }
  window.__VH_PERTURB_SAVED = null;
  return true;
})()
"""


# ---------------------------------------------------------------------------
# Live headless Chrome WebGL runner + turntable z-fighting audit
# ---------------------------------------------------------------------------

def open_html_in_browser(html_path: Path, *, chrome_bin: str | None = None) -> tuple[bool, str]:
    """Open a self-contained HTML scene directly via file:// in a new browser window (no 127.0.0.1 server)."""
    url = html_path.resolve().as_uri()
    chrome = chrome_bin or find_chrome()
    try:
        if chrome:
            subprocess.Popen(
                [chrome, "--new-window", url],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                start_new_session=True,
            )
            return True, url
        return bool(webbrowser.open_new(url)), url
    except OSError:
        return bool(webbrowser.open_new(url)), url


def audit_html_in_chrome(
    html_path: Path,
    *,
    scene_id: str = DEFAULT_SCENE,
    scene_spec: dict | None = None,
    angles: int = DEFAULT_ANGLES,
    viewport: tuple[int, int] = DEFAULT_VIEWPORT,
    hero_viewport: tuple[int, int] = DEFAULT_HERO_VIEWPORT,
    load_timeout: float = DEFAULT_LOAD_TIMEOUT,
    observe_s: float | None = None,
    delta_threshold: int = DEFAULT_DELTA_THRESHOLD,
    min_patch_px: int = DEFAULT_MIN_PATCH_PX,
    hero_out: Path | None = None,
    turntable_out: Path | None = None,
    heatmap_out: Path | None = None,
    chrome_bin: str | None = None,
) -> dict:
    """Render a voxel, WebGL2 demo, or self-playing 3D game HTML file via file:// in headless Chrome."""
    chrome = chrome_bin or find_chrome()
    if not chrome:
        return {"skipped": True, "reason": "Chrome/Chromium binary not found (set CHROME_BIN to enable live WebGL z-fighting audit)"}

    spec = scene_spec if scene_spec is not None else (SCENES.get(scene_id) or {})
    spec_kind = str(spec.get("kind") or "diorama")
    is_demoscene_spec = spec_kind == "demoscene"
    is_game_spec = spec_kind == "game"
    w, h = viewport
    file_url = html_path.resolve().as_uri()

    proc = None
    cdp = None
    with tempfile.TemporaryDirectory(prefix="recipe-voxel-chrome-", ignore_cleanup_errors=True) as prof_dir:
        try:
            cmd = [
                chrome,
                "--headless=new",
                "--no-first-run",
                "--no-default-browser-check",
                "--disable-background-networking",
                "--disable-extensions",
                "--mute-audio",
                "--ignore-gpu-blocklist",
                f"--window-size={w},{h}",
                "--remote-debugging-port=0",
                f"--user-data-dir={prof_dir}",
                "about:blank",
            ]
            proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
            cdp_port = None
            t0 = time.monotonic()
            while time.monotonic() - t0 < 12.0:
                if proc.poll() is not None:
                    err = proc.stderr.read() if proc.stderr else ""
                    return {"skipped": False, "ok": False, "error": f"Chrome exited early ({proc.returncode}): {err[:240]}"}
                line = proc.stderr.readline() if proc.stderr else ""
                m = re.search(r"ws://127\.0\.0\.1:(\d+)/", line)
                if m:
                    cdp_port = int(m.group(1))
                    break
            if not cdp_port:
                return {"skipped": False, "ok": False, "error": "timed out waiting for Chrome DevTools port"}

            pages = json.loads(urllib.request.urlopen(f"http://127.0.0.1:{cdp_port}/json/list", timeout=5).read())
            page = next((p for p in pages if p.get("type") == "page" and p.get("webSocketDebuggerUrl")), None) or pages[0]
            cdp = _CDPClient(page["webSocketDebuggerUrl"], timeout=max(20.0, load_timeout + 10.0))
            cdp.call("Page.enable")
            cdp.call("Runtime.enable")
            try:
                cdp.call("Network.enable")
            except Exception:  # noqa: BLE001
                pass
            cdp.call("Emulation.setDeviceMetricsOverride", {"width": w, "height": h, "deviceScaleFactor": 1, "mobile": False})
            try:
                cdp.call("Page.addScriptToEvaluateOnNewDocument", {"source": _JS_PRELOAD_RAF_HOOK})
            except Exception:  # noqa: BLE001
                pass

            cdp.call("Page.navigate", {"url": file_url})

            console_errors: list[str] = []
            page_exceptions: list[str] = []
            _strip_file_url = lambda s: re.sub(r"file://[^\s)]*/([^/\s)]+)", r"\1", s)

            def _drain_cdp_errors() -> None:
                for ev in cdp.events:
                    mname = ev.get("method")
                    params = ev.get("params") or {}
                    if mname == "Runtime.exceptionThrown":
                        ex = params.get("exceptionDetails") or {}
                        msg = _strip_file_url(str((ex.get("exception") or {}).get("description") or ex.get("text") or "JS exception"))[:240]
                        if msg and msg not in page_exceptions:
                            page_exceptions.append(msg)
                    elif mname == "Runtime.consoleAPICalled" and params.get("type") == "error":
                        args = params.get("args") or []
                        txt = " ".join(str(a.get("value") or a.get("description") or "") for a in args).strip()
                        if txt:
                            clean = _strip_file_url(txt)[:240]
                            if clean not in console_errors:
                                console_errors.append(clean)
                    elif mname == "Network.loadingFailed":
                        if params.get("canceled"):
                            continue
                        err_txt = str(params.get("errorText") or "loadingFailed")
                        rtype = str(params.get("type") or "")
                        if rtype in ("Script", "Document", "Fetch", "XHR", "") and err_txt:
                            msg = f"network {rtype or 'resource'} failed: {err_txt}"[:240]
                            if msg not in console_errors:
                                console_errors.append(msg)
                cdp.events.clear()

            if is_game_spec:
                has_canvas = False
                has_game_api = False
                has_game_state = False
                has_game_act = False
                last_poll: dict = {}
                wait_t0 = time.monotonic()
                while time.monotonic() - wait_t0 < load_timeout:
                    st = cdp.eval_json(_JS_GAME_POLL)
                    if isinstance(st, dict):
                        last_poll = st
                        has_canvas = bool(st.get("hasCanvas"))
                        has_game_api = bool(st.get("hasGame"))
                        has_game_state = bool(st.get("hasState"))
                        has_game_act = bool(st.get("hasAct"))
                        if has_canvas and has_game_state:
                            break
                        if (
                            st.get("ready") == "complete"
                            and (time.monotonic() - wait_t0) >= 3.0
                            and any(ev.get("method") == "Runtime.exceptionThrown" for ev in cdp.events)
                        ):
                            break
                    time.sleep(0.25)

                _drain_cdp_errors()
                if not has_canvas:
                    shot_b64 = (cdp.call("Page.captureScreenshot", {"format": "png"})).get("data", "")
                    rich = {"unique_colors": 0, "luma_std": 0.0}
                    saved_hero = None
                    if shot_b64:
                        raw_shot = base64.b64decode(shot_b64)
                        if hero_out is not None:
                            hero_out.write_bytes(raw_shot)
                            saved_hero = hero_out.name
                        rw, rh, rgb = decode_png_rgb(raw_shot)
                        rich = frame_richness(rgb, rw, rh)
                    detail = (
                        f" (exceptions: {page_exceptions[0]})"
                        if page_exceptions
                        else (f" (console: {console_errors[0]})" if console_errors else "")
                    )
                    return {
                        "skipped": False,
                        "ok": False,
                        "has_harness": False,
                        "has_canvas": False,
                        "console_errors": console_errors,
                        "page_exceptions": page_exceptions,
                        "richness": rich,
                        "hero_png": saved_hero,
                        "error": f"game did not render a WebGL canvas within {load_timeout:.0f}s{detail}",
                    }

                # Let attract mode play live and sample frames + window.__game.state() across observe_s
                total_obs = max(1.2, float(observe_s if observe_s is not None else (spec.get("observe_s") or 12.0)))
                warmup_s = min(1.5, total_obs * 0.15)
                if warmup_s > 0:
                    time.sleep(warmup_s)
                n_frames = max(2, int(angles))
                step_s = max(0.15, (total_obs - warmup_s) / max(n_frames - 1, 1))
                hero_idx = min(n_frames - 1, max(1, n_frames // 2))

                obs_t0 = time.monotonic()
                poll0 = cdp.eval_json(_JS_GAME_POLL) or last_poll
                raf_start = int(poll0.get("rafCount") or 0) if isinstance(poll0, dict) else 0

                per_angle: list[dict] = []
                sheet_frames: list[tuple[int | str, int, int, bytearray]] = []
                snapshots: list[dict] = []
                state_errors: list[str] = []

                for idx in range(n_frames):
                    if idx > 0:
                        time.sleep(step_s)
                    elapsed_s = time.monotonic() - obs_t0 + warmup_s
                    poll = cdp.eval_json(_JS_GAME_POLL) or {}
                    if isinstance(poll, dict):
                        has_game_api = has_game_api or bool(poll.get("hasGame"))
                        has_game_state = has_game_state or bool(poll.get("hasState"))
                        has_game_act = has_game_act or bool(poll.get("hasAct"))
                        if poll.get("stateErr"):
                            state_errors.append(str(poll["stateErr"]))
                        snap = _extract_game_snapshot(poll.get("state"))
                        snap["t"] = round(elapsed_s, 2)
                        snapshots.append(snap)

                    png_a = base64.b64decode(cdp.call("Page.captureScreenshot", {"format": "png"})["data"])
                    fw, fh, rgb_a = decode_png_rgb(png_a)
                    rich = frame_richness(rgb_a, fw, fh)
                    lbl = f"T {int(round(elapsed_s)):02d}S"
                    per_angle.append(
                        {
                            "deg": int(round(elapsed_s)),
                            "time_s": round(elapsed_s, 2),
                            "label": lbl,
                            "raw_diff_px": 0,
                            "zfight_px": 0,
                            "zfight_patches": 0,
                            "max_patch_px": 0,
                            "zfight_pct": 0.0,
                            "unique_colors": rich["unique_colors"],
                            "luma_std": rich["luma_std"],
                        }
                    )
                    sheet_frames.append((lbl, fw, fh, rgb_a))

                    if idx == hero_idx and hero_out is not None:
                        hw, hh = hero_viewport
                        cdp.call("Emulation.setDeviceMetricsOverride", {"width": hw, "height": hh, "deviceScaleFactor": 1, "mobile": False})
                        try:
                            cdp.eval_json(
                                "new Promise(r => { window.dispatchEvent(new Event('resize')); "
                                "requestAnimationFrame(() => requestAnimationFrame(() => r(true))); })",
                                await_promise=True,
                            )
                        except Exception:  # noqa: BLE001
                            time.sleep(0.15)
                        hero_png = base64.b64decode(cdp.call("Page.captureScreenshot", {"format": "png"})["data"])
                        hero_out.write_bytes(hero_png)
                        cdp.call("Emulation.setDeviceMetricsOverride", {"width": w, "height": h, "deviceScaleFactor": 1, "mobile": False})
                        try:
                            cdp.eval_json(
                                "new Promise(r => { window.dispatchEvent(new Event('resize')); "
                                "requestAnimationFrame(() => r(true)); })",
                                await_promise=True,
                            )
                        except Exception:  # noqa: BLE001
                            pass

                obs_elapsed = max(0.1, time.monotonic() - obs_t0)
                poll_end = cdp.eval_json(_JS_GAME_POLL) or {}
                raf_end = int(poll_end.get("rafCount") or 0) if isinstance(poll_end, dict) else raf_start
                raf_frames = max(0, raf_end - raf_start)
                approx_fps = round(raf_frames / obs_elapsed, 1)

                # Non-destructive first-input handover probe after all attract screenshots are captured
                handover_mode = None
                try:
                    cdp.eval_json(_JS_GAME_HANDOVER_KEY)
                    time.sleep(0.25)
                    poll_after = cdp.eval_json(_JS_GAME_POLL) or {}
                    if isinstance(poll_after, dict):
                        handover_mode = _extract_game_snapshot(poll_after.get("state")).get("mode")
                except Exception:  # noqa: BLE001
                    pass

                _drain_cdp_errors()

                if turntable_out and sheet_frames:
                    turntable_out.write_bytes(render_turntable_sheet(sheet_frames))

                motion_deltas = [
                    mean_abs_diff(sheet_frames[i][3], sheet_frames[i + 1][3])
                    for i in range(len(sheet_frames) - 1)
                ]
                avg_motion = round(sum(motion_deltas) / len(motion_deltas), 2) if motion_deltas else 0.0
                max_motion = max(motion_deltas) if motion_deltas else 0.0
                min_motion = min(motion_deltas) if motion_deltas else 0.0

                positions = [s["pos"] for s in snapshots if s.get("pos") is not None]
                hero_distance = 0.0
                hero_displacement = 0.0
                if len(positions) >= 2:
                    p0 = positions[0]
                    for i in range(1, len(positions)):
                        a, b = positions[i - 1], positions[i]
                        hero_distance += math.sqrt((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2 + (b[2] - a[2]) ** 2)
                        disp = math.sqrt((b[0] - p0[0]) ** 2 + (b[1] - p0[1]) ** 2 + (b[2] - p0[2]) ** 2)
                        if disp > hero_displacement:
                            hero_displacement = disp
                hero_distance = round(hero_distance, 3)
                hero_displacement = round(hero_displacement, 3)

                modes_seen = [s["mode"] for s in snapshots if s.get("mode")]
                initial_mode = modes_seen[0] if modes_seen else None
                goals_seen: list[str] = []
                for s in snapshots:
                    g_lbl = s.get("goal")
                    if g_lbl and g_lbl not in goals_seen:
                        goals_seen.append(g_lbl)
                slain_vals = [s["slain"] for s in snapshots if s.get("slain") is not None]
                gold_vals = [s["gold"] for s in snapshots if s.get("gold") is not None]
                depth_vals = [s["depth"] for s in snapshots if s.get("depth") is not None]
                handover_ok = bool(
                    handover_mode
                    and handover_mode != initial_mode
                    and handover_mode in ("player", "manual", "human", "user")
                )

                min_colors = min((a["unique_colors"] for a in per_angle), default=0)
                min_luma_std = min((a["luma_std"] for a in per_angle), default=0.0)
                game_info = {
                    "has_game_api": has_game_api,
                    "has_game_state": has_game_state,
                    "has_game_act": has_game_act,
                    "state_errors": state_errors[:4],
                    "raf_frames": raf_frames,
                    "approx_fps": approx_fps,
                    "observe_s": round(obs_elapsed, 2),
                    "initial_mode": initial_mode,
                    "handover_mode": handover_mode,
                    "handover_ok": handover_ok,
                    "positions_sampled": len(positions),
                    "hero_distance": hero_distance,
                    "hero_displacement": hero_displacement,
                    "goals_seen": goals_seen[:8],
                    "max_slain": int(max(slain_vals)) if slain_vals else None,
                    "max_gold": int(max(gold_vals)) if gold_vals else None,
                    "max_depth": int(max(depth_vals)) if depth_vals else None,
                    "min_motion_delta": min_motion,
                    "max_motion_delta": max_motion,
                    "avg_motion_delta": avg_motion,
                }
                return {
                    "skipped": False,
                    "ok": True,
                    "has_harness": bool(has_canvas and has_game_state),
                    "has_canvas": has_canvas,
                    "engine": "threejs-game",
                    "console_errors": console_errors,
                    "page_exceptions": page_exceptions,
                    "geometry": {
                        "ok": True,
                        "engine": "threejs-game",
                        "camera": {"type": "IsometricGame", "is_perspective": False, "near": 0.5, "far": 220, "far_near_ratio": 440},
                        "counts": {
                            "meshes": 0, "instanced_meshes": 0, "instances": 0, "triangles": 0,
                            "faces_audited": 0, "textured_materials": 0, "canvas_textures": 0, "transparent_materials": 0,
                        },
                        "duplicate_voxels": 0,
                        "same_normal_coplanar_pairs": 0,
                        "doubleside_opposing_pairs": 0,
                        "coplanar_zfight_pairs": 0,
                        "game": game_info,
                    },
                    "game": game_info,
                    "angles": per_angle,
                    "max_angle_zfight_px": 0,
                    "total_zfight_px": 0,
                    "total_zfight_patches": 0,
                    "min_unique_colors": min_colors,
                    "min_luma_std": min_luma_std,
                    "min_orbit_delta": avg_motion,
                    "hero_png": hero_out.name if (hero_out and hero_out.is_file()) else None,
                    "turntable_png": turntable_out.name if (turntable_out and turntable_out.is_file()) else None,
                    "heatmap_png": None,
                }

            # Wait for window.__VOXEL_HARNESS (or fail fast once a fatal page exception lands)
            ready = False
            has_harness = False
            has_canvas = False
            wait_t0 = time.monotonic()
            while time.monotonic() - wait_t0 < load_timeout:
                st = cdp.eval_json(
                    "(() => ({"
                    "  ready: document.readyState,"
                    "  harness: Boolean(window.__VOXEL_HARNESS && ("
                    "    (window.__VOXEL_HARNESS.scene && window.__VOXEL_HARNESS.renderer && window.__VOXEL_HARNESS.camera) ||"
                    "    (window.__VOXEL_HARNESS.canvas && typeof window.__VOXEL_HARNESS.setTime === 'function')"
                    "  )),"
                    "  canvas: Boolean(document.querySelector('canvas'))"
                    "}))()"
                )
                if isinstance(st, dict):
                    has_canvas = bool(st.get("canvas"))
                    if st.get("harness"):
                        ready = True
                        has_harness = True
                        break
                    if (
                        st.get("ready") == "complete"
                        and (time.monotonic() - wait_t0) >= 3.0
                        and any(ev.get("method") == "Runtime.exceptionThrown" for ev in cdp.events)
                    ):
                        break
                time.sleep(0.25)

            # Allow 2 animation frames so procedural textures and initial shadow map settle
            if ready or has_canvas:
                try:
                    cdp.eval_json(
                        "new Promise(r => requestAnimationFrame(() => requestAnimationFrame(() => r(true))))",
                        await_promise=True,
                    )
                except Exception:  # noqa: BLE001
                    pass

            _drain_cdp_errors()

            if not has_harness:
                # Capture and persist a diagnostic screenshot even when the scene crashed or missed the hook
                shot_b64 = (cdp.call("Page.captureScreenshot", {"format": "png"})).get("data", "")
                rich = {"unique_colors": 0, "luma_std": 0.0}
                saved_hero = None
                if shot_b64:
                    raw_shot = base64.b64decode(shot_b64)
                    if hero_out is not None:
                        hero_out.write_bytes(raw_shot)
                        saved_hero = hero_out.name
                    rw, rh, rgb = decode_png_rgb(raw_shot)
                    rich = frame_richness(rgb, rw, rh)
                detail = (
                    f" (exceptions: {page_exceptions[0]})"
                    if page_exceptions
                    else (f" (console: {console_errors[0]})" if console_errors else "")
                )
                return {
                    "skipped": False,
                    "ok": False,
                    "has_harness": False,
                    "has_canvas": has_canvas,
                    "console_errors": console_errors,
                    "page_exceptions": page_exceptions,
                    "richness": rich,
                    "hero_png": saved_hero,
                    "error": f"scene did not expose window.__VOXEL_HARNESS within {load_timeout:.0f}s{detail}",
                }

            # Freeze animations and initialize deterministic stepping
            init_info = cdp.eval_json(_JS_FREEZE_AND_INIT) or {}
            has_three = bool(isinstance(init_info, dict) and init_info.get("hasThree"))
            is_demoscene = bool(
                is_demoscene_spec
                or (isinstance(init_info, dict) and (init_info.get("kind") == "demoscene" or (init_info.get("hasDemo") and not has_three)))
            )

            # Capture high-resolution establishing hero screenshot for recipe/target pages
            if hero_out is not None:
                hw, hh = hero_viewport
                hero_t = spec.get("hero_time")
                cdp.call("Emulation.setDeviceMetricsOverride", {"width": hw, "height": hh, "deviceScaleFactor": 1, "mobile": False})
                hero_time_js = (
                    f'if (typeof h.setTime === "function") {{ h.setTime({float(hero_t):.4f}); }}'
                    if (is_demoscene and hero_t is not None)
                    else ""
                )
                cdp.eval_json(
                    f"""(() => {{
                      const h = window.__VOXEL_HARNESS;
                      if (!h) return false;
                      if (typeof h.setHudVisible === "function") {{
                        try {{ h.setHudVisible(false); }} catch (e) {{}}
                      }}
                      if (typeof h.setSize === "function") {{
                        h.setSize({hw}, {hh});
                        {hero_time_js}
                        if (typeof window.__VH_PUMP_RAF === "function" && !(h.scene && h.camera && h.renderer)) {{
                          window.__VH_PUMP_RAF(performance.now());
                        }}
                      }} else if (h.renderer && h.camera && h.scene) {{
                        h.camera.aspect = {hw} / {hh};
                        h.camera.updateProjectionMatrix();
                        h.renderer.setSize({hw}, {hh}, false);
                        h.renderer.domElement.style.width = "{hw}px";
                        h.renderer.domElement.style.height = "{hh}px";
                        {hero_time_js}
                        h.camera.updateMatrixWorld(true);
                        h.renderer.render(h.scene, h.camera);
                      }}
                      const gl = h.gl || (h.renderer && h.renderer.getContext && h.renderer.getContext());
                      if (gl && gl.finish) gl.finish();
                      return true;
                    }})()"""
                )
                hero_png = base64.b64decode(cdp.call("Page.captureScreenshot", {"format": "png"})["data"])
                hero_out.write_bytes(hero_png)
                cdp.call("Emulation.setDeviceMetricsOverride", {"width": w, "height": h, "deviceScaleFactor": 1, "mobile": False})
                cdp.eval_json(
                    f"""(() => {{
                      const h = window.__VOXEL_HARNESS;
                      if (!h) return false;
                      if (typeof h.setSize === "function") {{
                        h.setSize({w}, {h});
                        if (typeof window.__VH_PUMP_RAF === "function" && !(h.scene && h.camera && h.renderer)) {{
                          window.__VH_PUMP_RAF(performance.now());
                        }}
                      }} else if (h.renderer && h.camera && h.scene) {{
                        h.camera.aspect = {w} / {h};
                        h.camera.updateProjectionMatrix();
                        h.renderer.setSize({w}, {h}, false);
                        h.renderer.domElement.style.width = "{w}px";
                        h.renderer.domElement.style.height = "{h}px";
                        h.camera.updateMatrixWorld(true);
                        h.renderer.render(h.scene, h.camera);
                      }}
                      const gl = h.gl || (h.renderer && h.renderer.getContext && h.renderer.getContext());
                      if (gl && gl.finish) gl.finish();
                      return true;
                    }})()"""
                )

            # Layer 2: Scene-graph geometry audit (Three.js) or WebGL2 shader/demoscene metrics audit
            geom = cdp.eval_json(_JS_GEOM_AUDIT if has_three else _JS_DEMO_AUDIT)
            if not isinstance(geom, dict) or not geom.get("ok"):
                return {
                    "skipped": False,
                    "ok": False,
                    "has_harness": True,
                    "console_errors": console_errors,
                    "page_exceptions": page_exceptions,
                    "error": f"geometry audit failed: {geom}",
                }
            if has_three and is_demoscene:
                demo_meta = cdp.eval_json(_JS_DEMO_AUDIT)
                if isinstance(demo_meta, dict) and demo_meta.get("demoscene"):
                    geom["demoscene"] = demo_meta["demoscene"]

            # Layer 3: Storyboard sweep (demoscene) OR 360-degree orbital z-fighting perturbation (diorama)
            n_angles = max(2, int(angles))
            per_angle: list[dict] = []
            sheet_frames: list[tuple[int | str, int, int, bytearray]] = []
            worst_zfight: tuple[int, int, int, int, bytearray, bytearray] | None = None

            if is_demoscene:
                dur = float(spec.get("duration") or ((geom.get("demoscene") or {}).get("duration")) or 32.0)
                raw_times = list(spec.get("storyboard_times") or [])
                raw_labels = list(spec.get("storyboard_labels") or [])
                if len(raw_times) != n_angles:
                    raw_times = [round((idx + 0.5) * dur / n_angles, 2) for idx in range(n_angles)]
                for idx, sec in enumerate(raw_times):
                    act_num = min(4, int(float(sec) // max(dur / 4.0, 1.0)) + 1)
                    lbl = str(raw_labels[idx]) if idx < len(raw_labels) else f"T {int(round(float(sec))):02d}S"
                    cdp.eval_json(_js_step_time(float(sec)))
                    png_a = base64.b64decode(cdp.call("Page.captureScreenshot", {"format": "png"})["data"])
                    fw, fh, rgb_a = decode_png_rgb(png_a)
                    if has_three:
                        cdp.eval_json(_JS_PERTURB_ON)
                        png_b = base64.b64decode(cdp.call("Page.captureScreenshot", {"format": "png"})["data"])
                        cdp.eval_json(_JS_PERTURB_OFF)
                        _, _, rgb_b = decode_png_rgb(png_b)
                        diff = diff_zfight_frames(
                            rgb_a, rgb_b, fw, fh, delta_threshold=delta_threshold, min_patch_px=min_patch_px
                        )
                    else:
                        diff = {
                            "raw_diff_px": 0, "zfight_px": 0, "zfight_patches": 0,
                            "max_patch_px": 0, "zfight_pct": 0.0, "mask": bytearray(fw * fh),
                        }
                    rich = frame_richness(rgb_a, fw, fh)
                    per_angle.append(
                        {
                            "deg": int(round(float(sec))),
                            "time_s": round(float(sec), 2),
                            "act": act_num,
                            "label": lbl,
                            "raw_diff_px": diff["raw_diff_px"],
                            "zfight_px": diff["zfight_px"],
                            "zfight_patches": diff["zfight_patches"],
                            "max_patch_px": diff["max_patch_px"],
                            "zfight_pct": diff["zfight_pct"],
                            "unique_colors": rich["unique_colors"],
                            "luma_std": rich["luma_std"],
                        }
                    )
                    sheet_frames.append((lbl, fw, fh, rgb_a))
                    if diff["zfight_px"] > 0 and (worst_zfight is None or diff["zfight_px"] > worst_zfight[0]):
                        worst_zfight = (diff["zfight_px"], int(round(float(sec))), fw, fh, rgb_a, diff["mask"])
            else:
                for idx in range(n_angles):
                    deg = round(idx * 360.0 / n_angles)
                    rad = idx * (2.0 * math.pi / n_angles)
                    cdp.eval_json(_js_step_angle(rad))
                    png_a = base64.b64decode(cdp.call("Page.captureScreenshot", {"format": "png"})["data"])
                    cdp.eval_json(_JS_PERTURB_ON)
                    png_b = base64.b64decode(cdp.call("Page.captureScreenshot", {"format": "png"})["data"])
                    cdp.eval_json(_JS_PERTURB_OFF)

                    fw, fh, rgb_a = decode_png_rgb(png_a)
                    _, _, rgb_b = decode_png_rgb(png_b)
                    diff = diff_zfight_frames(
                        rgb_a, rgb_b, fw, fh, delta_threshold=delta_threshold, min_patch_px=min_patch_px
                    )
                    rich = frame_richness(rgb_a, fw, fh)
                    per_angle.append(
                        {
                            "deg": deg,
                            "raw_diff_px": diff["raw_diff_px"],
                            "zfight_px": diff["zfight_px"],
                            "zfight_patches": diff["zfight_patches"],
                            "max_patch_px": diff["max_patch_px"],
                            "zfight_pct": diff["zfight_pct"],
                            "unique_colors": rich["unique_colors"],
                            "luma_std": rich["luma_std"],
                        }
                    )
                    sheet_frames.append((deg, fw, fh, rgb_a))
                    if diff["zfight_px"] > 0 and (worst_zfight is None or diff["zfight_px"] > worst_zfight[0]):
                        worst_zfight = (diff["zfight_px"], deg, fw, fh, rgb_a, diff["mask"])

            # Check 3D orbital continuity (diorama) or temporal dynamism (demoscene)
            orbit_deltas: list[float] = []
            if is_demoscene and len(sheet_frames) >= 4:
                for i in range(0, len(sheet_frames) - 1):
                    orbit_deltas.append(mean_abs_diff(sheet_frames[i][3], sheet_frames[i + 1][3]))
            elif len(sheet_frames) >= 4:
                q_idx = len(sheet_frames) // 4
                h_idx = len(sheet_frames) // 2
                orbit_deltas.append(mean_abs_diff(sheet_frames[0][3], sheet_frames[q_idx][3]))
                orbit_deltas.append(mean_abs_diff(sheet_frames[0][3], sheet_frames[h_idx][3]))
            elif len(sheet_frames) >= 2:
                orbit_deltas.append(mean_abs_diff(sheet_frames[0][3], sheet_frames[1][3]))

            if turntable_out and sheet_frames:
                turntable_out.write_bytes(render_turntable_sheet(sheet_frames))
            if heatmap_out and worst_zfight is not None:
                zf_px, deg, fw, fh, rgb_a, mask = worst_zfight
                heatmap_out.write_bytes(render_zfight_heatmap(rgb_a, mask, fw, fh, deg, zf_px))

            # Collect any late runtime errors from stepping/rendering
            for ev in cdp.events:
                if ev.get("method") == "Runtime.exceptionThrown":
                    ex = (ev.get("params") or {}).get("exceptionDetails") or {}
                    msg = _strip_file_url(str((ex.get("exception") or {}).get("description") or ex.get("text") or "JS exception"))[:240]
                    if msg not in page_exceptions:
                        page_exceptions.append(msg)

            max_angle_zf = max((a["zfight_px"] for a in per_angle), default=0)
            total_zf_px = sum(a["zfight_px"] for a in per_angle)
            total_zf_patches = sum(a["zfight_patches"] for a in per_angle)
            min_colors = min((a["unique_colors"] for a in per_angle), default=0)
            min_luma_std = min((a["luma_std"] for a in per_angle), default=0.0)
            min_orbit_delta = min(orbit_deltas) if orbit_deltas else 0.0

            return {
                "skipped": False,
                "ok": True,
                "has_harness": True,
                "console_errors": console_errors,
                "page_exceptions": page_exceptions,
                "geometry": geom,
                "angles": per_angle,
                "max_angle_zfight_px": max_angle_zf,
                "total_zfight_px": total_zf_px,
                "total_zfight_patches": total_zf_patches,
                "min_unique_colors": min_colors,
                "min_luma_std": min_luma_std,
                "min_orbit_delta": min_orbit_delta,
                "hero_png": hero_out.name if (hero_out and hero_out.is_file()) else None,
                "turntable_png": turntable_out.name if (turntable_out and turntable_out.is_file()) else None,
                "heatmap_png": heatmap_out.name if (heatmap_out and heatmap_out.is_file()) else None,
            }
        except Exception as exc:  # noqa: BLE001
            clean_msg = re.sub(r"file://[^\s)]*/([^/\s)]+)", r"\1", str(exc))[:320]
            pe = list(locals().get("page_exceptions") or [])
            ce = list(locals().get("console_errors") or [])
            if clean_msg and clean_msg not in pe:
                pe.append(clean_msg)
            return {
                "skipped": False,
                "ok": False,
                "has_harness": bool(locals().get("has_harness")),
                "console_errors": ce,
                "page_exceptions": pe,
                "hero_png": hero_out.name if (hero_out and hero_out.is_file()) else None,
                "error": clean_msg,
            }
        finally:
            if cdp is not None:
                cdp.close()
            if proc is not None:
                try:
                    proc.terminate()
                    proc.wait(timeout=4)
                except Exception:  # noqa: BLE001
                    try:
                        proc.kill()
                        proc.wait(timeout=2)
                    except Exception:  # noqa: BLE001
                        pass
                for pipe in (proc.stdout, proc.stderr):
                    if pipe is not None:
                        try:
                            pipe.close()
                        except OSError:
                            pass


def evaluate_html_file(
    html_path: Path,
    *,
    scene_id: str = DEFAULT_SCENE,
    scene_spec: dict | None = None,
    render: bool = True,
    angles: int = DEFAULT_ANGLES,
    viewport: tuple[int, int] = DEFAULT_VIEWPORT,
    load_timeout: float = DEFAULT_LOAD_TIMEOUT,
    observe_s: float | None = None,
    delta_threshold: int = DEFAULT_DELTA_THRESHOLD,
    min_patch_px: int = DEFAULT_MIN_PATCH_PX,
    max_zfight_px: int = DEFAULT_MAX_ZFIGHT_PX,
    max_duplicate_voxels: int = DEFAULT_MAX_DUPLICATE_VOXELS,
    max_coplanar_pairs: int = DEFAULT_MAX_COPLANAR_PAIRS,
    out_dir: Path | None = None,
    stem: str | None = None,
    chrome_bin: str | None = None,
) -> dict:
    """Run static + live WebGL geometry/demoscene/game evaluation on an HTML scene file."""
    html = html_path.read_text(encoding="utf-8", errors="replace")
    static = validate_html(html, scene_id=scene_id, scene_spec=scene_spec)
    reasons = list(static["errors"])

    artifact_dir = out_dir or html_path.parent
    prefix = stem or html_path.stem
    hero_out = artifact_dir / f"{prefix}.hero.png"
    turntable_out = artifact_dir / f"{prefix}.turntable.png"
    heatmap_out = artifact_dir / f"{prefix}.zfight-heatmap.png"

    live: dict = {"skipped": True, "reason": "render disabled"}
    low_html = html.lower()
    can_render = bool(html.strip()) and ("<script" in low_html or "<html" in low_html or "<!doctype html" in low_html)
    if render:
        for stale in (hero_out, turntable_out, heatmap_out):
            if stale.is_file():
                try:
                    stale.unlink()
                except OSError:
                    pass
    if render and can_render:
        live = audit_html_in_chrome(
            html_path,
            scene_id=scene_id,
            scene_spec=scene_spec,
            angles=angles,
            viewport=viewport,
            load_timeout=load_timeout,
            observe_s=observe_s,
            delta_threshold=delta_threshold,
            min_patch_px=min_patch_px,
            hero_out=hero_out,
            turntable_out=turntable_out,
            heatmap_out=heatmap_out,
            chrome_bin=chrome_bin,
        )
        if not live.get("skipped"):
            if not live.get("ok"):
                reasons.append(live.get("error") or "live WebGL render failed")
            else:
                if live.get("page_exceptions"):
                    reasons.append(f"JS exception: {live['page_exceptions'][0]}")
                if live.get("console_errors"):
                    reasons.append(f"console error: {live['console_errors'][0]}")
                geom = live.get("geometry") or {}
                shader_errs = list((geom.get("demoscene") or {}).get("shader_errors") or [])
                live["shader_errors"] = shader_errs
                if geom.get("engine"):
                    live["engine"] = geom.get("engine")
                if shader_errs:
                    reasons.append(f"WebGL shader error: {shader_errs[0]}")
                if static.get("kind") == "game":
                    ginfo = live.get("game") or geom.get("game") or {}
                    if not ginfo.get("has_game_state") or not ginfo.get("has_game_act"):
                        reasons.append("missing window.__game with state() and act(name, args)")
                    if ginfo.get("state_errors"):
                        reasons.append(f"window.__game.state() error: {ginfo['state_errors'][0]}")
                    if live.get("min_unique_colors", 0) < 12 or live.get("min_luma_std", 0.0) < 6.0:
                        reasons.append(
                            f"blank or flat render (colors={live.get('min_unique_colors')}, luma_std={live.get('min_luma_std')})"
                        )
                    if int(ginfo.get("raf_frames") or 0) < 4:
                        reasons.append(f"game loop stalled (raf_frames={ginfo.get('raf_frames', 0)})")
                    if float(ginfo.get("max_motion_delta") or 0.0) < 1.5:
                        reasons.append(
                            f"game frames did not animate (max_motion_delta={ginfo.get('max_motion_delta', 0.0)})"
                        )
                    if ginfo.get("initial_mode") in ("player", "manual", "human"):
                        reasons.append(f"game did not start in attract mode (initial_mode={ginfo.get('initial_mode')})")
                    if int(ginfo.get("positions_sampled") or 0) >= 2 and float(ginfo.get("hero_distance") or 0.0) < 0.01:
                        reasons.append("attract AI hero did not move during observation")
                else:
                    cam = geom.get("camera") or {}
                    if cam.get("is_perspective"):
                        if cam.get("near", 1.0) < 0.05:
                            reasons.append(f"live camera near too small ({cam.get('near')} < 0.05)")
                        elif cam.get("far_near_ratio", 0.0) > 5000:
                            reasons.append(f"live camera far/near ratio too large ({cam.get('far_near_ratio')} > 5000)")
                    if live.get("min_unique_colors", 0) < 12 or live.get("min_luma_std", 0.0) < 6.0:
                        reasons.append(
                            f"blank or flat render (colors={live.get('min_unique_colors')}, luma_std={live.get('min_luma_std')})"
                        )
                    if live.get("min_orbit_delta", 0.0) < 2.0:
                        lbl_motion = "demo timeline did not animate" if static.get("kind") == "demoscene" else "camera did not orbit in 3D"
                        reasons.append(f"{lbl_motion} (min_orbit_delta={live.get('min_orbit_delta')})")
                    dups = int(geom.get("duplicate_voxels") or 0)
                    if dups > max_duplicate_voxels:
                        reasons.append(f"duplicate/overlapping voxels ({dups} > {max_duplicate_voxels})")
                    cop = int(geom.get("coplanar_zfight_pairs") or 0)
                    if cop > max_coplanar_pairs:
                        reasons.append(
                            f"coplanar z-fighting face pairs ({cop} = "
                            f"{geom.get('same_normal_coplanar_pairs', 0)} same-normal + "
                            f"{geom.get('doubleside_opposing_pairs', 0)} doubleside-opposing > {max_coplanar_pairs})"
                        )
                    max_zf = int(live.get("max_angle_zfight_px") or 0)
                    if max_zf >= max_zfight_px:
                        reasons.append(
                            f"visual z-fighting detected during 3D rotation (worst angle {max_zf} px across "
                            f"{live.get('total_zfight_patches', 0)} patches, threshold {max_zfight_px} px)"
                        )

    return {
        "ok": not reasons,
        "reasons": reasons,
        "scene_id": scene_id,
        "html_file": str(html_path),
        "static": static,
        "live": live,
    }


# ---------------------------------------------------------------------------
# Harness check entrypoint (OpenAI-compatible LLM generation + evaluation)
# ---------------------------------------------------------------------------

def _run_one_mode(
    target: Target,
    scene: dict,
    run_dir: Path,
    name: str,
    *,
    thinking: bool,
    max_tokens: int,
    temp: float | None,
    top_p: float | None,
    seed: int,
    timeout: float,
    render: bool,
    angles: int,
    viewport: tuple[int, int],
    load_timeout: float,
    observe_s: float | None = None,
    delta_threshold: int,
    min_patch_px: int,
    max_zfight_px: int,
    max_duplicate_voxels: int,
    max_coplanar_pairs: int,
    reasoning_effort: str | None = None,
    thinking_budget: int | None = None,
    max_repairs: int = DEFAULT_MAX_REPAIRS,
    repair_max_tokens: int = DEFAULT_REPAIR_MAX_TOKENS,
    repair_thinking_budget: int | None = None,
    context_length: int | None = None,
    max_output_tokens: int | None = None,
    supports_thinking_budget: bool = False,
    supported_efforts: list[str] | None = None,
    thinking_switch: bool | None = None,
) -> dict:
    mode = "thinking" if thinking else "direct"
    stem = f"{name}.{mode}"
    art_suffixes = (".scene.html", ".hero.png", ".turntable.png", ".zfight-heatmap.png")
    eff_list = list(supported_efforts or [])
    info_limits = {"context_length": context_length, "max_output_tokens": max_output_tokens}

    def _clear_arts(directory: Path) -> None:
        for suf in art_suffixes:
            p = directory / f"{stem}{suf}"
            if p.is_file():
                try:
                    p.unlink()
                except OSError:
                    pass

    def _copy_arts(src_dir: Path, dst_dir: Path) -> None:
        _clear_arts(dst_dir)
        for suf in art_suffixes:
            p = src_dir / f"{stem}{suf}"
            if p.is_file():
                shutil.copy2(p, dst_dir / f"{stem}{suf}")

    def _stream_and_eval(
        messages: list[dict[str, str]],
        *,
        att_thinking: bool,
        att_max_tokens: int,
        att_tb: int | None,
        att_effort: str | None,
        att_temp: float | None,
        att_seed: int,
    ) -> tuple[dict, str]:
        extra: dict = {
            "max_tokens": int(att_max_tokens),
            "seed": int(att_seed),
            "chat_template_kwargs": {"enable_thinking": att_thinking},
        }
        if not target.feature("thinking", True):
            extra.pop("chat_template_kwargs", None)
        if att_effort:
            extra["reasoning_effort"] = att_effort
        if att_tb is not None and int(att_tb) > 0:
            extra["thinking_budget"] = int(att_tb)
        if not target.feature("sampling"):
            extra["temperature"] = 0
        else:
            if att_temp is not None:
                extra["temperature"] = att_temp
            if top_p is not None:
                extra["top_p"] = top_p

        r = api.stream(target.url, target.model, messages, timeout=timeout, **extra)
        status = r.get("status")
        text = (r.get("text") or "").strip()
        reasoning = (r.get("reasoning") or "").strip()
        finish = r.get("finish")
        usage = r.get("usage") or {}
        comp_tok = usage.get("completion_tokens") or 0
        sec = r.get("s") or 0.0
        ttft_any = r.get("ttft_any") if r.get("ttft_any") is not None else r.get("ttft")
        tps = (
            round((comp_tok - 1) / (sec - ttft_any), 1)
            if (status == 200 and comp_tok > 1 and ttft_any is not None and sec > ttft_any)
            else (round(comp_tok / sec, 1) if (status == 200 and comp_tok > 0 and sec > 0) else None)
        )

        reasons: list[str] = []
        if status != 200:
            reasons.append(f"HTTP {status}: {str(r.get('error', ''))[:160]}")
        if finish != "stop":
            reasons.append(f"finish={finish}")
        if "<think>" in text or "</think>" in text:
            reasons.append("think-tag leak in content")
        if asm_check._has_loop(text, limit=6):
            reasons.append("repetition loop in content")

        _clear_arts(run_dir)
        html = extract_html(text)
        eval_res: dict | None = None
        html_file: str | None = None
        if not html:
            reasons.append("missing runnable HTML scene")
        else:
            model_label = str(target.raw.get("model_name") or target.model or target.name)
            mode_lbl = "Thinking On" if thinking else "Thinking Off"
            hw_lbl = str(target.raw.get("hardware") or "").strip() or None
            stamped = stamp_model_badge(
                html,
                model_label=model_label,
                mode_label=mode_lbl,
                scene_title=scene.get("title"),
                hardware=hw_lbl,
                target_href=f"/target/{target.name}/",
            )
            scene_path = run_dir / f"{stem}.scene.html"
            scene_path.write_text(stamped + "\n", encoding="utf-8")
            html_file = scene_path.name
            eval_res = evaluate_html_file(
                scene_path,
                scene_id=scene["id"],
                scene_spec=scene,
                render=render,
                angles=angles,
                viewport=viewport,
                load_timeout=load_timeout,
                observe_s=observe_s,
                delta_threshold=delta_threshold,
                min_patch_px=min_patch_px,
                max_zfight_px=max_zfight_px,
                max_duplicate_voxels=max_duplicate_voxels,
                max_coplanar_pairs=max_coplanar_pairs,
                out_dir=run_dir,
                stem=stem,
            )
            reasons.extend(eval_res["reasons"])

        live = (eval_res or {}).get("live")
        rendered = bool(isinstance(live, dict) and not live.get("skipped") and live.get("ok") and live.get("has_harness"))
        out = {
            "scene_id": scene["id"],
            "mode": mode,
            "thinking": thinking,
            "ok": not reasons,
            "rendered": rendered,
            "reasons": reasons,
            "status": status,
            "finish": finish,
            "completion_tokens": comp_tok,
            "reasoning_chars": len(reasoning),
            "reasoning_tail": reasoning[-800:] if (reasoning and finish == "length") else None,
            "decode_tps": tps,
            "ttft_any_s": round(ttft_any, 3) if ttft_any is not None else None,
            "elapsed_s": round(sec, 3),
            "html_file": html_file,
            "static": (eval_res or {}).get("static"),
            "live": live,
            "error": r.get("error"),
            "max_tokens": int(att_max_tokens),
            "thinking_budget": int(att_tb) if (att_tb is not None and int(att_tb) > 0) else None,
            "reasoning_effort": att_effort,
            "context_length": context_length,
        }
        return out, html

    n_repairs = max(0, int(max_repairs))
    messages: list[dict[str, str]] = [{"role": "user", "content": scene["prompt"]}]
    att_thinking = thinking
    att_max_tokens = max_tokens
    att_tb = thinking_budget
    att_effort = reasoning_effort
    att_temp = temp
    att_seed = seed

    first_res: dict | None = None
    best_res: dict | None = None
    best_html: str = ""
    best_attempt = 1
    attempts_run = 0
    attempt1_html_file: str | None = None
    total_elapsed = 0.0
    total_comp_tok = 0

    with tempfile.TemporaryDirectory(prefix="recipe-voxel-best-") as best_tmp:
        best_dir = Path(best_tmp)
        for attempt_idx in range(n_repairs + 1):
            att, att_html = _stream_and_eval(
                messages,
                att_thinking=att_thinking,
                att_max_tokens=att_max_tokens,
                att_tb=att_tb,
                att_effort=att_effort,
                att_temp=att_temp,
                att_seed=att_seed,
            )
            attempts_run = attempt_idx + 1
            total_elapsed += float(att.get("elapsed_s") or 0.0)
            total_comp_tok += int(att.get("completion_tokens") or 0)
            if first_res is None:
                first_res = att
            if best_res is None or _attempt_rank(att) > _attempt_rank(best_res):
                best_res = att
                if att_html:
                    best_html = att_html
                best_attempt = attempts_run
                if n_repairs > 0:
                    _copy_arts(run_dir, best_dir)
            elif att_html and not best_html:
                best_html = att_html

            if attempt_idx >= n_repairs or not _needs_render_repair(att, render=render):
                break

            if attempt_idx == 0:
                src_html = run_dir / f"{stem}.scene.html"
                if src_html.is_file():
                    attempt1_html_file = f"{stem}.attempt1.scene.html"
                    shutil.copy2(src_html, run_dir / attempt1_html_file)
                src_hero = run_dir / f"{stem}.hero.png"
                if src_hero.is_file():
                    shutil.copy2(src_hero, run_dir / attempt1_html_file.replace(".scene.html", ".hero.png"))

            # If a repair attempt truncated without emitting HTML, keep patching our best complete HTML
            # instead of discarding it and regenerating from scratch.
            repair_src_html = att_html
            repair_src_att = att
            if _is_truncation_failure(att) and best_html and best_res is not None and not _is_truncation_failure(best_res):
                repair_src_html = best_html
                repair_src_att = best_res
            next_msgs, is_trunc = _build_repair_messages(scene, repair_src_html, repair_src_att, context_length=context_length)
            est_prompt = max(VOXEL_PROMPT_HEADROOM, sum(len(m["content"]) for m in next_msgs) // 3 + 2048)
            avail = _clamp_output_tokens(max(max_tokens, repair_max_tokens), info_limits, prompt_headroom=est_prompt)
            if context_length and (context_length - est_prompt) < 8192:
                log(f"[{name}] {scene['id']} ({mode}): skipping repair (only {context_length - est_prompt} ctx tokens left)")
                break

            if is_trunc:
                r_max = min(max_tokens, avail)
                r_thinking = thinking
                r_effort = reasoning_effort
                if thinking and supports_thinking_budget:
                    step_cap = 16384 if attempt_idx == 0 else DEFAULT_REPAIR_THINKING_BUDGET
                    base_tb = thinking_budget if thinking_budget is not None else step_cap
                    r_tb = min(base_tb, step_cap)
                    if r_max > 16384:
                        r_tb = max(1024, min(r_tb, r_max - 12288))
                    else:
                        r_tb = max(1024, r_max // 3)
                elif thinking:
                    r_tb = None
                    if attempt_idx + 1 >= n_repairs and thinking_switch is not False and target.feature("thinking", True):
                        r_thinking = False
                        r_effort = "none" if "none" in eff_list else None
                    elif "low" in eff_list:
                        r_effort = "low"
                else:
                    r_tb = 1 if (supports_thinking_budget and (att.get("reasoning_chars") or 0) > 0 and thinking_switch is not False) else thinking_budget
            else:
                r_max = min(repair_max_tokens, avail)
                r_thinking = thinking
                r_effort = reasoning_effort
                if thinking and repair_thinking_budget is not None:
                    r_tb = max(1024, min(repair_thinking_budget, r_max - 16384)) if r_max > 18432 else max(1024, r_max // 3)
                elif thinking and supports_thinking_budget:
                    r_tb = max(1024, min(DEFAULT_REPAIR_THINKING_BUDGET, r_max - 16384)) if r_max > 18432 else max(1024, r_max // 3)
                elif thinking and thinking_switch is not False and target.feature("thinking", True):
                    # Without server-enforced thinking_budget, uncapped thinking starves repair_max_tokens;
                    # run surgical render-only repair in direct mode so the model emits the patched HTML cleanly.
                    r_thinking = False
                    r_effort = "none" if "none" in eff_list else None
                    r_tb = None
                else:
                    r_tb = 1 if (supports_thinking_budget and (att.get("reasoning_chars") or 0) > 0 and thinking_switch is not False) else thinking_budget

            r_temp = min(float(temp), 0.2) if temp is not None else 0.2
            top_err = (att.get("reasons") or ["render failed"])[0][:140]
            rtb_note = f", thinking_budget={r_tb}" if r_tb else ""
            rmode_note = ", fallback=direct" if (thinking and not r_thinking) else ""
            log(
                f"[{name}] {scene['id']} ({mode}): attempt {attempts_run} did not render ({top_err}); "
                f"repair attempt {attempts_run + 1}/{n_repairs + 1} (max_tokens={r_max}{rtb_note}{rmode_note})"
            )
            messages = next_msgs
            att_thinking = r_thinking
            att_max_tokens = r_max
            att_tb = r_tb
            att_effort = r_effort
            att_temp = r_temp
            att_seed = seed + attempts_run

        assert first_res is not None and best_res is not None
        if attempts_run > 1 and best_attempt != attempts_run:
            _copy_arts(best_dir, run_dir)

    first_reasons = list(first_res.get("reasons") or [])
    best_clean = bool(best_res.get("ok"))
    repaired = best_attempt > 1
    best_res["first_shot_ok"] = bool(first_res.get("ok"))
    best_res["first_shot_rendered"] = bool(first_res.get("rendered"))
    best_res["first_shot_reasons"] = first_reasons
    best_res["attempts"] = attempts_run
    best_res["best_attempt"] = best_attempt
    best_res["repaired"] = repaired
    best_res["repaired_clean"] = best_clean if repaired else None
    best_res["repaired_from"] = first_reasons[0][:180] if (repaired and first_reasons) else None
    best_res["attempt1_html_file"] = attempt1_html_file
    best_res["total_elapsed_s"] = round(total_elapsed, 3)
    best_res["total_completion_tokens"] = total_comp_tok
    best_res["max_tokens"] = int(max_tokens)
    best_res["thinking_budget"] = int(thinking_budget) if (thinking_budget is not None and int(thinking_budget) > 0) else None
    best_res["reasoning_effort"] = reasoning_effort
    if repaired:
        note = f"repaired on attempt {best_attempt}/{attempts_run}" + (
            f" (attempt 1: {first_reasons[0][:140]})" if first_reasons else ""
        )
        best_res["reasons"] = list(best_res.get("reasons") or []) + [note]
        best_res["ok"] = False
    return best_res


def render_transcript(name: str, target_name: str, model: str, scene: dict, cases: list[dict], summary: str) -> str:
    credit_line = (
        [f"- Prompt credit: [{scene.get('credit_label') or scene['credit']}]({scene['credit']})"]
        if scene.get("credit")
        else []
    )
    lines = [
        f"# Voxel Scene & Z-Fighting Qualifier: {target_name} ({name})",
        "",
        f"- Scene: **{scene['title']}** (`{scene['id']}`)",
        *credit_line,
        f"- Model: `{model}`",
        f"- Summary: {summary}",
        "",
        "| Mode | Status | Tokens | Decode tok/s | Themes | Dup Voxels | Coplanar Pairs | Max Z-Fight (px) | Orbit Delta | Artifacts | Notes |",
        "|---|---|---:|---:|---:|---:|---:|---:|---:|---|---|",
    ]
    for c in cases:
        st_lbl = "PASS" if c["ok"] else ("FAIL (repaired)" if c.get("repaired") else ("FAIL (rendered)" if c.get("rendered") else "FAIL"))
        dt = f"{c['decode_tps']:.1f}" if c.get("decode_tps") is not None else "-"
        s_info = c.get("static") or {}
        th = f"{s_info.get('theme_score', 0)}/{s_info.get('theme_total', 0)}" if s_info else "-"
        live = c.get("live") or {}
        geom = live.get("geometry") or {}
        if live and not live.get("skipped") and live.get("ok"):
            dups = str(geom.get("duplicate_voxels", 0))
            cop = str(geom.get("coplanar_zfight_pairs", 0))
            zf = str(live.get("max_angle_zfight_px", 0))
            orb = f"{live.get('min_orbit_delta', 0):.1f}"
        elif live.get("skipped"):
            dups = cop = zf = orb = "skipped"
        else:
            dups = cop = zf = orb = "err"
        arts = [x for x in (c.get("html_file"), live.get("hero_png"), live.get("turntable_png"), live.get("heatmap_png")) if x]
        art_s = ", ".join(f"`{a}`" for a in arts) if arts else "-"
        notes = re.sub(r"\s+", " ", "; ".join(c["reasons"])).replace("|", "\\|").strip() if c["reasons"] else "clean"
        lines.append(f"| {c['mode']} | {st_lbl} | {c['completion_tokens']} | {dt} | {th} | {dups} | {cop} | {zf} | {orb} | {art_s} | {notes} |")

    for c in cases:
        live = c.get("live") or {}
        geom = live.get("geometry") or {}
        if geom.get("duplicate_samples") or geom.get("coplanar_samples"):
            lines += ["", f"## Geometry Z-Fighting Diagnostics ({c['mode']})", ""]
            for s in geom.get("duplicate_samples") or []:
                lines.append(f"- Duplicate/overlapping box: `{s.get('a')}` vs `{s.get('b')}` (cell `{s.get('cell', 'slab')}`)")
            for s in geom.get("coplanar_samples") or []:
                lines.append(
                    f"- Coplanar `{s.get('kind')}`: `{s.get('a')}` vs `{s.get('b')}` "
                    f"(dist={s.get('dist')}, overlap_area={s.get('area')})"
                )
    return "\n".join(lines) + "\n"


_LINE_REF_RE = re.compile(r"(?:scene\.html|\.html|<anonymous>|line)\s*[: ]\s*(\d+)", re.IGNORECASE)
_GLSL_ERR_RE = re.compile(r"ERROR:\s*\d+:(\d+):\s*'([^']+)'", re.IGNORECASE)


def _model_entry(info: dict, model: str | None = None) -> dict | None:
    """Return the matching model object from ``probe_endpoint`` raw ``/v1/models`` JSON."""
    raw = info.get("raw")
    if not raw:
        return None
    try:
        data = json.loads(raw)
    except Exception:  # noqa: BLE001
        return None
    items = data.get("data") if isinstance(data, dict) else None
    if not isinstance(items, list) or not items:
        return None
    explicit = model if model not in (None, "", "default") else None
    entry = next((m for m in items if isinstance(m, dict) and m.get("id") == explicit), None) or items[0]
    return entry if isinstance(entry, dict) else None


def _supports_thinking_budget(info: dict, model: str | None = None) -> bool:
    """Return True when /v1/models explicitly advertises capabilities.thinking_budget."""
    entry = _model_entry(info, model)
    caps = entry.get("capabilities") if isinstance(entry, dict) else None
    return bool(isinstance(caps, dict) and caps.get("thinking_budget"))


def _supported_efforts(info: dict, model: str | None = None) -> list[str]:
    """Return normalized lowercase ``reasoning.supported_efforts`` advertised by /v1/models."""
    entry = _model_entry(info, model)
    reasoning = entry.get("reasoning") if isinstance(entry, dict) else None
    raw_list = reasoning.get("supported_efforts") if isinstance(reasoning, dict) else None
    if not isinstance(raw_list, list):
        return []
    out: list[str] = []
    for item in raw_list:
        val = str(item).strip().lower()
        if val and val not in out:
            out.append(val)
    return out


def _resolve_reasoning_effort(
    info: dict,
    model: str | None,
    requested: object,
    *,
    thinking: bool,
    has_budget: bool,
) -> str | None:
    """Resolve a safe ``reasoning_effort`` value against ``/v1/models`` capabilities."""
    supported = _supported_efforts(info, model)
    req = str(requested).strip().lower() if requested is not None else ""
    if not thinking:
        if req in ("none", "off"):
            if "none" in supported or (not supported and req == "none"):
                return "none"
            return None
        if req and req != "auto":
            if not supported or req in supported:
                return req
            return "none" if "none" in supported else None
        if "none" in supported:
            return "none"
        if info.get("thinking_switch") is False and "low" in supported:
            return "low"
        return None

    if req in ("", "auto"):
        if not supported:
            return None
        order = ("medium", "high", "low", "max") if has_budget else ("medium", "low", "high", "max")
        return next((e for e in order if e in supported), None)
    if not supported or req in supported:
        return req
    fallbacks: dict[str, tuple[str, ...]] = {
        "medium": ("high", "low", "max") if has_budget else ("low", "high", "max"),
        "high": ("medium", "max", "low"),
        "max": ("high", "medium", "low"),
        "low": ("medium", "high", "max"),
        "none": ("none", "low"),
    }
    return next((e for e in fallbacks.get(req, ()) if e in supported), None)


def _clamp_output_tokens(requested: int, info: dict, prompt_headroom: int = VOXEL_PROMPT_HEADROOM) -> int:
    """Clamp an output token cap to ``max_output_tokens`` and ``context_length - prompt_headroom``."""
    cap = int(requested)
    if info.get("max_output_tokens"):
        cap = min(cap, int(info["max_output_tokens"]))
    if info.get("context_length"):
        cap = min(cap, max(logic_check.MIN_OUTPUT_TOKENS, int(info["context_length"]) - int(prompt_headroom)))
    return max(logic_check.MIN_OUTPUT_TOKENS, cap)


def _resolve_voxel_budgets(info: dict, model: str | None, spec: dict) -> dict:
    """Compute stabilized direct/thinking/repair token limits and reasoning efforts for a voxel check."""
    supports_tb = _supports_thinking_budget(info, model)
    supported_efforts = _supported_efforts(info, model)
    entry = _model_entry(info, model)
    caps = entry.get("capabilities") if isinstance(entry, dict) else None
    reasoning_optional = bool(isinstance(caps, dict) and caps.get("reasoning_optional"))
    ctx_len = int(info["context_length"]) if info.get("context_length") else None
    max_out = int(info["max_output_tokens"]) if info.get("max_output_tokens") else None

    def _parse_req(raw_val: object, default_tok: int) -> int:
        if isinstance(raw_val, str) and raw_val.strip().lower() == "max":
            return int(max_out or ctx_len or default_tok)
        return int(raw_val) if raw_val is not None else int(default_tok)

    direct_max = _clamp_output_tokens(_parse_req(spec.get("direct_max_tokens"), DEFAULT_DIRECT_TOKENS), info)

    raw_tb = spec.get("thinking_budget")
    tb_disabled = raw_tb in (0, False, "0", "none", "off")
    explicit_tb = raw_tb is not None and not tb_disabled
    req_tb = int(raw_tb) if explicit_tb else DEFAULT_THINKING_BUDGET
    can_send_tb = (not tb_disabled) and req_tb > 0 and (supports_tb or (explicit_tb and not info.get("raw")))

    raw_tm = spec.get("thinking_max_tokens")
    raw_utm = spec.get("uncapped_thinking_max_tokens")
    uncapped_default = _parse_req(raw_utm, DEFAULT_UNCAPPED_THINKING_TOKENS) if raw_utm not in (0, False, "0") else 0
    if raw_tm is not None:
        parsed_tm = _parse_req(raw_tm, DEFAULT_THINKING_TOKENS)
        if can_send_tb or (isinstance(raw_tm, str) and raw_tm.strip().lower() == "max"):
            think_req = parsed_tm
        else:
            think_req = max(parsed_tm, uncapped_default) if uncapped_default > 0 else parsed_tm
    else:
        think_req = DEFAULT_THINKING_TOKENS if can_send_tb else (uncapped_default or DEFAULT_UNCAPPED_THINKING_TOKENS)

    think_max = _clamp_output_tokens(think_req, info)
    thinking_budget: int | None = None
    if can_send_tb:
        if raw_tm is None and req_tb + VOXEL_HTML_HEADROOM > think_max:
            think_max = _clamp_output_tokens(req_tb + VOXEL_HTML_HEADROOM, info)
        if think_max > 12288:
            html_reserve = min(VOXEL_HTML_HEADROOM, max(8192, think_max // 2))
        else:
            html_reserve = think_max - max(2048, think_max // 3)
        avail_tb = think_max - html_reserve
        if avail_tb >= 1024:
            thinking_budget = min(req_tb, avail_tb)
        elif think_max > 3072:
            thinking_budget = max(1024, think_max // 3)

    direct_thinking_budget: int | None = None
    if supports_tb and direct_max > 4096:
        if info.get("thinking_switch") is False:
            direct_thinking_budget = max(1024, min(DEFAULT_REPAIR_THINKING_BUDGET, direct_max // 3))
        elif reasoning_optional:
            # Cap spontaneous [THINK] blocks in direct mode without altering normal non-thinking replies.
            direct_thinking_budget = 1

    default_repair_max = DEFAULT_REPAIR_MAX_TOKENS if can_send_tb else max(DEFAULT_REPAIR_MAX_TOKENS, 49152)
    repair_max = _clamp_output_tokens(_parse_req(spec.get("repair_max_tokens"), default_repair_max), info)
    raw_rtb = spec.get("repair_thinking_budget")
    if can_send_tb and raw_rtb not in (0, False, "0"):
        req_rtb = int(raw_rtb) if raw_rtb is not None else DEFAULT_REPAIR_THINKING_BUDGET
        repair_thinking_budget: int | None = max(1024, min(req_rtb, max(1024, repair_max - 16384))) if repair_max > 18432 else max(1024, repair_max // 3)
    else:
        repair_thinking_budget = None

    raw_eff = spec.get("reasoning_effort", DEFAULT_REASONING_EFFORT)
    thinking_effort = _resolve_reasoning_effort(info, model, raw_eff, thinking=True, has_budget=thinking_budget is not None)
    direct_effort = _resolve_reasoning_effort(
        info,
        model,
        spec.get("direct_reasoning_effort"),
        thinking=False,
        has_budget=direct_thinking_budget is not None,
    )

    return {
        "context_length": ctx_len,
        "max_output_tokens": max_out,
        "supports_thinking_budget": supports_tb,
        "supported_efforts": supported_efforts,
        "direct_max_tokens": direct_max,
        "direct_thinking_budget": direct_thinking_budget,
        "direct_reasoning_effort": direct_effort,
        "thinking_max_tokens": think_max,
        "thinking_budget": thinking_budget,
        "thinking_reasoning_effort": thinking_effort,
        "repair_max_tokens": repair_max,
        "repair_thinking_budget": repair_thinking_budget,
    }


def _extract_error_snippets(html: str, errors: list[str], *, context_lines: int = 10, max_snippets: int = 3) -> str:
    """Return numbered line excerpts from ``html`` around JS and GLSL shader lines referenced in browser errors."""
    if not html or not errors:
        return ""
    lines = html.splitlines()
    seen: list[int] = []
    shader_starts = [idx for idx, line in enumerate(lines, 1) if "#version 300 es" in line]

    def _add(ln: int) -> bool:
        if 1 <= ln <= len(lines) and ln not in seen:
            seen.append(ln)
        return len(seen) >= max_snippets

    # First resolve GLSL shader compiler line numbers relative to embedded #version 300 es blocks.
    for err in errors:
        for gm in _GLSL_ERR_RE.finditer(str(err)):
            s_ln = int(gm.group(1))
            tok = gm.group(2).strip()
            tok_re = re.compile(rf"\b{re.escape(tok)}\b") if tok and re.match(r"^[A-Za-z_]\w*$", tok) else None
            matched_ln: int | None = None
            for start in shader_starts:
                cand = start + s_ln - 1
                for probe in (cand, cand - 1, cand + 1, cand - 2, cand + 2):
                    if 1 <= probe <= len(lines) and (tok_re is None or tok_re.search(lines[probe - 1])):
                        matched_ln = probe
                        break
                if matched_ln is not None:
                    break
            if matched_ln is None and tok_re is not None and shader_starts:
                for start in shader_starts:
                    for probe in range(start, min(len(lines), start + max(s_ln + 40, 400)) + 1):
                        if tok_re.search(lines[probe - 1]):
                            matched_ln = probe
                            break
                    if matched_ln is not None:
                        break
            if matched_ln is not None and _add(matched_ln):
                break
        if len(seen) >= max_snippets:
            break

    for err in errors:
        if len(seen) >= max_snippets:
            break
        for m in _LINE_REF_RE.finditer(str(err)):
            if _add(int(m.group(1))):
                break
    if not seen:
        return ""
    parts: list[str] = []
    for ln in seen:
        lo = max(1, ln - context_lines)
        hi = min(len(lines), ln + context_lines)
        block = "\n".join(f"{'>>' if i == ln else '  '} {i:4d}: {lines[i - 1]}" for i in range(lo, hi + 1))
        parts.append(f"Around line {ln}:\n{block}")
    return "\n\n".join(parts)


def _needs_render_repair(attempt: dict, *, render: bool) -> bool:
    """Return True only when an attempt failed to finish or render (never for geometry/z-fight audit failures)."""
    if attempt.get("status") != 200:
        return False
    if attempt.get("ok"):
        return False
    reasons = attempt.get("reasons") or []
    if attempt.get("finish") != "stop":
        return True
    if not attempt.get("html_file"):
        return True
    if any("repetition loop" in r for r in reasons):
        return True
    if not render:
        return False
    live = attempt.get("live") or {}
    if live.get("skipped"):
        return False
    if not live.get("ok") or not live.get("has_harness"):
        return True
    if live.get("page_exceptions") or live.get("shader_errors"):
        return True
    if live.get("game") and live.get("console_errors"):
        return True
    if any(
        any(tok in str(e).lower() for tok in ("error: 0:", "shader", "compile", "link", "webgl", "fbo"))
        for e in (live.get("console_errors") or [])
    ):
        return True
    if live.get("min_unique_colors", 999) < 12 or live.get("min_luma_std", 999.0) < 6.0:
        return True
    if live.get("min_orbit_delta", 999.0) < 2.0 and live.get("console_errors"):
        return True
    return False


def _is_truncation_failure(attempt: dict) -> bool:
    reasons = attempt.get("reasons") or []
    return (
        attempt.get("finish") != "stop"
        or not attempt.get("html_file")
        or any("repetition loop" in r for r in reasons)
    )


def _build_repair_messages(
    scene: dict,
    html: str,
    attempt: dict,
    *,
    context_length: int | None,
) -> tuple[list[dict[str, str]], bool]:
    """Construct follow-up messages to rescue a non-rendering or truncated voxel scene."""
    is_demoscene = scene.get("kind") == "demoscene"
    is_game = scene.get("kind") == "game"
    trunc = _is_truncation_failure(attempt)
    live = attempt.get("live") or {}
    errs = (
        list(live.get("page_exceptions") or [])[:3]
        + list(live.get("shader_errors") or [])[:3]
        + list(live.get("console_errors") or [])[:3]
    )
    reason_lines = [r for r in (attempt.get("reasons") or []) if r][:4]
    err_summary = "\n".join(f"- {e}" for e in (errs or reason_lines)) or "- scene failed to render"

    if trunc or not html:
        why = (
            "Your previous attempt was truncated before finishing the runnable HTML document "
            f"(finish={attempt.get('finish')}, tokens={attempt.get('completion_tokens')})."
            if attempt.get("finish") != "stop"
            else "Your previous attempt did not produce a valid runnable HTML document."
        )
        if is_demoscene:
            extra_hint = (
                "check every GLSL 300 es shader compiles cleanly with zero undeclared identifiers, "
                "never use GLSL ES 3.00 reserved keywords (half, fixed, sample, filter, input, output, active, common, partition, patch, resource, superp, sizeof, cast, namespace, using) as variable/function names, "
                "declare explicit layout(location = N) on every fragment shader out variable when using multiple render targets, "
                "and expose window.__VOXEL_HARNESS with kind: 'demoscene', setTime(sec), setSize(w, h), setHudVisible(visible), getMetrics(), "
            )
        elif is_game:
            extra_hint = (
                "ensure the game boots straight into active attract mode with zero console errors, "
                "exposes window.__game = { state(), act(name, args) }, and runs a smooth Three.js WebGL loop, "
            )
        else:
            extra_hint = "never throw inside setVoxel or geometry checks (overwrite/skip duplicates and skip/shift overlaps), "
        prompt = (
            f"{scene['prompt']}\n\n"
            f"IMPORTANT RETRY NOTE: {why} "
            "Keep your internal reasoning very brief, write slightly more compact JavaScript, "
            f"{extra_hint}"
            "and output the complete runnable single-file HTML inside one fenced ```html code block right now."
        )
        return [{"role": "user", "content": prompt}], True

    snippets = _extract_error_snippets(html, errs)
    snippet_block = f"\n\nRelevant source lines:\n{snippets}" if snippets else ""
    if is_demoscene:
        fix_msg = (
            "The WebGL2 HTML demo you just generated failed to load/render in headless Chrome:\n"
            f"{err_summary}{snippet_block}\n\n"
            "Fix ONLY what is needed so the page loads cleanly with zero JS exceptions and zero GLSL shader compile/link errors "
            "(never use GLSL ES 3.00 reserved keywords such as half, fixed, sample, filter, input, output, active, common, partition, patch, resource, superp, sizeof, cast, namespace, using as variable/function names; "
            "declare explicit layout(location = N) on every fragment out variable when using multiple render targets), "
            "renders real animated WebGL2 graphics (never a flat black screen), and exposes "
            "window.__VOXEL_HARNESS = { kind: 'demoscene', canvas, gl, duration, setTime(sec), setPaused(paused), setOrbitAngle(rad), setHudVisible(visible), setSize(w, h), getMetrics() }. "
            "Return the complete, updated single-file HTML inside one fenced ```html code block."
        )
    elif is_game:
        fix_msg = (
            "The single-file Three.js game HTML you just generated failed its headless Chrome verification:\n"
            f"{err_summary}{snippet_block}\n\n"
            "Fix ONLY what is needed so the page starts cleanly with zero console errors and zero JS exceptions, "
            "renders the lit 3D isometric dungeon in Three.js, runs attract mode immediately so the hero moves and fights on its own, "
            "and exposes window.__game with state() and act(name, args). "
            "Return the complete, updated single-file HTML inside one fenced ```html code block."
        )
    else:
        fix_msg = (
            "The HTML scene you just generated failed to load/render in headless Chrome:\n"
            f"{err_summary}{snippet_block}\n\n"
            "Fix ONLY what is needed so the page loads cleanly with zero JS exceptions, renders the 3D scene in Three.js, "
            "and exposes window.__VOXEL_HARNESS = { scene, camera, renderer, controls, setOrbitAngle(rad), setPaused(paused) }. "
            "In setVoxel, overwrite or skip duplicate 'x,y,z' keys and ignore out-of-bounds coordinates instead of throwing. "
            "In any geometry self-check, skip (return early) or shift overlapping boxes instead of throwing. "
            "Return the complete, updated single-file HTML inside one fenced ```html code block."
        )
    msgs = [
        {"role": "user", "content": scene["prompt"]},
        {"role": "assistant", "content": f"```html\n{html}\n```"},
        {"role": "user", "content": fix_msg},
    ]
    if context_length:
        est_tok = sum(len(m["content"]) for m in msgs) // 3 + 2048
        if context_length - est_tok < 16384:
            compact_prompt = (
                f"{scene['prompt']}\n\n"
                f"IMPORTANT RETRY NOTE: Your previous attempt failed to render with:\n{err_summary}\n"
                "Avoid that error, keep reasoning brief, never throw inside setVoxel or geometry checks, "
                "and output the complete runnable single-file HTML inside one fenced ```html code block."
            )
            return [{"role": "user", "content": compact_prompt}], True
    return msgs, False


def _attempt_rank(attempt: dict) -> tuple:
    """Sort key picking the highest-value artifact across attempts (higher is better)."""
    live = attempt.get("live") or {}
    static = attempt.get("static") or {}
    rendered = bool(live and not live.get("skipped") and live.get("ok") and live.get("has_harness"))
    non_blank = rendered and live.get("min_unique_colors", 0) >= 12 and live.get("min_luma_std", 0.0) >= 6.0
    no_exc = not (live.get("page_exceptions") or [])
    return (
        1 if attempt.get("ok") else 0,
        1 if (non_blank and no_exc) else 0,
        1 if rendered else 0,
        1 if live.get("turntable_png") else 0,
        1 if live.get("hero_png") else 0,
        1 if attempt.get("html_file") else 0,
        1 if attempt.get("finish") == "stop" else 0,
        int(static.get("theme_score") or 0),
        -len(attempt.get("reasons") or []),
    )


def _case_primary_rank(case: dict) -> tuple[int, int, int, int, int, int, int, int]:
    """Rank a demo/voxel case for primary hero/HTML selection (higher is better)."""
    live = case.get("live") if isinstance(case.get("live"), dict) else {}
    rendered = bool(case.get("rendered"))
    motion = float(live.get("min_orbit_delta") or 0.0)
    colors_raw = live.get("min_unique_colors")
    colors = int(colors_raw) if colors_raw is not None else 0
    return (
        1 if case.get("ok") else 0,
        1 if (rendered and case.get("repaired_clean") is True) else 0,
        1 if (rendered and motion >= 2.0 and colors >= 64) else 0,
        1 if (rendered and motion > 0.0 and colors >= 64) else 0,
        1 if (rendered and case.get("first_shot_rendered")) else 0,
        1 if rendered else 0,
        1 if live.get("hero_png") else 0,
        1 if case.get("html_file") else 0,
    )


def _select_primary_case(cases: list[dict]) -> dict:
    """Pick the cleanest rendered mode as the primary card hero and default HTML."""
    if not cases:
        return {}
    return max(
        enumerate(cases),
        key=lambda ic: (*_case_primary_rank(ic[1]), -ic[0]),
    )[1]


def run(
    target: Target,
    spec: dict,
    run_dir: Path,
    name: str,
    *,
    scene_catalog: dict[str, dict] | None = None,
) -> dict:
    catalog = scene_catalog if scene_catalog is not None else SCENES
    scene_id = str(spec.get("scene", DEFAULT_SCENE))
    if scene_id not in catalog:
        raise KeyError(f"unknown voxel scene {scene_id!r}; known: {', '.join(catalog)}")
    scene = catalog[scene_id]

    timeout = float(spec.get("timeout", 1800))
    info = logic_check.probe_endpoint(target.url, target.model)
    budgets = _resolve_voxel_budgets(info, target.model, spec)

    direct_budget = budgets["direct_max_tokens"]
    think_budget = budgets["thinking_max_tokens"]
    thinking_budget = budgets["thinking_budget"]
    direct_thinking_budget = budgets["direct_thinking_budget"]
    thinking_effort = budgets["thinking_reasoning_effort"]
    direct_effort = budgets["direct_reasoning_effort"]
    max_repairs = max(0, int(spec.get("max_repairs", DEFAULT_MAX_REPAIRS)))
    repair_max_tokens = budgets["repair_max_tokens"]
    repair_thinking_budget = budgets["repair_thinking_budget"]

    temp = float(spec["temperature"]) if "temperature" in spec else 0.6
    top_p = float(spec["top_p"]) if "top_p" in spec else 0.95
    seed = int(spec.get("seed", 42))
    render = bool(spec.get("render", True))
    angles = int(spec.get("angles", DEFAULT_ANGLES))
    vp = spec.get("viewport")
    viewport = (int(vp[0]), int(vp[1])) if isinstance(vp, (list, tuple)) and len(vp) == 2 else DEFAULT_VIEWPORT
    load_timeout = float(spec.get("load_timeout", DEFAULT_LOAD_TIMEOUT))
    observe_s = float(spec["observe_s"]) if spec.get("observe_s") is not None else None
    delta_threshold = int(spec.get("delta_threshold", DEFAULT_DELTA_THRESHOLD))
    min_patch_px = int(spec.get("min_patch_px", DEFAULT_MIN_PATCH_PX))
    max_zfight_px = int(spec.get("max_zfight_px", DEFAULT_MAX_ZFIGHT_PX))
    max_duplicate_voxels = int(spec.get("max_duplicate_voxels", DEFAULT_MAX_DUPLICATE_VOXELS))
    max_coplanar_pairs = int(spec.get("max_coplanar_pairs", DEFAULT_MAX_COPLANAR_PAIRS))

    mode_spec = str(spec.get("mode", "both")).lower()
    allow_thinking = target.feature("thinking", True)
    if mode_spec == "direct":
        modes = [False]
    elif mode_spec == "thinking":
        modes = [True] if allow_thinking else [False]
    else:
        # Default ("both" / "auto"): run Thinking Off (direct) + Thinking On (thinking) when supported
        modes = [False] + ([True] if allow_thinking else [])

    cases: list[dict] = []
    for thinking in modes:
        m = "thinking" if thinking else "direct"
        mode_budget = think_budget if thinking else direct_budget
        mode_tb = thinking_budget if thinking else direct_thinking_budget
        mode_effort = thinking_effort if thinking else direct_effort
        tb_note = f", thinking_budget={mode_tb}" if mode_tb else ""
        eff_note = f", effort={mode_effort}" if mode_effort else ""
        ctx_note = f", ctx={budgets['context_length']}" if budgets.get("context_length") else ""
        log(f"[{name}] generating voxel scene '{scene['title']}' ({m}, max_tokens={mode_budget}{tb_note}{eff_note}{ctx_note})")
        res = _run_one_mode(
            target,
            scene,
            run_dir,
            name,
            thinking=thinking,
            max_tokens=mode_budget,
            temp=temp,
            top_p=top_p,
            seed=seed,
            timeout=timeout,
            render=render,
            angles=angles,
            viewport=viewport,
            load_timeout=load_timeout,
            observe_s=observe_s,
            delta_threshold=delta_threshold,
            min_patch_px=min_patch_px,
            max_zfight_px=max_zfight_px,
            max_duplicate_voxels=max_duplicate_voxels,
            max_coplanar_pairs=max_coplanar_pairs,
            reasoning_effort=mode_effort,
            thinking_budget=mode_tb,
            max_repairs=max_repairs,
            repair_max_tokens=repair_max_tokens,
            repair_thinking_budget=repair_thinking_budget,
            context_length=budgets.get("context_length"),
            max_output_tokens=budgets.get("max_output_tokens"),
            supports_thinking_budget=budgets["supports_thinking_budget"],
            supported_efforts=budgets["supported_efforts"],
            thinking_switch=info.get("thinking_switch"),
        )
        cases.append(res)
        tag = "PASS" if res["ok"] else f"FAIL ({'; '.join(res['reasons'])})"
        live = res.get("live") or {}
        if scene.get("kind") == "game" and live and not live.get("skipped") and live.get("ok"):
            ginfo = live.get("game") or {}
            zf_note = (
                f"fps={ginfo.get('approx_fps', 0)}, dist={ginfo.get('hero_distance', 0)}, "
                f"motion={live.get('min_orbit_delta', 0)}, mode={ginfo.get('initial_mode') or '?'}"
            )
        else:
            zf_note = (
                f"zfight={live.get('max_angle_zfight_px', 0)}px, cop={(live.get('geometry') or {}).get('coplanar_zfight_pairs', 0)}"
                if (live and not live.get("skipped") and live.get("ok"))
                else ("render=skipped" if live.get("skipped") else "render=err")
            )
        att_note = f", attempts={res.get('attempts', 1)}" if res.get("attempts", 1) > 1 else ""
        log(f"[{name}] {scene['id']} ({m}): {tag} | {res['completion_tokens']} tok, {res['decode_tps']} tok/s, {zf_note}{att_note}")

    passed = sum(1 for c in cases if c["ok"])
    rendered_cnt = sum(1 for c in cases if c.get("rendered"))
    total = len(cases)
    all_ok = passed == total
    tps_vals = [c["decode_tps"] for c in cases if c.get("decode_tps") is not None]
    avg_tps = round(sum(tps_vals) / len(tps_vals), 1) if tps_vals else None
    failed_bits = [f"{c['mode']}: {', '.join(c['reasons'])}" for c in cases if not c["ok"]]

    summary = f"{passed}/{total} voxel '{scene['id']}' clean"
    if render:
        summary += f", {rendered_cnt}/{total} rendered"
    if avg_tps is not None:
        summary += f" ({avg_tps} tok/s)"
    live_cases = [c["live"] for c in cases if isinstance(c.get("live"), dict) and not c["live"].get("skipped") and c["live"].get("ok")]
    if live_cases:
        if scene.get("kind") == "game":
            best_fps = max(float((l.get("game") or {}).get("approx_fps") or 0.0) for l in live_cases)
            best_dist = max(float((l.get("game") or {}).get("hero_distance") or 0.0) for l in live_cases)
            best_mot = max(float(l.get("min_orbit_delta") or 0.0) for l in live_cases)
            summary += f"; game live fps={best_fps:.1f}, hero_dist={best_dist:.2f}, motion={best_mot:.1f}"
        else:
            worst_px = max(int(l.get("max_angle_zfight_px") or 0) for l in live_cases)
            worst_cop = max(int((l.get("geometry") or {}).get("coplanar_zfight_pairs") or 0) for l in live_cases)
            worst_dup = max(int((l.get("geometry") or {}).get("duplicate_voxels") or 0) for l in live_cases)
            summary += f"; z-fighting worst={worst_px}px, coplanar={worst_cop}, dup_voxels={worst_dup}"
    elif any(isinstance(c.get("live"), dict) and c["live"].get("skipped") for c in cases):
        summary += "; live WebGL render skipped"
    if failed_bits:
        summary += "; failed: " + "; ".join(failed_bits)

    payload = {
        "ok": all_ok,
        "scene_id": scene["id"],
        "scene_title": scene["title"],
        "summary": summary,
        "passed": passed,
        "total": total,
        "avg_tps": avg_tps,
        "cases": cases,
    }
    (run_dir / f"{name}.json").write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    (run_dir / f"{name}.transcript.md").write_text(
        render_transcript(name, target.name, target.model, scene, cases, summary),
        encoding="utf-8",
    )

    primary_case = _select_primary_case(cases)
    primary_live = (primary_case.get("live") or {}) if isinstance(primary_case, dict) else {}
    primary_static = (primary_case.get("static") or {}) if isinstance(primary_case, dict) else {}

    modes_metrics: dict[str, dict] = {}
    for c in cases:
        mkey = c["mode"]
        clive = c.get("live") or {}
        cstatic = c.get("static") or {}
        cgeom = clive.get("geometry") or {}
        modes_metrics[mkey] = {
            "mode": mkey,
            "label": "Thinking On" if c.get("thinking") else "Thinking Off",
            "thinking": bool(c.get("thinking")),
            "ok": bool(c.get("ok")),
            "rendered": bool(c.get("rendered")),
            "first_shot_ok": bool(c.get("first_shot_ok", c.get("ok"))),
            "first_shot_rendered": bool(c.get("first_shot_rendered", c.get("rendered"))),
            "attempts": int(c.get("attempts", 1)),
            "repaired": bool(c.get("repaired")),
            "repaired_clean": c.get("repaired_clean"),
            "repaired_from": c.get("repaired_from"),
            "thinking_budget": c.get("thinking_budget"),
            "reasoning_effort": c.get("reasoning_effort"),
            "max_tokens": c.get("max_tokens"),
            "reasons": list(c.get("reasons") or []),
            "finish": c.get("finish"),
            "completion_tokens": c.get("completion_tokens"),
            "reasoning_chars": c.get("reasoning_chars"),
            "decode_tps": c.get("decode_tps"),
            "elapsed_s": c.get("elapsed_s"),
            "theme_score": cstatic.get("theme_score"),
            "theme_total": cstatic.get("theme_total"),
            "duplicate_voxels": int(cgeom.get("duplicate_voxels") or 0) if (clive and not clive.get("skipped") and clive.get("ok")) else None,
            "coplanar_zfight_pairs": int(cgeom.get("coplanar_zfight_pairs") or 0) if (clive and not clive.get("skipped") and clive.get("ok")) else None,
            "max_angle_zfight_px": int(clive.get("max_angle_zfight_px") or 0) if (clive and not clive.get("skipped") and clive.get("ok")) else None,
            "min_orbit_delta": clive.get("min_orbit_delta"),
            "min_unique_colors": clive.get("min_unique_colors"),
            "shader_errors": len(clive.get("shader_errors") or []),
            "game": clive.get("game"),
            "badge_in_hero": bool(cstatic.get("has_model_badge")),
            "html_file": c.get("html_file"),
            "hero_png": clive.get("hero_png"),
            "turntable_png": clive.get("turntable_png"),
            "heatmap_png": clive.get("heatmap_png"),
        }

    return {
        "ok": all_ok,
        "summary": summary,
        "metrics": {
            "scene_id": scene["id"],
            "scene_title": scene["title"],
            "kind": scene.get("kind", "diorama"),
            "category": scene.get("category"),
            "mode": "both" if len(modes_metrics) > 1 else (primary_case.get("mode") if isinstance(primary_case, dict) else None),
            "passed": passed,
            "rendered": rendered_cnt,
            "total": total,
            "first_shot_ok": all(bool(c.get("first_shot_ok", c.get("ok"))) for c in cases) if cases else False,
            "repaired": any(bool(c.get("repaired")) for c in cases),
            "attempts": max((int(c.get("attempts", 1)) for c in cases), default=1),
            "config": {
                "context_length": budgets.get("context_length"),
                "supports_thinking_budget": budgets["supports_thinking_budget"],
                "direct_max_tokens": direct_budget,
                "direct_reasoning_effort": direct_effort,
                "thinking_max_tokens": think_budget,
                "thinking_budget": thinking_budget,
                "thinking_reasoning_effort": thinking_effort,
                "max_repairs": max_repairs,
            },
            "avg_tps": avg_tps,
            "completion_tokens": primary_case.get("completion_tokens") if isinstance(primary_case, dict) else None,
            "elapsed_s": primary_case.get("elapsed_s") if isinstance(primary_case, dict) else None,
            "theme_score": primary_static.get("theme_score"),
            "theme_total": primary_static.get("theme_total"),
            "min_orbit_delta": primary_live.get("min_orbit_delta"),
            "min_unique_colors": primary_live.get("min_unique_colors"),
            "shader_errors": len(primary_live.get("shader_errors") or []),
            "game": primary_live.get("game"),
            "credit": scene.get("credit"),
            "credit_label": scene.get("credit_label"),
            "badge_in_hero": bool(primary_static.get("has_model_badge")),
            "html_file": primary_case.get("html_file") if isinstance(primary_case, dict) else None,
            "hero_png": primary_live.get("hero_png"),
            "turntable_png": primary_live.get("turntable_png"),
            "heatmap_png": primary_live.get("heatmap_png"),
            "max_angle_zfight_px": max((int((c.get("live") or {}).get("max_angle_zfight_px") or 0) for c in cases), default=0),
            "coplanar_zfight_pairs": max(
                (int(((c.get("live") or {}).get("geometry") or {}).get("coplanar_zfight_pairs") or 0) for c in cases),
                default=0,
            ),
            "duplicate_voxels": max(
                (int(((c.get("live") or {}).get("geometry") or {}).get("duplicate_voxels") or 0) for c in cases),
                default=0,
            ),
            "modes": modes_metrics,
            "failures": failed_bits,
        },
    }
