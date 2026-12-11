"""Static GitHub repository mirror builder for Cloudflare Workers Static Assets (recipes.c21r.com).

Produces completely static, self-contained mirrors of every public recipe repository plus core
dependencies (``TensorFold`` and ``recipe-harness``) inside the built ``_site`` directory:

- ``/git/<repo>.git/``: dumb-HTTP static bare git repositories repacked with ``--max-pack-size=15m``
  and ``git update-server-info`` so standard ``git clone`` (including ``--branch ... --single-branch``)
  and ``git config url."https://recipes.c21r.com/git/".insteadOf "https://github.com/BobClawblaw/"``
  work without any server-side git process or R2 bucket.
- ``/archives/<slug>.tar.gz``: downloadable release-style source archives (falls back to a code-only
  archive excluding ``evidence/`` if a repo's full archive exceeds the 24 MiB Workers asset cap).
- ``/raw/<slug>/<path>``: extracted HEAD working tree files for inline browsing, raw downloads, and
  working README images/links when GitHub is unavailable.
- ``/raw/recipe-harness/``: mirrored ``STATS.md``, ``STATS.txt``, ``STATS.pdf``, and ``stats/*.md``.

Stdlib + ``git`` (and optional ``gh`` CLI for syncing) only.
"""

from __future__ import annotations

import concurrent.futures
import gzip
import hashlib
import io
import json
import os
import shutil
import subprocess
import tarfile
import time
from pathlib import Path
from typing import Any

from . import recipes as recipe_registry

DEFAULT_CACHE_DIR = Path.home() / ".cache" / "recipe-harness" / "mirrors"
CORE_GIT_REPOS: tuple[str, ...] = ("TensorFold", "recipe-harness")

# Keep individual files comfortably below Cloudflare Workers Static Assets' 25 MiB cap.
MAX_ASSET_BYTES = 24 * 1024 * 1024
PACK_CHUNK_BYTES = 20 * 1024 * 1024

_SKIP_NAMES = frozenset({".DS_Store", "Thumbs.db"})
_SKIP_DIR_PARTS = frozenset({".git", "__pycache__"})

_TEXT_EXTS = frozenset({
    ".py", ".toml", ".md", ".txt", ".json", ".jsonl", ".yaml", ".yml", ".sh", ".bash", ".zsh",
    ".ps1", ".bat", ".cmd", ".c", ".cc", ".cpp", ".cxx", ".h", ".hh", ".hpp", ".cu", ".cuh",
    ".metal", ".zig", ".rs", ".go", ".js", ".mjs", ".cjs", ".ts", ".tsx", ".jsx", ".css", ".scss",
    ".html", ".htm", ".xml", ".svg", ".csv", ".tsv", ".ini", ".cfg", ".conf", ".env", ".service",
    ".plist", ".patch", ".diff", ".cmake", ".mk", ".dockerfile", ".gitignore", ".gitattributes",
    ".editorconfig", ".lock", ".nix", ".sql", ".rb", ".java", ".kt", ".swift", ".mm", ".m",
    ".log", ".rst", ".tex", ".bib",
})
_TEXT_FILENAMES = frozenset({
    "README", "LICENSE", "NOTICE", "Makefile", "Dockerfile", "CMakeLists.txt",
    "Containerfile", "Procfile", "Brewfile", "Vagrantfile", ".gitignore", ".gitattributes",
    ".dockerignore", ".env.example", ".env.cluster", "requirements.txt", "pyproject.toml",
})
_IMAGE_EXTS = frozenset({".png", ".jpg", ".jpeg", ".webp", ".gif", ".svg", ".bmp", ".ico"})
_AUDIO_EXTS = frozenset({".wav", ".mp3", ".flac", ".ogg", ".m4a", ".opus"})


def default_cache_dir() -> Path:
    override = os.environ.get("RECIPE_HARNESS_MIRROR_CACHE", "").strip()
    return Path(override).expanduser() if override else DEFAULT_CACHE_DIR


def _git(repo_dir: Path, *args: str, check: bool = True, text: bool = True) -> subprocess.CompletedProcess:
    env = dict(os.environ)
    env["GIT_TERMINAL_PROMPT"] = "0"
    return subprocess.run(
        ["git", "-C", str(repo_dir), *args],
        check=check,
        capture_output=True,
        text=text,
        env=env,
    )


def _guess_file_kind(rel_path: str) -> str:
    p = Path(rel_path)
    ext = p.suffix.lower()
    if ext in _IMAGE_EXTS:
        return "image"
    if ext in _AUDIO_EXTS:
        return "audio"
    if ext == ".pdf":
        return "pdf"
    if ext in _TEXT_EXTS or p.name in _TEXT_FILENAMES:
        return "text"
    return "binary"


def _is_safe_rel_path(rel: str) -> bool:
    if not rel or rel.startswith("/") or "\x00" in rel:
        return False
    parts = Path(rel).parts
    if not parts:
        return False
    for part in parts:
        if part in ("", ".", "..") or part in _SKIP_DIR_PARTS:
            return False
    if parts[-1] in _SKIP_NAMES:
        return False
    return True


def sync_mirrors(
    cache_dir: Path | None = None,
    *,
    owner: str = recipe_registry.DEFAULT_OWNER,
    max_workers: int = 8,
) -> list[dict[str, Any]]:
    """Discover and mirror all public recipe repos plus core repos via ``gh`` + ``git``."""
    cache = Path(cache_dir) if cache_dir else default_cache_dir()
    bare_dir = cache / "bare"
    bare_dir.mkdir(parents=True, exist_ok=True)

    raw = subprocess.check_output(
        [
            "gh", "repo", "list", owner, "--limit", "200",
            "--json",
            "name,isPrivate,isFork,defaultBranchRef,description,homepageUrl,pushedAt,stargazerCount,repositoryTopics,diskUsage",
        ],
        text=True,
    )
    all_repos = json.loads(raw)
    selected: list[dict[str, Any]] = []
    for r in all_repos:
        if r.get("isPrivate"):
            continue
        name = str(r.get("name") or "")
        if not name:
            continue
        if name in CORE_GIT_REPOS or name.lower() not in recipe_registry.NON_RECIPE_REPOS:
            selected.append(r)

    (cache / "repos_meta.json").write_text(json.dumps(selected, indent=2))

    env = dict(os.environ)
    env["GIT_TERMINAL_PROMPT"] = "0"

    def _sync_one(repo: dict[str, Any]) -> tuple[str, bool, str]:
        name = str(repo["name"])
        dest = bare_dir / f"{name}.git"
        url = f"https://github.com/{owner}/{name}.git"
        try:
            if dest.is_dir():
                subprocess.run(
                    ["git", "-C", str(dest), "remote", "update", "--prune"],
                    check=True, capture_output=True, text=True, env=env,
                )
            else:
                cmd = ["git", "clone", "--mirror"]
                local_cand = Path.home() / "github" / name
                if (local_cand / ".git").is_dir():
                    cmd += ["--reference-if-able", str(local_cand)]
                cmd += [url, str(dest)]
                subprocess.run(cmd, check=True, capture_output=True, text=True, env=env)
                alt = dest / "objects" / "info" / "alternates"
                if alt.exists():
                    subprocess.run(
                        ["git", "-C", str(dest), "repack", "-a", "-d"],
                        check=True, capture_output=True, text=True, env=env,
                    )
                    alt.unlink(missing_ok=True)
            return (name, True, "")
        except subprocess.CalledProcessError as exc:
            msg = (exc.stderr or exc.stdout or str(exc)).strip()[:240]
            return (name, False, msg)

    with concurrent.futures.ThreadPoolExecutor(max_workers=max(1, max_workers)) as pool:
        results = list(pool.map(_sync_one, selected))

    failed = [(n, m) for n, ok, m in results if not ok]
    if failed:
        for n, m in failed:
            print(f"mirror: warning: failed to sync {n}: {m}")
    return selected


def load_cached_repos_meta(cache_dir: Path | None = None) -> dict[str, dict[str, Any]]:
    """Load cached GitHub repo metadata keyed by lower-case repo name."""
    cache = Path(cache_dir) if cache_dir else default_cache_dir()
    meta_path = cache / "repos_meta.json"
    if not meta_path.is_file():
        return {}
    try:
        rows = json.loads(meta_path.read_text())
    except (OSError, ValueError):
        return {}
    if not isinstance(rows, list):
        return {}
    out: dict[str, dict[str, Any]] = {}
    for r in rows:
        if not isinstance(r, dict) or not r.get("name"):
            continue
        # Normalize gh JSON shape into the GitHub REST API shape used by recipe_catalog.py
        topics_raw = r.get("repositoryTopics") or []
        topics: list[str] = []
        if isinstance(topics_raw, list):
            for t in topics_raw:
                if isinstance(t, dict) and t.get("name"):
                    topics.append(str(t["name"]))
                elif isinstance(t, str):
                    topics.append(t)
        branch_ref = r.get("defaultBranchRef")
        default_branch = (
            branch_ref.get("name")
            if isinstance(branch_ref, dict) and branch_ref.get("name")
            else str(r.get("default_branch") or "main")
        )
        out[str(r["name"]).lower()] = {
            "name": str(r["name"]),
            "default_branch": default_branch,
            "description": r.get("description") or "",
            "homepage": r.get("homepageUrl") or r.get("homepage") or "",
            "pushed_at": r.get("pushedAt") or r.get("pushed_at") or "",
            "stargazers_count": int(r.get("stargazerCount") or r.get("stargazers_count") or 0),
            "topics": topics,
            "fork": bool(r.get("isFork") or r.get("fork")),
            "private": bool(r.get("isPrivate") or r.get("private")),
        }
    return out


def _repo_default_branch(bare_repo: Path, preferred: str | None = None) -> str:
    res = _git(bare_repo, "symbolic-ref", "--short", "HEAD", check=False)
    if res.returncode == 0 and res.stdout.strip():
        return res.stdout.strip()
    if preferred:
        chk = _git(bare_repo, "rev-parse", "--verify", f"refs/heads/{preferred}", check=False)
        if chk.returncode == 0:
            return preferred
    for cand in ("main", "master"):
        chk = _git(bare_repo, "rev-parse", "--verify", f"refs/heads/{cand}", check=False)
        if chk.returncode == 0:
            return cand
    refs = _git(bare_repo, "for-each-ref", "--format=%(refname:short)", "refs/heads/", check=False)
    if refs.returncode == 0:
        for line in refs.stdout.splitlines():
            if line.strip():
                return line.strip()
    return preferred or "main"


def _repo_refs_fingerprint(bare_repo: Path) -> tuple[str, list[str], str, str]:
    """Return (fingerprint_sha256, branch_names, head_sha, head_date)."""
    refs_res = _git(
        bare_repo, "for-each-ref", "--sort=refname",
        "--format=%(refname) %(objectname)", "refs/heads/", "refs/tags/",
        check=False,
    )
    refs_text = refs_res.stdout if refs_res.returncode == 0 else ""
    head_sym = _repo_default_branch(bare_repo)
    head_sha = ""
    head_date = ""
    r_sha = _git(bare_repo, "rev-parse", f"refs/heads/{head_sym}", check=False)
    if r_sha.returncode == 0:
        head_sha = r_sha.stdout.strip()
    if head_sha:
        r_date = _git(bare_repo, "show", "-s", "--format=%cs", head_sha, check=False)
        if r_date.returncode == 0:
            head_date = r_date.stdout.strip()
    branches = [
        line.split(" ", 1)[0].removeprefix("refs/heads/")
        for line in refs_text.splitlines()
        if line.startswith("refs/heads/")
    ]
    fp = hashlib.sha256(f"smart-v1\n{head_sym}\n{PACK_CHUNK_BYTES}\n{refs_text}".encode("utf-8")).hexdigest()[:16]
    return fp, branches, head_sha, head_date


def _pkt_line(data: bytes) -> bytes:
    return f"{len(data) + 4:04x}".encode("ascii") + data


def read_blob_text(bare_repo: Path, branch: str, rel_path: str) -> str | None:
    """Read a UTF-8 file directly from a mirrored bare repository's HEAD tree."""
    if not bare_repo.is_dir():
        return None
    res = _git(bare_repo, "show", f"{branch}:{rel_path}", check=False, text=False)
    if res.returncode != 0:
        return None
    return res.stdout.decode("utf-8", errors="replace")


def _prepare_static_git_repo(
    bare_repo: Path,
    repack_cache_dir: Path,
    dest_dir: Path,
    *,
    name: str,
) -> dict[str, Any]:
    """Build a Git Smart HTTP static bundle (pkt-line refs + 20 MiB pack slices) and copy to ``dest_dir``."""
    fp, branches, head_sha, head_date = _repo_refs_fingerprint(bare_repo)
    head_branch = _repo_default_branch(bare_repo)
    cached_pub = repack_cache_dir / f"{name}.git"
    stamp_file = cached_pub / ".mirror_fp"

    if not (stamp_file.is_file() and stamp_file.read_text().strip() == fp):
        refs_raw = _git(
            bare_repo,
            "for-each-ref",
            "--sort=refname",
            "--format=%(objectname) %(refname)%0a%(*objectname) %(refname)^{}",
            "refs/heads/",
            "refs/tags/",
            check=True,
        ).stdout
        refs: list[tuple[str, str]] = []
        for raw_line in refs_raw.splitlines():
            if not raw_line or raw_line.startswith(" "):
                continue
            parts = raw_line.strip().split(" ", 1)
            if len(parts) == 2 and len(parts[0]) == 40:
                refs.append((parts[0], parts[1]))

        if not head_sha and refs:
            head_sha = refs[0][0]

        caps = f"symref=HEAD:refs/heads/{head_branch} ofs-delta agent=recipes-c21r/1.0"
        adv = bytearray()
        adv += _pkt_line(b"# service=git-upload-pack\n")
        adv += b"0000"
        if head_sha:
            adv += _pkt_line(f"{head_sha} HEAD\x00{caps}\n".encode("utf-8"))
        for sha, ref in refs:
            adv += _pkt_line(f"{sha} {ref}\n".encode("utf-8"))
        adv += b"0000"

        want_shas = sorted({sha for sha, _ in refs} | ({head_sha} if head_sha else set()))
        revs_input = ("\n".join(want_shas) + "\n").encode("utf-8")
        env = dict(os.environ)
        env["GIT_TERMINAL_PROMPT"] = "0"
        pack_res = subprocess.run(
            ["git", "-C", str(bare_repo), "pack-objects", "--stdout", "--revs", "--delta-base-offset", "-q"],
            input=revs_input,
            check=True,
            capture_output=True,
            env=env,
        )
        pack_bytes = pack_res.stdout

        clean_pub = repack_cache_dir / f".{name}.git.clean"
        if clean_pub.exists():
            shutil.rmtree(clean_pub)
        clean_pub.mkdir(parents=True, exist_ok=True)
        (clean_pub / "smart-refs.bin").write_bytes(bytes(adv))

        chunks: list[str] = []
        for idx in range(0, len(pack_bytes), PACK_CHUNK_BYTES):
            cname = f"pack-{idx // PACK_CHUNK_BYTES:02d}.bin"
            slice_bytes = pack_bytes[idx : idx + PACK_CHUNK_BYTES]
            if len(slice_bytes) > MAX_ASSET_BYTES:
                raise RuntimeError(f"Pack chunk exceeds Workers 24 MiB cap: {name}/{cname}")
            (clean_pub / cname).write_bytes(slice_bytes)
            chunks.append(cname)

        manifest = {
            "name": name,
            "default_branch": head_branch,
            "head_sha": head_sha,
            "chunks": chunks,
            "total_bytes": len(pack_bytes),
        }
        (clean_pub / "pack-manifest.json").write_text(json.dumps(manifest, separators=(",", ":")))

        if cached_pub.exists():
            shutil.rmtree(cached_pub)
        clean_pub.rename(cached_pub)
        stamp_file.write_text(fp)

    # Copy cached smart-HTTP git bundle into _site/git/<name>.git (excluding .mirror_fp)
    if dest_dir.exists():
        shutil.rmtree(dest_dir)
    dest_dir.mkdir(parents=True, exist_ok=True)
    file_count = 0
    total_bytes = 0
    pack_count = 0
    for src in sorted(cached_pub.rglob("*")):
        if not src.is_file() or src.name == ".mirror_fp":
            continue
        rel = src.relative_to(cached_pub)
        dst = dest_dir / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
        file_count += 1
        total_bytes += src.stat().st_size
        if src.name.startswith("pack-") and src.suffix == ".bin":
            pack_count += 1

    return {
        "name": name,
        "head_sha": head_sha,
        "head_date": head_date,
        "default_branch": head_branch,
        "branches": branches,
        "git_files": file_count,
        "git_bytes": total_bytes,
        "pack_count": pack_count,
    }


def _export_head_tree_and_archive(
    bare_repo: Path,
    slug: str,
    branch: str,
    raw_dest: Path,
    archive_dest: Path,
) -> dict[str, Any]:
    """Extract HEAD tree files into ``raw_dest`` and build a Workers-safe ``.tar.gz`` archive."""
    tar_res = _git(bare_repo, "archive", "--format=tar", branch, text=False)
    tar_bytes = tar_res.stdout

    if raw_dest.exists():
        shutil.rmtree(raw_dest)
    raw_dest.mkdir(parents=True, exist_ok=True)

    files: list[dict[str, Any]] = []
    skipped_large: list[str] = []
    tree_bytes = 0

    with tarfile.open(fileobj=io.BytesIO(tar_bytes), mode="r:") as tf:
        for member in tf.getmembers():
            if not member.isfile():
                continue
            rel = member.name.removeprefix("./").lstrip("/")
            if not _is_safe_rel_path(rel):
                continue
            if member.size > MAX_ASSET_BYTES:
                skipped_large.append(rel)
                continue
            fobj = tf.extractfile(member)
            if fobj is None:
                continue
            payload = fobj.read()
            dst = raw_dest / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_bytes(payload)
            tree_bytes += len(payload)
            files.append({
                "path": rel,
                "size": len(payload),
                "kind": _guess_file_kind(rel),
            })

    files.sort(key=lambda x: x["path"].lower())

    # Build downloadable .tar.gz archive (full repo if <= 24 MiB, else code-only excluding evidence/)
    archive_dest.parent.mkdir(parents=True, exist_ok=True)
    gz_res = _git(bare_repo, "archive", "--format=tar.gz", f"--prefix={slug}/", branch, text=False)
    archive_bytes = gz_res.stdout
    archive_kind = "full"

    if len(archive_bytes) > MAX_ASSET_BYTES:
        buf = io.BytesIO()
        with tarfile.open(fileobj=io.BytesIO(tar_bytes), mode="r:") as src_tf, \
                gzip.GzipFile(filename="", mode="wb", fileobj=buf, mtime=0) as gz_out, \
                tarfile.open(fileobj=gz_out, mode="w:") as dst_tf:
            for member in src_tf.getmembers():
                rel = member.name.removeprefix("./").lstrip("/")
                if not member.isfile() or not _is_safe_rel_path(rel):
                    continue
                top = Path(rel).parts[0].lower()
                if top in ("evidence", "results", "samples"):
                    continue
                fobj = src_tf.extractfile(member)
                if fobj is None:
                    continue
                data = fobj.read()
                info = tarfile.TarInfo(name=f"{slug}/{rel}")
                info.size = len(data)
                info.mode = member.mode
                info.mtime = member.mtime
                dst_tf.addfile(info, io.BytesIO(data))
        archive_bytes = buf.getvalue()
        archive_kind = "code-only"

    if len(archive_bytes) <= MAX_ASSET_BYTES:
        archive_dest.write_bytes(archive_bytes)
        archive_ok = True
    else:
        archive_ok = False

    return {
        "files": files,
        "files_count": len(files),
        "tree_bytes": tree_bytes,
        "skipped_large": skipped_large,
        "archive_ok": archive_ok,
        "archive_bytes": len(archive_bytes) if archive_ok else 0,
        "archive_kind": archive_kind if archive_ok else "",
    }


def build_site_mirrors(
    out_dir: Path,
    recipe_slugs: list[str],
    site_url: str,
    *,
    root: Path,
    cache_dir: Path | None = None,
    max_workers: int = 6,
) -> dict[str, Any]:
    """Populate ``_site/git/``, ``_site/archives/``, and ``_site/raw/`` from local bare mirrors.

    Returns a dictionary with:
      - ``recipes``: mapping ``slug.lower() -> per-recipe mirror metadata & file manifest``
      - ``core``: mapping ``TensorFold`` / ``recipe-harness`` -> static git mirror metadata
      - ``summary``: compact top-level mirror status embedded in ``data/summary.json``
    """
    cache = Path(cache_dir) if cache_dir else default_cache_dir()
    bare_dir = cache / "bare"
    repack_cache = cache / "repacked"
    repack_cache.mkdir(parents=True, exist_ok=True)
    base_url = site_url.rstrip("/")

    if not bare_dir.is_dir():
        return {"recipes": {}, "core": {}, "summary": {"enabled": False}}

    git_root = out_dir / "git"
    archives_root = out_dir / "archives"
    raw_root = out_dir / "raw"
    git_root.mkdir(parents=True, exist_ok=True)
    archives_root.mkdir(parents=True, exist_ok=True)
    raw_root.mkdir(parents=True, exist_ok=True)

    meta_by_lower = load_cached_repos_meta(cache)

    def _build_recipe(slug: str) -> tuple[str, dict[str, Any] | None]:
        bare_repo = bare_dir / f"{slug}.git"
        if not bare_repo.is_dir():
            return (slug.lower(), None)
        pref_branch = (meta_by_lower.get(slug.lower()) or {}).get("default_branch") or "main"
        branch = _repo_default_branch(bare_repo, pref_branch)
        git_info = _prepare_static_git_repo(
            bare_repo, repack_cache, git_root / f"{slug}.git", name=slug
        )
        tree_info = _export_head_tree_and_archive(
            bare_repo,
            slug,
            branch,
            raw_root / slug,
            archives_root / f"{slug}.tar.gz",
        )
        return (
            slug.lower(),
            {
                "slug": slug,
                "branch": branch,
                "head_sha": git_info["head_sha"],
                "head_date": git_info["head_date"],
                "branches": git_info["branches"],
                "git_url": f"{base_url}/git/{slug}.git",
                "git_clone_cmd": f"git clone {base_url}/git/{slug}.git",
                "git_bytes": git_info["git_bytes"],
                "git_files": git_info["git_files"],
                "archive_url": f"{base_url}/archives/{slug}.tar.gz" if tree_info["archive_ok"] else "",
                "archive_rel": f"archives/{slug}.tar.gz" if tree_info["archive_ok"] else "",
                "archive_bytes": tree_info["archive_bytes"],
                "archive_kind": tree_info["archive_kind"],
                "raw_base": f"raw/{slug}",
                "files": tree_info["files"],
                "files_count": tree_info["files_count"],
                "tree_bytes": tree_info["tree_bytes"],
            },
        )

    recipes_out: dict[str, dict[str, Any]] = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=max(1, max_workers)) as pool:
        for key, info in pool.map(_build_recipe, recipe_slugs):
            if info:
                recipes_out[key] = info

    # Mirror core git repos (TensorFold + recipe-harness)
    core_out: dict[str, dict[str, Any]] = {}
    for cname in CORE_GIT_REPOS:
        bare_repo = bare_dir / f"{cname}.git"
        if not bare_repo.is_dir():
            continue
        ginfo = _prepare_static_git_repo(bare_repo, repack_cache, git_root / f"{cname}.git", name=cname)
        core_out[cname] = {
            **ginfo,
            "git_url": f"{base_url}/git/{cname}.git",
            "git_clone_cmd": f"git clone {base_url}/git/{cname}.git",
        }

    # Mirror local recipe-harness STATS.md, STATS.txt, STATS.pdf, and stats/*.md so no dashboard link breaks
    rh_raw = raw_root / "recipe-harness"
    rh_raw.mkdir(parents=True, exist_ok=True)
    for fname in ("STATS.md", "STATS.txt", "STATS.pdf", "README.md"):
        src = root / fname
        if src.is_file() and src.stat().st_size <= MAX_ASSET_BYTES:
            shutil.copy2(src, rh_raw / fname)
    stats_md_dir = root / "stats"
    if stats_md_dir.is_dir():
        dst_stats = rh_raw / "stats"
        dst_stats.mkdir(parents=True, exist_ok=True)
        for p in sorted(stats_md_dir.glob("*.md")):
            if p.is_file() and p.stat().st_size <= MAX_ASSET_BYTES:
                shutil.copy2(p, dst_stats / p.name)

    tf_core = core_out.get("TensorFold")
    rh_core = core_out.get("recipe-harness")
    summary = {
        "enabled": bool(recipes_out or core_out),
        "updated_utc": time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime()),
        "site_url": base_url,
        "git_base_url": f"{base_url}/git/",
        "recipes_mirrored": len(recipes_out),
        "total_raw_files": sum(r["files_count"] for r in recipes_out.values()),
        "instead_of_cmd": f'git config --global url."{base_url}/git/".insteadOf "https://github.com/{recipe_registry.DEFAULT_OWNER}/"',
        "undo_instead_of_cmd": f'git config --global --unset url."{base_url}/git/".insteadOf',
        "tensorfold": {
            "git_url": tf_core["git_url"],
            "clone_cmd": tf_core["git_clone_cmd"],
            "head_sha": tf_core["head_sha"],
            "head_date": tf_core["head_date"],
            "branches_count": len(tf_core["branches"]),
            "default_branch": tf_core["default_branch"],
        } if tf_core else None,
        "recipe_harness": {
            "git_url": rh_core["git_url"],
            "clone_cmd": rh_core["git_clone_cmd"],
            "head_sha": rh_core["head_sha"],
            "head_date": rh_core["head_date"],
        } if rh_core else None,
    }
    return {"recipes": recipes_out, "core": core_out, "summary": summary}
