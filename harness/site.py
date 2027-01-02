"""Static GitHub Pages dashboard generator for recipe-harness (Python 3.11+ stdlib only).

Reads ``stats/*.json``, ``targets/*.toml``, and ``stats/notes.md`` to build a self-contained static web
application (HTML, CSS, JS, and compact JSON data bundles) documenting every measured model, hardware
platform, quantization variant, speculative drafter, OCR, speech, and agentic benchmark run.
"""

from __future__ import annotations

import functools
import hashlib
import html as html_lib
import http.server
import json
import os
import re
import shutil
import time
import tomllib
from collections import Counter, defaultdict
from pathlib import Path

from . import mirror as repo_mirror
from . import og as og_cards
from . import recipe_catalog
from . import recipes
from . import stats as ledger
from . import weights as weight_meta
from .checks import gpu_demo as gpu_demo_check
from .checks import images as images_check
from .checks import logic as logic_check
from .checks import videos as videos_check
from .checks import vision as vision_check
from .checks import voxel as voxel_check

ROOT = Path(__file__).resolve().parent.parent
ASSETS = Path(__file__).resolve().parent / "site_assets"
PHASES = ledger.PHASES
DEFAULT_SITE_URL = "https://recipes.c21r.com"
SITE_URL = os.environ.get("RECIPE_HARNESS_SITE_URL", DEFAULT_SITE_URL).rstrip("/")

# Benchmarks included in the general LLM composite quality score (each weighted equally when present).
COMPOSITE_BENCHMARKS = ("gsm8k", "humaneval", "ifeval", "mmlu", "math500", "tools", "json", "vision")
CORE_SUITE_ORDER = (
    "gsm8k", "humaneval", "ifeval", "mmlu", "math500", "mgsm", "gpqa",
    "tools", "json", "json-guided", "vision", "vision-concurrent",
    "long-context", "long-tasks", "soak", "drafts", "concurrent",
    "streaming", "multiturn", "stop", "thinking", "copy", "max-tokens",
    "repetition", "snapshot", "docvision", "chartqa", "docvqa", "behaviour",
)

# Curated quantization, drafting, and cross-hardware comparison groups.
QUANT_GROUPS = [
    {
        "id": "ajax-9b-hw",
        "title": "Ajax-9B (Official BF16 + PEFT LoRA): M5 Ultra Metal vs RTX 5090 CUDA",
        "subtitle": "Official lossless BF16 (18.22 GiB) with runtime PEFT LoRA (ajax-adapter, r=32, scale=2.0), vision, and BF16 MTP drafting across Apple M5 Ultra Metal and NVIDIA RTX 5090 CUDA.",
        "category": "hardware",
        "baseline": "ajax-9b-bf16-m5-ultra",
        "targets": [
            "ajax-9b-bf16-m5-ultra",
            "ajax-9b-bf16-rtx5090",
        ],
    },
    {
        "id": "hy41-flash-quants",
        "title": "Hy4.1-flash: Official BF16 vs EXL3 & FITQ 2.0 (2.5/3.0bpw)",
        "subtitle": "Official lossless BF16 (292.3 GiB) on M5 Ultra 512 GB and 4x DGX Spark vs EXL3 and FITQ 2.0 2.5bpw dense4 (86.8 GiB) and 3.0bpw variants across 1x/2x DGX Spark and M5 Ultra.",
        "category": "quantization",
        "baseline": "hy41-flash-bf16-m5-ultra-512",
        "targets": [
            "hy41-flash-bf16-m5-ultra-512",
            "hy41-flash-bf16-4x-dgx-spark-roce",
            "hy41-flash-exl3-2p5bpw-dense4bpw-m5-ultra-512",
            "hy41-flash-exl3-2p5bpw-dense4bpw-m5-ultra-256",
            "hy41-flash-fitq2-2p5bpw-dense4bpw-m5-ultra-256",
            "hy41-flash-exl3-2p5bpw-dense4bpw-2x-dgx-spark-roce",
            "hy41-flash-fitq2-2p5bpw-dense4bpw-2x-dgx-spark-roce",
            "hy41-flash-exl3-2p5bpw-dense4bpw-1x-dgx-spark",
            "hy41-flash-fitq2-2p5bpw-dense4bpw-1x-dgx-spark",
        ],
    },
    {
        "id": "glm54-quants",
        "title": "GLM-5.4: Official MXFP8 vs EXL3 & FITQ 2.0 (1.85-4.00bpw)",
        "subtitle": "Official lossless MXFP8 (726.7 GiB on 2x M5 Ultra RDMA) vs EXL3 2.0/2.08/4.00bpw and FITQ 2.0 1.85/2.0bpw on 1x M5 Ultra 512 GB with DFlash2.",
        "category": "quantization",
        "baseline": "glm54-mxfp8-dflash2-2x-m5-ultra-rdma",
        "targets": [
            "glm54-mxfp8-2x-m5-ultra-rdma",
            "glm54-mxfp8-dflash2-2x-m5-ultra-rdma",
            "glm54-exl3-4p00bpw-m5-ultra",
            "glm54-exl3-2p08bpw-m5-ultra",
            "glm54-exl3-2p0bpw-dense3bpw-dflash2-m5-ultra",
            "glm54-fitq2-2p0bpw-dense3bpw-dflash2-m5-ultra",
            "glm54-fitq2-1p85bpw-m5-ultra",
        ],
    },
    {
        "id": "ling33-flash-quants",
        "title": "Ling-3.3-flash: Official FP8 vs EXL3 & FITQ 2.0 2.5bpw + DSpark",
        "subtitle": "Official lossless FP8 (527.8 GiB) on 2x M5 Ultra RDMA vs EXL3 and FITQ 2.0 2.5bpw (171-178 GiB) with DSpark on 1x M5 Ultra (512 GB) and 2x/4x DGX Spark.",
        "category": "quantization",
        "baseline": "ling-33-flash-fp8-dspark-2x-m5-ultra-rdma",
        "targets": [
            "ling-33-flash-fp8-2x-m5-ultra-rdma",
            "ling-33-flash-fp8-dspark-2x-m5-ultra-rdma",
            "ling-33-flash-exl3-2p5bpw-dense4bpw-dspark-m5-ultra-512",
            "ling-33-flash-fitq2-2p5bpw-dense4bpw-dspark-m5-ultra-512",
            "ling-33-flash-exl3-2p5bpw-dspark-m5-ultra-512",
            "ling-33-flash-fitq2-2p5bpw-dspark-m5-ultra-512",
            "ling-33-flash-exl3-2p5bpw-dspark-4x-dgx-spark-roce",
            "ling-33-flash-fitq2-2p5bpw-dspark-4x-dgx-spark-roce",
            "ling-33-flash-exl3-2p5bpw-dspark-2x-dgx-spark-roce",
            "ling-33-flash-fitq2-2p5bpw-dspark-2x-dgx-spark-roce",
        ],
    },
    {
        "id": "qwen38-27b-5090-quants",
        "title": "Qwen3.8-27B Quantization Showdown (RTX 5090)",
        "subtitle": "EXL3 4.00/5.00 bpw vs MLX 4/5/6-bit vs NVFP4, all with DFlash2 speculative decoding on 1x RTX 5090 (32 GB).",
        "category": "quantization",
        "baseline": "qwen38-27b-5090-mlx4",
        "targets": [
            "qwen38-27b-5090",
            "qwen38-27b-5090-exl3-5",
            "qwen38-27b-5090-mlx4",
            "qwen38-27b-5090-bf16prompt",
            "qwen38-27b-5090-mlx5",
            "qwen38-27b-5090-mlx6",
            "qwen38-27b-5090-nvfp4",
        ],
    },
    {
        "id": "nanbeige43-33b-m5",
        "title": "Nanbeige4.3-33B Formats & Drafters (M5 Ultra)",
        "subtitle": "bf16, QAT INT4 g32, MLX 4/8-bit, affine 4/8-bit, and speculative drafting with Nanbeige4.1-3B (up to 4.92 tok/round).",
        "category": "drafting",
        "baseline": "nanbeige43-33b-m5",
        "targets": [
            "nanbeige43-33b-m5",
            "nanbeige43-33b-bf16draft-m5",
            "nanbeige43-33b-draft-m5",
            "nanbeige43-33b-mlxdraft-m5",
            "nanbeige43-33b-int4-m5",
            "nanbeige43-33b-int4draft-m5",
            "nanbeige43-33b-mlx4-m5",
            "nanbeige43-33b-mlx8-m5",
            "nanbeige43-33b-4bit-m5",
            "nanbeige43-33b-8bit-m5",
        ],
    },
    {
        "id": "ripple-65b-m5",
        "title": "Ripple-65B-Preview: bf16 vs NVFP4 & DFlash2 (M5 Ultra)",
        "subtitle": "2x2 ablation of precision (bf16 vs NVFP4 MLPs) and speculative DFlash2 drafting scaling up to 7 streams.",
        "category": "drafting",
        "baseline": "ripple-65b-m5",
        "targets": [
            "ripple-65b-m5",
            "ripple-65b-dflash2-m5",
            "ripple-65b-nvfp4-m5",
            "ripple-65b-nvfp4-dflash2-m5",
        ],
    },
    {
        "id": "minimax-m31-quants",
        "title": "MiniMax-M3.1-Flash Across Formats & Platforms",
        "subtitle": "EXL3 3.06 bpw, MLX mixed 3/4-bit, and NVFP4 + 3-bit refit on 1x Apple M5 Ultra vs 2x NVIDIA DGX Spark (TP=2).",
        "category": "quantization",
        "baseline": "minimax-m31-exl3-m5",
        "targets": [
            "minimax-m31-exl3-m5",
            "minimax-m31-mix256k-m5",
            "minimax-m31-mix34-m5",
            "minimax-m31-exl3-gb10x2",
            "minimax-m31-nvfp4mix-gb10x2",
            "minimax-m31-nvfp4mix-dense4-gb10x2",
        ],
    },
    {
        "id": "ornith-15-122b-m5",
        "title": "Ornith-1.5-122B: 4-bit vs 8-bit & YaRN 1M (M5 Ultra)",
        "subtitle": "MLX affine 4-bit vs 8-bit and YaRN x4 1M-context scaling up to 871.1 tok/s aggregate at 4 streams.",
        "category": "quantization",
        "baseline": "ornith-15-122b-native-m5",
        "targets": [
            "ornith-15-122b-native-m5",
            "ornith-15-122b-8bit-native-m5",
            "ornith-15-122b-yarn1m-native-m5",
            "ornith-15-122b-m5",
        ],
    },
    {
        "id": "glm53-fleet",
        "title": "GLM-5.3 Fleet: M5 Ultra (256/512 GB) vs 2x DGX Spark",
        "subtitle": "MLX 4-bit, EXL3 4bpw DERISKED 1M context on M5 Ultra 512 GB, and TP=2 RoCE serving on 2x DGX Spark.",
        "category": "hardware",
        "baseline": "glm53-m5",
        "targets": [
            "glm53-m5",
            "glm53-derisked-exl3-m5",
            "glm53-exl3-sparks",
            "glm53-exl3-gb10-best",
            "glm53-exl3-gb10-dflash2",
            "glm53-exl3-gb10-many",
            "glm53-exl3-gb10-many-mtp",
            "glm53-exl3-gb10-port16",
        ],
    },
    {
        "id": "gemma4-m5",
        "title": "Gemma 4 (12B & 31B): MLX 4-bit vs oQ8e 8-bit (M5 Ultra)",
        "subtitle": "4-bit MLX vs oQ8e 8-bit with MTP assistant (12B) and DFlash drafter (31B) on TensorFold native Metal.",
        "category": "quantization",
        "baseline": "gemma4-12b-m5",
        "targets": [
            "gemma4-12b-m5",
            "gemma4-12b-oq8e-m5",
            "gemma4-31b-m5",
            "gemma4-31b-oq8e-m5",
        ],
    },
    {
        "id": "spark-x26-4b-hw",
        "title": "Spark-X2.6-4B Cross-Hardware Comparison",
        "subtitle": "Same compact 4B model measured across RTX 5090, RTX 4090, and Apple M5 Ultra (bf16 & 8-bit).",
        "category": "hardware",
        "baseline": "spark-x26-4b-8bit-m5",
        "targets": [
            "spark-x26-4b-5090",
            "spark-x26-4b-4090",
            "spark-x26-4b-8bit-m5",
            "spark-x26-4b-m5",
        ],
    },
    {
        "id": "qwen38-flashnext-hw",
        "title": "Qwen3.8-Flash-Next: 2x DGX Spark TP=2 vs M5 Ultra",
        "subtitle": "INT4-Mixed at 16 streams over RoCE vs MLX 6-bit (text & vision) on 1x Apple M5 Ultra.",
        "category": "hardware",
        "baseline": "qwen38-int4mixed",
        "targets": [
            "qwen38-int4mixed",
            "qwen38-flashnext-mlx6bit-m5",
            "qwen38-flashnext-vision-m5",
        ],
    },
]


def _read_json(p: Path):
    try:
        return json.loads(p.read_text())
    except (OSError, ValueError):
        return None


def _target_toml(name: str, root: Path = ROOT) -> dict:
    p = root / "targets" / f"{name}.toml"
    if not p.is_file():
        return {}
    try:
        return tomllib.loads(p.read_text())
    except (OSError, ValueError):
        return {}


def _run_stamp(r: dict) -> str:
    """Normalized YYYYMMDD-HHMMSS UTC timestamp for chronological sorting and display."""
    u = str(r.get("started_utc") or "").strip()
    if len(u) >= 19 and u[4] == "-" and u[7] == "-" and u[10] in ("T", " "):
        return f"{u[0:4]}{u[5:7]}{u[8:10]}-{u[11:13]}{u[14:16]}{u[17:19]}"
    if len(u) >= 15 and u[8] == "-":
        return u[:15]
    return str(r.get("started") or "")


def _fmt_date(stamp: str | None) -> str:
    if not stamp or len(stamp) < 8:
        return ""
    if len(stamp) >= 13 and stamp[8] == "-":
        return f"{stamp[0:4]}-{stamp[4:6]}-{stamp[6:8]} {stamp[9:11]}:{stamp[11:13]}"
    return f"{stamp[0:4]}-{stamp[4:6]}-{stamp[6:8]}"


def _day(stamp: str | None) -> str:
    if not stamp or len(stamp) < 8 or not stamp[:8].isdigit():
        return ""
    return f"{stamp[0:4]}-{stamp[4:6]}-{stamp[6:8]}"


def _infer_hardware(target: str, hw: str, runs: list[dict]) -> tuple[str, str, str]:
    """Return (full_hardware, hw_key, hw_short)."""
    raw = (hw or "").strip()
    if not raw or raw == "?":
        # Infer from target name or nvidia-smi memory readout in early experiment snapshots
        mem_text = " ".join(
            str((r.get("checks") or {}).get("memory-idle", {}).get("summary", ""))
            for r in runs[-3:]
        )
        if "5090" in target or "32607 MiB" in mem_text or target.startswith("q27-"):
            raw = "1x NVIDIA RTX 5090 (32 GB)"
        elif "-m5" in target:
            raw = "1x Apple M5 Ultra (256 GB unified), macOS"
        elif "4090" in target:
            raw = "1x NVIDIA RTX 4090 (24 GB)"
        elif "4080" in target:
            raw = "1x NVIDIA RTX 4080 SUPER (16 GB)"
        elif "gb10" in target or "spark" in target:
            if "4x" in target:
                raw = "4x NVIDIA DGX Spark (GB10, 128 GB unified each), TP=4 over RoCE"
            elif "1x" in target:
                raw = "1x NVIDIA DGX Spark (GB10, 128 GB unified)"
            else:
                raw = "2x NVIDIA DGX Spark (GB10, 128 GB unified each), TP=2 over RoCE"
        else:
            raw = "Unlabeled hardware"

    low = raw.lower()
    m_node = (
        re.search(r"(?:^|[\s,(])(\d+)x\s+(?:apple|nvidia|m5|dgx|gb10|rtx)", low)
        or re.match(r"^\s*(\d+)x\b", low)
        or re.search(r"\bgb10x(\d+)\b", low)
    )
    node_cnt = int(m_node.group(1)) if m_node else None
    if "m5 ultra" in low:
        if node_cnt and node_cnt >= 2:
            if node_cnt == 2:
                return raw, "m5-512-x2", "2x M5 Ultra"
            return raw, f"m5-512-x{node_cnt}", f"{node_cnt}x M5 Ultra"
        if "512" in low:
            return raw, "m5-512", "M5 Ultra 512 GB"
        return raw, "m5-256", "M5 Ultra 256 GB"
    if "5090" in low:
        if node_cnt and node_cnt >= 2:
            return raw, f"rtx-5090-x{node_cnt}", f"{node_cnt}x RTX 5090"
        return raw, "rtx-5090", "RTX 5090 32 GB"
    if "dgx spark" in low or "gb10" in low:
        if node_cnt == 4 or (node_cnt is None and ("tp=4" in low or "ep=4" in low)):
            return raw, "dgx-spark-x4", "4x DGX Spark"
        if node_cnt == 2 or (node_cnt is None and ("tp=2" in low or "ep=2" in low)):
            return raw, "dgx-spark-x2", "2x DGX Spark"
        if node_cnt and node_cnt > 1:
            return raw, f"dgx-spark-x{node_cnt}", f"{node_cnt}x DGX Spark"
        return raw, "gb10-1x", "1x GB10 128 GB"
    if "4090" in low:
        return raw, "rtx-4090", "RTX 4090 24 GB"
    if "4080" in low:
        return raw, "rtx-4080", "RTX 4080 SUPER"
    if "cloud" in low or "frontier" in low or "reference" in low or "gemini" in low:
        return raw, "cloud", "Cloud Reference"
    return raw, "other", raw[:24]


def _engine_short(eng: str, hw_key: str) -> str:
    low = (eng or "").lower()
    if "gemini" in low:
        return "Gemini Neon"
    if "vllm-mlx" in low:
        return "vllm-mlx"
    if "python" in low or "0.6." in low:
        return "TensorFold Python"
    if "metal" in low:
        return "TensorFold Metal"
    if "cuda" in low:
        return "TensorFold CUDA"
    if hw_key.startswith("m5"):
        return "TensorFold Metal"
    if hw_key in ("rtx-5090", "rtx-4090", "rtx-4080", "gb10-1x") or hw_key.startswith(("dgx-spark", "rtx-")):
        return "TensorFold CUDA"
    return eng[:24] if eng else "TensorFold"


def _slugify(text: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", (text or "").lower()).strip("-")
    return s or "model"


def _infer_family(target: str, model_name: str) -> str:
    s = f"{target} {model_name}".lower()
    rules = [
        ("ajax-9b", "Ajax-9B"),
        ("ajax 9b", "Ajax-9B"),
        ("gemini-4-neon", "Gemini Neon"),
        ("gemini 4 neon", "Gemini Neon"),
        ("gemini neon", "Gemini Neon"),
        ("zonos3", "ZONOS3 Mini"),
        ("ideogram-4.6", "Ideogram-4.6-Dev"),
        ("ideogram 4.6", "Ideogram-4.6-Dev"),
        ("moss-image", "MOSS-Image-SFT"),
        ("unlimited-ocr", "Unlimited-OCR-2"),
        ("ergo", "Amazon Ergo 1.1T"),
        ("qwen4-35b", "Qwen4-35B-A3B"),
        ("ling-33", "Ling-3.3-flash"),
        ("ling-3.3", "Ling-3.3-flash"),
        ("ling-32", "Ling-3.2-flash"),
        ("ling-3.2", "Ling-3.2-flash"),
        ("hy41-flash", "Hy4.1-flash"),
        ("hy4.1-flash", "Hy4.1-flash"),
        ("hy4-flash", "Hy4-flash"),
        ("llada3", "LLaDA3.0-Air-Preview"),
        ("llada-3", "LLaDA3.0-Air-Preview"),
        ("magenta", "Magenta RealTime 3"),
        ("inkling", "Inkling-2-Small"),
        ("cyber-frost", "Cyber-Frost-35B"),
        ("qwen38-27b", "Qwen3.8-27B"),
        ("qwen38-cybersec", "Qwen3.8-27B"),
        ("q27-", "Qwen3.8-27B"),
        ("qwen38-flash", "Qwen3.8-Flash-Next"),
        ("qwen38-int4", "Qwen3.8-Flash-Next"),
        ("glm54", "GLM-5.4"),
        ("glm-5.4", "GLM-5.4"),
        ("glm53", "GLM-5.3"),
        ("glm-5.3", "GLM-5.3"),
        ("minimax-m31", "MiniMax-M3.1-Flash"),
        ("nanbeige43", "Nanbeige4.3-33B"),
        ("ornith-15", "Ornith-1.5-122B"),
        ("deepseek-v41", "DeepSeek-V4.1-Flash"),
        ("dsv41", "DeepSeek-V4.1-Flash"),
        ("ripple-65b", "Ripple-65B-Preview"),
        ("gemma4", "Gemma 4"),
        ("spark-x26", "Spark-X2.6-4B"),
        ("nemotron-cascade", "Nemotron Cascade 3 30B-A3B"),
        ("nemochonk-flash", "Mistral 5 Flash (NemoChonk-422B)"),
        ("nemochonk-nano", "Mistral 5 Nano Preview (NemoChonk-95B)"),
        ("muse-glimmer", "Muse-Glimmer-1.5-30B"),
        ("nemotron-bolt", "Nemotron 3.5 Bolt"),
        ("step5", "Step-5-Preview"),
        ("flint-40b", "Flint 40B"),
        ("bimo-7b", "Bimo-7B"),
    ]
    for needle, label in rules:
        if needle in s:
            return label
    return model_name.split(",")[0].strip() if model_name else target


def _parse_served_model(runs: list[dict]) -> dict:
    """Extract context_length, capabilities, reasoning efforts, and input_types from identity.served_model."""
    for r in reversed(runs):
        ident = r.get("identity") or {}
        raw = ident.get("served_model")
        if not raw:
            # Some early targets stored /v1/models under target name key
            for v in ident.values():
                if isinstance(v, str) and '"object": "list"' in v:
                    raw = v
                    break
        if not isinstance(raw, str):
            continue
        try:
            obj = json.loads(raw)
        except ValueError:
            continue
        items = obj.get("data") if isinstance(obj, dict) else None
        if not items or not isinstance(items[0], dict):
            continue
        m = items[0]
        caps = m.get("capabilities") or {}
        limits = caps.get("limits") or {}
        ctx = m.get("context_length") or m.get("max_model_len") or limits.get("context_window")
        return {
            "id": m.get("id"),
            "context_length": ctx,
            "vision": bool(caps.get("vision")) or ("image" in (m.get("input_types") or [])),
            "speech": bool(caps.get("speech")),
            "reasoning": bool(caps.get("reasoning")) or bool(m.get("reasoning")),
            "structures": bool(caps.get("structures")),
            "prompt_cache": bool(caps.get("prompt_cache")),
            "tools": bool(limits.get("tools")),
            "greedy_only": bool(caps.get("greedy_only")),
            "input_types": m.get("input_types") or [],
        }
    return {}


def _pick_ruler(r: dict) -> tuple[str | None, list[dict] | None]:
    rulers = r.get("rulers") or {}
    if not rulers:
        return None, None
    for k in ("ruler-fresh", "ruler"):
        if k in rulers and rulers[k]:
            return k, rulers[k]
    plain = {
        k: v for k, v in rulers.items()
        if v and not any(w in k for w in ("sampled", "old", "before", "vllm", "repeat"))
    }
    pool = plain or {k: v for k, v in rulers.items() if v}
    if not pool:
        return None, None
    best_k = max(pool, key=lambda k: (len({x["c"] for x in pool[k]}), len(pool[k])))
    return best_k, pool[best_k]


def _summarize_ruler(cells: list[dict]) -> dict:
    by_c: dict[int, dict[str, dict]] = defaultdict(dict)
    for x in cells:
        by_c[int(x["c"])][x["phase"]] = x

    scaling = []
    for c in sorted(by_c):
        ph = by_c[c]
        row = {"c": c}
        agg_vals = []
        ps_vals = []
        ttfts = []
        has_std = any(p in ph for p in PHASES)
        if has_std:
            for p in PHASES:
                cell = ph.get(p)
                if cell and cell.get("agg") is not None:
                    row[p] = round(float(cell["agg"]), 1)
                    agg_vals.append(float(cell["agg"]))
                if cell and cell.get("per_stream") is not None:
                    row[f"{p}_ps"] = round(float(cell["per_stream"]), 1)
                    ps_vals.append(float(cell["per_stream"]))
                if cell and cell.get("ttft") is not None:
                    ttfts.append(float(cell["ttft"]))
        else:
            # Named-prompt benchmark (e.g. bench_openai-64tok)
            for cell in ph.values():
                if cell.get("agg") is not None:
                    agg_vals.append(float(cell["agg"]))
                if cell.get("per_stream") is not None:
                    ps_vals.append(float(cell["per_stream"]))
                if cell.get("ttft") is not None:
                    ttfts.append(float(cell["ttft"]))
            if agg_vals:
                med = sorted(agg_vals)[len(agg_vals) // 2]
                row["median_prompt"] = round(med, 1)
                row["prompt_count"] = len(agg_vals)
        row["avg"] = round(sum(agg_vals) / len(agg_vals), 1) if agg_vals else None
        row["per_stream_avg"] = round(sum(ps_vals) / len(ps_vals), 1) if ps_vals else None
        row["max_agg"] = round(max(agg_vals), 1) if agg_vals else None
        row["ttft_min"] = round(min(ttfts), 3) if ttfts else None
        row["ttft_max"] = round(max(ttfts), 3) if ttfts else None
        scaling.append(row)

    c1 = next((row for row in scaling if row["c"] == 1), None)
    top_c = max(scaling, key=lambda row: row["c"]) if scaling else None
    peak_agg_row = max(
        (row for row in scaling if row.get("max_agg") is not None),
        key=lambda row: row["max_agg"],
        default=None,
    )
    return {
        "c1": c1,
        "top": top_c,
        "peak_agg": peak_agg_row.get("max_agg") if peak_agg_row else None,
        "peak_c": peak_agg_row.get("c") if peak_agg_row else None,
        "max_streams": top_c["c"] if top_c else None,
        "scaling": scaling,
    }


def _parse_prefill(summary: str) -> list[dict]:
    pts = []
    for tok, tps, sec in re.findall(r"(\d+)\s+tokens\s+([\d.]+)\s+tok/s\s+\(([\d.]+)\s*s\)", summary or ""):
        pts.append({"tokens": int(tok), "tps": round(float(tps), 1), "seconds": round(float(sec), 3)})
    pts.sort(key=lambda x: x["tokens"])
    return pts


def _parse_ocr(summary: str) -> dict:
    s = summary or ""
    out: dict = {"raw": s}
    if m := re.search(r"(\d+)/(\d+)\s+cases answered", s):
        out["answered"], out["cases"] = int(m.group(1)), int(m.group(2))
    if m := re.search(r"decode\s+([\d.]+)-([\d.]+)\s+tok/s", s):
        out["decode_min"], out["decode_max"] = float(m.group(1)), float(m.group(2))
    if m := re.search(r"first token\s+([\d.]+)-([\d.]+)\s*s", s):
        out["ttft_min"], out["ttft_max"] = float(m.group(1)), float(m.group(2))
    if m := re.search(r"(\d+)\s+at once\s+([\d.]+)-([\d.]+)\s+tok/s", s):
        out["conc_streams"] = int(m.group(1))
        out["conc_min"], out["conc_max"] = float(m.group(2)), float(m.group(3))
    if m := re.search(r"identical\s+(\d+)/(\d+),\s+similarity\s+([\d.]+)-([\d.]+)", s):
        out["exact_match"], out["ref_cases"] = int(m.group(1)), int(m.group(2))
        out["sim_min"], out["sim_max"] = float(m.group(3)), float(m.group(4))
    if m := re.search(r"text without boxes identical\s+(\d+)/(\d+)", s):
        out["text_exact"], out["text_cases"] = int(m.group(1)), int(m.group(2))
    if m := re.search(r"box coords moved\s+(\d+)/(\d+)\s+\(at most\s+(\d+)\)", s):
        out["box_moved"], out["box_total"], out["box_max_drift"] = int(m.group(1)), int(m.group(2)), int(m.group(3))
    return out


def _parse_speech(summary: str, is_edit: bool = False) -> dict:
    s = summary or ""
    out: dict = {"raw": s, "is_edit": is_edit}
    if not is_edit:
        if m := re.search(r"(\d+)/(\d+)\s+cases spoken", s):
            out["passed"], out["cases"] = int(m.group(1)), int(m.group(2))
        if m := re.search(r"([\d.]+)-([\d.]+)\s+times real time\s+\(([\d.]+)\s*s of audio\)", s):
            out["rt_min"], out["rt_max"], out["audio_s"] = float(m.group(1)), float(m.group(2)), float(m.group(3))
        if m := re.search(r"streamed first byte\s+([\d.]+)-([\d.]+)\s*s", s):
            out["ttfb_min"], out["ttfb_max"] = float(m.group(1)), float(m.group(2))
        if m := re.search(r"WER\s+([\d.]+)-([\d.]+)", s):
            out["wer_min"], out["wer_max"] = float(m.group(1)), float(m.group(2))
        if m := re.search(r"at once:\s+(\d+)/(\d+)\s+equal to alone(?:[^,;]*,\s*([\d.]+)-([\d.]+)\s+times real time in total)?", s):
            out["conc_eq_passed"], out["conc_eq_total"] = int(m.group(1)), int(m.group(2))
            if m.group(3) and m.group(4):
                out["conc_rt_min"], out["conc_rt_max"] = float(m.group(3)), float(m.group(4))
        if m := re.search(r"same audio\s+(\d+)/(\d+)", s):
            out["same_audio"] = f"{m.group(1)}/{m.group(2)}"
        if m := re.search(r"refusals\s+(\d+)/(\d+)", s):
            out["refusals"] = f"{m.group(1)}/{m.group(2)}"
    else:
        if m := re.search(r"(\d+)/(\d+)\s+edits made in\s+([\d.]+)-([\d.]+)\s*s each\s+\((\d+)\s+regions\)", s):
            out["passed"], out["cases"] = int(m.group(1)), int(m.group(2))
            out["edit_s_min"], out["edit_s_max"] = float(m.group(3)), float(m.group(4))
            out["regions"] = int(m.group(5))
        if m := re.search(r"WER against the target\s+([\d.]+)-([\d.]+)", s):
            out["wer_min"], out["wer_max"] = float(m.group(1)), float(m.group(2))
        if m := re.search(r"aligned\s+(\d+)\s+words in\s+(\d+)\s+clips\s+\(([\d.]+)\s*s\)", s):
            out["aligned_words"], out["aligned_clips"], out["align_s"] = int(m.group(1)), int(m.group(2)), float(m.group(3))
        if m := re.search(r"at once:\s+(\d+)/(\d+)\s+equal to alone", s):
            out["conc_eq_passed"], out["conc_eq_total"] = int(m.group(1)), int(m.group(2))
        if m := re.search(r"refusals\s+(\d+)/(\d+)", s):
            out["refusals"] = f"{m.group(1)}/{m.group(2)}"
    return out


def _parse_agentic(summary: str) -> dict:
    s = summary or ""
    out: dict = {"raw": s}
    if m := re.search(r"(\d+)\s+replies", s):
        out["replies"] = int(m.group(1))
    if m := re.search(r"(\d+)/(\d+)\s+trail modules read", s):
        out["modules_read"], out["modules_total"] = int(m.group(1)), int(m.group(2))
    if m := re.search(r"(\d+)\s+repeat reads", s):
        out["repeat_reads"] = int(m.group(1))
    if m := re.search(r"peak prompt\s+(\d+)\s+tokens", s):
        out["peak_prompt"] = int(m.group(1))
    if m := re.search(r"([\d.]+)\s*s\s*$", s):
        out["seconds"] = float(m.group(1))
    if m := re.search(r"turn1\s+(\d+)\s+tok\s+@\s+([\d.]+)\s+tok/s\s+\(([\d.]+)s\)", s):
        out["turn1_prompt"] = int(m.group(1))
        out["turn1_prefill_tps"] = float(m.group(2))
        out["turn1_ttft"] = float(m.group(3))
    if m := re.search(r"warm cache\s+([\d.]+)%\s+\(avg ttft\s+([\d.]+)s\)", s):
        out["warm_cache_pct"] = float(m.group(1))
        out["warm_ttft_avg"] = float(m.group(2))
    return out


def _parse_notes(path: Path) -> list[dict]:
    """Parse stats/notes.md into structured sections (title, paragraphs, markdown tables)."""
    if not path.is_file():
        return []
    sections: list[dict] = []
    cur: dict | None = None
    lines = path.read_text().splitlines()
    i = 0
    while i < len(lines):
        line = lines[i].rstrip()
        if line.startswith("## "):
            cur = {"title": line[3:].strip(), "blocks": []}
            sections.append(cur)
            i += 1
            continue
        if cur is None:
            i += 1
            continue
        if not line.strip():
            i += 1
            continue
        if line.startswith("|"):
            tlines = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                tlines.append(lines[i].strip())
                i += 1
            if len(tlines) >= 2:
                headers = [c.strip() for c in tlines[0].strip("|").split("|")]
                rows = []
                for row_line in tlines[2:]:
                    cells = [c.strip() for c in row_line.strip("|").split("|")]
                    rows.append(cells)
                cur["blocks"].append({"type": "table", "headers": headers, "rows": rows})
            continue
        para = []
        while i < len(lines) and lines[i].strip() and not lines[i].startswith(("#", "|")):
            para.append(lines[i].strip())
            i += 1
        if para:
            cur["blocks"].append({"type": "text", "text": " ".join(para)})
    return sections


def _extract_commit(r: dict) -> str:
    ident = r.get("identity") or {}
    for k in ("engine_commit", "recipe_commit", "patch", "image"):
        v = ident.get(k)
        if v:
            return str(v).strip().splitlines()[0][:12]
    return ""


def _build_target(book: dict, root: Path = ROOT) -> tuple[dict, dict]:
    """Compile (summary_record, full_detail_record) for one target ledger."""
    target = book["target"]
    runs = sorted(book.get("runs") or [], key=lambda r: (_run_stamp(r), r.get("run") or ""))
    tf = _target_toml(target, root)
    last = runs[-1] if runs else {}

    model_name = tf.get("model_name") or last.get("model_name") or last.get("model") or target
    hw_raw = tf.get("hardware") or last.get("hardware") or ""
    hardware, hw_key, hw_short = _infer_hardware(target, hw_raw, runs)
    engine_raw = tf.get("engine") or last.get("engine") or ""
    engine_short = _engine_short(engine_raw, hw_key)
    description = tf.get("description") or last.get("description") or ""
    experimental = not bool(tf) and (not hw_raw or hw_raw == "?")
    family = _infer_family(target, model_name)
    served = _parse_served_model(runs)

    # Determine modality and collect check inventory
    all_checks: set[str] = set()
    for r in runs:
        all_checks.update((r.get("checks") or {}).keys())

    has_rulers = any(r.get("rulers") for r in runs)
    has_suite = any(r.get("suite") for r in runs)
    has_logic = any(r.get("logic") for r in runs)
    has_speculative = any(r.get("speculative") for r in runs)
    has_rounds = any(r.get("rounds") for r in runs)
    has_ocr = "ocr" in all_checks
    has_speech = "speech" in all_checks or "speech-edit" in all_checks
    has_images = "images" in all_checks or any(r.get("images") for r in runs)
    has_videos = "videos" in all_checks or any(r.get("videos") for r in runs)
    has_music = "music" in all_checks or any(r.get("music") for r in runs)
    has_agentic = bool({"agentic-off", "agentic-thinking", "agentic-hermes"} & all_checks)
    has_voxel = any(isinstance(r.get("voxel"), dict) and r["voxel"].get("scene_id") for r in runs)
    has_gpu_demos = any(isinstance(r.get("gpu_demos"), list) and r["gpu_demos"] for r in runs)

    if has_videos:
        modality = "video"
    elif has_music:
        modality = "music"
    elif has_speech:
        modality = "speech"
    elif has_images:
        modality = "image"
    elif has_ocr:
        modality = "ocr"
    elif (
        has_agentic
        and not has_rulers
        and not has_logic
        and not has_suite
        and not has_speculative
        and not has_voxel
        and not has_gpu_demos
    ):
        modality = "agentic"
    elif (
        not has_rulers
        and not has_suite
        and not has_logic
        and not has_speculative
        and not has_voxel
        and not has_gpu_demos
        and any("prefill" in c for c in all_checks)
    ):
        modality = "prefill"
    else:
        modality = "llm"

    # Latest ruler run & engine rounds
    latest_ruler_run = None
    latest_ruler_name = None
    ruler_summary = None
    rounds_latest = None
    for r in reversed(runs):
        rname, cells = _pick_ruler(r)
        if cells:
            latest_ruler_run = r["run"]
            latest_ruler_name = rname
            ruler_summary = _summarize_ruler(cells)
            if rname and rname in (r.get("rounds") or {}):
                rounds_latest = r["rounds"][rname]
            break

    # If the latest ruler run had no rounds, fall back to the most recent run that had rounds
    if rounds_latest is None:
        for r in reversed(runs):
            if r.get("rounds"):
                rname, _ = _pick_ruler(r)
                if rname and rname in r["rounds"]:
                    rounds_latest = r["rounds"][rname]
                else:
                    rounds_latest = next(iter(r["rounds"].values()))
                break

    rounds_c1 = None
    if rounds_latest:
        r1 = rounds_latest.get("1") or rounds_latest.get(1)
        if r1 and r1.get("tokens_a_round") is not None:
            rounds_c1 = r1

    # Merge suite scores (thinking off vs thinking on), keeping the highest-case/latest run per benchmark
    suite_off: dict[str, dict] = {}
    suite_thinking: dict[str, dict] = {}
    for r in runs:
        for sname, sc in (r.get("suite") or {}).items():
            dest = suite_thinking if "thinking" in sname else suite_off
            for bench, val in sc.items():
                cases = val.get("cases") or 0
                passed = val.get("passed")
                if not cases or passed is None:
                    continue
                prev = dest.get(bench)
                # Prefer equal-or-larger case count so a 50-case mini run doesn't overwrite a full 250-case run
                if prev is None or cases >= prev["cases"]:
                    dest[bench] = {
                        "passed": int(passed),
                        "cases": int(cases),
                        "pct": round(100.0 * passed / cases, 1),
                        "run": r["run"],
                        "date": _day(_run_stamp(r)),
                    }

    # Composite quality across core general benchmarks (ignoring vision 0/6 on text-only models)
    comp_vals = []
    for bk in COMPOSITE_BENCHMARKS:
        if bk in suite_off:
            if bk == "vision" and suite_off[bk]["passed"] == 0 and not served.get("vision"):
                continue
            comp_vals.append(suite_off[bk]["pct"])
    composite_quality = round(sum(comp_vals) / len(comp_vals), 1) if comp_vals else None

    # Latest prefill curves (off & thinking)
    prefill_off = []
    prefill_thinking = []
    for r in reversed(runs):
        cks = r.get("checks") or {}
        if not prefill_off:
            for k in ("prefill-off", "prefill-245k", "prefill"):
                if k in cks and cks[k].get("summary"):
                    pts = _parse_prefill(cks[k]["summary"])
                    if pts:
                        prefill_off = pts
                        break
        if not prefill_thinking and "prefill-thinking" in cks and cks["prefill-thinking"].get("summary"):
            pts = _parse_prefill(cks["prefill-thinking"]["summary"])
            if pts:
                prefill_thinking = pts
        if prefill_off and prefill_thinking:
            break

    # OCR summary & timeline
    ocr_latest = None
    ocr_trend = []
    if has_ocr:
        for r in runs:
            ck = (r.get("checks") or {}).get("ocr")
            if ck and ck.get("summary"):
                parsed = _parse_ocr(ck["summary"])
                parsed["ok"] = ck.get("ok")
                parsed["run"] = r["run"]
                parsed["plan"] = r.get("plan")
                parsed["date"] = _fmt_date(_run_stamp(r))
                parsed["commit"] = _extract_commit(r)
                ocr_trend.append(parsed)
        if ocr_trend:
            # Prefer latest standard 'ocr' plan if present for headline conc metrics, else latest
            ocr_latest = ocr_trend[-1]
            # Merge conc_min/max from most recent run that measured 2-at-once
            if "conc_max" not in ocr_latest:
                for item in reversed(ocr_trend):
                    if "conc_max" in item:
                        ocr_latest = {**ocr_latest, "conc_streams": item.get("conc_streams"), "conc_min": item.get("conc_min"), "conc_max": item.get("conc_max")}
                        break

    # Speech summary by plan & timeline
    speech_plans: dict[str, dict] = {}
    speech_trend = []
    if has_speech:
        for r in runs:
            cks = r.get("checks") or {}
            pl = r.get("plan") or "speech"
            if "speech-edit" in cks:
                ck = cks["speech-edit"]
                parsed = _parse_speech(ck.get("summary") or "", is_edit=True)
                parsed.update({"ok": ck.get("ok"), "run": r["run"], "plan": pl, "date": _fmt_date(_run_stamp(r)), "commit": _extract_commit(r)})
                speech_plans[pl] = parsed
                speech_trend.append(parsed)
            elif "speech" in cks:
                ck = cks["speech"]
                parsed = _parse_speech(ck.get("summary") or "", is_edit=False)
                parsed.update({"ok": ck.get("ok"), "run": r["run"], "plan": pl, "date": _fmt_date(_run_stamp(r)), "commit": _extract_commit(r)})
                speech_plans[pl] = parsed
                speech_trend.append(parsed)

    # Agentic runs
    agentic_runs = []
    if has_agentic:
        for r in runs:
            cks = r.get("checks") or {}
            for mode_key, mode_label in (("agentic-off", "thinking-off"), ("agentic-thinking", "thinking-on"), ("agentic-hermes", "hermes")):
                if mode_key in cks:
                    ck = cks[mode_key]
                    parsed = _parse_agentic(ck.get("summary") or "")
                    parsed.update({
                        "mode": mode_label,
                        "ok": ck.get("ok"),
                        "run": r["run"],
                        "plan": r.get("plan"),
                        "date": _fmt_date(_run_stamp(r)),
                        "commit": _extract_commit(r),
                    })
                    agentic_runs.append(parsed)

    # Latest non-ruler/non-suite checks status
    latest_checks: dict[str, dict] = {}
    for r in runs:
        for ck_name, ck_val in (r.get("checks") or {}).items():
            if ck_name.startswith(("ruler", "suite", "memory")):
                continue
            latest_checks[ck_name] = {
                "ok": ck_val.get("ok"),
                "summary": ck_val.get("summary") or "",
                "run": r["run"],
                "date": _day(_run_stamp(r)),
            }

    # Longitudinal performance trend for this target (across all runs)
    trend = []
    for r in runs:
        dt = _fmt_date(_run_stamp(r))
        commit = _extract_commit(r)
        if has_ocr and "ocr" in (r.get("checks") or {}):
            po = _parse_ocr(r["checks"]["ocr"].get("summary") or "")
            if po.get("decode_max"):
                trend.append({
                    "run": r["run"], "date": dt, "plan": r.get("plan"), "commit": commit,
                    "val": po["decode_max"], "val_min": po.get("decode_min"), "unit": "tok/s",
                    "ok": r["checks"]["ocr"].get("ok"),
                })
        elif has_speech and "speech" in (r.get("checks") or {}):
            ps = _parse_speech(r["checks"]["speech"].get("summary") or "", is_edit=False)
            if ps.get("rt_max"):
                trend.append({
                    "run": r["run"], "date": dt, "plan": r.get("plan"), "commit": commit,
                    "val": ps["rt_max"], "conc_val": ps.get("conc_rt_max"), "unit": "x RT",
                    "ok": r["checks"]["speech"].get("ok"),
                })
        else:
            _, cells = _pick_ruler(r)
            if cells:
                rs = _summarize_ruler(cells)
                c1 = rs.get("c1") or {}
                v = c1.get("code") or c1.get("avg") or rs.get("peak_agg")
                if v is not None:
                    trend.append({
                        "run": r["run"], "date": dt, "plan": r.get("plan"), "commit": commit,
                        "val": v, "prose": c1.get("prose"), "peak": rs.get("peak_agg"),
                        "unit": "tok/s", "status": r.get("status"),
                    })
            elif r.get("speculative") and r["speculative"].get("drafted_tps"):
                sp = r["speculative"]
                trend.append({
                    "run": r["run"], "date": dt, "plan": r.get("plan"), "commit": commit,
                    "val": sp["drafted_tps"], "prose": sp.get("plain_tps"), "peak": None,
                    "unit": "tok/s", "status": r.get("status"),
                })
            elif r.get("logic"):
                l_tps = None
                for lm in r["logic"].values():
                    if isinstance(lm, dict):
                        t_v = lm.get("avg_tps")
                        if t_v is None and lm.get("avg_tokens") and lm.get("avg_s"):
                            t_v = round(lm["avg_tokens"] / lm["avg_s"], 1)
                        if t_v is not None:
                            l_tps = max(l_tps or 0.0, float(t_v))
                if l_tps:
                    trend.append({
                        "run": r["run"], "date": dt, "plan": r.get("plan"), "commit": commit,
                        "val": round(l_tps, 1), "prose": None, "peak": None,
                        "unit": "tok/s", "status": r.get("status"),
                    })

    # Compact headline speech metrics
    speech_summary = None
    if speech_plans:
        rt_vals = [p["rt_max"] for p in speech_plans.values() if p.get("rt_max") is not None]
        conc_vals = [p["conc_rt_max"] for p in speech_plans.values() if p.get("conc_rt_max") is not None]
        ttfb_vals = [p["ttfb_min"] for p in speech_plans.values() if p.get("ttfb_min") is not None]
        speech_summary = {
            "plans": speech_plans,
            "plans_passed": sum(1 for p in speech_plans.values() if p.get("ok") is True),
            "plans_total": len(speech_plans),
            "peak_rt": max(rt_vals) if rt_vals else None,
            "peak_conc_rt": max(conc_vals) if conc_vals else None,
            "best_ttfb": min(ttfb_vals) if ttfb_vals else None,
        }

    # Latest logic assessment (thinking off vs thinking on), enriching tok/s per mode and per question
    logic_latest: dict[str, dict] = {}
    for r in runs:
        for lname, lm in (r.get("logic") or {}).items():
            key = "thinking" if "thinking" in (lm.get("mode") or lname) and "off" not in (lm.get("mode") or lname) else "off"
            qs_in = lm.get("questions") or []
            qs_out = []
            tot_tok, tot_s = 0, 0.0
            for q in qs_in:
                qt = q.get("tokens") or 0
                qs_val = q.get("s") or 0.0
                tot_tok += qt
                tot_s += qs_val
                qtps = q.get("tps")
                if qtps is None and qt and qs_val > 0:
                    qtps = round(qt / qs_val, 1)
                qs_out.append({**q, "tps": qtps})
            avg_tps = lm.get("avg_tps")
            if avg_tps is None:
                if tot_tok and tot_s > 0:
                    avg_tps = round(tot_tok / tot_s, 1)
                elif lm.get("avg_tokens") and lm.get("avg_s"):
                    avg_tps = round(lm["avg_tokens"] / lm["avg_s"], 1)
            logic_latest[key] = {
                **lm,
                **({"questions": qs_out} if qs_out else {}),
                "avg_tps": avg_tps,
                "run": r["run"],
                "date": _day(_run_stamp(r)),
            }
    has_logic_transcripts = (root / "stats" / "logic" / f"{target}.json").is_file()

    # Latest image generation metrics (keep full gallery from latest run; pick fastest uncontended
    # latency among passing runs with the same engine commit so background GPU load on gallery runs
    # does not mask verified solo-GPU headline timings).
    images_latest = None
    if has_images:
        img_runs: list[tuple[dict, dict, str]] = []
        for r in runs:
            im = r.get("images")
            if isinstance(im, dict) and im.get("cases"):
                commit = str((r.get("identity") or {}).get("engine_commit") or "")
                img_runs.append((r, im, commit))
        if img_runs:
            r, im, latest_commit = img_runs[-1]
            cases = im["cases"]

            def _base_of(cs: dict) -> tuple[str, dict]:
                bk = next(
                    (
                        k for k in ("euler-50", "bench-fox-sign", "default-12")
                        if isinstance(cs.get(k), dict) and cs[k].get("s")
                    ),
                    next(
                        (
                            k for k, v in cs.items()
                            if isinstance(v, dict) and v.get("mode", "generate") != "edit" and v.get("dims") == [1024, 1024] and v.get("s")
                        ),
                        next(iter(cs.keys())),
                    ),
                )
                return bk, (cs.get(bk) if isinstance(cs.get(bk), dict) else {})

            base_key, base = _base_of(cases)
            speed_r, speed_im, speed_base = r, im, base
            same_commit_ok = [
                (rr, rim) for rr, rim, rc in img_runs
                if rc == latest_commit and not (rim.get("failures") or [])
            ]
            for rr, rim in same_commit_ok:
                _, rb = _base_of(rim["cases"])
                if rb.get("s") and (not speed_base.get("s") or rb["s"] < speed_base["s"]):
                    speed_r, speed_im, speed_base = rr, rim, rb

            speed_cases = speed_im["cases"]
            gen_1024_s = [
                v["s"] for k, v in speed_cases.items()
                if isinstance(v, dict) and v.get("mode", "generate") != "edit" and v.get("dims") == [1024, 1024] and v.get("s")
            ]
            fast_s = [
                v["s"] for k, v in speed_cases.items()
                if k != "euler-50" and isinstance(v, dict) and v.get("mode", "generate") != "edit" and v.get("dims") == [1024, 1024] and v.get("s")
            ]
            base_size = speed_base.get("size") or (f"{speed_base['dims'][0]}x{speed_base['dims'][1]}" if isinstance(speed_base.get("dims"), list) and len(speed_base["dims"]) == 2 else "1024x1024")
            base_steps = speed_base.get("steps")
            base_sampler = speed_base.get("sampler")
            base_lbl_bits = [str(base_size)]
            if base_steps:
                base_lbl_bits.append(f"{base_steps}-step")
            if base_sampler:
                base_lbl_bits.append("Euler" if base_sampler == "euler" else str(base_sampler))
            hero_case = next(
                (
                    cases[k] for k in ("bench-fox-sign", "euler-50", "default-12", "bench-poster-type")
                    if isinstance(cases.get(k), dict) and cases[k].get("image_png")
                ),
                next((v for v in cases.values() if isinstance(v, dict) and v.get("image_png")), None),
            )
            gallery_count = sum(1 for v in cases.values() if isinstance(v, dict) and v.get("image_png"))
            benchmark_count = sum(1 for v in cases.values() if isinstance(v, dict) and v.get("benchmark_id") and v.get("image_png"))
            edit_count = sum(1 for v in cases.values() if isinstance(v, dict) and v.get("mode") == "edit" and v.get("status") == 200)
            images_latest = {
                "run": r["run"],
                "speed_run": speed_r["run"],
                "date": _day(_run_stamp(r)),
                "cases": cases,
                "speed_cases": speed_cases if speed_r["run"] != r["run"] else None,
                "cases_passed": sum(1 for v in cases.values() if isinstance(v, dict) and v.get("status") == 200 and v.get("dims")),
                "cases_total": len(cases),
                "base_case": base_key,
                "base_s": speed_base.get("s"),
                "base_steps": base_steps,
                "base_size": base_size,
                "base_label": " ".join(base_lbl_bits),
                "euler_50_s": speed_base.get("s"),
                "s_per_step": speed_base.get("s_per_step"),
                "best_1024_s": min(fast_s) if fast_s else (min(gen_1024_s) if gen_1024_s else speed_base.get("s")),
                "gallery_count": gallery_count,
                "benchmark_count": benchmark_count,
                "edit_count": edit_count,
                "edit_supported": edit_count > 0,
                "hero_png": hero_case.get("image_png") if isinstance(hero_case, dict) else None,
                "hero_thumb": (hero_case.get("thumb_webp") or hero_case.get("image_png")) if isinstance(hero_case, dict) else None,
                "refusals": im.get("refusals") or {},
                "ok": not (im.get("failures") or []),
            }

    # Latest video generation metrics (qual + showcase demo clips with audio)
    videos_latest = None
    if has_videos:
        vid_runs = [(r, r.get("videos")) for r in runs if isinstance(r.get("videos"), dict) and r["videos"].get("cases")]
        if vid_runs:
            vr, vd = vid_runs[-1]
            vcases = vd["cases"]
            base_key = next(
                (k for k in ("bench-golden-beach", "bench-neon-rain", "bench-alpine-steam") if isinstance(vcases.get(k), dict) and vcases[k].get("s")),
                next(iter(vcases.keys())),
            )
            base_c = vcases.get(base_key) if isinstance(vcases.get(base_key), dict) else {}
            base_s_vals = [float(v) for v in (base_c.get("s"), base_c.get("repeat_s")) if v is not None]
            base_s = min(base_s_vals) if base_s_vals else None
            demo_c = vcases.get("demo-campfire-dusk") if isinstance(vcases.get("demo-campfire-dusk"), dict) else None
            hero_c = next(
                (vcases[k] for k in ("bench-golden-beach", "demo-campfire-dusk", "bench-neon-rain") if isinstance(vcases.get(k), dict) and vcases[k].get("poster_png")),
                next((v for v in vcases.values() if isinstance(v, dict) and v.get("poster_png")), None),
            )
            videos_latest = {
                "run": vr["run"],
                "date": _day(_run_stamp(vr)),
                "cases": vcases,
                "cases_passed": sum(1 for v in vcases.values() if isinstance(v, dict) and v.get("status") == 200 and v.get("nb_frames")),
                "cases_total": len(vcases),
                "base_case": base_key,
                "base_s": base_s,
                "base_size": base_c.get("size") or "512x320",
                "base_frames": base_c.get("nb_frames") or base_c.get("frames") or 25,
                "base_label": f"{base_c.get('size') or '512x320'} {base_c.get('nb_frames') or 25}f",
                "demo_s": demo_c.get("s") if isinstance(demo_c, dict) else None,
                "demo_label": f"{demo_c.get('size') or '768x512'} {demo_c.get('nb_frames') or 49}f" if isinstance(demo_c, dict) else None,
                "gallery_count": sum(1 for v in vcases.values() if isinstance(v, dict) and v.get("video_mp4")),
                "benchmark_count": sum(1 for v in vcases.values() if isinstance(v, dict) and v.get("benchmark_id") and v.get("video_mp4")),
                "hero_poster": hero_c.get("poster_png") if isinstance(hero_c, dict) else None,
                "hero_thumb": (hero_c.get("poster_webp") or hero_c.get("poster_png")) if isinstance(hero_c, dict) else None,
                "refusals": vd.get("refusals") or {},
                "ok": not (vd.get("failures") or []),
            }

    # Latest music generation metrics
    music_latest = None
    if has_music:
        for r in runs:
            mm = r.get("music")
            if isinstance(mm, dict) and (mm.get("cases") or mm.get("ws")):
                cases = mm.get("cases") or {}
                ws = mm.get("ws") if isinstance(mm.get("ws"), dict) else None
                rts = [v.get("steady_rt") or v.get("times_real_time") for v in cases.values() if v.get("status") == 200]
                mss = [v["steady_ms"] for v in cases.values() if v.get("steady_ms")]
                if ws and ws.get("steady_rt"):
                    rts.append(ws["steady_rt"])
                if ws and ws.get("steady_ms"):
                    mss.append(ws["steady_ms"])
                music_latest = {
                    "run": r["run"],
                    "date": _day(_run_stamp(r)),
                    "cases": cases,
                    "ws": ws,
                    "cases_passed": sum(1 for v in cases.values() if v.get("status") == 200 and v.get("audio_s")),
                    "cases_total": len(cases),
                    "peak_rt": round(max(rts), 2) if rts else None,
                    "best_ms": round(min(mss), 2) if mss else None,
                    "ws_rt": ws.get("steady_rt") if ws else None,
                    "ws_ttff_s": ws.get("first_s") if ws else None,
                    "refusals": mm.get("refusals") or {},
                    "ok": not (mm.get("failures") or []),
                }

    # Latest built-in offline vision check result
    vision_latest = None
    for r in runs:
        if r.get("vision"):
            vision_latest = {**r["vision"], "run": r["run"], "date": _day(_run_stamp(r))}

    # Latest built-in speculative decoding measurement
    speculative_latest = None
    for r in runs:
        if r.get("speculative"):
            speculative_latest = {**r["speculative"], "run": r["run"], "date": _day(_run_stamp(r))}

    # Creative 3D voxel diorama & voxel demoscene qualifications (latest overall + latest per scene)
    voxel_latest = None
    voxel_by_scene: dict[str, dict] = {}
    for r in runs:
        if isinstance(r.get("voxel"), dict) and r["voxel"].get("scene_id"):
            ident = r.get("identity") or {}
            vrec = _apply_best_demo_mode({
                **r["voxel"],
                "run": r["run"],
                "date": _day(_run_stamp(r)),
                "model": r.get("model") or last.get("model") or "",
                "engine_commit": ident.get("engine_commit") or None,
            })
            voxel_latest = vrec
            voxel_by_scene[str(vrec["scene_id"])] = vrec
    voxels_list = list(reversed(list(voxel_by_scene.values())))

    # Separate 5-demo Real-Time WebGL2 GPU shader & simulation benchmarks (latest per scene in canonical order)
    gpu_demo_by_scene: dict[str, dict] = {}
    for r in runs:
        raw_demos = r.get("gpu_demos")
        if isinstance(raw_demos, list):
            ident = r.get("identity") or {}
            for dm in raw_demos:
                if not isinstance(dm, dict) or not dm.get("scene_id"):
                    continue
                drec = _apply_best_demo_mode({
                    **dm,
                    "run": r["run"],
                    "date": _day(_run_stamp(r)),
                    "model": r.get("model") or last.get("model") or "",
                    "engine_commit": ident.get("engine_commit") or None,
                })
                gpu_demo_by_scene[str(drec["scene_id"])] = drec
    scene_order = list(gpu_demo_check.SCENES.keys())
    gpu_demos_list = [gpu_demo_by_scene[sid] for sid in scene_order if sid in gpu_demo_by_scene]
    for sid, drec in gpu_demo_by_scene.items():
        if sid not in scene_order:
            gpu_demos_list.append(drec)

    # Check pass/fail tally across latest checks
    checks_pass = sum(1 for v in latest_checks.values() if v.get("ok") is True)
    checks_fail = sum(1 for v in latest_checks.values() if v.get("ok") is False)

    # Dates (normalized to UTC when started_utc is available)
    started_days = [d for r in runs if (d := _day(_run_stamp(r)))]
    started_raws = [st for r in runs if (st := _run_stamp(r))]
    first_date = min(started_days) if started_days else ""
    last_date = max(started_days) if started_days else ""
    last_started = max(started_raws) if started_raws else ""

    # Recognized public GitHub recipe repository (if any)
    recipe_info = recipes.resolve_recipe(
        target,
        explicit=tf.get("recipe") or last.get("recipe"),
        sources=[r["source"] for r in runs if r.get("source")],
        model_name=model_name,
        served_model=last.get("model") or "",
        hardware=hardware,
        description=description,
        root=root,
    )

    weights_info = weight_meta.resolve_weights(
        target,
        model_name=model_name,
        description=description,
        engine=engine_raw or engine_short,
        explicit={**last, **tf},
    )

    summary = {
        "target": target,
        "model_name": model_name,
        "served_model": last.get("model") or "",
        "recipe_url": recipe_info["url"] if recipe_info else None,
        "recipe_repo": recipe_info["repo"] if recipe_info else None,
        "family": family,
        "family_slug": _slugify(family),
        "hardware": hardware,
        "hw_key": hw_key,
        "hw_short": hw_short,
        "engine": engine_raw or engine_short,
        "engine_short": engine_short,
        "weights": weights_info,
        "description": description,
        "experimental": experimental,
        "modality": modality,
        "runs_count": len(runs),
        "first_date": first_date,
        "last_date": last_date,
        "last_started": last_started,
        "last_run": last.get("run") or "",
        "last_plan": last.get("plan") or "",
        "last_status": last.get("status") or "",
        "served": served,
        "features": tf.get("features") or {},
        "ruler": ruler_summary,
        "ruler_name": latest_ruler_name,
        "ruler_run": latest_ruler_run,
        "rounds_c1": rounds_c1,
        "rounds": rounds_latest,
        "suite_off": suite_off,
        "suite_thinking": suite_thinking,
        "composite_quality": composite_quality,
        "composite_n": len(comp_vals),
        "prefill_off": prefill_off,
        "prefill_thinking": prefill_thinking,
        "ocr": ocr_latest,
        "speech": speech_summary,
        "images": images_latest,
        "videos": videos_latest,
        "music": music_latest,
        "agentic": agentic_runs,
        "logic": logic_latest or None,
        "has_logic_transcripts": has_logic_transcripts,
        "vision": vision_latest,
        "speculative": speculative_latest,
        "voxel": voxel_latest,
        "voxels": voxels_list,
        "gpu_demos": gpu_demos_list,
        "latest_checks": latest_checks,
        "checks_pass": checks_pass,
        "checks_fail": checks_fail,
        "trend": trend,
    }

    # Full detail bundle for lazy loading on Target Dossier page
    compact_runs = []
    for r in reversed(runs):
        ident = {}
        for k, v in (r.get("identity") or {}).items():
            if not v:
                continue
            sv = str(v).strip()
            if k == "served_model" and len(sv) > 200:
                ident[k] = "(OpenAI /v1/models payload parsed in header)"
            else:
                ident[k] = sv[:240]
        compact_runs.append({
            "run": r.get("run"),
            "plan": r.get("plan"),
            "started": _fmt_date(_run_stamp(r)),
            "finished": _fmt_date(r.get("finished")),
            "status": r.get("status"),
            "model": r.get("model"),
            "source": r.get("source"),
            "identity": ident,
            "rulers": r.get("rulers") or {},
            "rounds": r.get("rounds") or {},
            "suite": r.get("suite") or {},
            "logic": r.get("logic") or {},
            "vision": r.get("vision") or None,
            "speculative": r.get("speculative") or None,
            "voxel": r.get("voxel") or None,
            "gpu_demos": r.get("gpu_demos") or None,
            "images": r.get("images") or None,
            "videos": r.get("videos") or None,
            "checks": r.get("checks") or {},
        })

    detail = {
        "target": target,
        "summary": summary,
        "ocr_trend": ocr_trend,
        "speech_trend": speech_trend,
        "runs": compact_runs,
    }
    return summary, detail


def _is_game_demo(dm: dict | None) -> bool:
    if not isinstance(dm, dict):
        return False
    if dm.get("kind") == "game":
        return True
    sid = str(dm.get("scene_id") or "")
    if sid == "torchlight-depths":
        return True
    spec = gpu_demo_check.SCENES.get(sid) if sid else None
    return bool(spec and spec.get("kind") == "game")


def _demo_mode_rendered(m: dict) -> bool:
    if m.get("rendered") is True:
        return True
    return m.get("rendered") is None and bool(m.get("hero_png"))


def _demo_mode_rank(m: dict) -> tuple[int, int, int, int, int, int, int, int]:
    """Rank a demo/voxel mode dict (higher is better), matching voxel._case_primary_rank."""
    rendered = _demo_mode_rendered(m)
    motion = float(m.get("min_orbit_delta") or 0.0)
    colors_raw = m.get("min_unique_colors")
    colors = int(colors_raw) if colors_raw is not None else 0
    return (
        1 if m.get("ok") else 0,
        1 if (rendered and m.get("repaired_clean") is True) else 0,
        1 if (rendered and motion >= 2.0 and colors >= 64) else 0,
        1 if (rendered and motion > 0.0 and colors >= 64) else 0,
        1 if (rendered and m.get("first_shot_rendered")) else 0,
        1 if rendered else 0,
        1 if m.get("hero_png") else 0,
        1 if m.get("html_file") else 0,
    )


def _select_best_demo_mode(rec: dict, *, require_html: bool = False) -> dict | None:
    """Pick the cleanest rendered mode from rec['modes'] (preferring direct on exact ties)."""
    modes = rec.get("modes") if isinstance(rec.get("modes"), dict) else {}
    if not modes:
        return None
    ordered: list[dict] = []
    for k in ("direct", "thinking"):
        if isinstance(modes.get(k), dict):
            ordered.append(modes[k])
    for k, v in modes.items():
        if k not in ("direct", "thinking") and isinstance(v, dict):
            ordered.append(v)
    if require_html:
        ordered = [m for m in ordered if m.get("html_file")]
    if not ordered:
        return None
    return max(
        enumerate(ordered),
        key=lambda im: (*_demo_mode_rank(im[1]), -im[0]),
    )[1]


def _apply_best_demo_mode(rec: dict) -> dict:
    """Normalize top-level hero/HTML display fields from the cleanest mode in rec['modes']."""
    best_m = _select_best_demo_mode(rec)
    if not best_m:
        return rec
    out = dict(rec)
    for fld in (
        "hero_png",
        "html_file",
        "turntable_png",
        "heatmap_png",
        "min_orbit_delta",
        "min_unique_colors",
        "game",
        "theme_score",
        "theme_total",
        "shader_errors",
    ):
        if best_m.get(fld) is not None:
            out[fld] = best_m[fld]
    return out


def _summarize_game_entry(target_obj: dict, dm: dict) -> dict:
    """Compact summary of a target's playable 3D game benchmark for model-level aggregation."""
    modes = dm.get("modes") if isinstance(dm.get("modes"), dict) else {}
    cand_modes: list[tuple[str, dict]] = []
    for k in ("thinking", "direct"):
        if isinstance(modes.get(k), dict):
            cand_modes.append((k, modes[k]))
    for k, v in modes.items():
        if k not in ("thinking", "direct") and isinstance(v, dict):
            cand_modes.append((k, v))

    best_m: dict | None = None
    best_key: tuple | None = None
    for idx, (_k, m) in enumerate(cand_modes):
        if not m.get("html_file"):
            continue
        g_m = m.get("game") if isinstance(m.get("game"), dict) else {}
        fps_v = float(g_m.get("approx_fps") or 0.0)
        rank = (*_demo_mode_rank(m), fps_v, -idx)
        if best_key is None or rank > best_key:
            best_key = rank
            best_m = m

    src = best_m or dm
    ginfo = src.get("game") if isinstance(src.get("game"), dict) else (dm.get("game") if isinstance(dm.get("game"), dict) else {})
    rendered = bool(
        (best_m and _demo_mode_rendered(best_m))
        or dm.get("rendered") is True
        or bool(src.get("hero_png") or dm.get("hero_png"))
    )
    return {
        "target": target_obj["target"],
        "model_name": target_obj.get("model_name") or target_obj["target"],
        "hw_short": target_obj.get("hw_short") or "",
        "hw_key": target_obj.get("hw_key") or "other",
        "scene_id": dm.get("scene_id"),
        "scene_title": dm.get("scene_title") or dm.get("scene_id"),
        "ok": bool(dm.get("ok") or (best_m and best_m.get("ok"))),
        "rendered": rendered,
        "html_file": src.get("html_file") or dm.get("html_file"),
        "hero_png": src.get("hero_png") or dm.get("hero_png"),
        "turntable_png": src.get("turntable_png") or dm.get("turntable_png"),
        "approx_fps": ginfo.get("approx_fps"),
        "hero_distance": ginfo.get("hero_distance"),
        "handover_ok": bool(ginfo.get("handover_ok")) if ginfo else False,
        "run": dm.get("run"),
        "date": dm.get("date"),
    }


def _build_models(targets: list[dict]) -> list[dict]:
    """Aggregate all measured targets into a model-level catalog with clean slugs and headline stats."""
    grouped: dict[str, list[dict]] = defaultdict(list)
    for t in targets:
        grouped[t["family"]].append(t)

    models: list[dict] = []
    used_slugs: set[str] = set()
    for fam, members in grouped.items():
        base_slug = _slugify(fam)
        slug = base_slug
        n_idx = 2
        while slug in used_slugs:
            slug = f"{base_slug}-{n_idx}"
            n_idx += 1
        used_slugs.add(slug)

        ordered = sorted(
            members,
            key=lambda x: (
                0 if not x.get("experimental") else 1,
                x.get("last_started") or x.get("last_date") or "",
                x.get("runs_count") or 0,
            ),
            reverse=False,
        )
        # Keep non-experimental first, newest-first inside each group
        non_exp = sorted(
            [x for x in members if not x.get("experimental")],
            key=lambda x: (x.get("last_started") or x.get("last_date") or "", x.get("runs_count") or 0, x["target"]),
            reverse=True,
        )
        exp_only = sorted(
            [x for x in members if x.get("experimental")],
            key=lambda x: (x.get("last_started") or x.get("last_date") or "", x.get("runs_count") or 0, x["target"]),
            reverse=True,
        )
        ordered = non_exp + exp_only
        primary = ordered[0]

        # Primary modality
        mods = [x["modality"] for x in ordered]
        if all(m == "video" for m in mods):
            modality = "video"
        elif all(m == "music" for m in mods):
            modality = "music"
        elif all(m == "speech" for m in mods):
            modality = "speech"
        elif all(m == "ocr" for m in mods):
            modality = "ocr"
        elif "llm" in mods:
            modality = "llm"
        else:
            modality = mods[0] if mods else "llm"

        # Hardware platforms and recognized GitHub recipes (deduplicated, order-preserving)
        hw_seen: set[str] = set()
        hw_list: list[dict] = []
        rec_seen: set[str] = set()
        recipes_list: list[dict] = []
        engines_seen: list[str] = []
        for x in ordered:
            hk = x.get("hw_key") or "other"
            if hk not in hw_seen:
                hw_seen.add(hk)
                hw_list.append({"hw_key": hk, "hw_short": x.get("hw_short") or hk})
            if x.get("recipe_url") and x["recipe_url"] not in rec_seen:
                rec_seen.add(x["recipe_url"])
                recipes_list.append({"url": x["recipe_url"], "repo": x.get("recipe_repo") or x["recipe_url"]})
            es = x.get("engine_short") or ""
            if es and es not in engines_seen:
                engines_seen.append(es)

        # Best headline 1-stream speed across variants
        best_speed = None
        for x in ordered:
            cand = None
            if modality == "music" and x.get("music") and x["music"].get("peak_rt"):
                cand = {
                    "value": round(float(x["music"]["peak_rt"]), 2),
                    "unit": "x RT",
                    "source": "music",
                    "target": x["target"],
                    "hw_short": x["hw_short"],
                    "hw_key": x["hw_key"],
                }
            elif modality == "speech" and x.get("speech") and x["speech"].get("peak_rt"):
                cand = {
                    "value": round(float(x["speech"]["peak_rt"]), 1),
                    "unit": "x RT",
                    "source": "speech",
                    "target": x["target"],
                    "hw_short": x["hw_short"],
                    "hw_key": x["hw_key"],
                }
            elif modality == "ocr" and x.get("ocr") and x["ocr"].get("decode_max"):
                cand = {
                    "value": round(float(x["ocr"]["decode_max"]), 1),
                    "unit": "tok/s",
                    "source": "ocr",
                    "target": x["target"],
                    "hw_short": x["hw_short"],
                    "hw_key": x["hw_key"],
                }
            elif modality == "video" and x.get("videos") and x["videos"].get("base_s"):
                cand = {
                    "value": round(float(x["videos"]["base_s"]), 2),
                    "unit": "s/clip",
                    "source": x["videos"].get("base_label") or "videos",
                    "target": x["target"],
                    "hw_short": x["hw_short"],
                    "hw_key": x["hw_key"],
                }
            elif modality == "image" and x.get("images") and (x["images"].get("base_s") or x["images"].get("euler_50_s")):
                im_s = x["images"].get("base_s") or x["images"].get("euler_50_s")
                cand = {
                    "value": round(float(im_s), 2),
                    "unit": "s/img",
                    "source": x["images"].get("base_label") or "images",
                    "target": x["target"],
                    "hw_short": x["hw_short"],
                    "hw_key": x["hw_key"],
                }
            else:
                c1 = (x.get("ruler") or {}).get("c1") or {}
                v_ruler = c1.get("code") or c1.get("avg") or c1.get("median_prompt")
                sp = x.get("speculative") or {}
                lg = x.get("logic") or {}
                lo_tps = (lg.get("off") or {}).get("avg_tps")
                lt_tps = (lg.get("thinking") or {}).get("avg_tps")
                v_logic = max((v for v in (lo_tps, lt_tps) if v is not None), default=None)
                if v_ruler is not None:
                    cand = {"value": round(float(v_ruler), 1), "unit": "tok/s", "source": "ruler", "target": x["target"], "hw_short": x["hw_short"], "hw_key": x["hw_key"]}
                elif sp.get("drafted_tps") is not None:
                    cand = {"value": round(float(sp["drafted_tps"]), 1), "unit": "tok/s", "source": "speculative", "target": x["target"], "hw_short": x["hw_short"], "hw_key": x["hw_key"]}
                elif v_logic is not None:
                    cand = {"value": round(float(v_logic), 1), "unit": "tok/s", "source": "logic", "target": x["target"], "hw_short": x["hw_short"], "hw_key": x["hw_key"]}
            if cand and (best_speed is None or cand["value"] > best_speed["value"]):
                best_speed = cand

        # Best aggregate speed
        best_peak_agg = None
        for x in ordered:
            cand = None
            if modality == "speech" and x.get("speech") and x["speech"].get("peak_conc_rt"):
                cand = {"value": round(float(x["speech"]["peak_conc_rt"]), 1), "unit": "x RT", "streams": 4, "target": x["target"], "hw_short": x["hw_short"]}
            elif modality == "ocr" and x.get("ocr") and x["ocr"].get("conc_max"):
                cand = {"value": round(float(x["ocr"]["conc_max"]), 1), "unit": "tok/s", "streams": 2, "target": x["target"], "hw_short": x["hw_short"]}
            elif (x.get("ruler") or {}).get("peak_agg") and (x["ruler"].get("peak_c") or 0) > 1:
                cand = {"value": round(float(x["ruler"]["peak_agg"]), 1), "unit": "tok/s", "streams": x["ruler"]["peak_c"], "target": x["target"], "hw_short": x["hw_short"]}
            if cand and (best_peak_agg is None or cand["value"] > best_peak_agg["value"]):
                best_peak_agg = cand

        # Best speculative decoding measurement (built-in check preferred, fallback to engine rounds)
        best_spec = None
        for x in ordered:
            sp = x.get("speculative") or {}
            if sp.get("speedup"):
                cand = {
                    "speedup": sp["speedup"],
                    "drafted_tps": sp.get("drafted_tps"),
                    "plain_tps": sp.get("plain_tps"),
                    "parity_passed": sp.get("parity_passed"),
                    "parity_total": sp.get("parity_total"),
                    "target": x["target"],
                    "hw_short": x["hw_short"],
                }
                if best_spec is None or (best_spec.get("speedup") or 0) < cand["speedup"]:
                    best_spec = cand
        if best_spec is None:
            for x in ordered:
                rc = x.get("rounds_c1") or {}
                if rc.get("tokens_a_round"):
                    cand = {
                        "tokens_a_round": rc["tokens_a_round"],
                        "accept_rate": rc.get("accept_rate"),
                        "target": x["target"],
                        "hw_short": x["hw_short"],
                    }
                    if best_spec is None or (best_spec.get("tokens_a_round") or 0) < cand["tokens_a_round"]:
                        best_spec = cand

        # Best 10-question logic gate result
        best_logic = None
        for x in ordered:
            lg = x.get("logic") or {}
            lo, lt = lg.get("off"), lg.get("thinking")
            if not lo and not lt:
                continue
            score_key = (
                (lt.get("pct") if lt else -1),
                (lo.get("pct") if lo else -1),
                x.get("last_started") or x.get("last_date") or "",
            )
            if best_logic is None or score_key > best_logic["_key"]:
                best_logic = {
                    "_key": score_key,
                    "off_right": lo.get("right") if lo else None,
                    "off_n": lo.get("n") if lo else None,
                    "off_tps": lo.get("avg_tps") if lo else None,
                    "think_right": lt.get("right") if lt else None,
                    "think_n": lt.get("n") if lt else None,
                    "think_tps": lt.get("avg_tps") if lt else None,
                    "target": x["target"],
                    "has_transcripts": bool(x.get("has_logic_transcripts")),
                }
        if best_logic:
            best_logic.pop("_key", None)

        # Best vision check
        best_vision = None
        for x in ordered:
            v = x.get("vision")
            if v and not v.get("skipped") and v.get("n"):
                if best_vision is None or best_vision.get("skipped") or (v["right"] / v["n"]) > (best_vision["right"] / best_vision["n"]):
                    best_vision = {"right": v["right"], "n": v["n"], "skipped": False, "target": x["target"]}
            elif x.get("suite_off") and x["suite_off"].get("vision") and x["suite_off"]["vision"].get("cases"):
                sv = x["suite_off"]["vision"]
                if best_vision is None or best_vision.get("skipped"):
                    best_vision = {"right": sv["passed"], "n": sv["cases"], "skipped": False, "target": x["target"]}
            elif v and v.get("skipped") and best_vision is None:
                best_vision = {"right": 0, "n": 0, "skipped": True, "reason": v.get("reason") or "text-only", "target": x["target"]}

        # Best composite quality suite score
        best_quality = None
        for x in ordered:
            if x.get("composite_quality") is not None:
                if best_quality is None or x["composite_quality"] > best_quality["composite"]:
                    best_quality = {"composite": x["composite_quality"], "composite_n": x.get("composite_n") or 0, "target": x["target"]}

        # Aggregated capabilities
        ctxs = [x["served"]["context_length"] for x in ordered if (x.get("served") or {}).get("context_length")]
        model_games: list[dict] = []
        shader_total = 0
        shader_passed = 0
        for x in ordered:
            for dm in x.get("gpu_demos") or []:
                if _is_game_demo(dm):
                    model_games.append(_summarize_game_entry(x, dm))
                else:
                    shader_total += 1
                    if dm.get("ok"):
                        shader_passed += 1
        caps = {
            "max_context": max(ctxs) if ctxs else None,
            "vision": any((x.get("served") or {}).get("vision") for x in ordered) or bool(best_vision and not best_vision.get("skipped")),
            "reasoning": any((x.get("served") or {}).get("reasoning") for x in ordered) or bool(best_logic),
            "tools": any((x.get("served") or {}).get("tools") or ((x.get("latest_checks") or {}).get("tools") or {}).get("ok") is True for x in ordered),
            "structures": any((x.get("served") or {}).get("structures") or ((x.get("latest_checks") or {}).get("structured") or {}).get("ok") is True for x in ordered),
            "speech": any((x.get("served") or {}).get("speech") for x in ordered) or modality == "speech",
            "torchlight": bool(model_games),
        }

        first_dates = [x["first_date"] for x in ordered if x.get("first_date")]
        last_dates = [x["last_date"] for x in ordered if x.get("last_date")]
        last_starteds = [x["last_started"] for x in ordered if x.get("last_started")]
        tagline = primary.get("description") or primary.get("model_name") or fam
        if len(tagline) > 180:
            tagline = tagline[:177].rstrip() + "..."

        models.append({
            "slug": slug,
            "name": fam,
            "tagline": tagline,
            "modality": modality,
            "primary_target": primary["target"],
            "targets": [x["target"] for x in ordered],
            "target_count": len(non_exp) or len(ordered),
            "total_targets": len(ordered),
            "runs_count": sum(x.get("runs_count") or 0 for x in ordered),
            "first_date": min(first_dates) if first_dates else "",
            "last_date": max(last_dates) if last_dates else "",
            "last_started": max(last_starteds) if last_starteds else "",
            "hardware": hw_list,
            "engines": engines_seen,
            "weights": weight_meta.summarize_model_weights(ordered),
            "recipes": recipes_list,
            "best_speed": best_speed,
            "best_peak_agg": best_peak_agg,
            "best_speculative": best_spec,
            "best_logic": best_logic,
            "best_vision": best_vision,
            "best_quality": best_quality,
            "games": model_games,
            "gpu_demos_summary": {"passed": shader_passed, "total": shader_total} if shader_total else None,
            "capabilities": caps,
        })

    models.sort(key=lambda m: (m["last_started"] or m["last_date"] or "", m["runs_count"], m["name"]), reverse=True)
    return models


def compile_data(root: Path = ROOT) -> tuple[dict, dict[str, dict]]:
    """Compile the complete summary payload and per-target detail payloads from the ledger."""
    ledger_dir = root / "stats"
    books = [
        b for b in (_read_json(p) for p in sorted(ledger_dir.glob("*.json")))
        if isinstance(b, dict) and b.get("runs")
    ]

    targets: list[dict] = []
    details: dict[str, dict] = {}
    activity_by_day: dict[str, Counter] = defaultdict(Counter)
    hw_counts: Counter = Counter()
    modality_counts: Counter = Counter()
    family_counts: Counter = Counter()
    total_runs = 0
    all_days = []
    recent_pool: list[dict] = []

    for book in books:
        s, d = _build_target(book, root)
        targets.append(s)
        details[s["target"]] = d
        total_runs += s["runs_count"]
        hw_counts[s["hw_key"]] += 1
        modality_counts[s["modality"]] += 1
        family_counts[s["family"]] += 1
        for r in book["runs"]:
            started_raw = _run_stamp(r)
            day = _day(started_raw)
            if day:
                activity_by_day[day][s["hw_key"]] += 1
                all_days.append(day)
            # Collect compact feed item for the Latest Benchmark Runs strip on Overview
            if not started_raw:
                continue
            r_cks = r.get("checks") or {}
            r_logic = {}
            for lname, lm in (r.get("logic") or {}).items():
                mk = "thinking" if "thinking" in (lm.get("mode") or lname) and "off" not in (lm.get("mode") or lname) else "off"
                tps = lm.get("avg_tps")
                if tps is None and lm.get("avg_tokens") and lm.get("avg_s"):
                    tps = round(lm["avg_tokens"] / lm["avg_s"], 1)
                r_logic[mk] = {"right": lm.get("right"), "n": lm.get("n"), "pct": lm.get("pct"), "avg_tps": tps}
            r_spec = None
            if r.get("speculative"):
                sm = r["speculative"]
                r_spec = {
                    "drafted_tps": sm.get("drafted_tps"),
                    "plain_tps": sm.get("plain_tps"),
                    "speedup": sm.get("speedup"),
                    "parity_passed": sm.get("parity_passed"),
                    "parity_total": sm.get("parity_total"),
                }
            r_vis = None
            if r.get("vision"):
                vm = r["vision"]
                r_vis = {"right": vm.get("right"), "n": vm.get("n"), "skipped": vm.get("skipped"), "avg_tps": vm.get("avg_tps")}
            _, r_cells = _pick_ruler(r)
            r_c1 = None
            if r_cells:
                rs = _summarize_ruler(r_cells)
                c1 = rs.get("c1") or {}
                r_c1 = c1.get("code") or c1.get("avg") or rs.get("peak_agg")
            r_prefill = None
            pf_pts = []
            for pk in ("prefill-off", "prefill-thinking", "prefill-245k", "prefill"):
                if pk in r_cks and r_cks[pk].get("summary"):
                    pf_pts.extend(_parse_prefill(r_cks[pk]["summary"]))
            if pf_pts:
                peak_pt = max(pf_pts, key=lambda x: x["tps"])
                max_pt = max(pf_pts, key=lambda x: x["tokens"])
                r_prefill = {
                    "peak_tps": peak_pt["tps"],
                    "max_tokens": max_pt["tokens"],
                    "max_seconds": max_pt["seconds"],
                }
            r_raw_demos = r.get("gpu_demos") if isinstance(r.get("gpu_demos"), list) else []
            r_games = [
                {
                    "scene_id": dm.get("scene_id"),
                    "scene_title": dm.get("scene_title") or dm.get("scene_id"),
                    "ok": bool(dm.get("ok")),
                    "rendered": bool(dm.get("rendered") if dm.get("rendered") is not None else dm.get("hero_png")),
                    "html_file": dm.get("html_file"),
                }
                for dm in r_raw_demos
                if _is_game_demo(dm)
            ] or None
            r_shaders = [dm for dm in r_raw_demos if not _is_game_demo(dm)]
            r_gpu_summary = (
                {"passed": sum(1 for dm in r_shaders if dm.get("ok")), "total": len(r_shaders)}
                if r_shaders
                else None
            )
            r_img_summary = None
            if isinstance(r.get("images"), dict) and r["images"].get("cases"):
                rc = r["images"]["cases"]
                r_img_summary = {
                    "passed": sum(1 for v in rc.values() if isinstance(v, dict) and v.get("status") == 200 and v.get("dims")),
                    "total": len(rc),
                    "gallery": sum(1 for v in rc.values() if isinstance(v, dict) and v.get("image_png")),
                }
            r_vid_summary = None
            if isinstance(r.get("videos"), dict) and r["videos"].get("cases"):
                rc = r["videos"]["cases"]
                r_vid_summary = {
                    "passed": sum(1 for v in rc.values() if isinstance(v, dict) and v.get("status") == 200 and v.get("nb_frames")),
                    "total": len(rc),
                    "gallery": sum(1 for v in rc.values() if isinstance(v, dict) and v.get("video_mp4")),
                }
            recent_pool.append({
                "target": s["target"],
                "model_name": s["model_name"],
                "family": s["family"],
                "family_slug": s["family_slug"],
                "recipe_url": s.get("recipe_url"),
                "recipe_repo": s.get("recipe_repo"),
                "hw_key": s["hw_key"],
                "hw_short": s["hw_short"],
                "weights": s.get("weights"),
                "run": r.get("run") or "",
                "plan": r.get("plan") or "run",
                "status": r.get("status") or "",
                "started": _fmt_date(started_raw),
                "started_raw": started_raw,
                "day": day,
                "has_logic_transcripts": s["has_logic_transcripts"] and bool(r_logic),
                "logic": r_logic or None,
                "speculative": r_spec,
                "vision": r_vis,
                "structured_ok": r_cks["structured"].get("ok") if "structured" in r_cks else None,
                "tools_ok": r_cks["tools"].get("ok") if "tools" in r_cks else None,
                "ruler_c1": r_c1,
                "prefill": r_prefill,
                "games": r_games,
                "gpu_demos_summary": r_gpu_summary,
                "images_summary": r_img_summary,
                "videos_summary": r_vid_summary,
                "suite_count": sum(len(sc) for sc in (r.get("suite") or {}).values()),
            })

    recent_pool.sort(key=lambda x: (x["started_raw"], x["target"], x["run"]), reverse=True)
    recent_runs = recent_pool[:30]
    seen_recent_targets: dict[str, dict] = {}
    latest_per_target: list[dict] = []
    for item in recent_pool:
        tid = item["target"]
        if tid not in seen_recent_targets:
            if len(latest_per_target) >= 30:
                continue
            merged = dict(item)
            seen_recent_targets[tid] = merged
            latest_per_target.append(merged)
        else:
            merged = seen_recent_targets[tid]
            for key in ("logic", "speculative", "vision", "structured_ok", "tools_ok", "ruler_c1", "prefill", "games", "gpu_demos_summary"):
                if merged.get(key) is None and item.get(key) is not None:
                    merged[key] = item[key]
            if not merged.get("has_logic_transcripts") and item.get("has_logic_transcripts"):
                merged["has_logic_transcripts"] = True
            if not merged.get("suite_count") and item.get("suite_count"):
                merged["suite_count"] = item["suite_count"]
    models = _build_models(targets)

    activity = [
        {"date": day, "total": sum(cnt.values()), "by_hw": dict(cnt)}
        for day, cnt in sorted(activity_by_day.items())
    ]

    # Headline records
    llm_with_c1 = [t for t in targets if t["ruler"] and t["ruler"].get("c1") and (t["ruler"]["c1"].get("code") or t["ruler"]["c1"].get("avg"))]
    peak_c1_t = max(llm_with_c1, key=lambda t: t["ruler"]["c1"].get("code") or t["ruler"]["c1"].get("avg") or 0, default=None)
    multi_stream_agg = [
        t for t in targets
        if t["ruler"] and t["ruler"].get("peak_agg") and (t["ruler"].get("peak_c") or 0) > 1
    ]
    peak_agg_t = max(
        multi_stream_agg or [t for t in targets if t["ruler"] and t["ruler"].get("peak_agg")],
        key=lambda t: t["ruler"]["peak_agg"],
        default=None,
    )
    peak_prefill_t = max(
        (t for t in targets if t["prefill_off"]),
        key=lambda t: max(p["tps"] for p in t["prefill_off"]),
        default=None,
    )
    peak_ocr_t = max((t for t in targets if t["ocr"] and t["ocr"].get("decode_max")), key=lambda t: t["ocr"]["decode_max"], default=None)
    peak_speech_t = max(
        (t for t in targets if t["speech"] and (t["speech"].get("peak_conc_rt") or t["speech"].get("peak_rt"))),
        key=lambda t: t["speech"].get("peak_conc_rt") or t["speech"].get("peak_rt") or 0,
        default=None,
    )
    peak_draft_t = max(
        (t for t in targets if t["rounds_c1"] and t["rounds_c1"].get("tokens_a_round")),
        key=lambda t: t["rounds_c1"]["tokens_a_round"],
        default=None,
    )

    # Filter curated quant groups to existing targets
    by_id = {t["target"]: t for t in targets}
    quant_groups = []
    for g in QUANT_GROUPS:
        members = [tid for tid in g["targets"] if tid in by_id]
        if len(members) >= 2:
            quant_groups.append({**g, "targets": members})

    # Notes & methodology from stats/notes.md
    notes_sections = _parse_notes(ledger_dir / "notes.md")

    # Export canonical 10-question logic battery metadata (single source of truth)
    logic_questions = [
        {
            "id": q["id"],
            "category": q["category"],
            "prompt": q["prompt"],
            "answer": q["answer"],
            "reason": q["reason"],
        }
        for q in logic_check.QUESTIONS
    ]
    vision_cases = [
        {
            "id": c["id"],
            "category": c["category"],
            "answer": c["answer"],
            "prompt": c["prompt"],
        }
        for c in vision_check.VISION_CASES
    ]
    voxel_scenes = {
        sid: {
            "id": s["id"],
            "title": s["title"],
            "kind": s.get("kind", "diorama"),
            "category": s.get("category"),
            "prompt": s["prompt"],
            "themes": list((s.get("themes") or {}).keys()),
        }
        for sid, s in voxel_check.SCENES.items()
    }
    gpu_demo_scenes = {
        sid: {
            "id": s["id"],
            "title": s["title"],
            "kind": s.get("kind", "demoscene"),
            "category": s.get("category"),
            "credit": s.get("credit"),
            "credit_label": s.get("credit_label"),
            "prompt": s["prompt"],
            "themes": list((s.get("themes") or {}).keys()),
        }
        for sid, s in gpu_demo_check.SCENES.items()
    }

    image_benchmarks = {
        bid: {
            "id": b["id"],
            "order": b["order"],
            "title": b["title"],
            "category": b["category"],
            "size": b["size"],
            "seed": b["seed"],
            "focus": b["focus"],
            "prompt": b["prompt"],
        }
        for bid, b in images_check.BENCHMARK_PROMPTS.items()
    }
    video_benchmarks = {
        bid: {
            "id": b["id"],
            "order": b["order"],
            "kind": b["kind"],
            "title": b["title"],
            "category": b["category"],
            "size": f"{b['width']}x{b['height']}",
            "width": b["width"],
            "height": b["height"],
            "frames": b["frames"],
            "fps": b["fps"],
            "seed": b["seed"],
            "focus": b["focus"],
            "prompt": b["prompt"],
        }
        for bid, b in videos_check.BENCHMARK_VIDEO_PROMPTS.items()
    }

    summary_payload = {
        "generated_utc": time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime()),
        "repo": "cantkow/recipe-harness",
        "repo_url": "https://github.com/cantkow",
        "meta": {
            "total_targets": len(targets),
            "total_runs": total_runs,
            "date_min": min(all_days) if all_days else "",
            "date_max": max(all_days) if all_days else "",
            "hw_counts": dict(hw_counts),
            "modality_counts": dict(modality_counts),
            "family_count": len(family_counts),
            "suite_order": list(CORE_SUITE_ORDER),
            "records": {
                "peak_c1": {
                    "value": round(peak_c1_t["ruler"]["c1"].get("code") or peak_c1_t["ruler"]["c1"].get("avg"), 1),
                    "target": peak_c1_t["target"],
                    "model": peak_c1_t["model_name"],
                    "hw": peak_c1_t["hw_short"],
                } if peak_c1_t else None,
                "peak_agg": {
                    "value": peak_agg_t["ruler"]["peak_agg"],
                    "streams": peak_agg_t["ruler"]["peak_c"],
                    "target": peak_agg_t["target"],
                    "model": peak_agg_t["model_name"],
                    "hw": peak_agg_t["hw_short"],
                } if peak_agg_t else None,
                "peak_prefill": {
                    "value": max(p["tps"] for p in peak_prefill_t["prefill_off"]),
                    "target": peak_prefill_t["target"],
                    "model": peak_prefill_t["model_name"],
                    "hw": peak_prefill_t["hw_short"],
                } if peak_prefill_t else None,
                "peak_ocr": {
                    "value": peak_ocr_t["ocr"]["decode_max"],
                    "target": peak_ocr_t["target"],
                    "model": peak_ocr_t["model_name"],
                    "hw": peak_ocr_t["hw_short"],
                } if peak_ocr_t else None,
                "peak_speech": {
                    "value": peak_speech_t["speech"].get("peak_conc_rt") or peak_speech_t["speech"].get("peak_rt"),
                    "single_rt": peak_speech_t["speech"].get("peak_rt"),
                    "target": peak_speech_t["target"],
                    "model": peak_speech_t["model_name"],
                    "hw": peak_speech_t["hw_short"],
                } if peak_speech_t else None,
                "peak_draft": {
                    "value": peak_draft_t["rounds_c1"]["tokens_a_round"],
                    "accept_rate": peak_draft_t["rounds_c1"].get("accept_rate"),
                    "target": peak_draft_t["target"],
                    "model": peak_draft_t["model_name"],
                    "hw": peak_draft_t["hw_short"],
                } if peak_draft_t else None,
            },
        },
        "activity": activity,
        "recent_runs": recent_runs,
        "latest_per_target": latest_per_target,
        "models": models,
        "quant_groups": quant_groups,
        "logic_questions": logic_questions,
        "vision_cases": vision_cases,
        "voxel_scenes": voxel_scenes,
        "gpu_demo_scenes": gpu_demo_scenes,
        "image_benchmarks": image_benchmarks,
        "video_benchmarks": video_benchmarks,
        "notes_sections": notes_sections,
        "targets": targets,
    }
    return summary_payload, details


def build(
    out_dir: Path,
    root: Path = ROOT,
    *,
    site_url: str | None = None,
    fetch_recipes: bool = True,
    include_mirror: bool = False,
    mirror_cache: Path | None = None,
    require_og: bool = False,
) -> Path:
    """Build the full static site into ``out_dir``."""
    global SITE_URL
    if site_url:
        SITE_URL = site_url.rstrip("/")
    else:
        SITE_URL = os.environ.get("RECIPE_HARNESS_SITE_URL", DEFAULT_SITE_URL).rstrip("/")

    out_dir = Path(out_dir)
    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    # Copy static frontend assets and stamp content-hash cache-busters into index.html
    hashes: dict[str, str] = {}
    for src in sorted(ASSETS.iterdir()):
        if src.is_file():
            raw = src.read_bytes()
            hashes[src.name] = hashlib.sha256(raw).hexdigest()[:8]
            shutil.copy2(src, out_dir / src.name)
    idx_path = out_dir / "index.html"
    if idx_path.is_file():
        html = idx_path.read_text()
        if SITE_URL != DEFAULT_SITE_URL:
            html = html.replace(DEFAULT_SITE_URL, SITE_URL)
        for asset in ("styles.css", "charts.js", "app.js"):
            if asset in hashes:
                html = html.replace(f'"{asset}"', f'"{asset}?v={hashes[asset]}"')
        idx_path.write_text(html)

    # Mark nojekyll for GitHub Pages compatibility and add Cloudflare _headers
    (out_dir / ".nojekyll").write_text("")
    (out_dir / "_headers").write_text(
        "/og/*\n"
        "  Cache-Control: public, max-age=86400\n"
        "/voxel/*\n"
        "  Cache-Control: public, max-age=3600\n"
        "/demos/*\n"
        "  Cache-Control: public, max-age=3600\n"
        "/images/*\n"
        "  Cache-Control: public, max-age=3600\n"
        "/videos/*\n"
        "  Cache-Control: public, max-age=3600\n"
        "/data/*\n"
        "  Cache-Control: public, max-age=120, must-revalidate\n"
        "/git/*\n"
        "  Cache-Control: public, max-age=300, must-revalidate\n"
        "  Access-Control-Allow-Origin: *\n"
        "/archives/*\n"
        "  Cache-Control: public, max-age=600, must-revalidate\n"
        "  Content-Type: application/gzip\n"
        "/raw/*\n"
        "  Cache-Control: public, max-age=300, must-revalidate\n"
        "  Access-Control-Allow-Origin: *\n"
        "/*\n"
        "  X-Content-Type-Options: nosniff\n"
        "  Referrer-Policy: strict-origin-when-cross-origin\n"
    )

    # Write compiled JSON bundles
    data_dir = out_dir / "data"
    targets_dir = data_dir / "targets"
    targets_dir.mkdir(parents=True, exist_ok=True)

    summary_payload, details = compile_data(root)

    cache_path = (
        Path(mirror_cache).expanduser()
        if mirror_cache is not None
        else (repo_mirror.default_cache_dir() if include_mirror else None)
    )

    # Collect published recipe catalog (README.md, recipe.toml, GitHub metadata, live benchmarks)
    recipe_entries, recipe_details = recipe_catalog.collect_recipes(
        summary_payload,
        root,
        fetch=fetch_recipes,
        mirror_cache=cache_path if include_mirror else None,
    )

    mirror_bundle: dict = {"recipes": {}, "core": {}, "summary": {"enabled": False}}
    if include_mirror and cache_path is not None:
        mirror_bundle = repo_mirror.build_site_mirrors(
            out_dir,
            [r["slug"] for r in recipe_entries],
            SITE_URL,
            root=root,
            cache_dir=cache_path,
        )
        m_recipes = mirror_bundle.get("recipes") or {}
        for entry in recipe_entries:
            slug = entry["slug"]
            minfo = m_recipes.get(slug.lower())
            if not minfo:
                continue
            rdet = recipe_details.get(slug) or {}
            uses_tf = (
                "bobclawblaw/tensorfold" in (rdet.get("recipe_toml_raw") or "").lower()
                or "bobclawblaw/tensorfold" in (rdet.get("readme_md") or "").lower()
            )
            m_fields = {
                "mirrored": True,
                "branch": minfo["branch"] or entry.get("branch") or "main",
                "head_sha": minfo["head_sha"],
                "head_date": minfo["head_date"],
                "mirror_git_url": minfo["git_url"],
                "mirror_clone_cmd": minfo["git_clone_cmd"],
                "archive_url": minfo["archive_url"],
                "archive_rel": minfo["archive_rel"],
                "archive_bytes": minfo["archive_bytes"],
                "archive_kind": minfo["archive_kind"],
                "raw_base": minfo["raw_base"],
                "files_count": minfo["files_count"],
                "tree_bytes": minfo["tree_bytes"],
                "uses_tensorfold_github": uses_tf,
            }
            entry.update(m_fields)
            if slug in recipe_details:
                recipe_details[slug].update(m_fields)
                recipe_details[slug]["files"] = minfo["files"]
                recipe_details[slug]["mirror_quickstart"] = recipe_catalog.build_mirror_quickstart(
                    recipe_details[slug].get("quickstart") or entry.get("clone_cmd") or "",
                    entry.get("owner") or recipes.DEFAULT_OWNER,
                    slug,
                    SITE_URL,
                    uses_tensorfold=uses_tf,
                )

    summary_payload["recipes"] = recipe_entries
    summary_payload["site_url"] = SITE_URL
    summary_payload["mirror"] = mirror_bundle.get("summary") or {"enabled": False}
    if isinstance(summary_payload.get("overview"), dict):
        summary_payload["overview"]["recipes_count"] = len(recipe_entries)

    # Write compact route resolution map used by worker.js for case-insensitive GitHub-mirror shortcuts
    mirror_routes = {
        "owner": recipes.DEFAULT_OWNER,
        "recipes": {r["slug"].lower(): r["slug"] for r in recipe_entries},
        "git": {
            **{k: v["slug"] for k, v in (mirror_bundle.get("recipes") or {}).items()},
            **{k.lower(): k for k in (mirror_bundle.get("core") or {}).keys()},
        },
    }
    (data_dir / "mirror-routes.json").write_text(json.dumps(mirror_routes, separators=(",", ":")))

    recipes_dir = data_dir / "recipes"
    recipes_dir.mkdir(parents=True, exist_ok=True)
    (data_dir / "recipes.json").write_text(json.dumps(recipe_entries, separators=(",", ":")))
    for slug, rdet in recipe_details.items():
        (recipes_dir / f"{slug}.json").write_text(json.dumps(rdet, separators=(",", ":")))

    (data_dir / "summary.json").write_text(json.dumps(summary_payload, separators=(",", ":")))
    for tid, detail in details.items():
        (targets_dir / f"{tid}.json").write_text(json.dumps(detail, separators=(",", ":")))

    # Bundle lazy-loaded logic before/after transcripts (full answers + reasoning_content)
    logic_src_dir = root / "stats" / "logic"
    if logic_src_dir.is_dir():
        logic_out_dir = data_dir / "logic"
        logic_out_dir.mkdir(parents=True, exist_ok=True)
        for p in sorted(logic_src_dir.glob("*.json")):
            obj = _read_json(p)
            if isinstance(obj, dict):
                (logic_out_dir / p.name).write_text(json.dumps(obj, separators=(",", ":")))

    # Copy committed 3D voxel diorama/demoscene screenshots, sheets, and live interactive HTML scenes
    voxel_out_dir: Path | None = None
    voxel_src_dir = root / "stats" / "voxel"
    if voxel_src_dir.is_dir():
        voxel_out_dir = out_dir / "voxel"
        shutil.copytree(voxel_src_dir, voxel_out_dir, dirs_exist_ok=True)

    # Copy committed non-voxel GPU shader/simulation demo screenshots, storyboards, and live HTML demos
    demos_out_dir: Path | None = None
    demos_src_dir = root / "stats" / "demos"
    if demos_src_dir.is_dir():
        demos_out_dir = out_dir / "demos"
        shutil.copytree(demos_src_dir, demos_out_dir, dirs_exist_ok=True)

    # Copy committed default benchmark test images & WebP thumbnails for image generation models
    images_out_dir: Path | None = None
    images_src_dir = root / "stats" / "images"
    if images_src_dir.is_dir():
        images_out_dir = out_dir / "images"
        shutil.copytree(images_src_dir, images_out_dir, dirs_exist_ok=True)

    # Copy committed qualification & demo MP4 videos and poster frames for audio-video models
    videos_out_dir: Path | None = None
    videos_src_dir = root / "stats" / "videos"
    if videos_src_dir.is_dir():
        videos_out_dir = out_dir / "videos"
        shutil.copytree(videos_src_dir, videos_out_dir, dirs_exist_ok=True)

    # Generate 1200x630 Open Graph / Twitter Card social graphics for every page before stamping HTML
    og_manifest = og_cards.generate_all(
        out_dir,
        summary_payload,
        details=details,
        recipe_details=recipe_details,
        raw_root=(out_dir / "raw") if (out_dir / "raw").is_dir() else None,
        voxel_dir=voxel_out_dir,
        demos_dir=demos_out_dir,
        images_dir=images_out_dir,
        videos_dir=videos_out_dir,
        require_og=require_og,
    )
    if og_manifest:
        (out_dir / "og" / "manifest.json").write_text(
            json.dumps({"count": len(og_manifest), "files": og_manifest}, separators=(",", ":"))
        )

    # Stamp generating-model badges and per-scene Open Graph / Twitter Card metadata into standalone HTML demos
    if voxel_out_dir is not None:
        _stamp_voxel_html_badges(voxel_out_dir, summary_payload, og_manifest=og_manifest, collection="voxels")
    if demos_out_dir is not None:
        _stamp_voxel_html_badges(demos_out_dir, summary_payload, og_manifest=og_manifest, collection="gpu_demos")

    home_og = _og_image_url("og/home.png", og_manifest)
    if idx_path.is_file():
        html = idx_path.read_text()
        if home_og:
            html = html.replace("__OG_IMAGE_URL__", html_lib.escape(home_og, quote=True))
        else:
            html = "\n".join(line for line in html.splitlines() if "__OG_IMAGE_URL__" not in line) + "\n"
        html = html.replace('href="#/overview"', 'href="./"')
        html = re.sub(r'href="#/([a-z0-9_-]+)"', lambda m: f'href="{m.group(1)}/"', html)
        html = html.replace(
            '<link rel="canonical"',
            '<script>window.__SITE_ROOT__=new URL("./",location.href).pathname;</script>\n  <link rel="canonical"',
            1,
        )
        idx_path.write_text(html)

    # Generate clean, shareable static HTML permalinks (HTTP 200 with per-page Open Graph metadata)
    _build_permalinks(out_dir, summary_payload, details, og_manifest)

    if require_og:
        cov = verify_og_coverage(out_dir, site_url=SITE_URL)
        if not cov["ok"]:
            missing = cov["missing_meta"][:8]
            broken = cov["broken_images"][:8]
            raise RuntimeError(
                f"OG social card verification failed: {len(cov['missing_meta'])} page(s) missing OG meta "
                f"({missing}), {len(cov['broken_images'])} broken image reference(s) ({broken})"
            )

    return out_dir


def _og_image_url(rel: str | None, manifest: dict[str, str] | None) -> str | None:
    if not manifest:
        return None
    picked = rel if rel and rel in manifest else ("og/home.png" if "og/home.png" in manifest else None)
    if not picked:
        return None
    sha = manifest[picked]
    return f"{SITE_URL}/{picked}?v={sha}"


def _clean_parts(parts: tuple[str, ...]) -> tuple[str, ...] | None:
    out: list[str] = []
    for seg in parts:
        for sub in str(seg).strip("/").split("/"):
            if not sub or sub in (".", ".."):
                return None
            out.append(sub)
    return tuple(out) if out else None


@functools.lru_cache(maxsize=1)
def _spa_template() -> str:
    return (ASSETS / "index.html").read_text()


def _render_spa_shell(
    base_html: str,
    *,
    prefix: str,
    title: str,
    description: str,
    canonical: str,
    site_name: str,
    og_image_url: str | None,
    initial_route: str | None = None,
) -> str:
    """Render the full SPA shell with page-specific Open Graph metadata and clean path URLs."""
    t_esc = html_lib.escape(f"{title} | {site_name}", quote=True)
    sn_esc = html_lib.escape(site_name, quote=True)
    og_t = html_lib.escape(title, quote=True)
    d_esc = html_lib.escape(description, quote=True)
    c_esc = html_lib.escape(canonical, quote=True)
    card_type = "summary_large_image" if og_image_url else "summary"
    img_tags = ""
    if og_image_url:
        img_esc = html_lib.escape(og_image_url, quote=True)
        img_tags = (
            f'  <meta property="og:image" content="{img_esc}">\n'
            '  <meta property="og:image:width" content="1200">\n'
            '  <meta property="og:image:height" content="630">\n'
            '  <meta property="og:image:type" content="image/png">\n'
            f'  <meta property="og:image:alt" content="{og_t}">\n'
            f'  <meta name="twitter:image" content="{img_esc}">\n'
            f'  <meta name="twitter:image:alt" content="{og_t}">\n'
        )
    boot_script = (
        f'  <script>window.__SITE_ROOT__=new URL({json.dumps(prefix or "./")},location.href).pathname;'
        + (f'window.__INITIAL_ROUTE__={json.dumps(initial_route)};' if initial_route else "")
        + "</script>\n"
    )
    head_meta = (
        f"  <title>{t_esc}</title>\n"
        f'  <meta name="description" content="{d_esc}">\n'
        f'  <meta property="og:site_name" content="{sn_esc}">\n'
        f'  <meta property="og:title" content="{og_t}">\n'
        f'  <meta property="og:description" content="{d_esc}">\n'
        '  <meta property="og:type" content="website">\n'
        f'  <meta property="og:url" content="{c_esc}">\n'
        f'  <meta name="twitter:card" content="{card_type}">\n'
        f'  <meta name="twitter:title" content="{og_t}">\n'
        f'  <meta name="twitter:description" content="{d_esc}">\n'
        f"{img_tags}"
        f'  <link rel="canonical" href="{c_esc}">\n'
        f"{boot_script}"
    )

    out_html = re.sub(
        r'  <title>.*?</title>.*?  <link rel="canonical"[^>]*>\n?',
        lambda _: head_meta,
        base_html,
        count=1,
        flags=re.DOTALL,
    )
    if prefix:
        out_html = out_html.replace('href="styles.css"', f'href="{prefix}styles.css"')
        out_html = out_html.replace('src="charts.js"', f'src="{prefix}charts.js"')
        out_html = out_html.replace('src="app.js"', f'src="{prefix}app.js"')
        out_html = out_html.replace('href="data/summary.json"', f'href="{prefix}data/summary.json"')
        out_html = out_html.replace('href="raw/recipe-harness/STATS.md"', f'href="{prefix}raw/recipe-harness/STATS.md"')
        out_html = out_html.replace('href="raw/recipe-harness/STATS.pdf"', f'href="{prefix}raw/recipe-harness/STATS.pdf"')
    out_html = out_html.replace('href="#/overview"', f'href="{prefix or "./"}"')
    out_html = re.sub(
        r'href="#/([a-z0-9_-]+)"',
        lambda m: f'href="{prefix}{m.group(1)}/"',
        out_html,
    )
    return out_html


def _write_permalink_stub(
    out_dir: Path,
    rel_parts: tuple[str, ...],
    spa_hash: str,
    title: str,
    description: str,
    og_image_url: str | None = None,
    site_name: str = "recipe-harness",
) -> bool:
    clean = _clean_parts(rel_parts)
    if not clean:
        return False
    stub_dir = out_dir.joinpath(*clean)
    stub_dir.mkdir(parents=True, exist_ok=True)
    prefix = "../" * len(clean)
    canonical = f"{SITE_URL}/{'/'.join(clean)}/"
    page_html = _render_spa_shell(
        _spa_template(),
        prefix=prefix,
        title=title,
        description=description,
        canonical=canonical,
        site_name=site_name,
        og_image_url=og_image_url,
        initial_route=spa_hash.lstrip("/"),
    )
    (stub_dir / "index.html").write_text(page_html)
    return True


def _inject_scene_og_meta(
    html_text: str,
    *,
    title: str,
    description: str,
    canonical: str,
    og_image_url: str | None,
) -> str:
    """Inject (idempotently) Open Graph and Twitter Card tags into a standalone WebGL scene HTML page."""
    cleaned = re.sub(
        r"\s*<!-- rh-og-meta-start -->.*?<!-- rh-og-meta-end -->\s*",
        "\n",
        html_text,
        flags=re.DOTALL,
    )
    t_esc = html_lib.escape(title, quote=True)
    d_esc = html_lib.escape(description, quote=True)
    c_esc = html_lib.escape(canonical, quote=True)
    card_type = "summary_large_image" if og_image_url else "summary"
    img_tags = ""
    if og_image_url:
        img_esc = html_lib.escape(og_image_url, quote=True)
        img_tags = (
            f'  <meta property="og:image" content="{img_esc}">\n'
            '  <meta property="og:image:width" content="1200">\n'
            '  <meta property="og:image:height" content="630">\n'
            '  <meta property="og:image:type" content="image/png">\n'
            f'  <meta property="og:image:alt" content="{t_esc}">\n'
            f'  <meta name="twitter:image" content="{img_esc}">\n'
            f'  <meta name="twitter:image:alt" content="{t_esc}">\n'
        )
    block = (
        "\n  <!-- rh-og-meta-start -->\n"
        f'  <meta name="description" content="{d_esc}">\n'
        '  <meta property="og:site_name" content="recipes.c21r.com">\n'
        f'  <meta property="og:title" content="{t_esc}">\n'
        f'  <meta property="og:description" content="{d_esc}">\n'
        '  <meta property="og:type" content="website">\n'
        f'  <meta property="og:url" content="{c_esc}">\n'
        f'  <meta name="twitter:card" content="{card_type}">\n'
        f'  <meta name="twitter:title" content="{t_esc}">\n'
        f'  <meta name="twitter:description" content="{d_esc}">\n'
        f"{img_tags}"
        f'  <link rel="canonical" href="{c_esc}">\n'
        "  <!-- rh-og-meta-end -->\n"
    )
    head_close = re.search(r"</head>", cleaned, flags=re.IGNORECASE)
    if head_close:
        return cleaned[: head_close.start()] + block + cleaned[head_close.start() :]
    head_open = re.search(r"<head[^>]*>", cleaned, flags=re.IGNORECASE)
    if head_open:
        return cleaned[: head_open.end()] + block + cleaned[head_open.end() :]
    return block + cleaned


def _stamp_voxel_html_badges(
    voxel_out_dir: Path,
    summary_payload: dict,
    *,
    og_manifest: dict[str, str] | None = None,
    collection: str = "voxels",
) -> None:
    """Inject (or refresh idempotently) a visible on-screen generating-model badge and OG tags into every published HTML demo."""
    targets = summary_payload.get("targets") or []
    by_target: dict[str, dict] = {
        str(t.get("target") or ""): t for t in targets if isinstance(t, dict) and t.get("target")
    }
    scenes = (
        summary_payload.get("gpu_demo_scenes")
        if collection == "gpu_demos"
        else summary_payload.get("voxel_scenes")
    ) or {}
    url_prefix = "demos" if collection == "gpu_demos" else "voxel"
    kind_label = "Real-Time WebGL2 GPU Shader Demo" if collection == "gpu_demos" else "Interactive 3D Voxel Benchmark"
    for target_dir in sorted(voxel_out_dir.iterdir()):
        if not target_dir.is_dir():
            continue
        target_name = target_dir.name
        t = by_target.get(target_name) or {}
        model_label = str(t.get("model_name") or t.get("served_model") or target_name)
        hw_label = str(t.get("hw_short") or t.get("hardware") or "")
        eng_label = str(t.get("engine_short") or "")
        hw_sub = " · ".join(p for p in (hw_label, eng_label) if p and p != model_label)
        target_href = f"/target/{target_name}/"

        file_meta: dict[str, tuple[str, str, bool, str]] = {}
        items = list(t.get(collection) or [])
        if collection == "voxels" and isinstance(t.get("voxel"), dict):
            items.append(t["voxel"])
        for vx in items:
            if not isinstance(vx, dict):
                continue
            stitle = str(vx.get("scene_title") or vx.get("scene_id") or "")
            is_gm = bool(collection == "gpu_demos" and _is_game_demo(vx))
            cred_lbl = str(vx.get("credit_label") or "")
            modes = vx.get("modes") if isinstance(vx.get("modes"), dict) else {}
            for mkey, mobj in modes.items():
                if isinstance(mobj, dict) and mobj.get("html_file"):
                    mlabel = str(
                        mobj.get("label")
                        or ("Thinking On" if mkey == "thinking" else "Thinking Off" if mkey == "direct" else mkey)
                    )
                    file_meta[Path(str(mobj["html_file"])).name] = (stitle, mlabel, is_gm, cred_lbl)
            if vx.get("html_file"):
                raw_mode = str(vx.get("mode") or "")
                mlabel = (
                    "Thinking On" if raw_mode == "thinking"
                    else "Thinking Off" if raw_mode == "direct"
                    else ("Reference" if raw_mode == "reference" else ("" if raw_mode in ("", "both") else raw_mode))
                )
                file_meta.setdefault(Path(str(vx["html_file"])).name, (stitle, mlabel, is_gm, cred_lbl))

        for html_file in sorted(target_dir.glob("*.scene.html")):
            raw = html_file.read_text(encoding="utf-8", errors="replace")
            fname = html_file.name
            raw_stem = fname[: -len(".scene.html")]
            scene_title, mode_label, is_gm, cred_lbl = file_meta.get(fname, ("", "", False, ""))
            base_stem = raw_stem
            for suf, lbl in ((".thinking", "Thinking On"), (".direct", "Thinking Off")):
                if base_stem.endswith(suf):
                    base_stem = base_stem[: -len(suf)]
                    if not mode_label:
                        mode_label = lbl
                    break
            spec = scenes.get(base_stem) if isinstance(scenes, dict) else None
            if not scene_title:
                scene_title = str((spec or {}).get("title") or base_stem.replace("-", " ").title())
            if not is_gm and collection == "gpu_demos":
                is_gm = bool((spec or {}).get("kind") == "game" or base_stem == "torchlight-depths")
            if not cred_lbl and isinstance(spec, dict):
                cred_lbl = str(spec.get("credit_label") or "")
            if not mode_label:
                if ".thinking." in fname:
                    mode_label = "Thinking On"
                elif ".direct." in fname:
                    mode_label = "Thinking Off"

            stamped = voxel_check.stamp_model_badge(
                raw,
                model_label=model_label,
                mode_label=mode_label or None,
                scene_title=scene_title,
                hardware=hw_sub or None,
                target_href=target_href,
            )

            full_title = f"{scene_title} - {model_label}" + (f" ({mode_label})" if mode_label else "")
            title_match = re.search(r"<title>(.*?)</title>", stamped, flags=re.IGNORECASE | re.DOTALL)
            if title_match and model_label.lower() not in title_match.group(1).lower():
                stamped = stamped[: title_match.start()] + f"<title>{html_lib.escape(full_title)}</title>" + stamped[title_match.end() :]

            scene_og_rel = f"og/scene/{url_prefix}/{target_name}/{raw_stem}.png"
            scene_og_url = _og_image_url(
                scene_og_rel if og_manifest and scene_og_rel in og_manifest else f"og/target/{target_name}.png",
                og_manifest,
            )
            file_kind_label = "Self-Playing 3D Isometric Game Benchmark" if is_gm else kind_label
            desc_parts = [f"{file_kind_label}: {scene_title} generated by {model_label}"]
            if mode_label:
                desc_parts.append(f"({mode_label})")
            if hw_label:
                desc_parts.append(f"on {hw_label}")
            if cred_lbl:
                desc_parts.append(f"(prompt credit: {cred_lbl})")
            stamped = _inject_scene_og_meta(
                stamped,
                title=full_title,
                description=" ".join(desc_parts) + ".",
                canonical=f"{SITE_URL}/{url_prefix}/{target_name}/{fname}",
                og_image_url=scene_og_url,
            )
            html_file.write_text(stamped, encoding="utf-8")


def verify_og_coverage(out_dir: Path, site_url: str | None = None) -> dict:
    """Verify that every generated HTML page (excluding 404.html and raw/ mirrors) has valid OG/Twitter tags and PNGs."""
    out_dir = Path(out_dir)
    base = (site_url or SITE_URL).rstrip("/")
    missing_meta: list[str] = []
    broken_images: list[str] = []
    unique_images: set[str] = set()
    checked_paths: dict[str, bool] = {}
    html_checked = 0

    og_img_re = re.compile(r'<meta\s+property="og:image"\s+content="([^"]+)"', re.IGNORECASE)
    tw_img_re = re.compile(r'<meta\s+name="twitter:image"\s+content="([^"]+)"', re.IGNORECASE)
    tw_card_re = re.compile(r'<meta\s+name="twitter:card"\s+content="([^"]+)"', re.IGNORECASE)

    for html_path in sorted(out_dir.rglob("*.html")):
        rel = html_path.relative_to(out_dir).as_posix()
        if rel == "404.html" or rel.startswith("raw/"):
            continue
        html_checked += 1
        text = html_path.read_text(encoding="utf-8", errors="replace")
        m_og = og_img_re.search(text)
        m_tw = tw_img_re.search(text)
        m_card = tw_card_re.search(text)
        if not m_og or not m_tw or not m_card or m_card.group(1).lower() != "summary_large_image":
            missing_meta.append(rel)
            continue
        img_url = html_lib.unescape(m_og.group(1)).split("?", 1)[0]
        if img_url.startswith(base + "/"):
            img_rel = img_url[len(base) + 1 :]
        elif img_url.startswith("/"):
            img_rel = img_url.lstrip("/")
        else:
            img_rel = img_url
        unique_images.add(img_rel)
        ok_png = checked_paths.get(img_rel)
        if ok_png is None:
            fp = out_dir / img_rel
            ok_png = False
            if fp.is_file() and fp.stat().st_size > 100:
                with fp.open("rb") as fh:
                    ok_png = fh.read(8) == b"\x89PNG\r\n\x1a\n"
            checked_paths[img_rel] = ok_png
        if not ok_png:
            broken_images.append(f"{rel} -> {img_rel}")

    return {
        "ok": html_checked > 0 and not missing_meta and not broken_images,
        "html_checked": html_checked,
        "unique_images": len(unique_images),
        "missing_meta": missing_meta,
        "broken_images": broken_images,
    }


def _build_permalinks(
    out_dir: Path,
    summary_payload: dict,
    details: dict[str, dict],
    og_manifest: dict[str, str] | None = None,
) -> int:
    """Create static redirect stubs for every view, logic question, target, showdown, and benchmark run."""
    count = 0

    def _img(rel: str | None) -> str | None:
        return _og_image_url(rel, og_manifest)

    top_views = [
        ("overview", "Overview", "Measured local inference across every recipe and machine.", "og/home.png"),
        ("recipes", "Published Recipes", "Turnkey serving recipes with full READMEs, pinned recipe.toml configs, quickstart commands, and live verified benchmarks.", "og/recipes.png"),
        ("models", "All Tested Models", "Directory of every model tested by recipe-harness with links to per-model details, hardware configs, and GitHub recipes.", "og/models.png"),
        ("logic", "10-Question Logic Assessment", "Default initial quality benchmark: 10 orthogonal logic questions tested with Thinking Off and Thinking On, plus side-by-side Chain-of-Thought traces.", "og/logic.png"),
        ("leaderboard", "Master Leaderboard", "Every model and hardware target tracked in the recipe-harness ledger.", "og/leaderboard.png"),
        ("charts", "Charts Studio", "Concurrency scaling, cold prefill curves, speculative drafting efficiency, and quality heatmaps.", "og/charts.png"),
        ("quant", "Quantization & Drafting Showdowns", "Controlled precision, speculative drafting, and cross-hardware comparisons.", "og/quant.png"),
        ("modalities", "Specialized Modalities Hub", "Image generation, speech synthesis & audio editing, multi-GPU document OCR, and 262k-token agentic tool sessions.", "og/modalities.png"),
        ("compare", "Side-by-Side Target Comparator", "Compare up to 4 targets across decode throughput, prefill, speculative rounds, and quality suites.", "og/compare.png"),
        ("notes", "Methodology & Field Notes", "How recipe-harness measures models reproducibly, grader notes, and off-harness records.", "og/notes.png"),
    ]
    for slug, title, desc, img_rel in top_views:
        sn = "recipes.c21r.com" if slug == "recipes" else "recipe-harness"
        if _write_permalink_stub(out_dir, (slug,), slug, title, desc, _img(img_rel), site_name=sn):
            count += 1

    # Individual recipe permalinks (/recipe/<slug>/, /BobClawblaw/<slug>/, and /<slug>/)
    reserved_top = {
        "overview", "recipes", "recipe", "models", "logic", "leaderboard", "charts",
        "quant", "modalities", "compare", "notes", "target", "data", "og", "git",
        "raw", "archives", "voxel", "demos", "images", "videos", "bobclawblaw", "cantkow", "tensorfold", "recipe-harness",
    }
    if _write_permalink_stub(
        out_dir,
        ("cantkow",),
        "recipes",
        "cantkow Recipes Mirror",
        "Mirrored GitHub recipe repositories, full source trees, downloadable archives, and working git clones on recipes.c21r.com.",
        _img("og/recipes.png"),
        site_name="recipes.c21r.com",
    ):
        count += 1
    if _write_permalink_stub(
        out_dir,
        ("cantkow", "TensorFold"),
        "recipes?mirror=tensorfold",
        "TensorFold Git Mirror",
        "Cloudflare static git mirror for cantkow/TensorFold (all branches and commits).",
        _img("og/tensorfold.png"),
    ):
        count += 1
    if _write_permalink_stub(
        out_dir,
        ("TensorFold",),
        "recipes?mirror=tensorfold",
        "TensorFold Git Mirror",
        "Cloudflare static git mirror for cantkow/TensorFold (all branches and commits).",
        _img("og/tensorfold.png"),
    ):
        count += 1
    if _write_permalink_stub(
        out_dir,
        ("cantkow", "recipe-harness"),
        "overview",
        "recipe-harness Telemetry",
        "Served model telemetry dashboard and 10-question logic ledger on recipes.c21r.com.",
        _img("og/home.png"),
    ):
        count += 1

    for rec in summary_payload.get("recipes") or []:
        rslug = rec.get("slug")
        if not rslug:
            continue
        rtitle = rec.get("title") or rslug
        rbits = [rec.get("description") or f"Serving recipe {rec.get('repo', rslug)}."]
        if rec.get("hardware"):
            rbits.append("Hardware: " + ", ".join(rec["hardware"]) + ".")
        bs = rec.get("best_speed")
        if bs:
            rbits.append(f"Measured: {bs['value']} {bs['unit']}.")
        rdesc = " ".join(rbits)[:280]
        pt = rec.get("primary_target")
        r_img = _img(f"og/recipe/{rslug}.png") if f"og/recipe/{rslug}.png" in (og_manifest or {}) else (_img(f"og/target/{pt}.png") if pt else _img("og/recipes.png"))
        if _write_permalink_stub(out_dir, ("recipe", rslug), f"recipe/{rslug}", f"{rtitle}", rdesc, r_img, site_name="recipes.c21r.com"):
            count += 1
        if _write_permalink_stub(out_dir, ("cantkow", rslug), f"recipe/{rslug}", f"{rtitle}", rdesc, r_img, site_name="recipes.c21r.com"):
            count += 1
        if rslug.lower() not in reserved_top:
            if _write_permalink_stub(out_dir, (rslug,), f"recipe/{rslug}", f"{rtitle}", rdesc, r_img, site_name="recipes.c21r.com"):
                count += 1
        for doc in rec.get("docs") or []:
            dslug = doc.get("slug")
            if not dslug:
                continue
            dtitle = f"{doc.get('title') or dslug} | {rtitle}"
            dsum = (doc.get("summary") or f"{doc.get('title') or dslug} for {rtitle}.").strip()
            dentries = int(doc.get("entries") or 0)
            if dentries:
                ddesc = f"{dentries} entries. {dsum}"[:280]
            else:
                ddesc = dsum[:280]
            doc_og_rel = f"og/recipe/{rslug}/{dslug}.png"
            doc_img = _img(doc_og_rel) if doc_og_rel in (og_manifest or {}) else r_img
            if _write_permalink_stub(out_dir, ("recipe", rslug, dslug), f"recipe/{rslug}/{dslug}", dtitle, ddesc, doc_img, site_name="recipes.c21r.com"):
                count += 1
            if _write_permalink_stub(out_dir, ("cantkow", rslug, dslug), f"recipe/{rslug}/{dslug}", dtitle, ddesc, doc_img, site_name="recipes.c21r.com"):
                count += 1
            if rslug.lower() not in reserved_top:
                if _write_permalink_stub(out_dir, (rslug, dslug), f"recipe/{rslug}/{dslug}", dtitle, ddesc, doc_img, site_name="recipes.c21r.com"):
                    count += 1

    for sec, title, desc in (
        ("demos", "Real-Time GPU Shaders & Graphics Benchmarks", "Five single-file WebGL2 GPU benchmarks (relativistic black hole lensing, infinite SDF fractal cathedral, 100K GPGPU curl-noise particles, liquid chrome and prismatic dispersion glass, and GPU Navier-Stokes fluid cymatics) audited in headless Chrome WebGL2."),
        ("games", "Torchlight Depths: Self-Playing 3D Isometric Game Benchmark", "Self-playing Three.js 3D isometric dungeon action game benchmark (prompt credit: @loktar00) audited live in headless Chrome for real-time FPS, attract-mode hero AI, window.__game API, first-input player handover, and zero console errors."),
        ("voxel", "3D Voxel Diorama & Demoscene Qualification", "Interactive Three.js 32x24x32 voxel dioramas and WebGL2 90s voxel demoscene benchmarks audited in headless Chrome WebGL for zero z-fighting, zero shader errors, and smooth choreography."),
        ("video", "Audio-Video Generation Benchmarks & Demo Gallery", "Side-by-side LTX-2.5 and MAGI-2 official BF16 qualification and showcase MP4 videos with synchronized stereo audio across Apple M5 Ultra Metal, NVIDIA RTX 5090 CUDA, and NVIDIA DGX Spark GB10 CUDA."),
        ("image", "Image Generation Benchmarks & Reference Gallery", "Side-by-side 1024x1024 default benchmark test image gallery, latency, PSNR, byte-exact determinism, and image editing across Ideogram 4.6 Dev and MOSS-Image-SFT."),
        ("speech", "Speech Synthesis & Editing Benchmarks", "ZONOS3 Mini TTS and /v1/audio/edit benchmarks on RTX 5090 and Apple M5 Ultra."),
        ("ocr", "Document OCR Cross-Hardware Benchmarks", "Unlimited-OCR-2 bf16 throughput, similarity, and bounding-box drift across 4 GPU platforms."),
        ("agentic", "Long-Context Agentic Tool Sessions", "Multi-turn tool trails across 128k to 262k context windows."),
    ):
        sec_img = _img(f"og/modalities/{sec}.png") if f"og/modalities/{sec}.png" in (og_manifest or {}) else _img("og/modalities.png")
        if _write_permalink_stub(out_dir, ("modalities", sec), f"modalities/{sec}", title, desc, sec_img):
            count += 1

    for g in summary_payload.get("quant_groups") or []:
        gid = g.get("id")
        if gid and _write_permalink_stub(out_dir, ("quant", gid), f"quant/{gid}", g.get("title") or gid, g.get("subtitle") or "", _img(f"og/quant/{gid}.png")):
            count += 1

    for mod in summary_payload.get("models") or []:
        slug = mod.get("slug")
        if not slug:
            continue
        hws = ", ".join(h["hw_short"] for h in (mod.get("hardware") or []))
        mw = mod.get("weights") or {}
        w_bits = []
        if mw.get("params"):
            w_bits.append(mw["params"])
        if mw.get("types"):
            w_bits.append("/".join(x["short"] for x in mw["types"][:3]))
        if mw.get("weight_range") and mw["weight_range"] != "-":
            w_bits.append(f"{mw['weight_range']} weights")
        w_clause = f" ({', '.join(w_bits)})" if w_bits else ""
        bits = [f"{mod['name']}{w_clause} tested across {mod['target_count']} config(s) and {mod['runs_count']} run(s) on {hws}."]
        bs = mod.get("best_speed")
        if bs:
            bits.append(f"Best speed: {bs['value']} {bs['unit']}.")
        bl = mod.get("best_logic")
        if bl and bl.get("think_n"):
            off_s = f"{bl['off_right']}/{bl['off_n']} -> " if bl.get("off_n") else ""
            bits.append(f"10-Q Logic: {off_s}{bl['think_right']}/{bl['think_n']}.")
        bsp = mod.get("best_speculative")
        if bsp and bsp.get("speedup"):
            bits.append(f"Speculative: {bsp['speedup']:.2f}x.")
        mgames = mod.get("games") or []
        if mgames:
            g_ok = sum(1 for g in mgames if g.get("ok"))
            g_rend = sum(1 for g in mgames if g.get("rendered"))
            if g_ok:
                bits.append(f"Torchlight Depths: {g_ok}/{len(mgames)} PASS (playable live 3D game).")
            elif g_rend:
                bits.append("Torchlight Depths: playable live 3D game demo.")
            else:
                bits.append("Torchlight Depths: evaluated.")
        if _write_permalink_stub(out_dir, ("models", slug), f"models/{slug}", f"{mod['name']} Benchmarks", " ".join(bits), _img(f"og/models/{slug}.png")):
            count += 1

    questions = summary_payload.get("logic_questions") or []
    for idx, q in enumerate(questions, 1):
        qid = q["id"]
        title = f"Logic Q{idx}: {qid} ({q['category']})"
        desc = f"Ground truth: {q['answer']}. {q['reason']}"
        q_img = _img(f"og/logic/q/{qid}.png") if f"og/logic/q/{qid}.png" in (og_manifest or {}) else _img("og/logic.png")
        if _write_permalink_stub(out_dir, ("logic", "q", qid), f"logic/q/{qid}", title, desc, q_img):
            count += 1

    for t in summary_payload.get("targets") or []:
        tid = t["target"]
        model = t.get("model_name") or tid
        hw = t.get("hw_short") or t.get("hardware") or ""
        tw = t.get("weights") or {}
        tw_parts = []
        if tw.get("type_short") and tw["type_short"] != "Unknown":
            tw_parts.append(tw["type_short"])
        if tw.get("weight_gib") is not None:
            tw_parts.append(f"{weight_meta.format_gib(tw['weight_gib'])} weights")
        tw_clause = f" [{', '.join(tw_parts)}]" if tw_parts else ""
        t_parts = [f"{model}{tw_clause} on {hw}."]
        if t.get("logic"):
            lo, lt = t["logic"].get("off"), t["logic"].get("thinking")
            if lo and lt:
                t_parts.append(f"10-Q Logic: {lo['right']}/{lo['n']} off -> {lt['right']}/{lt['n']} thinking.")
        c1 = (t.get("ruler") or {}).get("c1") or {}
        if c1.get("code"):
            t_parts.append(f"1-stream code: {c1['code']} tok/s.")
        if t.get("composite_quality") is not None:
            t_parts.append(f"Composite quality: {t['composite_quality']}%.")
        if isinstance(t.get("videos"), dict):
            vd = t["videos"]
            b_lbl = vd.get("base_label") or "512x320 25f"
            b_s = vd.get("base_s") or 0
            gal_part = f", {vd['gallery_count']} playable MP4 clips" if vd.get("gallery_count") else ""
            t_parts.append(f"Videos: {vd.get('cases_passed', 0)}/{vd.get('cases_total', 0)}, {b_lbl} {b_s:.2f} s{gal_part}.")
        if isinstance(t.get("images"), dict):
            im = t["images"]
            b_lbl = im.get("base_label") or "1024x1024"
            b_s = im.get("base_s") or im.get("euler_50_s") or 0
            f_s = im.get("best_1024_s") or b_s
            fast_part = f", fast {f_s:.2f} s" if f_s and f_s < b_s else ""
            gal_part = f", {im['gallery_count']} reference images" if im.get("gallery_count") else ""
            t_parts.append(f"Images: {im.get('cases_passed', 0)}/{im.get('cases_total', 0)}, {b_lbl} {b_s:.2f} s{fast_part}{gal_part}.")
        if isinstance(t.get("music"), dict):
            mm = t["music"]
            rt_v = mm.get("peak_rt") or 0
            if mm.get("best_ms") is not None:
                t_parts.append(f"Music: {rt_v:.2f}x RT ({mm['best_ms']:.1f} ms/frame), {mm.get('cases_passed', 0)}/{mm.get('cases_total', 0)} cases.")
            else:
                t_parts.append(f"Music: {rt_v:.2f}x RT (48 kHz stereo), {mm.get('cases_passed', 0)}/{mm.get('cases_total', 0)} cases.")
        if isinstance(t.get("speech"), dict):
            sp = t["speech"]
            t_parts.append(f"Speech: {sp.get('peak_conc_rt', 0)}x RT concurrent, {sp.get('plans_passed', 0)}/{sp.get('plans_total', 0)} plans.")
        if isinstance(t.get("ocr"), dict):
            oc = t["ocr"]
            t_parts.append(f"OCR: {oc.get('decode_max', 0):.0f} tok/s, {oc.get('answered', 0)}/{oc.get('cases', 0)} cases.")
        if isinstance(t.get("voxel"), dict):
            vx = t["voxel"]
            t_parts.append(
                f"3D Voxel ({vx.get('scene_title') or vx.get('scene_id')}): "
                f"{'PASS' if vx.get('ok') else 'FAIL'}, {vx.get('max_angle_zfight_px', 0)} px z-fight, "
                f"{vx.get('duplicate_voxels', 0)} dup voxels, {vx.get('coplanar_zfight_pairs', 0)} coplanar pairs."
            )
        if isinstance(t.get("gpu_demos"), list) and t["gpu_demos"]:
            sh_demos = [dm for dm in t["gpu_demos"] if not _is_game_demo(dm)]
            gm_demos = [dm for dm in t["gpu_demos"] if _is_game_demo(dm)]
            if sh_demos:
                d_ok = sum(1 for dm in sh_demos if dm.get("ok"))
                t_parts.append(f"GPU Demos: {d_ok}/{len(sh_demos)} PASS.")
            if gm_demos:
                g_ok = sum(1 for dm in gm_demos if dm.get("ok"))
                t_parts.append(
                    f"Torchlight Depths: {'PASS' if g_ok else 'FAIL'} (playable live 3D game)."
                )
        t_img = _img(f"og/target/{tid}.png")
        if _write_permalink_stub(out_dir, ("target", tid), f"target/{tid}", f"{model} ({tid})", " ".join(t_parts), t_img):
            count += 1

        # Logic permalinks for this target and every individual question
        if t.get("logic"):
            lo = t["logic"].get("off") or {}
            lt = t["logic"].get("thinking") or {}
            off_s = f"{lo['right']}/{lo['n']} ({lo['pct']}%)" if lo.get("n") else "n/a"
            th_s = f"{lt['right']}/{lt['n']} ({lt['pct']}%)" if lt.get("n") else "n/a"
            ldesc = f"{model} ({hw}) on the 10-question logic gate: Thinking Off {off_s} vs Thinking On {th_s}."
            l_img = _img(f"og/logic/{tid}.png")
            if _write_permalink_stub(out_dir, ("logic", tid), f"logic/{tid}", f"10-Q Logic: {model}", ldesc, l_img):
                count += 1

            off_qs = {x["id"]: x for x in (lo.get("questions") or []) if isinstance(x, dict) and x.get("id")}
            th_qs = {x["id"]: x for x in (lt.get("questions") or []) if isinstance(x, dict) and x.get("id")}
            for q in questions:
                qid = q["id"]
                ro = off_qs.get(qid)
                rt = th_qs.get(qid)
                if ro is None and rt is None and qid not in (lo.get("per_question") or {}) and qid not in (lt.get("per_question") or {}):
                    continue
                bits = [f"{model} ({hw}) on {qid} (ground truth: {q['answer']})."]
                if ro:
                    bits.append(f"Thinking Off: {'PASS' if ro.get('ok') else 'FAIL'} (got {ro.get('got')}).")
                if rt:
                    tc = int(rt.get("reasoning_chars") or 0)
                    bits.append(f"Thinking On: {'PASS' if rt.get('ok') else 'FAIL'} (got {rt.get('got')}, {tc:,} think chars).")
                lq_rel = f"og/logic/{tid}/{qid}.png"
                lq_img = _img(lq_rel) if lq_rel in (og_manifest or {}) else l_img
                if _write_permalink_stub(
                    out_dir,
                    ("logic", tid, qid),
                    f"logic/{tid}/{qid}",
                    f"{qid}: {model} (Before/After + CoT)",
                    " ".join(bits),
                    lq_img,
                ):
                    count += 1

        # Individual run permalinks for this target
        det = details.get(tid) or {}
        for r in det.get("runs") or []:
            rid = r.get("run")
            if not rid:
                continue
            r_bits = [f"{model} ({hw}), plan {r.get('plan') or 'run'}, status {r.get('status') or '?'} ({r.get('started') or rid})."]
            if r.get("logic"):
                l_bits = [f"{lm.get('mode') or k}: {lm.get('right')}/{lm.get('n')}" for k, lm in r["logic"].items() if lm.get("n")]
                if l_bits:
                    r_bits.append("Logic " + ", ".join(l_bits) + ".")
            if r.get("gpu_demos"):
                r_gm = [dm for dm in r["gpu_demos"] if _is_game_demo(dm)]
                r_sh = [dm for dm in r["gpu_demos"] if not _is_game_demo(dm)]
                if r_gm:
                    r_bits.append(
                        f"Torchlight Depths: {'PASS' if any(dm.get('ok') for dm in r_gm) else 'FAIL'} (3D game)."
                    )
                if r_sh:
                    r_bits.append(f"GPU Demos: {sum(1 for dm in r_sh if dm.get('ok'))}/{len(r_sh)} PASS.")
            if r.get("checks"):
                r_bits.append(f"{len(r['checks'])} checks recorded.")
            clean_rid = _clean_parts((rid,))
            run_rel = f"og/run/{tid}/{'/'.join(clean_rid)}.png" if clean_rid else None
            run_img = _img(run_rel) if run_rel and run_rel in (og_manifest or {}) else t_img
            if _write_permalink_stub(
                out_dir,
                ("target", tid, rid),
                f"target/{tid}/{rid}",
                f"{tid} | {rid}",
                " ".join(r_bits),
                run_img,
            ):
                count += 1

    # Friendly 404.html fallback that routes deep paths and GitHub-style mirror URLs into clean SPA paths
    fallback_html = (
        "<!DOCTYPE html>\n"
        '<html lang="en"><head><meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width,initial-scale=1">\n'
        "<title>recipe-harness | Telemetry Ledger</title>\n"
        "<script>\n"
        "(function(){\n"
        "  var p = location.pathname.replace(/^\\/recipe-harness\\//, '/').replace(/^\\/+|\\/+$/g, '');\n"
        "  var root = location.pathname.indexOf('/recipe-harness/') === 0 ? '/recipe-harness/' : '/';\n"
        "  if (/^(overview|recipes|recipe|models|logic|leaderboard|charts|quant|modalities|compare|notes|target)(\\/|$)/.test(p)) {\n"
        "    location.replace(root + '#/' + p + location.search);\n"
        "    return;\n"
        "  }\n"
        "  var m = p.match(/^(?:(?:cantkow|bobclawblaw)\\/)?([^\\/]+)(?:\\/(blob|tree)\\/[^\\/]+\\/(.+))?$/i);\n"
        "  if (m && m[1]) {\n"
        "    var slug = m[1].replace(/\\.git$/i, '');\n"
        "    if (slug.toLowerCase() === 'tensorfold') {\n"
        "      location.replace(root + 'recipes/?mirror=tensorfold');\n"
        "      return;\n"
        "    }\n"
        "    if (slug.toLowerCase() === 'recipe-harness') {\n"
        "      location.replace(root);\n"
        "      return;\n"
        "    }\n"
        "    var q = '';\n"
        "    if (m[2] === 'blob' && m[3]) q = '?tab=files&file=' + encodeURIComponent(m[3]);\n"
        "    else if (m[2] === 'tree' && m[3]) q = '?tab=files&dir=' + encodeURIComponent(m[3]);\n"
        "    if (p.toLowerCase().indexOf('cantkow/') === 0 || p.toLowerCase().indexOf('bobclawblaw/') === 0 || m[2]) {\n"
        "      location.replace(root + 'recipe/' + encodeURIComponent(slug) + '/' + q);\n"
        "      return;\n"
        "    }\n"
        "  }\n"
        "})();\n"
        "</script>\n"
        "</head>"
        '<body style="background:#080c14;color:#e6eef9;font-family:system-ui,sans-serif;padding:32px;max-width:640px;margin:0 auto">'
        "<h1>recipe-harness Telemetry &amp; Recipe Hub</h1>"
        '<p>Page not found. <a style="color:#38bdf8" href="/">Open Dashboard</a>, '
        '<a style="color:#38bdf8" href="/recipes/">Browse Recipes</a>, or '
        '<a style="color:#38bdf8" href="/logic/">Open 10-Question Logic Assessment</a>.</p>'
        "</body></html>\n"
    )
    (out_dir / "404.html").write_text(fallback_html)
    return count


def serve(out_dir: Path, port: int = 8765) -> None:
    """Serve ``out_dir`` over local HTTP for previewing."""
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(out_dir))
    server = http.server.ThreadingHTTPServer(("127.0.0.1", port), handler)
    print(f"Serving recipe-harness Pages at http://127.0.0.1:{port}/ (Ctrl-C to stop)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
