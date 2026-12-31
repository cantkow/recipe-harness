"""Recognize and link published GitHub recipe repositories for benchmarked models and targets.

Resolution order (deterministic, offline, zero network calls):
  1. Explicit ``recipe`` field in ``targets/<target>.toml`` or a ledger run entry.
  2. Run-level ``source`` field in ``stats/<target>.json`` (e.g. ``github.com/<owner>/<repo>/evidence/...``).
  3. Exact target ID or target-family match against verified public ``BobClawblaw`` recipe repositories.
  4. Explicit ``github.com/BobClawblaw/<repo>`` URL in the committed ``targets/<target>.toml`` header/comments
     (automatically picks up brand-new recipes added in future target configs without touching Python code).
  5. Model + hardware fingerprint matching (handles ad-hoc ``harness logic <url>`` runs and alternate target names).
"""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_OWNER = "cantkow"
LEGACY_OWNERS = frozenset({"bobclawblaw"})

# Repositories under BobClawblaw (or upstream) that are engines, tooling, or non-recipes and must never be linked as a model recipe.
NON_RECIPE_REPOS = frozenset({
    "tensorfold",
    "recipe-harness",
    "noctyx",
    "torqwave",
    "dropconvert",
    "bitcoinmachinecode",
    "blockyard",
    "blockyard_bmc",
    "vector-protocol",
    "vector-protocol-open",
    "meteor-blitz",
    "heretic",
    "abliteration",
    "ablagent",
    "sparkdash",
    "hermes-agent",
    "hermes-webui",
    "hermes-moss-image",
    "vllm-mlx",
    "wheelers-spacetime",
    "research",
    "artex",
    "zero-breach-toolkit",
    "brainvm",
    "psylo",
    "21-for-21",
    "cl4r1t4s",
    "l1b3rt4s",
    "jailbreaks",
    "yt-dlp",
    "homebrew-tap",
    "claude-fable-rea-bla",
    "itcontractorsunion",
})

# Verified public model recipe repositories under github.com/BobClawblaw.
KNOWN_RECIPES: tuple[str, ...] = (
    "ace-music-v1-flash-bf16-m5-ultra",
    "bimo-7b-cyberagent-bf16-m5-ultra",
    "cyber-frost-35b-nvfp4-5090",
    "cyber-frost-35b-nvfp4-5090-dflash2",
    "deepseek-v41-flash-1017-2x-dgx-sparks",
    "deepseek-v41-flash-1214-exl3-m5-ultra",
    "deepseek-v41-flash-mlx-m5-ultra",
    "deepseek-v41-tensorfold-spark",
    "drama-tensorfold",
    "ergo-exl3-2x-m5-ultra",
    "ergo-exl3-3bpw-m5-ultra",
    "ergo-exl3-m5-ultra",
    "flint-40b-mlx-int4-m5-ultra",
    "glm53-derisked-exl3-m5-ultra",
    "glm53-flash-exl3-2x-dgx-sparks",
    "glm53-flash-mlx4bit-m5-ultra",
    "glm54-exl3-2p0bpw-m5-ultra",
    "glm54-fitq2-2p0bpw-m5-ultra",
    "hy4-flash-exl3-m5-ultra",
    "hy41-flash-exl3-2p5bpw-dgx-spark",
    "hy41-flash-exl3-2p5bpw-m5-ultra",
    "hy41-flash-fitq2-2p5bpw-dgx-spark",
    "hy41-flash-fitq2-2p5bpw-m5-ultra",
    "ideogram-4.6-dev-bf16-m5-ultra",
    "inkling2-small-derisked-exl3-m5-ultra",
    "ling-32-flash-exl3-m5-ultra",
    "ling-33-flash-exl3-2p5bpw-2x-dgx-sparks",
    "ling-33-flash-exl3-2p5bpw-m5-ultra",
    "ling-33-flash-fitq2-2p5bpw-2x-dgx-sparks",
    "ling-33-flash-fitq2-2p5bpw-m5-ultra",
    "ltx-2.5-bf16-tensorfold",
    "magenta-rt3-m5-ultra",
    "minimax-m31-flash-exl3-m5-ultra",
    "minimax-m31-flash-mlx-m5-ultra",
    "minimax-m31-flash-nvfp4-2x-dgx-sparks",
    "model-unfiltering",
    "moss-image-base-bf16-m5-ultra",
    "moss-image-base-bf16-rtx-4090",
    "muse-glimmer-15-30b-bf16-m5-ultra",
    "muse-glimmer-15-30b-exl3-m5-ultra",
    "nanbeige43-33b-bf16-m5-ultra",
    "nanbeige43-33b-int4-m5-ultra",
    "nemochonk-flash-422b-exl3-2x-dgx-sparks",
    "nemochonk-flash-422b-exl3-3bpw-2x-dgx-sparks",
    "nemochonk-flash-422b-exl3-3bpw-m5-ultra",
    "nemochonk-flash-422b-exl3-m5-ultra",
    "nemochonk-nano-95b-mxfp4-m5-ultra",
    "nemotron-bolt-74b-vision-rtx-5090",
    "ornith-15-122b-exl3-m5-ultra",
    "ornith-15-122b-mlx-m5-ultra",
    "ornith-15-122b-obliterated-exl3-m5-ultra",
    "qwen38-27b-exl3-4bpw-metal",
    "qwen38-27b-vision-rtx-5090",
    "qwen38-flashnext-exl3-2x-dgx-sparks",
    "qwen38-flashnext-int4mixed-2x-dgx-sparks",
    "qwen38-flashnext-mlx6bit-m5-ultra",
    "qwen38-flashnext-tensorfold-2x-dgx-sparks",
    "qwen38-flashnext-uncensored-exl3-m5-ultra",
    "qwen38-flashnext-vision-m5-ultra",
    "qwen4-35b-a3b-exl3-5090",
    "qwen4-35b-a3b-exl3-8bpw-metal",
    "qwen4-35b-a3b-exl3-metal",
    "qwen4-35b-abliterated-v1-exl3-5090",
    "qwen4-35b-abliterated-v1-exl3-metal",
    "qwen4-35b-obliterated-exl3-3p5bpw-5090",
    "qwen4-35b-obliterated-exl3-5090",
    "qwen4-35b-obliterated-exl3-8bpw-metal",
    "qwen4-35b-obliterated-exl3-metal",
    "qwen4-35b-unfiltered-exl3-5090",
    "qwen4-35b-unfiltered-exl3-metal",
    "ripple-65b-nvfp4-m5-ultra",
    "spark-x26-4b-bf16-m5-ultra",
    "tensorfold-qwen4-ios",
    "unlimited-ocr-2-gb10",
    "unlimited-ocr-2-m5-ultra",
    "unlimited-ocr-2-rtx-4080",
    "zonos3-mini-m5-ultra",
    "zonos3-mini-rtx-5090",
)
_KNOWN_BY_LOWER: dict[str, str] = {r.lower(): r for r in KNOWN_RECIPES}

# Explicit target ID -> BobClawblaw/<repo> mappings when target names are abbreviated.
TARGET_RECIPES: dict[str, str] = {
    "ace-music-v1-flash-m5": "ace-music-v1-flash-bf16-m5-ultra",
    "bimo-7b-m5": "bimo-7b-cyberagent-bf16-m5-ultra",
    "bimo-7b-tools-m5": "bimo-7b-cyberagent-bf16-m5-ultra",
    "cyber-frost-35b-nvfp4-5090": "cyber-frost-35b-nvfp4-5090",
    "cyber-frost-35b-nvfp4-5090-dflash2": "cyber-frost-35b-nvfp4-5090-dflash2",
    "deepseek-v41-m5": "deepseek-v41-flash-mlx-m5-ultra",
    "dsv41-1017-gb10": "deepseek-v41-flash-1017-2x-dgx-sparks",
    "dsv41-1017-gb10-native": "deepseek-v41-flash-1017-2x-dgx-sparks",
    "dsv41-1017-gb10-native-vision": "deepseek-v41-flash-1017-2x-dgx-sparks",
    "dsv41-1017-gb10-native-vision8": "deepseek-v41-flash-1017-2x-dgx-sparks",
    "dsv41-1017-gb10-sparks": "deepseek-v41-flash-1017-2x-dgx-sparks",
    "dsv41-1214-exl3-2p5bpw-mcg-m5": "deepseek-v41-flash-1214-exl3-m5-ultra",
    "ergo-exl3-2x-m5-ultra": "ergo-exl3-2x-m5-ultra",
    "ergo-exl3-3bpw-m5-ultra": "ergo-exl3-3bpw-m5-ultra",
    "ergo-exl3-m5-ultra": "ergo-exl3-m5-ultra",
    "flint-40b-native-m5": "flint-40b-mlx-int4-m5-ultra",
    "glm53-derisked-exl3-m5": "glm53-derisked-exl3-m5-ultra",
    "glm53-exl3-sparks": "glm53-flash-exl3-2x-dgx-sparks",
    "glm53-m5": "glm53-flash-mlx4bit-m5-ultra",
    "glm54-exl3-2p0bpw-dense3bpw-dflash2-m5-ultra": "glm54-exl3-2p0bpw-m5-ultra",
    "glm54-fitq2-2p0bpw-dense3bpw-dflash2-m5-ultra": "glm54-fitq2-2p0bpw-m5-ultra",
    "hy4-flash-exl3-3p5bpw-dense4bpw-m5": "hy4-flash-exl3-m5-ultra",
    "hy41-flash-exl3-2p5bpw-dense4bpw-1x-dgx-spark": "hy41-flash-exl3-2p5bpw-dgx-spark",
    "hy41-flash-exl3-2p5bpw-dense4bpw-2x-dgx-spark-roce": "hy41-flash-exl3-2p5bpw-dgx-spark",
    "hy41-flash-exl3-2p5bpw-dense4bpw-m5-ultra-256": "hy41-flash-exl3-2p5bpw-m5-ultra",
    "hy41-flash-exl3-2p5bpw-dense4bpw-m5-ultra-512": "hy41-flash-exl3-2p5bpw-m5-ultra",
    "hy41-flash-fitq2-2p5bpw-dense4bpw-1x-dgx-spark": "hy41-flash-fitq2-2p5bpw-dgx-spark",
    "hy41-flash-fitq2-2p5bpw-dense4bpw-2x-dgx-spark-roce": "hy41-flash-fitq2-2p5bpw-dgx-spark",
    "hy41-flash-fitq2-2p5bpw-dense4bpw-m5-ultra-256": "hy41-flash-fitq2-2p5bpw-m5-ultra",
    "ideogram-4.6-dev-bf16-m5": "ideogram-4.6-dev-bf16-m5-ultra",
    "inkling2-small-derisked-exl3-2p5bpw-m5": "inkling2-small-derisked-exl3-m5-ultra",
    "ling-32-flash-exl3-3bpw-mcg-sw4-m5": "ling-32-flash-exl3-m5-ultra",
    "ling-33-flash-exl3-2p5bpw-dspark-2x-dgx-spark-roce": "ling-33-flash-exl3-2p5bpw-2x-dgx-sparks",
    "ling-33-flash-exl3-2p5bpw-dspark-m5-ultra-512": "ling-33-flash-exl3-2p5bpw-m5-ultra",
    "ling-33-flash-fitq2-2p5bpw-dspark-2x-dgx-spark-roce": "ling-33-flash-fitq2-2p5bpw-2x-dgx-sparks",
    "ling-33-flash-fitq2-2p5bpw-dspark-m5-ultra-512": "ling-33-flash-fitq2-2p5bpw-m5-ultra",
    "ltx-2.5-bf16-m5-ultra": "ltx-2.5-bf16-tensorfold",
    "ltx-2.5-bf16-rtx-5090": "ltx-2.5-bf16-tensorfold",
    "ltx-2.5-bf16-dgx-spark": "ltx-2.5-bf16-tensorfold",
    "magenta-rt3-m5": "magenta-rt3-m5-ultra",
    "minimax-m31-exl3-m5": "minimax-m31-flash-exl3-m5-ultra",
    "minimax-m31-mix256k-m5": "minimax-m31-flash-mlx-m5-ultra",
    "minimax-m31-mix34-m5": "minimax-m31-flash-mlx-m5-ultra",
    "minimax-m31-nvfp4mix-gb10x2": "minimax-m31-flash-nvfp4-2x-dgx-sparks",
    "minimax-m31-nvfp4mix-dense4-gb10x2": "minimax-m31-flash-nvfp4-2x-dgx-sparks",
    "muse-glimmer-15-30b-bf16-m5": "muse-glimmer-15-30b-bf16-m5-ultra",
    "muse-glimmer-15-30b-exl3-2p5bpw-mcg-m5": "muse-glimmer-15-30b-exl3-m5-ultra",
    "muse-glimmer-15-30b-exl3-3bpw-mcg-m5": "muse-glimmer-15-30b-exl3-m5-ultra",
    "muse-glimmer-15-30b-exl3-3p5bpw-mcg-m5": "muse-glimmer-15-30b-exl3-m5-ultra",
    "muse-glimmer-15-30b-exl3-4bpw-mcg-m5": "muse-glimmer-15-30b-exl3-m5-ultra",
    "nanbeige43-33b-m5": "nanbeige43-33b-bf16-m5-ultra",
    "nanbeige43-33b-256k-m5": "nanbeige43-33b-bf16-m5-ultra",
    "nanbeige43-33b-bf16draft-m5": "nanbeige43-33b-bf16-m5-ultra",
    "nanbeige43-33b-draft-m5": "nanbeige43-33b-bf16-m5-ultra",
    "nanbeige43-33b-mlxdraft-m5": "nanbeige43-33b-bf16-m5-ultra",
    "nanbeige43-33b-int4-m5": "nanbeige43-33b-int4-m5-ultra",
    "nanbeige43-33b-int4draft-m5": "nanbeige43-33b-int4-m5-ultra",
    "nemochonk-flash-422b-exl3-3bpw-pruned-2xspark": "nemochonk-flash-422b-exl3-3bpw-2x-dgx-sparks",
    "nemochonk-flash-422b-exl3-3bpw-pruned-m5": "nemochonk-flash-422b-exl3-3bpw-m5-ultra",
    "nemochonk-flash-422b-exl3-4bpw-pruned-2xspark": "nemochonk-flash-422b-exl3-2x-dgx-sparks",
    "nemochonk-flash-422b-exl3-4bpw-pruned-m5": "nemochonk-flash-422b-exl3-m5-ultra",
    "nemochonk-nano-95b-mxfp4-m5": "nemochonk-nano-95b-mxfp4-m5-ultra",
    "nemotron-bolt-5090": "nemotron-bolt-74b-vision-rtx-5090",
    "ornith-15-122b-exl3-m5": "ornith-15-122b-exl3-m5-ultra",
    "ornith-15-122b-obliterated-exl3-m5": "ornith-15-122b-obliterated-exl3-m5-ultra",
    "ornith-15-122b-m5": "ornith-15-122b-mlx-m5-ultra",
    "ornith-15-122b-native-m5": "ornith-15-122b-mlx-m5-ultra",
    "ornith-15-122b-8bit-native-m5": "ornith-15-122b-mlx-m5-ultra",
    "ornith-15-122b-yarn1m-native-m5": "ornith-15-122b-mlx-m5-ultra",
    "qwen38-27b-5090": "qwen38-27b-vision-rtx-5090",
    "qwen38-27b-exl3-4bpw-m5": "qwen38-27b-exl3-4bpw-metal",
    "qwen38-flashnext-mlx6bit-m5": "qwen38-flashnext-mlx6bit-m5-ultra",
    "qwen38-flashnext-uncensored-exl3-m5": "qwen38-flashnext-uncensored-exl3-m5-ultra",
    "qwen38-flashnext-vision-m5": "qwen38-flashnext-vision-m5-ultra",
    "qwen38-int4mixed": "qwen38-flashnext-int4mixed-2x-dgx-sparks",
    "qwen4-35b-a3b-exl3-5090": "qwen4-35b-a3b-exl3-5090",
    "qwen4-35b-a3b-exl3-m5": "qwen4-35b-a3b-exl3-metal",
    "qwen4-35b-abliterated-v1-exl3-m5": "qwen4-35b-abliterated-v1-exl3-metal",
    "qwen4-35b-a3b-exl3-8bpw-m5": "qwen4-35b-a3b-exl3-8bpw-metal",
    "qwen4-35b-obliterated-exl3-3p5bpw-5090": "qwen4-35b-obliterated-exl3-3p5bpw-5090",
    "qwen4-35b-obliterated-exl3-5090": "qwen4-35b-obliterated-exl3-5090",
    "qwen4-35b-obliterated-exl3-m5": "qwen4-35b-obliterated-exl3-metal",
    "qwen4-35b-obliterated-exl3-8bpw-m5": "qwen4-35b-obliterated-exl3-8bpw-metal",
    "qwen4-unfiltered-exl3-4bpw-5090": "qwen4-35b-unfiltered-exl3-5090",
    "qwen4-unfiltered-exl3-4bpw-m5": "qwen4-35b-unfiltered-exl3-metal",
    "ripple-65b-nvfp4-m5": "ripple-65b-nvfp4-m5-ultra",
    "ripple-65b-nvfp4-dflash2-m5": "ripple-65b-nvfp4-m5-ultra",
    "spark-x26-4b-m5": "spark-x26-4b-bf16-m5-ultra",
    "spark-x26-4b-8bit-m5": "spark-x26-4b-bf16-m5-ultra",
    "unlimited-ocr-2-4080": "unlimited-ocr-2-rtx-4080",
    "unlimited-ocr-2-gb10": "unlimited-ocr-2-gb10",
    "unlimited-ocr-2-m5": "unlimited-ocr-2-m5-ultra",
    "zonos3-mini-5090": "zonos3-mini-rtx-5090",
    "zonos3-mini-m5": "zonos3-mini-m5-ultra",
}

# Prefix mappings for families of sweep/tuning targets belonging to one published recipe.
TARGET_PREFIX_RECIPES: tuple[tuple[str, str], ...] = (
    ("glm53-exl3-gb10-", "glm53-flash-exl3-2x-dgx-sparks"),
    ("qwen38-27b-5090-", "qwen38-27b-vision-rtx-5090"),
)

# Umbrella/methodology repos -> produced serving recipe repos linked prominently on their hub page.
RELATED_RECIPES: dict[str, tuple[str, ...]] = {
    "model-unfiltering": (
        "qwen4-35b-unfiltered-exl3-metal",
        "qwen4-35b-unfiltered-exl3-5090",
    ),
}

# Extra markdown documents to publish as first-class rendered tabs and static permalinks per recipe.
RECIPE_EXTRA_DOCS: dict[str, tuple[tuple[str, str, str], ...]] = {
    "model-unfiltering": (
        ("docs/RESEARCH_LOG.md", "research-log", "Research Log"),
        ("docs/EXPERIMENT_DASHBOARD.md", "experiment-dashboard", "Experiment Dashboard"),
        ("docs/BEHAVIORAL_SPEC.md", "behavioral-spec", "Behavioral Spec"),
    ),
    "nemochonk-nano-95b-mxfp4-m5-ultra": (
        ("docs/PR.md", "pr", "PR Code & Diff"),
    ),
}

_GH_URL_RE = re.compile(
    r"(?:https?://)?github\.com/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+)",
    re.IGNORECASE,
)
_BARE_SLUG_RE = re.compile(r"^([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+)(?:/.*)?$")


def _make_info(owner: str, name: str) -> dict[str, str] | None:
    name = name.rstrip(".,;:)]}>")
    if name.endswith(".git"):
        name = name[:-4]
    if not owner or not name or name.lower() in NON_RECIPE_REPOS:
        return None
    if owner.lower() in LEGACY_OWNERS:
        owner = DEFAULT_OWNER
    repo = f"{owner}/{name}"
    return {
        "owner": owner,
        "name": name,
        "repo": repo,
        "url": f"https://github.com/{repo}",
    }


def normalize_recipe_url(raw: str | None) -> dict[str, str] | None:
    """Parse an explicit GitHub recipe URL, ``github.com/owner/repo/...`` source, or ``owner/repo`` slug."""
    if not raw or not isinstance(raw, str):
        return None
    s = raw.strip()
    if not s:
        return None
    if s.startswith("git@github.com:"):
        s = "https://github.com/" + s[len("git@github.com:"):]
    m = _GH_URL_RE.search(s)
    if m:
        return _make_info(m.group(1), m.group(2))
    m = _BARE_SLUG_RE.match(s)
    if m:
        return _make_info(m.group(1), m.group(2))
    if s.lower() in _KNOWN_BY_LOWER:
        return _make_info(DEFAULT_OWNER, _KNOWN_BY_LOWER[s.lower()])
    return None


def _extract_from_toml_text(text: str) -> dict[str, str] | None:
    """Extract an explicit ``github.com/BobClawblaw/<recipe>`` reference from a committed target TOML."""
    for m in _GH_URL_RE.finditer(text):
        owner, name = m.group(1), m.group(2)
        if owner.lower() != DEFAULT_OWNER.lower() and owner.lower() not in LEGACY_OWNERS:
            continue
        info = _make_info(DEFAULT_OWNER, name)
        if info:
            return info
    return None


def _match_model_hardware(
    model_name: str,
    served_model: str,
    description: str,
    hardware: str,
) -> str | None:
    """Fallback recognizer matching served model identity + hardware against known public recipes."""
    text = f"{model_name} {served_model} {description}".lower()
    hw = (hardware or "").lower()
    is_5090 = "5090" in hw
    is_4090 = "4090" in hw
    is_4080 = "4080" in hw
    is_2x_m5 = "2x" in hw and "m5" in hw
    is_1x_m5 = "m5" in hw and not is_2x_m5
    is_4x_spark = ("4x" in hw or "tp=4" in hw or "ep=4" in hw) and ("spark" in hw or "gb10" in hw)
    is_2x_spark = ("2x" in hw or "tp=2" in hw) and ("spark" in hw or "gb10" in hw) and not is_4x_spark
    is_1x_gb10 = ("gb10" in hw or "spark" in hw) and not is_2x_spark and not is_4x_spark

    if "qwen4-35b" in text and "unfilter" in text:
        if is_1x_m5:
            return "qwen4-35b-unfiltered-exl3-metal"
        if is_5090 or not hw:
            return "qwen4-35b-unfiltered-exl3-5090"
    if "qwen4-35b" in text and "obliterat" in text:
        if is_1x_m5:
            if "8bpw" in text:
                return "qwen4-35b-obliterated-exl3-8bpw-metal"
            return "qwen4-35b-obliterated-exl3-metal"
        if is_5090 or not hw:
            return "qwen4-35b-obliterated-exl3-5090"
    if "qwen4-35b" in text and "exl3" in text:
        if is_1x_m5:
            if "8bpw" in text:
                return "qwen4-35b-a3b-exl3-8bpw-metal"
            return "qwen4-35b-a3b-exl3-metal"
        if is_5090:
            return "qwen4-35b-a3b-exl3-5090"
    if "cyber-frost-35b" in text and (is_5090 or not hw):
        if "dflash2" in text or "dflash" in text:
            return "cyber-frost-35b-nvfp4-5090-dflash2"
        return "cyber-frost-35b-nvfp4-5090"
    if ("amazon ergo" in text or "amazon-ergo" in text or "ergo-dspark" in text) and (is_2x_m5 or not hw):
        return "ergo-exl3-2x-m5-ultra"
    if "glm-5.3-derisked" in text or "glm53-derisked" in text:
        if is_1x_m5 or not hw:
            return "glm53-derisked-exl3-m5-ultra"
    if "glm-5.3-flash" in text or "glm53-flash" in text:
        if is_2x_spark and "exl3" in text:
            return "glm53-flash-exl3-2x-dgx-sparks"
        if is_1x_m5 and ("mlx" in text or "4-bit" in text or "4bit" in text):
            return "glm53-flash-mlx4bit-m5-ultra"
    if "deepseek-v4.1-flash" in text or "deepseek-v41" in text:
        if "ablit" not in text:
            if is_2x_spark:
                return "deepseek-v41-flash-1017-2x-dgx-sparks"
            if is_1x_m5 and "1214" in text and "exl3" in text:
                return "deepseek-v41-flash-1214-exl3-m5-ultra"
            if is_1x_m5 and "exl3" not in text:
                return "deepseek-v41-flash-mlx-m5-ultra"
    if "bimo-7b" in text and is_1x_m5:
        return "bimo-7b-cyberagent-bf16-m5-ultra"
    if "flint" in text and "40b" in text and is_1x_m5:
        return "flint-40b-mlx-int4-m5-ultra"
    if "ling-3.2-flash" in text or "ling-32-flash" in text:
        if is_1x_m5 and "exl3" in text:
            return "ling-32-flash-exl3-m5-ultra"
    if "ling-3.3-flash" in text or "ling-33-flash" in text:
        if is_2x_spark and "exl3" in text:
            return "ling-33-flash-exl3-2p5bpw-2x-dgx-sparks"
        if is_2x_spark and "fitq2" in text:
            return "ling-33-flash-fitq2-2p5bpw-2x-dgx-sparks"
        if is_1x_m5 and "exl3" in text:
            return "ling-33-flash-exl3-2p5bpw-m5-ultra"
        if is_1x_m5 and "fitq2" in text:
            return "ling-33-flash-fitq2-2p5bpw-m5-ultra"
    if "inkling" in text and "small" in text:
        if is_1x_m5 and "exl3" in text:
            return "inkling2-small-derisked-exl3-m5-ultra"
    if "magenta" in text and ("rt3" in text or "realtime-3" in text or "realtime 3" in text or "mrt3" in text):
        if is_1x_m5 or not hw:
            return "magenta-rt3-m5-ultra"
    if "minimax-m3.1" in text or "minimax-m31" in text:
        if is_1x_m5 and "exl3" in text:
            return "minimax-m31-flash-exl3-m5-ultra"
        if is_1x_m5 and ("mlx" in text or "mix" in text):
            return "minimax-m31-flash-mlx-m5-ultra"
        if is_2x_spark and "nvfp4" in text:
            return "minimax-m31-flash-nvfp4-2x-dgx-sparks"
    if "nemochonk" in text and "422b" in text and "exl3" in text:
        if is_2x_spark:
            return "nemochonk-flash-422b-exl3-2x-dgx-sparks"
        if is_1x_m5:
            return "nemochonk-flash-422b-exl3-m5-ultra"
    if "nemotron" in text and "bolt" in text and is_5090:
        return "nemotron-bolt-74b-vision-rtx-5090"
    if "ornith" in text and "122b" in text and is_1x_m5:
        return "ornith-15-122b-mlx-m5-ultra"
    if "qwen3.8-27b" in text and "cybersec" not in text and is_5090:
        return "qwen38-27b-vision-rtx-5090"
    if "qwen3.8-flash-next" in text:
        if is_2x_spark and "int4" in text:
            return "qwen38-flashnext-int4mixed-2x-dgx-sparks"
        if is_1x_m5 and "vision" in text:
            return "qwen38-flashnext-vision-m5-ultra"
        if is_1x_m5 and ("6-bit" in text or "mlx6" in text):
            return "qwen38-flashnext-mlx6bit-m5-ultra"
    if "ripple-65b" in text and "nvfp4" in text and is_1x_m5:
        return "ripple-65b-nvfp4-m5-ultra"
    if "spark-x2.6-4b" in text and is_1x_m5:
        return "spark-x26-4b-bf16-m5-ultra"
    if "nanbeige4.3-33b" in text and is_1x_m5:
        if "int4" in text:
            return "nanbeige43-33b-int4-m5-ultra"
        if "bf16" in text:
            return "nanbeige43-33b-bf16-m5-ultra"
    if "unlimited-ocr-2" in text:
        if is_4080:
            return "unlimited-ocr-2-rtx-4080"
        if is_1x_gb10:
            return "unlimited-ocr-2-gb10"
        if is_1x_m5:
            return "unlimited-ocr-2-m5-ultra"
    if "zonos3" in text:
        if is_5090:
            return "zonos3-mini-rtx-5090"
        if is_1x_m5:
            return "zonos3-mini-m5-ultra"
    if "ideogram" in text and is_1x_m5:
        return "ideogram-4.6-dev-bf16-m5-ultra"
    if "moss-image" in text:
        if is_4090:
            return "moss-image-base-bf16-rtx-4090"
        if is_1x_m5:
            return "moss-image-base-bf16-m5-ultra"
    return None


def resolve_recipe(
    target: str = "",
    *,
    explicit: str | None = None,
    sources: list[str] | tuple[str, ...] | None = None,
    model_name: str = "",
    served_model: str = "",
    hardware: str = "",
    description: str = "",
    root: Path | None = None,
) -> dict[str, str] | None:
    """Resolve the recognized public GitHub recipe repository for a target or ad-hoc model run."""
    # 1. Explicit recipe field from target TOML or ledger entry
    if explicit:
        info = normalize_recipe_url(explicit)
        if info:
            return info

    # 2. Run-level source field (e.g. from --import-evidence)
    for src in sources or ():
        info = normalize_recipe_url(src)
        if info:
            return info

    # 3. Exact target ID or known target-family prefix match
    tid = (target or "").strip()
    if tid:
        if tid.lower() in _KNOWN_BY_LOWER:
            return _make_info(DEFAULT_OWNER, _KNOWN_BY_LOWER[tid.lower()])
        if tid in TARGET_RECIPES:
            return _make_info(DEFAULT_OWNER, TARGET_RECIPES[tid])
        for prefix, repo_name in TARGET_PREFIX_RECIPES:
            if tid.startswith(prefix):
                return _make_info(DEFAULT_OWNER, repo_name)

        # 4. Explicit github.com/BobClawblaw/<repo> URL in committed targets/<target>.toml
        base = root or ROOT
        toml_path = base / "targets" / f"{tid}.toml"
        if toml_path.is_file():
            try:
                info = _extract_from_toml_text(toml_path.read_text())
                if info:
                    return info
            except OSError:
                pass

    # 5. Model + hardware fingerprint matching (covers ad-hoc URL runs and alternate target IDs)
    matched = _match_model_hardware(model_name, served_model, description, hardware)
    if matched:
        return _make_info(DEFAULT_OWNER, matched)

    return None
