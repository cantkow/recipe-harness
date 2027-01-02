"""Unified recipe catalog collector for static site generation (recipes.c21r.com).

Collects every published GitHub recipe repository tracked by ``harness/recipes.py``, enriches it with
live GitHub repo metadata, ``README.md``, and ``recipe.toml`` (from GitHub raw/REST APIs when fetching
is enabled, with automatic local sibling-directory fallback), and joins it with live benchmark telemetry
from ``summary_payload``.

Stdlib only (no third-party dependencies).
"""

from __future__ import annotations

import concurrent.futures
import json
import os
import re
import textwrap
import tomllib
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

from . import mirror as repo_mirror
from . import recipes as recipe_registry
from . import weights as weight_meta

_GH_USER_AGENT = "recipe-harness-site-builder/1.0"
_FENCE_RE = re.compile(r"```([a-zA-Z0-9_-]*)\n(.*?)```", re.DOTALL)
_HF_URL_RE = re.compile(r"https://huggingface\.co/([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+)")


def _gh_headers() -> dict[str, str]:
    headers = {
        "User-Agent": _GH_USER_AGENT,
        "Accept": "application/vnd.github+json",
    }
    tok = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN") or ""
    if tok.strip():
        headers["Authorization"] = f"Bearer {tok.strip()}"
    return headers


def _http_get_text(
    url: str,
    *,
    timeout: float = 10.0,
    api: bool = False,
    accept: str | None = None,
) -> str | None:
    headers = _gh_headers() if api else {"User-Agent": _GH_USER_AGENT}
    if accept:
        headers = {**headers, "Accept": accept}
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            if resp.status != 200:
                return None
            return resp.read().decode("utf-8", errors="replace")
    except (urllib.error.URLError, TimeoutError, OSError):
        return None


def _fetch_repo_file(owner: str, slug: str, path: str, branch: str, timeout: float = 10.0) -> str | None:
    """Fetch raw file content via GitHub Contents API (always fresh, auth-aware), falling back to raw CDN."""
    api_url = f"https://api.github.com/repos/{owner}/{slug}/contents/{path}?ref={branch}"
    txt = _http_get_text(api_url, timeout=timeout, api=True, accept="application/vnd.github.raw+json")
    if txt is not None:
        return txt
    raw_url = f"https://raw.githubusercontent.com/{owner}/{slug}/{branch}/{path}"
    return _http_get_text(raw_url, timeout=timeout, api=False)


def _fetch_owner_repos(owner: str, timeout: float = 12.0) -> dict[str, dict[str, Any]]:
    """Fetch public repository metadata for ``owner`` via GitHub REST API (paginated)."""
    out: dict[str, dict[str, Any]] = {}
    for page in range(1, 5):
        url = f"https://api.github.com/users/{owner}/repos?per_page=100&type=public&sort=pushed&page={page}"
        raw = _http_get_text(url, timeout=timeout, api=True)
        if not raw:
            break
        try:
            rows = json.loads(raw)
        except ValueError:
            break
        if not isinstance(rows, list) or not rows:
            break
        for r in rows:
            if isinstance(r, dict) and r.get("name"):
                out[str(r["name"]).lower()] = r
        if len(rows) < 100:
            break
    return out


def _extract_quickstart(readme: str, owner: str, slug: str) -> str:
    """Extract the best copy-pasteable quickstart shell snippet from a README."""
    best = ""
    for lang, body in _FENCE_RE.findall(readme or ""):
        lang_l = (lang or "").strip().lower()
        if lang_l not in ("bash", "sh", "zsh", "shell", ""):
            continue
        code = textwrap.dedent(body).strip()
        if not code:
            continue
        if f"git clone https://github.com/{owner}/{slug}" in code or "python3 -m " in code:
            return code
        if not best and ("git clone" in code or "serve" in code or "docker" in code):
            best = code
    if best:
        return best
    return f"git clone https://github.com/{owner}/{slug}.git\ncd {slug}"


def _extract_readme_summary(readme: str) -> str:
    """Extract a clean first plain-text paragraph from README.md (skipping HTML, badges, and headings)."""
    if not readme:
        return ""
    lines = readme.splitlines()
    buf: list[str] = []
    in_code = False
    in_html = False
    for raw in lines:
        s = raw.strip()
        if s.startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        if s.startswith("<div") or s.startswith("<!--"):
            if "</div>" not in s and "-->" not in s:
                in_html = True
            continue
        if in_html:
            if "</div>" in s or "-->" in s:
                in_html = False
            continue
        if not s:
            if buf:
                break
            continue
        if (
            s.startswith("#")
            or s.startswith("[![")
            or s.startswith("![")
            or s.startswith(">")
            or s.startswith("---")
            or s.startswith("|")
            or s.startswith("<")
            or s.startswith("[Quickstart]")
        ):
            if buf:
                break
            continue
        buf.append(s)
    text = " ".join(buf)
    # Strip markdown links/bold/code for clean meta description
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"[*_`]", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text[:280]


def _extract_hf_repos(toml_data: dict[str, Any], readme: str) -> list[str]:
    seen: list[str] = []

    def _add(val: Any) -> None:
        if not isinstance(val, str):
            return
        s = val.strip().rstrip("/")
        if s.startswith("https://huggingface.co/"):
            s = s[len("https://huggingface.co/"):]
        if "/" in s and len(s.split("/")) == 2 and s not in seen:
            seen.append(s)

    model_cfg = toml_data.get("model") if isinstance(toml_data.get("model"), dict) else {}
    _add(model_cfg.get("repo"))
    _add(model_cfg.get("drafter_repo"))
    for m in _HF_URL_RE.finditer(readme or ""):
        slug = m.group(1).rstrip(".,;:)]}>")
        if slug.split("/")[0].lower() not in ("spaces", "datasets", "docs", "blog"):
            _add(slug)
    return seen[:6]


def _infer_tags(slug: str, desc: str, topics: list[str], toml_data: dict[str, Any], targets: list[dict]) -> dict[str, Any]:
    hay = " ".join([
        slug,
        desc,
        " ".join(topics),
        json.dumps(toml_data, default=str),
        " ".join(f"{t.get('hardware', '')} {t.get('engine', '')} {t.get('model_name', '')} {t.get('modality', '')}" for t in targets),
    ]).lower()

    # Hardware bucket
    hw_tags: list[str] = []
    if targets:
        seen_hw: list[str] = []
        for t in targets:
            hs = t.get("hw_short")
            if hs and hs not in seen_hw:
                seen_hw.append(hs)
        hw_tags = seen_hw
    if not hw_tags:
        if "2x-m5" in slug:
            hw_tags.append("2x M5 Ultra")
        elif "m5" in slug or "metal" in slug:
            hw_tags.append("M5 Ultra")
        elif "5090" in slug:
            hw_tags.append("RTX 5090")
        elif "4090" in slug:
            hw_tags.append("RTX 4090")
        elif "4080" in slug:
            hw_tags.append("RTX 4080")
        elif "4x" in slug and ("sparks" in slug or "spark" in slug or "gb10" in slug):
            hw_tags.append("4x DGX Spark")
        elif "1x" in slug and ("spark" in slug or "gb10" in slug):
            hw_tags.append("1x DGX Spark")
        elif "sparks" in slug or "spark" in slug:
            hw_tags.append("2x DGX Spark")
        elif "gb10" in slug:
            hw_tags.append("DGX Spark (GB10)")

    # Format / quant tags
    fmt_tags: list[str] = []
    for label, pat in (
        ("EXL3", "exl3"),
        ("MLX", "mlx"),
        ("NVFP4", "nvfp4"),
        ("BF16", "bf16"),
        ("INT4", "int4"),
        ("DFlash2", "dflash"),
        ("MTP", "mtp"),
        ("Vision", "vision"),
    ):
        if pat in hay and label not in fmt_tags:
            fmt_tags.append(label)

    # Primary modality
    modalities: list[str] = []
    for t in targets:
        m = t.get("modality")
        if m and m not in modalities:
            modalities.append(m)
    if not modalities:
        if "ocr" in slug:
            modalities.append("ocr")
        elif "zonos" in slug or "speech" in slug:
            modalities.append("speech")
        elif "ltx-2" in slug or "ltx2" in slug or "magi-2" in slug or "magi2" in slug or "video" in slug:
            modalities.append("video")
        elif "moss-image" in slug or "ideogram" in slug or "image" in slug:
            modalities.append("image")
        elif "magenta" in slug or "music" in slug:
            modalities.append("music")
        else:
            modalities.append("llm")

    # Engine
    engine = ""
    if isinstance(toml_data.get("engine"), dict) and toml_data["engine"].get("tensorfold_repo"):
        engine = "TensorFold"
    elif targets:
        engine = str(targets[0].get("engine_short") or targets[0].get("engine") or "")
    elif "tensorfold" in hay or "metal" in slug or "exl3" in slug:
        engine = "TensorFold"
    elif "mlx" in hay:
        engine = "MLX"

    return {
        "hardware": hw_tags,
        "formats": fmt_tags,
        "modalities": modalities,
        "primary_modality": modalities[0] if modalities else "llm",
        "engine": engine,
    }


def _extract_toml_highlights(toml_data: dict[str, Any]) -> dict[str, Any]:
    if not isinstance(toml_data, dict):
        return {}
    m = toml_data.get("model") if isinstance(toml_data.get("model"), dict) else {}
    e = toml_data.get("engine") if isinstance(toml_data.get("engine"), dict) else {}
    s = toml_data.get("serve") if isinstance(toml_data.get("serve"), dict) else {}
    loc = toml_data.get("local") if isinstance(toml_data.get("local"), dict) else {}
    out = {
        "model_repo": m.get("repo") or "",
        "model_revision": m.get("revision") or "",
        "served_name": m.get("served_name") or "",
        "drafter_repo": m.get("drafter_repo") or "",
        "drafter_revision": m.get("drafter_revision") or "",
        "engine_branch": e.get("tensorfold_branch") or "",
        "engine_sha": e.get("tensorfold_sha") or "",
        "context": s.get("context"),
        "parallel": s.get("parallel"),
        "backbone_quant": s.get("backbone_quant") or "",
        "vision": s.get("vision"),
        "vision_pdf": s.get("vision_pdf"),
        "prompt_cache_gib": s.get("prompt_cache_gib"),
        "host": loc.get("host") or "",
        "port": loc.get("port"),
    }
    return {k: v for k, v in out.items() if v not in ("", None)}


def _fetch_one_recipe(
    owner: str,
    slug: str,
    meta: dict[str, Any] | None,
    *,
    fetch: bool,
    local_roots: list[Path],
    mirror_bare_dir: Path | None = None,
) -> dict[str, Any]:
    branch = str((meta or {}).get("default_branch") or "main")
    readme = ""
    toml_raw = ""
    toml_name = "recipe.toml"
    source = "registry"

    extra_specs = recipe_registry.RECIPE_EXTRA_DOCS.get(slug.lower()) or ()
    extra_docs: list[dict[str, Any]] = []

    # 1. Prefer mirrored bare repo when available (fresh, offline-safe, works during GitHub outages)
    if mirror_bare_dir is not None:
        bare_repo = mirror_bare_dir / f"{slug}.git"
        if bare_repo.is_dir():
            branch = repo_mirror._repo_default_branch(bare_repo, branch)
            r = repo_mirror.read_blob_text(bare_repo, branch, "README.md")
            if r:
                readme = r
                source = "mirror"
            for cand in ("recipe.toml", "config.toml"):
                t = repo_mirror.read_blob_text(bare_repo, branch, cand)
                if t:
                    toml_raw = t
                    toml_name = cand
                    break

    # 2. Remote GitHub Contents API when fetch=True and mirror did not already supply files
    if fetch and (not readme or not toml_raw):
        if not readme:
            r = _fetch_repo_file(owner, slug, "README.md", branch, timeout=10.0)
            if r:
                readme = r
                source = "github"
        if not toml_raw:
            for cand in ("recipe.toml", "config.toml"):
                t = _fetch_repo_file(owner, slug, cand, branch, timeout=8.0)
                if t:
                    toml_raw = t
                    toml_name = cand
                    break

    # 3. Local sibling checkout fallback (also picks up local checkouts when offline / --no-fetch-recipes)
    for base in local_roots:
        repo_dir = base / slug
        if not repo_dir.is_dir():
            continue
        if not readme and (repo_dir / "README.md").is_file():
            try:
                readme = (repo_dir / "README.md").read_text(errors="replace")
                source = "local"
            except OSError:
                pass
        if not toml_raw:
            for cand in ("recipe.toml", "config.toml"):
                if (repo_dir / cand).is_file():
                    try:
                        toml_raw = (repo_dir / cand).read_text(errors="replace")
                        toml_name = cand
                        break
                    except OSError:
                        pass

    # 4. Collect configured extra markdown docs (e.g. docs/RESEARCH_LOG.md) via mirror -> GitHub -> local
    for rel_path, doc_slug, default_title in extra_specs:
        doc_md = ""
        if mirror_bare_dir is not None:
            bare_repo = mirror_bare_dir / f"{slug}.git"
            if bare_repo.is_dir():
                d_txt = repo_mirror.read_blob_text(bare_repo, branch, rel_path)
                if d_txt:
                    doc_md = d_txt
        if fetch and not doc_md:
            d_txt = _fetch_repo_file(owner, slug, rel_path, branch, timeout=12.0)
            if d_txt:
                doc_md = d_txt
        if not doc_md:
            for base in local_roots:
                cand_path = base / slug / rel_path
                if cand_path.is_file():
                    try:
                        doc_md = cand_path.read_text(errors="replace")
                        break
                    except OSError:
                        pass
        if doc_md:
            doc_title = default_title
            for line in doc_md.splitlines()[:20]:
                m_h1 = re.match(r"^#\s+(.+?)\s*$", line.strip())
                if m_h1:
                    t_clean = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", m_h1.group(1)).strip()
                    t_clean = re.sub(r"[*_`]", "", t_clean).strip()
                    if t_clean:
                        doc_title = t_clean
                        break
            h2_count = sum(1 for ln in doc_md.splitlines() if re.match(r"^##\s+", ln.strip()))
            entry_count = sum(1 for ln in doc_md.splitlines() if re.match(r"^##\s+.*\bEntry\s+\d+\b", ln.strip()))
            extra_docs.append({
                "slug": doc_slug,
                "path": rel_path,
                "title": doc_title,
                "tab_label": default_title,
                "summary": _extract_readme_summary(doc_md),
                "entries": entry_count or h2_count,
                "markdown": doc_md,
            })

    toml_data: dict[str, Any] = {}
    if toml_raw:
        try:
            parsed = tomllib.loads(toml_raw)
            if isinstance(parsed, dict):
                toml_data = parsed
        except (ValueError, tomllib.TOMLDecodeError):
            toml_data = {}

    return {
        "owner": owner,
        "slug": slug,
        "branch": branch,
        "source": source,
        "readme_md": readme,
        "recipe_toml_name": toml_name if toml_raw else "",
        "recipe_toml_raw": toml_raw,
        "recipe_toml": toml_data,
        "extra_docs": extra_docs,
        "gh_meta": meta or {},
    }


def _target_headline(t: dict[str, Any]) -> dict[str, Any] | None:
    c1 = (t.get("ruler") or {}).get("c1") or {}
    if c1.get("code") is not None:
        return {"value": c1["code"], "unit": "tok/s", "label": "1-stream code"}
    if c1.get("avg") is not None:
        return {"value": c1["avg"], "unit": "tok/s", "label": "1-stream avg"}
    if isinstance(t.get("ocr"), dict) and t["ocr"].get("decode_max"):
        return {"value": t["ocr"]["decode_max"], "unit": "tok/s", "label": "OCR peak"}
    if isinstance(t.get("speech"), dict) and (t["speech"].get("peak_conc_rt") or t["speech"].get("peak_rt")):
        return {"value": t["speech"].get("peak_conc_rt") or t["speech"].get("peak_rt"), "unit": "x RT", "label": "Speech RT"}
    if isinstance(t.get("music"), dict) and t["music"].get("peak_rt"):
        return {"value": t["music"]["peak_rt"], "unit": "x RT", "label": "Music RT"}
    if isinstance(t.get("videos"), dict) and t["videos"].get("base_s"):
        return {"value": t["videos"]["base_s"], "unit": "s", "label": t["videos"].get("base_label") or "512x320 25f"}
    if isinstance(t.get("images"), dict) and t["images"].get("best_1024_s"):
        return {"value": t["images"]["best_1024_s"], "unit": "s", "label": "1024px fast"}
    return None


def build_mirror_quickstart(
    quickstart: str,
    owner: str,
    slug: str,
    site_url: str,
    *,
    uses_tensorfold: bool = False,
) -> str:
    """Rewrite a recipe quickstart snippet to clone from the Cloudflare mirror."""
    base = site_url.rstrip("/")
    git_base = f"{base}/git/"
    mirror_url = f"{git_base}{slug}.git"
    code = (quickstart or f"git clone https://github.com/{owner}/{slug}.git\ncd {slug}").strip()

    # Rewrite direct GitHub clone URLs for this recipe (with or without .git)
    code = re.sub(
        rf"https://github\.com/{re.escape(owner)}/{re.escape(slug)}(?:\.git)?(?=\s|$)",
        mirror_url,
        code,
        flags=re.IGNORECASE,
    )
    # Rewrite any other BobClawblaw git clone URLs inside the snippet
    code = re.sub(
        rf"https://github\.com/{re.escape(owner)}/([A-Za-z0-9_.-]+?)(?:\.git)?(?=\s|$)",
        lambda m: f"{git_base}{m.group(1)}.git",
        code,
        flags=re.IGNORECASE,
    )

    if mirror_url not in code and f"/{slug}" not in code:
        code = f"git clone {mirror_url}\ncd {slug}\n\n" + code

    if uses_tensorfold and "insteadOf" not in code and f"github.com/{owner}" in (quickstart or ""):
        header = (
            f"# Route {owner} git clones (including TensorFold) through the Cloudflare mirror:\n"
            f'git config --global url."{git_base}".insteadOf "https://github.com/{owner}/"\n\n'
        )
        code = header + code
    return code


def collect_recipes(
    summary_payload: dict[str, Any],
    root: Path,
    *,
    fetch: bool = True,
    max_workers: int = 8,
    mirror_cache: Path | None = None,
) -> tuple[list[dict[str, Any]], dict[str, dict[str, Any]]]:
    """Build compact recipe catalog entries and per-recipe full detail bundles."""
    owner_default = recipe_registry.DEFAULT_OWNER

    # Index targets by recipe repo (slug)
    repo_specs: dict[str, tuple[str, str]] = {}
    targets_by_slug: dict[str, list[dict[str, Any]]] = {}

    for slug in recipe_registry.KNOWN_RECIPES:
        repo_specs[slug.lower()] = (owner_default, slug)

    for t in summary_payload.get("targets") or []:
        repo = t.get("recipe_repo")
        url = t.get("recipe_url")
        info = recipe_registry.normalize_recipe_url(repo or url)
        if not info:
            continue
        k = info["name"].lower()
        repo_specs.setdefault(k, (info["owner"], info["name"]))
        targets_by_slug.setdefault(k, []).append(t)

    # Load cached mirror repo metadata first (populated by gh repo list during mirror sync)
    mirror_bare_dir: Path | None = None
    cached_meta: dict[str, dict[str, Any]] = {}
    if mirror_cache is not None and (mirror_cache / "bare").is_dir():
        mirror_bare_dir = mirror_cache / "bare"
        cached_meta = repo_mirror.load_cached_repos_meta(mirror_cache)
        for k, meta in cached_meta.items():
            if meta.get("private") or meta.get("fork"):
                continue
            if k in recipe_registry.NON_RECIPE_REPOS:
                continue
            rname = str(meta.get("name") or "")
            if rname:
                repo_specs.setdefault(k, (owner_default, rname))

    # Fetch GitHub repo list once per owner (fills gaps when mirror cache is absent)
    owners = sorted({ow for ow, _ in repo_specs.values()})
    gh_meta_by_owner: dict[str, dict[str, dict[str, Any]]] = {}
    if cached_meta:
        gh_meta_by_owner[owner_default] = dict(cached_meta)
    if fetch:
        for ow in owners:
            remote_meta = _fetch_owner_repos(ow)
            if remote_meta:
                merged = dict(gh_meta_by_owner.get(ow, {}))
                merged.update(remote_meta)
                gh_meta_by_owner[ow] = merged
                if ow.lower() == owner_default.lower():
                    for k, meta in remote_meta.items():
                        if meta.get("private") or meta.get("fork") or k in recipe_registry.NON_RECIPE_REPOS:
                            continue
                        rname = str(meta.get("name") or "")
                        if rname:
                            repo_specs.setdefault(k, (owner_default, rname))

    local_roots = [p for p in (root.parent, Path.home() / "github") if p.is_dir()]

    fetched: dict[str, dict[str, Any]] = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=max(1, max_workers)) as pool:
        futs = {
            pool.submit(
                _fetch_one_recipe,
                ow,
                slug,
                gh_meta_by_owner.get(ow, {}).get(slug.lower()),
                fetch=fetch,
                local_roots=local_roots,
                mirror_bare_dir=mirror_bare_dir,
            ): slug.lower()
            for ow, slug in repo_specs.values()
        }
        for fut in concurrent.futures.as_completed(futs):
            k = futs[fut]
            try:
                fetched[k] = fut.result()
            except Exception:
                continue

    catalog: list[dict[str, Any]] = []
    details: dict[str, dict[str, Any]] = {}

    for k, (ow, slug) in sorted(repo_specs.items(), key=lambda kv: kv[1][1].lower()):
        raw = fetched.get(k) or {
            "owner": ow,
            "slug": slug,
            "branch": "main",
            "source": "registry",
            "readme_md": "",
            "recipe_toml_name": "",
            "recipe_toml_raw": "",
            "recipe_toml": {},
            "gh_meta": {},
        }
        gh = raw.get("gh_meta") or {}
        readme = raw.get("readme_md") or ""
        toml_data = raw.get("recipe_toml") or {}
        linked = sorted(
            targets_by_slug.get(k, []),
            key=lambda t: (t.get("last_started") or t.get("last_date") or "", t.get("runs_count") or 0),
            reverse=True,
        )

        # Pick best speed, best prefill, best logic, and primary target across linked targets
        best_speed = None
        best_prefill = None
        best_logic = None
        runs_count = sum(int(t.get("runs_count") or 0) for t in linked)
        last_date = ""
        for t in linked:
            d = str(t.get("last_date") or "")
            if d > last_date:
                last_date = d
            hs = _target_headline(t)
            if hs and (best_speed is None or (hs["unit"] != "s" and hs["value"] > best_speed["value"])):
                best_speed = {**hs, "target": t["target"]}
            pf = t.get("prefill") or []
            if pf:
                mx = max((p.get("tps") or 0 for p in pf), default=0)
                if mx and (best_prefill is None or mx > best_prefill["tps"]):
                    best_prefill = {"tps": mx, "target": t["target"]}
            lg = t.get("logic") or {}
            lt = lg.get("thinking") or {}
            lo = lg.get("off") or {}
            if lt.get("n"):
                cand = {
                    "off_right": lo.get("right"),
                    "off_n": lo.get("n"),
                    "think_right": lt.get("right"),
                    "think_n": lt.get("n"),
                    "target": t["target"],
                }
                if best_logic is None or (cand["think_right"] or 0) > (best_logic["think_right"] or 0):
                    best_logic = cand

        gh_desc = str(gh.get("description") or "").strip()
        readme_summary = _extract_readme_summary(readme)
        description = gh_desc or readme_summary
        if not description and linked:
            description = f"{linked[0].get('model_name', slug)} on {linked[0].get('hardware', '')}".strip()

        topics = [str(x) for x in (gh.get("topics") or []) if isinstance(x, str)]
        tags = _infer_tags(slug, description, topics, toml_data, linked)
        highlights = _extract_toml_highlights(toml_data)
        hf_repos = _extract_hf_repos(toml_data, readme)
        quickstart = _extract_quickstart(readme, ow, slug)
        pushed_at = str(gh.get("pushed_at") or "")[:10]
        primary_target = linked[0]["target"] if linked else None

        # Derive a clean display title
        title = slug
        for line in readme.splitlines()[:25]:
            m = re.match(r"^#\s+(.+?)\s*$", line.strip())
            if m:
                t_clean = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", m.group(1)).strip()
                t_clean = re.sub(r"[*_`]", "", t_clean).strip()
                if t_clean:
                    title = t_clean
                    break

        extra_docs_full = raw.get("extra_docs") or []
        extra_docs_meta = [
            {
                "slug": d["slug"],
                "path": d["path"],
                "title": d["title"],
                "tab_label": d.get("tab_label") or d["title"],
                "summary": d.get("summary") or "",
                "entries": int(d.get("entries") or 0),
            }
            for d in extra_docs_full
        ]
        related_slugs = [
            r_slug
            for r_slug in (recipe_registry.RELATED_RECIPES.get(slug.lower()) or ())
            if r_slug.lower() in repo_specs
        ]

        entry = {
            "slug": slug,
            "owner": ow,
            "repo": f"{ow}/{slug}",
            "url": f"https://github.com/{ow}/{slug}",
            "branch": raw.get("branch") or "main",
            "title": title,
            "description": description,
            "topics": topics[:12],
            "stars": int(gh.get("stargazers_count") or 0),
            "pushed_at": pushed_at,
            "last_date": last_date,
            "hardware": tags["hardware"],
            "formats": tags["formats"],
            "weights": weight_meta.summarize_model_weights(linked) if linked else None,
            "modalities": tags["modalities"],
            "primary_modality": tags["primary_modality"],
            "engine": tags["engine"],
            "hf_repos": hf_repos,
            "config": highlights,
            "has_readme": bool(readme),
            "has_toml": bool(raw.get("recipe_toml_raw")),
            "source": raw.get("source") or "registry",
            "targets": [t["target"] for t in linked],
            "primary_target": primary_target,
            "runs_count": runs_count,
            "best_speed": best_speed,
            "best_prefill": best_prefill,
            "best_logic": best_logic,
            "related_recipes": related_slugs,
            "docs": extra_docs_meta,
            "clone_cmd": f"git clone https://github.com/{ow}/{slug}.git",
        }
        catalog.append(entry)

        details[slug] = {
            **entry,
            "quickstart": quickstart,
            "recipe_toml_name": raw.get("recipe_toml_name") or "",
            "recipe_toml_raw": raw.get("recipe_toml_raw") or "",
            "readme_md": readme,
            "docs": extra_docs_full,
        }

    # Sort catalog: most recently active (pushed_at / last_date), then stars, then runs
    catalog.sort(
        key=lambda r: (
            r.get("last_date") or r.get("pushed_at") or "",
            r.get("runs_count") or 0,
            r.get("stars") or 0,
            r["slug"],
        ),
        reverse=True,
    )
    return catalog, details
