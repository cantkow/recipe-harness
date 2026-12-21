"""recipe-harness check wrapper for cost-to-outcome multi-model cyber defense."""

from __future__ import annotations

import json
from pathlib import Path

from ..config import Target
from ..cyber_router import (
    ModelTier,
    benchmark_cost_to_outcome,
    default_offline_tiers,
    render_dashboard_html,
    render_markdown_table,
)


def run(target: Target, spec: dict, run_dir: Path, name: str) -> dict:
    """Run the 5-case C++20 cyber defense cost-to-outcome check against target or local tiers."""
    t1_def, t2_def, t3_def = default_offline_tiers()

    use_live = bool(spec.get("live_endpoint", False))
    tier1_family = str(spec.get("tier1_family") or target.get("family") or t1_def.family)
    tier2_family = str(spec.get("tier2_family") or ("nemotron" if tier1_family != "nemotron" else "qwen"))

    t1 = ModelTier(
        name=target.name if use_live else t1_def.name,
        family=tier1_family,
        endpoint=target.url() if use_live else "deterministic://reference",
        model=target.model() if use_live else t1_def.model,
        pricing_mode="compute",
        compute_usd_per_hour=float(spec.get("compute_usd_per_hour", 0.65)),
    )
    t2 = ModelTier(
        name=str(spec.get("tier2_name") or t2_def.name),
        family=tier2_family,
        endpoint=str(spec.get("tier2_url") or "deterministic://reference"),
        model=str(spec.get("tier2_model") or t2_def.model),
        pricing_mode="compute",
        compute_usd_per_hour=float(spec.get("compute_usd_per_hour", 0.65)),
    )
    t3 = t3_def

    cage_arg = spec.get("cage_root")
    cage_root = Path(str(cage_arg)).expanduser().resolve() if cage_arg else None
    out_dir = run_dir / name
    out_dir.mkdir(parents=True, exist_ok=True)

    report = benchmark_cost_to_outcome(
        t1,
        t2,
        t3,
        cage_root=cage_root,
        cage_audit_dir=(out_dir / "cage_audit") if cage_root else None,
    )
    (out_dir / "report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    (out_dir / "report.md").write_text(render_markdown_table(report), encoding="utf-8")
    (out_dir / "dashboard.html").write_text(render_dashboard_html(report), encoding="utf-8")

    st = report["summary"]["tiered_cyber_router"]
    sf = report["summary"]["frontier_only"]
    ok = st["verified"] == st["cases"]
    summary = (
        f"{st['verified']}/{st['cases']} verified ({st['pass_rate_pct']}%), "
        f"${st['cost_per_verified_fix_usd']:.5f}/fix vs ${sf['cost_per_verified_fix_usd']:.5f} frontier "
        f"(-{report['summary']['defense_tax_reduction_pct']}% defense tax)"
    )
    return {
        "ok": ok,
        "summary": summary,
        "metrics": {
            "verified": st["verified"],
            "cases": st["cases"],
            "pass_rate_pct": st["pass_rate_pct"],
            "cost_per_verified_fix_usd": st["cost_per_verified_fix_usd"],
            "frontier_cost_per_verified_fix_usd": sf["cost_per_verified_fix_usd"],
            "defense_tax_reduction_pct": report["summary"]["defense_tax_reduction_pct"],
            "mean_seconds_to_verified_patch": st["mean_seconds_to_verified_patch"],
            "escalations": st["escalations"],
        },
    }
