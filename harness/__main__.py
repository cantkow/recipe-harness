"""python3 -m harness run|logic|voxel|demo|compare|export|leaderboard|scrub|tables|targets|plans|check|stats|site"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from . import api, leaderboard, session
from .compare import compare
from .config import ROOT, ConfigError, load_plan, load_target
from .export import export, tables
from .scrub import scan_diff, scan_tree


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="python3 -m harness", description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run", help="a plan against a target: lock, down/up, identity, checks, results under runs/")
    r.add_argument("target")
    r.add_argument("--plan", default="logic", help="plan to run (default: logic, the initial gate: 10-question logic off+on, structured, tools, vision, and speculative decoding; optional suites: logic-only, structured, tools, vision-check, speculative, refusal, quick, quick-soak, quality-off, thinking, full)")
    r.add_argument("--no-restart", action="store_true", help="use the server as it is (it must be healthy)")
    r.add_argument("--dry-run", action="store_true", help="show the commands and checks, touch nothing")
    c = sub.add_parser("compare", help="run B against run A (the baseline): scores, tok/s, first token, checks")
    c.add_argument("a", type=Path)
    c.add_argument("b", type=Path)
    c.add_argument("--threshold", type=float, default=5.0, help="percent beyond which a slowdown is a regression")
    c.add_argument("--out", type=Path, help="also write the report here")
    e = sub.add_parser("export", help="copy a run into <recipe>/evidence/<name>/, scrubbed, and print its tables")
    e.add_argument("run", type=Path)
    e.add_argument("recipe", type=Path)
    e.add_argument("name")
    lb = sub.add_parser("leaderboard", help="the recipe down, tensorfold benchmark on its public checkpoint, the recipe up, the receipt published")
    lb.add_argument("target")
    lb.add_argument("--no-publish", action="store_true", help="keep the receipt local")
    t = sub.add_parser("tables", help="README-ready markdown tables of a run or an evidence folder")
    t.add_argument("run", type=Path)
    s = sub.add_parser("scrub", help="personal or machine details in a tree, a file, or a repo's staged diff")
    s.add_argument("path", type=Path)
    s.add_argument("--diff", nargs="?", const="--cached", help="scan `git diff <ref>` of the repo at path (default: staged)")
    sub.add_parser("targets", help="the targets and their settings")
    sub.add_parser("plans", help="the plans and their checks")
    h = sub.add_parser("check", help="is a target's server healthy now (no lock, no restart)")
    h.add_argument("target")
    st = sub.add_parser("stats", help="add runs to the stats/ ledger and render STATS.md, STATS.txt and STATS.pdf")
    st.add_argument("runs", type=Path, nargs="*", help="run folders to add (default: every finished run under runs/)")
    st.add_argument("--import-evidence", type=Path, metavar="RECIPE", help="a recipe checkout: every dated evidence/ folder into --target's ledger")
    st.add_argument("--target", help="the ledger to import into (a target name; a new one for a new model or machine)")
    st.add_argument("--source", help="where the evidence is published, e.g. github.com/<owner>/<recipe>")
    st.add_argument("--served-model", help="the served model name")
    st.add_argument("--model-name", help="the report's model column")
    st.add_argument("--hardware", help="the report's hardware column")
    st.add_argument("--engine", help="the report's engine (e.g. 'TensorFold native, CUDA')")
    si = sub.add_parser("site", help="build the static telemetry & recipe hub site from stats/")
    si.add_argument("--out", type=Path, default=ROOT / "_site", help="output directory (default: _site)")
    si.add_argument("--site-url", help="canonical site base URL (e.g. https://recipes.c21r.com)")
    si.add_argument("--no-fetch-recipes", action="store_true", help="skip fetching live README.md/recipe.toml from GitHub (use local checkouts & registry only)")
    si.add_argument("--mirror", action="store_true", help="bundle full static GitHub repo mirrors (/git, /archives, /raw) from local mirror cache")
    si.add_argument("--no-mirror", action="store_true", help="disable auto-mirroring even when --deploy is set and local mirror cache exists")
    wt = sub.add_parser("weights", help="audit resolved weight/disk specs across targets or measure a local checkpoint directory")
    wt.add_argument("--measure", type=Path, help="measure exact weight_size_gib and disk_storage_gib for a local checkpoint directory")
    wt.add_argument("--audit", action="store_true", help="list all targets with their resolved weight type, weight size, and disk storage")
    si.add_argument("--sync-mirrors", action="store_true", help="sync all public recipe repos plus TensorFold via gh/git into the mirror cache before building")
    si.add_argument("--mirror-cache", type=Path, help="override mirror cache directory (default ~/.cache/recipe-harness/mirrors)")
    si.add_argument("--require-og", action="store_true", help="require Pillow and verify 100%% per-page Open Graph social card coverage (auto-enabled with --deploy)")
    si.add_argument("--deploy", action="store_true", help="deploy built site directly to Cloudflare Workers (recipes.c21r.com) via wrangler")
    si.add_argument("--serve", nargs="?", const=8765, type=int, metavar="PORT", help="also serve the built site locally (default port 8765)")
    lg = sub.add_parser("logic", help="run the initial quality gate (10-Q logic off+on, structured, tools, vision, speculative) against any target or OpenAI URL")
    lg.add_argument("endpoint", help="configured target name or base URL (e.g. http://127.0.0.1:8000)")
    lg.add_argument("--model", help="model ID override (auto-detected from /v1/models when endpoint is a URL)")
    lg.add_argument("--mode", choices=("both", "off", "thinking"), default="both", help="which logic mode(s) to run (default: both)")
    lg.add_argument("--thinking-tokens", type=int, default=50176, help="max_tokens budget for thinking on (default: 50176, auto-capped to server window)")
    lg.add_argument("--off-tokens", type=int, default=16384, help="max_tokens budget for thinking off (default: 16384)")
    lg.add_argument("--workers", type=int, help="parallel requests (default: min(4, max_concurrency) for targets, 1 for raw URLs)")
    lg.add_argument("--ids", help="comma-separated subset of logic question IDs to run (implies --logic-only)")
    lg.add_argument("--logic-only", action="store_true", help="run only the 10 logic questions (skip structured, tools, vision, and speculative checks)")
    lg.add_argument("--out", type=Path, help="output folder (default: runs/<target>/<stamp>-logic)")
    lg.add_argument("--target-name", help="target name to use when recording a raw URL run into stats/")
    lg.add_argument("--record", action="store_true", help="record results into stats/<target>.json and re-render STATS.*")
    lg.add_argument("--no-record", action="store_true", help="do not record results into stats/ (even for configured targets)")
    vx = sub.add_parser("voxel", help="run a creative 3D voxel diorama or 90s voxel demoscene check (terraced-aqueduct-glasshouse, sunken-coral-metro, second-voxelity-94) on a target, OpenAI URL, or local HTML file")
    vx.add_argument("source", help="configured target name, base URL (http://...), or local .html scene file to audit directly")
    vx.add_argument("--scene", default="terraced-aqueduct-glasshouse", help="voxel scene prompt ID (default: terraced-aqueduct-glasshouse; also sunken-coral-metro, second-voxelity-94)")
    vx.add_argument("--model", help="model ID override when source is a URL or target")
    vx.add_argument("--mode", choices=("both", "auto", "direct", "thinking"), default="both", help="generation mode for endpoints (default: both, running Thinking Off + Thinking On)")
    vx.add_argument("--reasoning-effort", help="optional reasoning_effort override for thinking mode (e.g. low, medium, xhigh)")
    vx.add_argument("--thinking-budget", type=int, help="optional thinking_budget token cap for thinking mode")
    vx.add_argument("--seed", type=int, default=42, help="sampling seed for generation (default: 42)")
    vx.add_argument("--open", dest="open_browser", action="store_true", help="open generated/audited HTML scene(s) directly via file:// in a new browser window (no local HTTP server)")
    vx.add_argument("--angles", type=int, default=8, help="number of slow-rotation 360-degree turntable angles or storyboard frames to audit (default: 8)")
    vx.add_argument("--no-render", action="store_true", help="skip headless Chrome WebGL render & z-fighting audit (static HTML audit only)")
    vx.add_argument("--out", type=Path, help="output directory for HTML scene, hero screenshot, turntable/storyboard sheet, z-fighting heatmap, and report")
    vx.add_argument("--record", action="store_true", help="record results and screenshots into stats/<target>.json + stats/voxel/<target>/ and re-render STATS.*")
    vx.add_argument("--target", dest="record_target", help="target name when recording a local HTML file or URL run into stats/")
    vx.add_argument("--model-name", help="display model name override when recording or stamping a local HTML benchmark result")
    vx.add_argument("--hardware", help="hardware label override when recording a local HTML benchmark result")
    vx.add_argument("--engine", help="engine label override when recording a local HTML benchmark result")
    vx.add_argument("--description", help="description override when recording a local HTML benchmark result")
    dm = sub.add_parser("demo", help="run real-time WebGL2 GPU shader & interactive 3D game benchmarks (separate from voxel checks) on a target, OpenAI URL, or local HTML file")
    dm.add_argument("source", help="configured target name, base URL (http://...), or local .html demo file to audit directly")
    dm.add_argument("--scene", default="black-hole-lensing", help="GPU demo or game scene ID (black-hole-lensing, fractal-golden-cathedral, gpu-curl-particles, chrome-glass-kinetics, navier-stokes-cymatics, torchlight-depths, or all for the 5 core shader demos)")
    dm.add_argument("--model", help="model ID override when source is a URL or target")
    dm.add_argument("--mode", choices=("both", "auto", "direct", "thinking"), default="both", help="generation mode for endpoints (default: both, running Thinking Off + Thinking On)")
    dm.add_argument("--reasoning-effort", help="optional reasoning_effort override for thinking mode (e.g. low, medium, xhigh)")
    dm.add_argument("--thinking-budget", type=int, help="optional thinking_budget token cap for thinking mode")
    dm.add_argument("--seed", type=int, default=42, help="sampling seed for generation (default: 42)")
    dm.add_argument("--open", dest="open_browser", action="store_true", help="open generated/audited HTML demo(s) directly via file:// in a new browser window (no local HTTP server)")
    dm.add_argument("--angles", type=int, default=8, help="number of timeline storyboard frames to audit (default: 8)")
    dm.add_argument("--observe-s", type=float, help="live observation window in seconds for self-playing game benchmarks (default: scene observe_s)")
    dm.add_argument("--no-render", action="store_true", help="skip headless Chrome WebGL2 render audit (static HTML audit only)")
    dm.add_argument("--out", type=Path, help="output directory for HTML demo, hero screenshot, storyboard sheet, and report")
    dm.add_argument("--record", action="store_true", help="record results and screenshots into stats/<target>.json + stats/demos/<target>/ and re-render STATS.* (automatic for configured targets unless --no-record)")
    dm.add_argument("--no-record", action="store_true", help="do not record results into stats/ (even for configured targets)")
    dm.add_argument("--target", dest="record_target", help="target name when recording a local HTML file or URL run into stats/")
    dm.add_argument("--model-name", help="display model name override when recording or stamping a local HTML benchmark result")
    dm.add_argument("--hardware", help="hardware label override when recording a local HTML benchmark result")
    dm.add_argument("--engine", help="engine label override when recording a local HTML benchmark result")
    dm.add_argument("--description", help="description override when recording a local HTML benchmark result")
    a = ap.parse_args(argv)
    try:
        return COMMANDS[a.cmd](a)
    except ConfigError as err:
        print(f"config: {err}", file=sys.stderr)
        return 2


def cmd_run(a) -> int:
    target, plan = load_target(a.target), load_plan(a.plan)
    if a.dry_run:
        from .checks import applies
        print(f"target {target.name}: {target.url} as {target.model}; cwd {target.cwd}")
        for k, v in target.section("commands").items():
            print(f"  {k}: {target.expand(v, out='<out>', args='<args>', concurrency='<c>', since='<since>')}")
        for item in target.get("identity", []):
            print(f"  identity {item['name']}: {target.expand(item['cmd'])}" + (f" == {target.expand(item['expect'])}" if "expect" in item else ""))
        print(f"  session: {target.section('session')}")
        print(f"plan {a.plan}: restart {plan.get('restart', True) and not a.no_restart}")
        for spec in plan["checks"]:
            print(f"  {spec['type']:10s} {'' if applies(target, spec['type'], spec) else '(skipped: not served) '}{ {k: v for k, v in spec.items() if k != 'type'} }")
        return 0
    run_dir = session.run(target, plan, Path(a.plan).stem, restart=False if a.no_restart else None)  # a plan by path: its name
    meta = json.loads((run_dir / "meta.json").read_text())
    _record(run_dir)
    print(tables(run_dir))
    return 0 if meta["status"] == "done" and not any(c.get("ok") is False for c in meta["checks"]) else 1


def cmd_compare(a) -> int:
    text, regress = compare(a.a, a.b, a.threshold)
    print(text)
    if a.out:
        a.out.write_text(text)
    return 1 if regress else 0


def _print_demo_publish_urls(target_name: str, scene_ids: list[str]) -> None:
    """Print recipes.c21r.com model, target, and live demo/game publish URLs after recording."""
    try:
        from . import site, stats
        facts = stats.target_facts(target_name)
        model_name = str(facts.get("model_name") or target_name)
        fam = site._infer_family(target_name, model_name)
        fam_slug = site._slugify(fam)
        base = "https://recipes.c21r.com"
        print(f"  publish model page: {base}/models/{fam_slug}/")
        print(f"  publish target page: {base}/target/{target_name}/")
        for sid in scene_ids:
            if sid == "torchlight-depths":
                print(f"  publish live game: {base}/demos/{target_name}/{sid}.scene.html")
                print(f"  publish games hub: {base}/modalities/games/")
            else:
                print(f"  publish live demo: {base}/demos/{target_name}/{sid}.scene.html")
    except Exception:  # noqa: BLE001
        pass


def _record(run_dir: Path) -> None:
    """The run in the ledger and the reports rendered again; a report that fails never fails the run."""
    from . import stats
    try:
        if stats.record(run_dir):
            print(f"stats: {run_dir.name} recorded; STATS.md, STATS.txt and STATS.pdf rendered (commit stats/ and STATS.*)")
            meta = json.loads((run_dir / "meta.json").read_text()) if (run_dir / "meta.json").is_file() else {}
            demo_sids = [
                str(c.get("name") or "").removeprefix("demo-")
                for c in (meta.get("checks") or [])
                if isinstance(c, dict) and c.get("type") == "gpu-demo" and str(c.get("name") or "").startswith("demo-")
            ]
            if demo_sids and meta.get("target"):
                _print_demo_publish_urls(str(meta["target"]), demo_sids)
    except Exception as err:  # noqa: BLE001
        print(f"stats: not recorded ({err})", file=sys.stderr)


def cmd_stats(a) -> int:
    from . import stats
    if a.import_evidence:
        if not (a.target and a.model_name and a.hardware and a.engine):
            print("stats: --import-evidence needs --target, --model-name, --hardware and --engine", file=sys.stderr)
            return 2
        facts = {k: v for k, v in (("served_model", a.served_model), ("model_name", a.model_name), ("hardware", a.hardware),
                                   ("engine", a.engine)) if v}
        n = stats.import_evidence(a.import_evidence, a.target, a.source or a.import_evidence.name, facts)
        print(f"stats: {n} evidence folders of {a.import_evidence} in stats/{a.target}.json")
    runs = a.runs or sorted(p for p in (stats.ROOT / "runs").glob("*/*") if (p / "meta.json").is_file())
    added = [r.name for r in runs if stats.record(r, render_after=False)]
    paths = stats.render()
    print(f"stats: {len(added)} runs recorded; rendered {', '.join(p.name for p in paths)}")
    return 0


def cmd_export(a) -> int:
    _record(a.run)
    dest = export(a.run, a.recipe, a.name)
    hits = scan_tree(dest)
    print(f"exported to {dest}")
    print("publish the recipe's leaderboard result too: python3 -m harness leaderboard <target>")
    if hits:
        print("scrub hits (fix before committing):\n" + "\n".join(hits))
    print(tables(dest))
    return 1 if hits else 0


def cmd_leaderboard(a) -> int:
    run_dir = leaderboard.run(load_target(a.target), publish_it=not a.no_publish)
    return 0 if json.loads((run_dir / "meta.json").read_text())["status"] == "done" else 1


def cmd_tables(a) -> int:
    print(tables(a.run))
    return 0


def cmd_scrub(a) -> int:
    hits = scan_diff(a.path, a.diff) if a.diff else scan_tree(a.path)
    print("\n".join(hits) if hits else "clean")
    return 1 if hits else 0


def cmd_targets(a) -> int:
    for p in sorted((ROOT / "targets").glob("*.toml")):
        if p.stem.endswith(".local") or ".example" in p.stem:
            continue
        try:
            t = load_target(p.stem)
            print(f"{p.stem}: {t.url} ({t.model}) - {t.get('description', '')}")
        except ConfigError as e:
            print(f"{p.stem}: not configured ({e})")
    return 0


def cmd_plans(a) -> int:
    for p in sorted((ROOT / "plans").glob("*.toml")):
        plan = load_plan(p.stem)
        print(f"{p.stem}: {plan.get('description', '')}\n  " + ", ".join(c.get("name", c["type"] + (f"-{c['label']}" if "label" in c else "")) for c in plan["checks"]))
    return 0


def cmd_check(a) -> int:
    t = load_target(a.target)
    ok = api.healthy(t.url)
    print(f"{t.url}: {'healthy' if ok else 'not healthy'}")
    return 0 if ok else 1


def _load_cloudflare_env() -> dict[str, str]:
    import os
    env = dict(os.environ)
    env_file = Path.home() / ".config" / "recipe-harness" / "cloudflare.env"
    if env_file.is_file():
        for raw in env_file.read_text().splitlines():
            line = raw.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            k = k.strip()
            v = v.strip().strip('"').strip("'")
            if k and k not in env:
                env[k] = v
    return env


def cmd_site(a) -> int:
    import subprocess
    from . import mirror as repo_mirror
    from . import site

    cache_dir = a.mirror_cache or repo_mirror.default_cache_dir()
    if a.sync_mirrors:
        synced = repo_mirror.sync_mirrors(cache_dir)
        print(f"mirror: synced {len(synced)} repos into {cache_dir}")

    include_mirror = False
    if not a.no_mirror:
        if a.mirror or a.sync_mirrors:
            include_mirror = True
        elif a.deploy and (cache_dir / "bare").is_dir():
            include_mirror = True

    site_url = a.site_url or ("https://recipes.c21r.com" if a.deploy else None)
    require_og = bool(a.require_og or a.deploy)
    out = site.build(
        a.out,
        site_url=site_url,
        fetch_recipes=not a.no_fetch_recipes,
        include_mirror=include_mirror,
        mirror_cache=cache_dir if include_mirror else None,
        require_og=require_og,
    )
    n_targets = len(list((out / "data" / "targets").glob("*.json")))
    n_recipes = len(list((out / "data" / "recipes").glob("*.json")))
    n_og = len(list((out / "og").rglob("*.png"))) if (out / "og").is_dir() else 0
    n_links = sum(1 for p in out.rglob("index.html") if p != out / "index.html")
    all_assets = [p for p in out.rglob("*") if p.is_file()]
    max_file = max(all_assets, key=lambda p: p.stat().st_size) if all_assets else None
    max_mb = (max_file.stat().st_size / (1024 * 1024)) if max_file else 0.0
    extra = ""
    if include_mirror:
        n_git = len(list((out / "git").glob("*.git"))) if (out / "git").is_dir() else 0
        n_arc = len(list((out / "archives").glob("*.tar.gz"))) if (out / "archives").is_dir() else 0
        extra = f" + {n_git} git mirrors + {n_arc} archives"
    og_note = f" + {n_og} OG cards" + (" (100% verified)" if require_og else "")
    print(
        f"site: built {out} (summary + {n_targets} targets + {n_recipes} recipes{extra}{og_note} + "
        f"{n_links} shareable permalinks; {len(all_assets)} assets, max file {max_mb:.2f} MiB)"
    )
    if a.deploy:
        if max_file and max_file.stat().st_size > 25 * 1024 * 1024:
            print(
                f"site: refusing deploy, asset exceeds Cloudflare 25 MiB limit: {max_file} ({max_mb:.2f} MiB)",
                file=sys.stderr,
            )
            return 1
        env = _load_cloudflare_env()
        if not env.get("CLOUDFLARE_API_TOKEN") or not env.get("CLOUDFLARE_ACCOUNT_ID"):
            print("site: missing CLOUDFLARE_API_TOKEN or CLOUDFLARE_ACCOUNT_ID (check ~/.config/recipe-harness/cloudflare.env)", file=sys.stderr)
            return 1
        env.setdefault("CI", "1")
        r = subprocess.run(["npx", "--yes", "wrangler", "deploy"], cwd=str(ROOT), env=env)
        if r.returncode != 0:
            return r.returncode
    if a.serve:
        site.serve(out, port=a.serve)
    return 0


def cmd_logic(a) -> int:
    from .checks import logic as logic_check
    from .config import Target

    is_url = a.endpoint.startswith(("http://", "https://"))
    if is_url:
        base = a.endpoint.rstrip("/")
        if base.endswith("/v1"):
            base = base[:-3]
        tname = a.target_name or logic_check._slug(base)
        target = Target(tname, {"url": base, "model": a.model or "default", "features": {"max_concurrency": 1}})
    else:
        target = load_target(a.endpoint)
        if a.model:
            target = Target(target.name, {**target.raw, "model": a.model}, target.vars)

    ids = [x.strip() for x in a.ids.split(",") if x.strip()] if a.ids else None
    include_caps = (not a.logic_only) and (not ids)
    run_dir, meta, report = logic_check.quick_run(
        target,
        mode=a.mode,
        off_tokens=a.off_tokens,
        thinking_tokens=a.thinking_tokens,
        workers=a.workers,
        ids=ids,
        include_caps=include_caps,
        auto_features=is_url,
        out_dir=a.out,
    )
    should_record = (not a.no_record) and (a.record or (not is_url))
    if should_record and meta.get("status") == "done":
        _record(run_dir)
    if report:
        print("\n" + report)
    if include_caps:
        cap_lines = [f"- **{c['name']}**: {'PASS' if c.get('ok') else 'FAIL' if c.get('ok') is False else 'SKIPPED/MEASURED'}: {c.get('summary') or c.get('why', '')}"
                     for c in meta.get("checks", []) if c.get("name") in ("structured", "tools", "vision", "speculative")]
        if cap_lines:
            print("### Capability & Speculative Checks (Structured, Tools, Vision, Speculative)\n\n" + "\n".join(cap_lines) + "\n")
    print(f"Saved logs, full thinking transcripts, and findings report in: {run_dir}")
    return 0 if meta.get("status") == "done" and not any(c.get("ok") is False for c in meta.get("checks", [])) else 1


def cmd_voxel(a) -> int:
    from . import stats
    from .checks import logic as logic_check
    from .checks import voxel as voxel_check
    from .config import Target

    src_path = Path(a.source)
    if src_path.is_file():
        out_dir = a.out or src_path.parent
        out_dir.mkdir(parents=True, exist_ok=True)
        # Hard rule: visibly stamp the generating model badge before rendering hero/storyboard frames.
        tname_hint = a.record_target or (src_path.stem if a.record else None)
        facts_hint = stats.target_facts(tname_hint) if tname_hint else {}
        badge_model = a.model_name or facts_hint.get("model_name") or a.model
        if badge_model:
            scene_meta = voxel_check.SCENES.get(a.scene) or {}
            stamped = voxel_check.stamp_model_badge(
                src_path.read_text(encoding="utf-8", errors="replace"),
                model_label=badge_model,
                mode_label="Reference" if a.record else None,
                scene_title=scene_meta.get("title"),
                hardware=a.hardware or facts_hint.get("hardware"),
                target_href=f"/target/{tname_hint}/" if tname_hint else None,
            )
            src_path.write_text(stamped, encoding="utf-8")
        res = voxel_check.evaluate_html_file(
            src_path,
            scene_id=a.scene,
            render=not a.no_render,
            angles=a.angles,
            out_dir=out_dir,
            stem=src_path.stem,
        )
        live = res.get("live") or {}
        geom = live.get("geometry") or {}
        is_demo_kind = (voxel_check.SCENES.get(a.scene) or {}).get("kind") == "demoscene"
        print(f"voxel audit ({src_path.name}): {'PASS' if res['ok'] else 'FAIL'}")
        if live and not live.get("skipped") and live.get("ok"):
            if is_demo_kind:
                print(
                    f"  engine={live.get('engine') or 'webgl2'}, "
                    f"shader_errors={len(live.get('shader_errors') or [])}, "
                    f"motion_delta={live.get('min_orbit_delta', 0)}, "
                    f"unique_colors={live.get('min_unique_colors', 0)}"
                )
            else:
                print(
                    f"  z-fighting worst={live.get('max_angle_zfight_px', 0)} px "
                    f"(patches={live.get('total_zfight_patches', 0)}), "
                    f"coplanar_pairs={geom.get('coplanar_zfight_pairs', 0)}, "
                    f"duplicate_voxels={geom.get('duplicate_voxels', 0)}, "
                    f"orbit_delta={live.get('min_orbit_delta', 0)}"
                )
            if live.get("hero_png"):
                print(f"  hero screenshot: {out_dir / live['hero_png']}")
            if live.get("turntable_png"):
                print(f"  {'storyboard' if is_demo_kind else 'turntable'}: {out_dir / live['turntable_png']}")
            if live.get("heatmap_png"):
                print(f"  z-fighting heatmap: {out_dir / live['heatmap_png']}")
        elif live.get("skipped"):
            print(f"  live WebGL audit skipped: {live.get('reason')}")
        if res["reasons"]:
            for r in res["reasons"]:
                print(f"  - {r}")
        report_path = out_dir / f"{src_path.stem}.voxel-audit.json"
        report_path.write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8")
        print(f"  scene: {src_path.resolve().as_uri()}")
        print(f"  report: {report_path}")
        if a.open_browser:
            opened, url = voxel_check.open_html_in_browser(src_path)
            print(f"  browser window: {'opened' if opened else 'failed'} ({url})")
        if a.record:
            tname = a.record_target or src_path.stem
            ledger_p = stats.record_voxel_audit(
                src_path,
                res,
                target=tname,
                model_name=a.model_name,
                hardware=a.hardware,
                engine=a.engine,
                description=a.description,
                artifact_dir=out_dir,
            )
            print(f"  recorded ledger: {ledger_p}")
        return 0 if res["ok"] else 1

    is_url = a.source.startswith(("http://", "https://"))
    if is_url:
        base = a.source.rstrip("/")
        if base.endswith("/v1"):
            base = base[:-3]
        info = logic_check.probe_endpoint(base, a.model)
        tname = a.record_target or logic_check._slug(base)
        feats = {"thinking": bool(info.get("reasoning") or info.get("thinking_switch") is not False)}
        target = Target(tname, {"url": base, "model": a.model or info.get("model") or "default", "features": feats})
    else:
        target = load_target(a.source)
        if a.model:
            target = Target(target.name, {**target.raw, "model": a.model}, target.vars)

    now_utc = __import__("datetime").datetime.now(__import__("datetime").timezone.utc)
    stamp = now_utc.strftime("%Y%m%d-%H%M%S")
    plan_name = {
        "terraced-aqueduct-glasshouse": "voxel-aqueduct",
        "sunken-coral-metro": "voxel-coral",
        "second-voxelity-94": "voxel-demo94",
    }.get(a.scene, f"voxel-{a.scene}")
    run_dir = a.out or (ROOT / "runs" / target.name / f"{stamp}-{plan_name}")
    run_dir.mkdir(parents=True, exist_ok=True)
    spec = {
        "scene": a.scene,
        "mode": a.mode,
        "angles": a.angles,
        "render": not a.no_render,
        "seed": a.seed,
    }
    if a.reasoning_effort:
        spec["reasoning_effort"] = a.reasoning_effort
    if a.thinking_budget:
        spec["thinking_budget"] = a.thinking_budget
    cname = f"voxel-{a.scene}"
    res = voxel_check.run(target, spec, run_dir, cname)
    print(res["summary"])
    print(f"Saved HTML scene, hero screenshot, turntable contact sheet, z-fighting diagnostics, and transcript in: {run_dir}")
    html_files: list[Path] = []
    modes_m = (res.get("metrics") or {}).get("modes")
    if isinstance(modes_m, dict):
        for mval in modes_m.values():
            hf = mval.get("html_file") if isinstance(mval, dict) else None
            if hf and (run_dir / hf).is_file():
                html_files.append(run_dir / hf)
    if not html_files:
        hf = (res.get("metrics") or {}).get("html_file")
        if hf and (run_dir / hf).is_file():
            html_files.append(run_dir / hf)
    for hp in html_files:
        print(f"  scene: {hp.resolve().as_uri()}")
        if a.open_browser:
            opened, url = voxel_check.open_html_in_browser(hp)
            print(f"  browser window: {'opened' if opened else 'failed'} ({url})")
    (run_dir / f"{cname}.summary.json").write_text(
        json.dumps({"name": cname, "type": "voxel", "ok": res.get("ok"), "summary": res.get("summary"), "metrics": res.get("metrics")}, indent=2) + "\n",
        encoding="utf-8",
    )
    meta = {
        "target": target.name,
        "model": target.model,
        "plan": plan_name,
        "started": stamp,
        "started_utc": now_utc.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "finished": stamp,
        "status": "done" if res.get("ok") else "failed",
        "identity": {},
        "checks": [{"name": cname, "type": "voxel", "ok": res.get("ok"), "summary": res.get("summary")}],
    }
    (run_dir / "meta.json").write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8")
    if a.record:
        stats.record(run_dir)
        print(f"Recorded into stats/{target.name}.json + stats/voxel/{target.name}/ and re-rendered STATS.*")
    return 0 if res.get("ok") else 1


def cmd_demo(a) -> int:
    from . import stats
    from .checks import gpu_demo as demo_check
    from .checks import logic as logic_check
    from .checks import voxel as voxel_check
    from .config import Target

    src_path = Path(a.source)
    if src_path.is_file():
        scene_id = a.scene
        if scene_id == "all":
            scene_id = demo_check.DEFAULT_SCENE
        scene_meta = demo_check.get_scene(scene_id)
        out_dir = a.out or src_path.parent
        out_dir.mkdir(parents=True, exist_ok=True)
        # Hard rule: visibly stamp the generating model badge before rendering hero/storyboard frames.
        tname_hint = a.record_target or (src_path.stem if a.record else None)
        facts_hint = stats.target_facts(tname_hint) if tname_hint else {}
        badge_model = a.model_name or facts_hint.get("model_name") or a.model
        if badge_model:
            stamped = voxel_check.stamp_model_badge(
                src_path.read_text(encoding="utf-8", errors="replace"),
                model_label=badge_model,
                mode_label="Reference" if a.record else None,
                scene_title=scene_meta.get("title"),
                hardware=a.hardware or facts_hint.get("hardware"),
                target_href=f"/target/{tname_hint}/" if tname_hint else None,
            )
            src_path.write_text(stamped, encoding="utf-8")
        res = demo_check.evaluate_html_file(
            src_path,
            scene_id=scene_id,
            render=not a.no_render,
            angles=a.angles,
            observe_s=a.observe_s,
            out_dir=out_dir,
            stem=src_path.stem,
        )
        live = res.get("live") or {}
        print(f"gpu-demo audit ({src_path.name} / {scene_id}): {'PASS' if res['ok'] else 'FAIL'}")
        if live and not live.get("skipped") and live.get("ok"):
            if scene_meta.get("kind") == "game":
                ginfo = live.get("game") or {}
                print(
                    f"  engine={live.get('engine') or 'threejs-game'}, "
                    f"fps={ginfo.get('approx_fps', 0)}, "
                    f"mode={ginfo.get('initial_mode') or '?'}->{ginfo.get('handover_mode') or '?'}, "
                    f"hero_dist={ginfo.get('hero_distance', 0)}, "
                    f"motion_delta={live.get('min_orbit_delta', 0)}, "
                    f"unique_colors={live.get('min_unique_colors', 0)}"
                )
            else:
                print(
                    f"  engine={live.get('engine') or 'webgl2'}, "
                    f"shader_errors={len(live.get('shader_errors') or [])}, "
                    f"motion_delta={live.get('min_orbit_delta', 0)}, "
                    f"unique_colors={live.get('min_unique_colors', 0)}"
                )
            if live.get("hero_png"):
                print(f"  hero screenshot: {out_dir / live['hero_png']}")
            if live.get("turntable_png"):
                print(f"  storyboard: {out_dir / live['turntable_png']}")
        elif live.get("skipped"):
            print(f"  live WebGL2 audit skipped: {live.get('reason')}")
        if res["reasons"]:
            for r in res["reasons"]:
                print(f"  - {r}")
        report_path = out_dir / f"{src_path.stem}.demo-audit.json"
        report_path.write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8")
        print(f"  demo: {src_path.resolve().as_uri()}")
        print(f"  report: {report_path}")
        if a.open_browser:
            opened, url = voxel_check.open_html_in_browser(src_path)
            print(f"  browser window: {'opened' if opened else 'failed'} ({url})")
        if a.record:
            tname = a.record_target or src_path.stem
            ledger_p = stats.record_gpu_demo_audit(
                src_path,
                res,
                target=tname,
                model_name=a.model_name,
                hardware=a.hardware,
                engine=a.engine,
                description=a.description,
                artifact_dir=out_dir,
            )
            print(f"  recorded ledger: {ledger_p}")
            _print_demo_publish_urls(tname, [scene_id])
        return 0 if res["ok"] else 1

    is_url = a.source.startswith(("http://", "https://"))
    if is_url:
        base = a.source.rstrip("/")
        if base.endswith("/v1"):
            base = base[:-3]
        info = logic_check.probe_endpoint(base, a.model)
        tname = a.record_target or logic_check._slug(base)
        feats = {"thinking": bool(info.get("reasoning") or info.get("thinking_switch") is not False)}
        target = Target(tname, {"url": base, "model": a.model or info.get("model") or "default", "features": feats})
    else:
        target = load_target(a.source)
        if a.model:
            target = Target(target.name, {**target.raw, "model": a.model}, target.vars)

    scene_ids = list(demo_check.CORE_SCENES) if a.scene == "all" else [a.scene]
    for sid in scene_ids:
        demo_check.get_scene(sid)

    now_utc = __import__("datetime").datetime.now(__import__("datetime").timezone.utc)
    stamp = now_utc.strftime("%Y%m%d-%H%M%S")
    run_dir = a.out or (ROOT / "runs" / target.name / f"{stamp}-demo")
    run_dir.mkdir(parents=True, exist_ok=True)
    all_ok = True
    checks_meta: list[dict] = []
    for sid in scene_ids:
        spec = {
            "scene": sid,
            "mode": a.mode,
            "angles": a.angles,
            "render": not a.no_render,
            "seed": a.seed,
        }
        if a.observe_s is not None:
            spec["observe_s"] = a.observe_s
        if a.reasoning_effort:
            spec["reasoning_effort"] = a.reasoning_effort
        if a.thinking_budget:
            spec["thinking_budget"] = a.thinking_budget
        cname = f"demo-{sid}"
        res = demo_check.run(target, spec, run_dir, cname)
        all_ok = all_ok and bool(res.get("ok"))
        print(res["summary"])
        html_files: list[Path] = []
        modes_m = (res.get("metrics") or {}).get("modes")
        if isinstance(modes_m, dict):
            for mval in modes_m.values():
                hf = mval.get("html_file") if isinstance(mval, dict) else None
                if hf and (run_dir / hf).is_file():
                    html_files.append(run_dir / hf)
        if not html_files:
            hf = (res.get("metrics") or {}).get("html_file")
            if hf and (run_dir / hf).is_file():
                html_files.append(run_dir / hf)
        for hp in html_files:
            print(f"  demo: {hp.resolve().as_uri()}")
            if a.open_browser:
                opened, url = voxel_check.open_html_in_browser(hp)
                print(f"  browser window: {'opened' if opened else 'failed'} ({url})")
        (run_dir / f"{cname}.summary.json").write_text(
            json.dumps({"name": cname, "type": "gpu-demo", "ok": res.get("ok"), "summary": res.get("summary"), "metrics": res.get("metrics")}, indent=2) + "\n",
            encoding="utf-8",
        )
        checks_meta.append({"name": cname, "type": "gpu-demo", "ok": res.get("ok"), "summary": res.get("summary")})
    print(f"Saved GPU demo HTML, hero screenshots, storyboards, and transcripts in: {run_dir}")
    meta = {
        "target": target.name,
        "model": target.model,
        "plan": "demo-suite" if len(scene_ids) > 1 else f"demo-{scene_ids[0]}",
        "started": stamp,
        "started_utc": now_utc.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "finished": stamp,
        "status": "done" if all_ok else "failed",
        "identity": {},
        "checks": checks_meta,
    }
    (run_dir / "meta.json").write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8")
    should_record = (not a.no_record) and (a.record or (not is_url))
    if should_record:
        stats.record(run_dir)
        print(f"Recorded into stats/{target.name}.json + stats/demos/{target.name}/ and re-rendered STATS.*")
        _print_demo_publish_urls(target.name, scene_ids)
    return 0 if all_ok else 1


def cmd_weights(a) -> int:
    from . import site, weights as weight_meta
    if a.measure:
        m = weight_meta.measure_checkpoint_dir(a.measure)
        print(f"files = {m['files']}")
        print(f"weight_size_gib = {m['weight_size_gib']}")
        print(f"disk_storage_gib = {m['disk_storage_gib']}")
        if m["engram_gib"]:
            print(f"# engram_gib = {m['engram_gib']}")
        if m["ple_gib"]:
            print(f"# ple_gib = {m['ple_gib']}")
        return 0
    ledger_dir = ROOT / "stats"
    for p in sorted(ledger_dir.glob("*.json")):
        try:
            book = json.loads(p.read_text())
        except Exception:
            continue
        tid = book.get("target") or p.stem
        runs = book.get("runs") or []
        last = runs[-1] if runs else {}
        tf = site._target_toml(tid, ROOT)
        mn = tf.get("model_name") or last.get("model_name") or last.get("model") or tid
        w = weight_meta.resolve_weights(
            tid,
            model_name=mn,
            description=tf.get("description") or last.get("description") or "",
            engine=tf.get("engine") or last.get("engine") or "",
            explicit={**last, **tf},
        )
        print(
            f"{tid:54s} | {w['type_short']:14s} | wt={weight_meta.format_gib(w['weight_gib']):>10s} | "
            f"disk={weight_meta.format_gib(w['disk_gib']):>10s} | {w.get('params') or '-'}"
        )
    return 0


COMMANDS = {
    "run": cmd_run, "logic": cmd_logic, "voxel": cmd_voxel, "demo": cmd_demo, "stats": cmd_stats, "compare": cmd_compare, "export": cmd_export,
    "leaderboard": cmd_leaderboard, "tables": cmd_tables, "scrub": cmd_scrub, "targets": cmd_targets,
    "plans": cmd_plans, "check": cmd_check, "site": cmd_site, "weights": cmd_weights}

if __name__ == "__main__":
    sys.exit(main())
