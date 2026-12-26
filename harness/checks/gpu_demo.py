"""Real-time WebGL2 GPU shader, simulation & interactive 3D game benchmark suite (separate from 3D voxel checks).

Includes 5 core opt-in single-file WebGL2 graphics benchmarks (run by ``demo-suite``):
- ``black-hole-lensing``: Event Horizon (relativistic null-geodesic black hole & Doppler accretion disk)
- ``fractal-golden-cathedral``: Aurelia (infinite smooth SDF KIFS/Menger architectural fractal cathedral)
- ``gpu-curl-particles``: Aether Drift (100K GPGPU transform-feedback curl-noise morphing particle field)
- ``chrome-glass-kinetics``: Mercuria '94 (liquid-chrome metaballs & true RGB Snell chromatic dispersion glass)
- ``navier-stokes-cymatics``: Chroma Fluid (real-time GPU incompressible Navier-Stokes solver + Chladni cymatics)

Plus extra standalone opt-in benchmarks:
- ``torchlight-depths``: Torchlight Depths (self-playing 3D isometric dungeon action game in Three.js; credit: @loktar00)

Reuses the headless-Chrome WebGL2 CDP auditor, storyboard sheet renderer, and mandatory always-visible
generating-model attribution badge (``stamp_model_badge``) from ``harness.checks.voxel``.
"""

from __future__ import annotations

import json
from pathlib import Path

from ..config import Target
from . import voxel as voxel_check

DEFAULT_SCENE = "black-hole-lensing"
CORE_SCENES: tuple[str, ...] = (
    "black-hole-lensing",
    "fractal-golden-cathedral",
    "gpu-curl-particles",
    "chrome-glass-kinetics",
    "navier-stokes-cymatics",
)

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
            + voxel_check.GLSL_ES300_HYGIENE_RULE
            + "- Keep the top-left corner uncluttered for the harness generating-model attribution badge.\n"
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
            + voxel_check.GLSL_ES300_HYGIENE_RULE
            + "- Keep the top-left corner uncluttered for the harness generating-model attribution badge.\n"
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
            + voxel_check.GLSL_ES300_HYGIENE_RULE
            + "- Keep the top-left corner uncluttered for the harness generating-model attribution badge.\n"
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
            + voxel_check.GLSL_ES300_HYGIENE_RULE
            + "- Keep the top-left corner uncluttered for the harness generating-model attribution badge.\n"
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
            + voxel_check.GLSL_ES300_HYGIENE_RULE
            + "- Keep the top-left corner uncluttered for the harness generating-model attribution badge.\n"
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
    "torchlight-depths": {
        "id": "torchlight-depths",
        "title": "Torchlight Depths: Self-Playing 3D Isometric Dungeon",
        "kind": "game",
        "category": "3D Isometric Action Game (Three.js)",
        "credit": "https://x.com/loktar00/status/2135188103421657434",
        "credit_label": "@loktar00",
        "observe_s": 14.0,
        "prompt": (
            "Create one complete, self-contained HTML file for TORCHLIGHT DEPTHS, a self-playing 3D isometric dungeon "
            "action game in three.js that needs no user input (the player can take over at any time): a lone adventurer "
            "carrying a burning torch in one hand and a sword in the other fights down through a gritty stone dungeon, "
            "room by room, by torchlight.\n\n"
            "Use a dark, gritty, lovingly lit aesthetic. The camera is a true isometric-style view (orthographic or a "
            "long-lens perspective at a classic three-quarter angle from above) that follows the player smoothly, "
            "framed CLOSE: the hero stands about one tenth of the screen height tall and one room fills most of the "
            "screen, so the hero, the monsters and the fights read clearly at a glance. The overall vibe is dark, but "
            "never so dark that you cannot see: everything the light reaches reads clearly, with warm, generous pools "
            "of firelight in every room, and unlit areas fall into deep blue-grey shadow with a faint cold ambient so "
            "walls and floors still show their shapes. The shadows are clean and deep, never a flat navy or grey wash "
            "over the whole frame. LIGHT IS THE STAR: the player's torch is a flickering warm point light that casts "
            "real moving shadows of pillars, crates, bars and monsters across the floor and walls; every room has two "
            "to four LIT wall torches or braziers with visible flames that throw their own warm pools of light onto the "
            "walls and floor (never unlit red dots); a few cold accents (a blue glow from a magic rune, moonlight "
            "through a grate) contrast with the warm fire; embers and sparks drift up from every flame; dust hangs in "
            "the torch beams. The look is inspired by an ordered-dither style, rendered LIGHTER than a heavy dither: "
            "render the scene to a reduced-resolution target (about half resolution) with nearest filtering for a "
            "slightly chunky, crafted pixel feel, then a full-screen post-process that applies a subtle ordered (Bayer) "
            "dither across many tonal levels (so the dither only shows as fine texture in the gradients, never as a "
            "heavy screen-door pattern over everything), keeping the colour: cold desaturated blue-greys for the stone "
            "in shadow, warm amber and orange for everything the torches light. Add a gentle TILT-SHIFT treatment in "
            "that post-process: a depth-aware lens blur that leaves a wide horizontal band through the player and the "
            "whole room around it razor sharp and only softens the top and bottom edges of the screen, so the dungeon "
            "reads as a tiny miniature diorama while the action stays crisp; plus a soft vignette and light film grain. "
            "NO HAZE AND NO SMEAR: no full-screen fog, no glow wash, no bloom that smears whole walls, no blur over the "
            "play area, and the image must stay sharp and contrasty where the action is. Do not use a heavy screen-door "
            "dither, bright saturated colours, glossy plastic materials, a clean modern look or a stained-glass look.\n\n"
            "Build the dungeon in code: rough stone-block walls with cut-away fronts so the isometric camera can always "
            "see the player (any wall between the camera and the hero fades or cuts down), flagstone floors with cracks, "
            "moss and puddles that reflect the firelight, wooden doors, iron-barred cells, pillars, stairs down, rubble, "
            "barrels, crates, bones, cobwebs, chests, banners and a few traps (spike plates, a swinging blade) that hurt "
            "monsters as well as the hero; rooms linked by short corridors, with a sense of going deeper: each new depth "
            "gets a little darker, colder and more crowded, and its stone, props and light colour shift (old halls, "
            "flooded cells, bone crypt, ember forge). Monsters roam: skeletons, giant rats and slimes, each readable by "
            "torchlight with a small glow in their eyes and a faint rim of light so they never vanish into the shadows, "
            "and each behaves differently: skeletons wind up a clear telegraphed swing and can block from the front, "
            "rats come in fast packs that dart in and out, slimes hop slowly and split in two when struck, and a bigger "
            "boss monster on every third level has a few telegraphed attacks and a health bar. The PLAYER is a small, "
            "clearly built adventurer (hooded cloak, armour, a torch held high casting the main light, a sword) with a "
            "proper walk cycle, a three-hit sword combo with clear arcs and impacts, a quick dodge roll, a hit flinch, "
            "and a torch that sways with each step; the torch also matters in play: swung close it makes rats and slimes "
            "recoil. GAME FEEL: every hit lands with a short hit-pause, a small screen shake, a white hit flash, "
            "knockback, sparks or bone chips, and a crisp sound; kills burst into bones and goo that stay on the floor "
            "for a while; gold coins spill out and are pulled to the hero. PROGRESSION: chests and kills give gold and "
            "potions; between depths the hero spends gold at a small shrine on simple upgrades (more hearts, a stronger "
            "sword, a brighter torch with a wider light pool), so the hero visibly grows stronger over the run; a floor "
            "takes about one to two minutes, so the descent keeps moving. SELF-PLAYING, WITH OPTIONAL CONTROLS: the hero "
            "plays itself from the moment the page loads and never needs a key, click or touch, but the player can take "
            "over at any time with WASD or the arrow keys to move, Space to attack and Shift to dodge (a gamepad works "
            "too); after a few seconds without input, the hero goes back to playing itself from where it is, and it "
            "never gets stuck on walls, doors or props. It explores room by room on its own, walks to monsters and "
            "fights them with combos and dodges, opens chests for gold and potions, drinks a potion when hurt, buys "
            "upgrades, finds the key, unlocks the door to the stairs and descends to the next, deeper level, forever, "
            "so the page is a self-running game to watch. If the hero dies, a short death card shows depth reached and "
            "monsters slain for a few seconds, then a fresh run starts by itself. ENEMIES MUST BE PRESENT AND ACTIVE: "
            "every room and most corridors hold monsters that are clearly visible on screen, they notice the hero, "
            "approach and attack, and the hero fights them in frequent, readable sword fights; a fight should be on "
            "screen most of the time, never long stretches of an empty dungeon. A small HUD shows health hearts, gold, "
            "depth and monsters slain, plus a short line when the key is found or a door unlocks, in a crisp pixel font "
            "large enough to read at a glance, with no other text over the scene; the game title shows for only a couple "
            "of seconds at the start and never covers the play. Nothing passes through anything it should not: no "
            "walking through walls, pillars or monsters. Expose window.__game with state() (hero position and health, "
            "depth, gold, slain, current AI goal, mode: attract or player) and act(name, args) helpers for tests. Add "
            "synthesized sound with Web Audio: footsteps on stone, the crackling torch, sword swings and hits, monster "
            "squeals, coins, a door unlocking, the stairs, and a low dungeon drone; because browsers gate audio behind a "
            "gesture, show only a small, unobtrusive \"click for sound\" hint in a corner that enables audio when "
            "clicked; the game itself starts and runs immediately without it and never waits for any input. Make it fill "
            "the window, resize cleanly, run smoothly at 60 fps and start with zero console errors. Deliver it as a "
            "single self-contained HTML file; any libraries are allowed.\n\n"
            "ATTRACT MODE QUALITY (REQUIRED, in addition to everything else said about attract mode): the self-playing "
            "demo must look like a skilled player is really playing. It starts on its own as soon as the page has loaded, "
            "and starts again by itself after about 15 seconds without input (and after a game-over, win or result card "
            "has been idle for 15 seconds). The AI must (1) move with the real gait and the real physics, exactly as the "
            "player would: it uses the same movement, aiming, shooting, building and interaction code paths and the same "
            "rules, never teleports and never cheats; (2) choose purposeful targets (the nearest ripe plant, the most "
            "dangerous enemy, the next chimney, the best tile, the stray sheep) and head for them along a real path that "
            "goes around obstacles, walls and props, never through them; (3) show EVERY core mechanic of the game within "
            "about 60 seconds (for example moving, aiming, firing or throwing, picking up, upgrading or building, using "
            "cover, taking damage, a kill, a wave or level change, a refill or pickup, a failure and a restart if the "
            "game has them); (4) make visible progress (score, wave, harvest, flock or build counts rise over time) and "
            "never stay stuck, idle, jittering, spinning on the spot, oscillating between two targets or repeating one "
            "action; add a watchdog that, when no progress has happened for 6 seconds, picks a new goal; (5) vary its "
            "behaviour with a seeded generator so successive minutes differ; (6) never block the first-input hand-over: "
            "any key, click or touch ends the demo cleanly, resets to a fresh game with the normal controls, and does "
            "not trigger an action itself. For this game the hand-over keeps the current run: the first input simply "
            "gives the player control of the hero where it stands, without an action of its own, and control returns to "
            "the AI after a few seconds without input, as described above."
        ),
        "themes": {
            "isometric_camera": ("orthographiccamera", "isometric", "perspectivecamera", "cutaway", "cut-away"),
            "torchlight_shadows": ("pointlight", "shadowmap", "castshadow", "torch", "brazier", "ember"),
            "dither_tiltshift": ("bayer", "dither", "tilt", "vignette", "webglrendertarget", "nearestfilter"),
            "dungeon_world": ("flagstone", "puddle", "barrel", "crate", "chest", "cobweb", "stairs", "spike"),
            "monsters_and_boss": ("skeleton", "rat", "slime", "boss"),
            "combat_progression": ("combo", "dodge", "knockback", "shrine", "potion", "shake"),
            "attract_ai_watchdog": ("attract", "watchdog", "goal", "path"),
            "web_audio_and_api": ("audiocontext", "webkitaudiocontext", "__game"),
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
    observe_s: float | None = None,
    out_dir: Path | None = None,
    stem: str | None = None,
    chrome_bin: str | None = None,
) -> dict:
    """Audit a single-file WebGL2 GPU demo or 3D HTML5 game against SCENES[scene_id]."""
    scene = get_scene(scene_id)
    res = voxel_check.evaluate_html_file(
        html_path,
        scene_id=scene_id,
        scene_spec=scene,
        render=render,
        angles=angles,
        viewport=viewport,
        load_timeout=load_timeout,
        observe_s=observe_s,
        out_dir=out_dir,
        stem=stem,
        chrome_bin=chrome_bin,
    )
    res["suite"] = "gpu-demo"
    res["category"] = scene.get("category")
    if scene.get("credit"):
        res["credit"] = scene["credit"]
    return res


def run(target: Target, spec: dict, run_dir: Path, name: str) -> dict:
    """Run one GPU demo or interactive 3D game benchmark against an OpenAI-compatible target."""
    scene_id = str(spec.get("scene", DEFAULT_SCENE))
    scene = get_scene(scene_id)
    res = voxel_check.run(target, spec, run_dir, name, scene_catalog=SCENES)
    m = res.get("metrics") or {}
    m["suite"] = "gpu-demo"
    m["category"] = scene.get("category")
    if scene.get("credit"):
        m["credit"] = scene["credit"]
    if scene.get("credit_label"):
        m["credit_label"] = scene["credit_label"]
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
            if scene.get("credit"):
                payload["credit"] = scene["credit"]
            payload["summary"] = res["summary"]
            jpath.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
        except Exception:  # noqa: BLE001
            pass
    return res
