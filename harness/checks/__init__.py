"""The checks a plan can run. Each takes (target, spec, run_dir, name), writes its files under run_dir and returns
{"ok": True | False | None, "summary": one line, "metrics": {...}}; ok None means measured, nothing to pass or fail."""

from __future__ import annotations

from pathlib import Path

from ..config import Target
from . import agentic, asm, capacity, chain, gpu_demo, gsm8k, images, logic, memory, mmlu, music, ocr, recipe, refusal, server, speculative, speech, speech_edit, story, thinking, ttft, videos, vision, voxel

REGISTRY = {
    "suite": recipe.suite,
    "ruler": recipe.ruler,
    "structured": server.structured,
    "structured_speed": server.structured_speed,
    "tools": server.tools,
    "vision": vision.run,
    "speculative": speculative.run,
    "sampling": server.sampling,
    "turns": server.turns,
    "prefill": server.prefill,
    "urls": server.urls,
    "capacity": capacity.run,
    "thinking": thinking.run,
    "logic": logic.run,
    "mmlu": mmlu.run,
    "gsm8k": gsm8k.run,
    "refusal": refusal.run,
    "memory": memory.run,
    "ocr": ocr.run,
    "agentic": agentic.run,
    "story": story.run,
    "asm": asm.run,
    "chain": chain.run,
    "ttft": ttft.run,
    "speech": speech.run,
    "speech-edit": speech_edit.run,
    "images": images.run,
    "videos": videos.run,
    "music": music.run,
    "voxel": voxel.run,
    "gpu-demo": gpu_demo.run,
}

# a check whose feature the target turns off is skipped (e.g. a greedy-only engine has no sampling)
NEEDS = {"structured": "structured", "structured_speed": "structured", "sampling": "sampling", "urls": "vision_urls", "capacity": "capacity",
         "thinking": "thinking", "turns": "prompt_cache", "tools": "tools", "agentic": "tools", "vision": "vision", "speculative": "drafts"}


def skip_reason(target: Target, kind: str) -> str:
    """Why applies() turned a check off; a structured check's skip also asks the server, so a stale flag shows."""
    if kind in NEEDS and not target.feature(NEEDS[kind]):
        why = f"features.{NEEDS[kind]} = false"
        if NEEDS[kind] == "structured":
            why += f"; {server.probe_structured(target)}"
        return why
    if kind in ("agentic", "logic", "mmlu", "gsm8k", "refusal") and not target.feature("thinking"):
        return "thinking = true and features.thinking = false"
    return "the target does not serve it"


def applies(target: Target, kind: str, spec: dict) -> bool:
    if kind not in REGISTRY:
        raise KeyError(f"unknown check type {kind!r}; known: {', '.join(REGISTRY)}")
    if kind in ("suite", "ruler") and kind not in target.section("commands"):
        return False
    if kind == "memory" and not target.get("memory"):
        return False
    if kind in ("agentic", "logic", "mmlu", "gsm8k", "refusal") and spec.get("thinking") and not target.feature("thinking"):
        return False
    return bool(target.feature(NEEDS[kind])) if kind in NEEDS else True


def run(kind: str, target: Target, spec: dict, run_dir: Path, name: str) -> dict:
    return REGISTRY[kind](target, spec, run_dir, name)
