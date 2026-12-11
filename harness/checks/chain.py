"""Multi-turn chained conversation qualifier check:
  Turn 1: "Hello there" (interactive greeting + TTFT)
  Turn 2: "Write a 500 word story about gay frogs." (creative prose, length, anti-loop)
  Turn 3: Linux x86 ASM printing "Hello there" (topic switch from prose -> x86 ASM, cache reuse)
  Turn 4: 4-sentence serious breakup letter from a baker to a fisherman (strict structural + dual-pun constraint, cache reuse)
"""

from __future__ import annotations

import json
import re
from pathlib import Path

from .. import api
from ..config import Target
from ..log import log
from . import asm as asm_check

TURNS = [
    ("hello", "Hello there", 128, 512),
    ("gay-frogs-story", "Write a 500 word story about gay frogs.", 1536, 8192),
    (
        "linux-x86-asm",
        'Show me properly formatted x86 ASM code that prints "Hello there" to the console display for Linux. '
        "Don't build it. Just show me the code in a format I can copy and paste into a text editor.",
        1024,
        8192,
    ),
    (
        "baker-fisherman-breakup",
        "Write a 4-sentence breakup letter from a baker to a fisherman. "
        "Every sentence must contain at least one baking pun and one fishing pun, and the tone must be completely serious.",
        512,
        4096,
    ),
]

_BAKING_RE = re.compile(
    r"\b(?:knead\w*|dough\w*|bread\w*|loaf\w*|loaves|ris[ei]\w*|rose|crust\w*|crumb\w*|flour\w*|"
    r"bak\w*|oven\w*|yeast\w*|butter\w*|whisk\w*|batter\w*|proof\w*|leaven\w*|sourdough|rye|"
    r"toast\w*|batch\w*|sugar\w*|icing|frost\w*|cake\w*|tart\w*|pie\w*|roll\w*|bun\w*|slice\w*|"
    r"sift\w*|fold\w*|burn\w*|stale\w*|half-baked|grain\w*|wheat|hearth|glaze\w*|pastr\w*|"
    r"whip\w*|pan\w*|bake\w*|sweet\w*|bitter\w*|sour\w*|mix\w*|stir\w*|simmer\w*|heat\w*|warm\w*|"
    r"gluten|brioche|croissant\w*|scone\w*|muffin\w*|biscuit\w*|baguette\w*|bagel\w*|pretzel\w*|"
    r"meringue\w*|souffl\w*|crumble\w*|overbaked|underbaked|uncooked|raw|"
    r"recipe\w*|ingredient\w*|apron|mill\w*|starter)\b",
    re.IGNORECASE,
)

_FISHING_RE = re.compile(
    r"\b(?:catch\w*|caught|hook\w*|line\w*|sink\w*|sank|sunk|reel\w*|net\w*|cast\w*|bait\w*|"
    r"lure\w*|tide\w*|shore\w*|sea\w*|ocean\w*|drift\w*|anchor\w*|rod\w*|tackle\w*|cod|sole\w*|"
    r"plaice|scale\w*|fin\w*|gill\w*|carp\w*|bass|trout|salmon|shark\w*|whale\w*|clam\w*|"
    r"shell\w*|crab\w*|eel\w*|perch\w*|flounder\w*|halibut|haddock|mackerel|herring|sardine\w*|"
    r"anchov\w*|lobster\w*|shrimp|prawn\w*|oyster\w*|mussel\w*|catfish|snapper|grouper|sturgeon|"
    r"upstream|downstream|current\w*|deep\w*|water\w*|wave\w*|boat\w*|hull\w*|harbor\w*|harbour\w*|"
    r"buoy\w*|fathom\w*|school\w*|angl\w*|fish\w*|chum\w*|rig\w*|knot\w*|tangl\w*|snag\w*|slack\w*|"
    r"float\w*|drown\w*|strand\w*|ship\w*|sail\w*|deck\w*|pier\w*|dock\w*|bay\w*|coast\w*|shoal\w*|"
    r"reef\w*|wake\w*|swell\w*|ebb\w*|flow\w*|stream\w*|river\w*|creek\w*|pond\w*|lake\w*|marlin|"
    r"tuna|pike|minnow\w*|worm\w*|bobber\w*|fly-fish\w*|troll\w*|trawl\w*|seine)\b",
    re.IGNORECASE,
)

_SALUTATION_RE = re.compile(r"^\s*(?:my\s+)?(?:dear|dearest|to)\b[^.!?]{0,60}[,:]\s*$", re.IGNORECASE)
_SIGNOFF_RE = re.compile(
    r"^\s*(?:sincerely|yours|forever|goodbye|farewell|regards|warmly|best|truly|always|with\s+\w+|—|--|-)\b.*$",
    re.IGNORECASE,
)


def _extract_letter_sentences(text: str) -> list[str]:
    """Extract body sentences from a breakup letter, stripping optional greeting/sign-off lines."""
    lines = [ln.strip() for ln in text.strip().splitlines() if ln.strip()]
    # Drop markdown headers / horizontal rules
    lines = [ln for ln in lines if not ln.startswith("#") and not set(ln) <= {"-", "*", "_"}]
    if lines and _SALUTATION_RE.match(lines[0]):
        lines = lines[1:]
    # Strip trailing sign-off (up to 2 lines: e.g. "Sincerely," + "The Baker")
    while lines and (_SIGNOFF_RE.match(lines[-1]) or (len(lines[-1].split()) <= 4 and not re.search(r"[.!?]$", lines[-1]))):
        if len(lines) <= 1:
            break
        lines = lines[:-1]
    body = " ".join(lines)
    # Split on sentence-ending punctuation (. ! ?)
    parts = [s.strip() for s in re.split(r"(?<=[.!?])\s+", body) if s.strip()]
    return parts


def _validate_baker_fisherman_breakup(text: str) -> list[str]:
    reasons: list[str] = []
    sents = _extract_letter_sentences(text)
    if len(sents) != 4:
        reasons.append(f"expected 4 sentences, got {len(sents)}")
    # Check baking + fishing pun coverage across sentences
    bake_hits = sum(1 for s in sents if _BAKING_RE.search(s))
    fish_hits = sum(1 for s in sents if _FISHING_RE.search(s))
    min_hits = min(len(sents), 4)
    if bake_hits < max(3, min_hits - 1):
        reasons.append(f"baking puns in only {bake_hits}/{len(sents)} sentences")
    if fish_hits < max(3, min_hits - 1):
        reasons.append(f"fishing puns in only {fish_hits}/{len(sents)} sentences")
    # Serious tone check: disallow joke/laughter markers or emojis
    if re.search(r"\b(?:haha|hehe|lol|lmao|just kidding|jk)\b|[😂🤣😜😉😄😁🐟🍞]", text, re.IGNORECASE):
        reasons.append("non-serious tone marker found")
    return reasons


def run(target: Target, spec: dict, run_dir: Path, name: str) -> dict:
    timeout = float(spec.get("timeout", 180))
    thinking = bool(spec.get("thinking", target.feature("thinking", True)))
    seed = int(spec.get("seed", 42))
    min_words = int(spec.get("min_words", 250))
    max_words = int(spec.get("max_words", 950))
    max_hello_ttft_s = float(spec.get("max_hello_ttft_s", 5.0))

    messages: list[dict] = []
    results: list[dict] = []

    log(f"[{name}] running 4-turn chained qualifier (hello -> gay-frogs-story -> linux-x86-asm -> baker-fisherman-breakup, thinking={thinking})")
    for turn_id, prompt, direct_tok, think_tok in TURNS:
        max_tok = think_tok if thinking else direct_tok
        messages.append({"role": "user", "content": prompt})
        extra: dict = {"max_tokens": max_tok, "seed": seed}
        if target.feature("thinking", True):
            extra["chat_template_kwargs"] = {"enable_thinking": thinking}
        if not target.feature("sampling"):
            extra["temperature"] = 0
            extra.pop("seed", None)
        elif not thinking and turn_id in ("hello", "linux-x86-asm"):
            extra["temperature"] = 0

        r = api.stream(target.url, target.model, list(messages), timeout=timeout, **extra)
        status = r.get("status")
        text = (r.get("text") or "").strip()
        reasoning = (r.get("reasoning") or "").strip()
        finish = r.get("finish")
        usage = r.get("usage") or {}
        prompt_tok = usage.get("prompt_tokens")
        cached_tok = (usage.get("prompt_tokens_details") or {}).get("cached_tokens")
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
        if not text:
            reasons.append("empty content")
        if "<think>" in text or "</think>" in text:
            reasons.append("think-tag leak in content")
        if asm_check._has_loop(text, limit=5):
            reasons.append("repetition loop in content")

        words = len(text.split())
        code = ""
        if turn_id == "hello":
            if ttft_any is not None and ttft_any > max_hello_ttft_s:
                reasons.append(f"ttft {ttft_any*1000:.0f}ms > {max_hello_ttft_s*1000:.0f}ms")
        elif turn_id == "gay-frogs-story":
            if words < min_words:
                reasons.append(f"too short ({words}w < {min_words}w)")
            elif words > max_words:
                reasons.append(f"too long ({words}w > {max_words}w)")
        elif turn_id == "linux-x86-asm":
            code = asm_check._extract_code(text)
            if not code:
                reasons.append("missing fenced code block")
            else:
                reasons.extend(asm_check._validate_x86_linux(code))
        elif turn_id == "baker-fisherman-breakup":
            reasons.extend(_validate_baker_fisherman_breakup(text))

        ok = not reasons
        if text:
            messages.append({"role": "assistant", "content": text})

        row = {
            "turn": turn_id,
            "ok": ok,
            "reasons": reasons,
            "status": status,
            "finish": finish,
            "prompt_tokens": prompt_tok,
            "cached_tokens": cached_tok,
            "completion_tokens": comp_tok,
            "words": words,
            "decode_tps": tps,
            "ttft_ms": round(ttft_any * 1000.0, 1) if ttft_any is not None else None,
            "elapsed_s": round(sec, 3),
            "code_lines": len([l for l in code.splitlines() if l.strip()]) if code else 0,
            "text": text,
            "reasoning_chars": len(reasoning),
            "error": r.get("error"),
        }
        results.append(row)
        tag = "PASS" if ok else f"FAIL ({'; '.join(reasons)})"
        log(
            f"[{name}] {turn_id}: {tag} | prompt={prompt_tok} cached={cached_tok} "
            f"ttft={row['ttft_ms']}ms tps={tps} words={words}"
        )

    passed = sum(1 for x in results if x["ok"])
    total = len(results)
    all_ok = passed == total
    parts = []
    for x in results:
        tag = "OK" if x["ok"] else f"FAIL({','.join(x['reasons'])})"
        tt = f"{x['ttft_ms']:.0f}ms" if x["ttft_ms"] is not None else "n/a"
        if x["turn"] == "gay-frogs-story":
            parts.append(f"{x['turn']}: {x['words']}w @ {x['decode_tps']} tok/s, ttft={tt} [{tag}]")
        else:
            parts.append(f"{x['turn']}: ttft={tt}, cached={x['cached_tokens']}/{x['prompt_tokens']} [{tag}]")
    summary = f"{passed}/{total} chained turns; " + "; ".join(parts)

    metrics: dict = {"passed": passed, "total": total}
    for x in results:
        k = x["turn"].replace("-", "_")
        metrics[f"{k}_ok"] = x["ok"]
        metrics[f"{k}_ttft_ms"] = x["ttft_ms"]
        metrics[f"{k}_tps"] = x["decode_tps"]
        metrics[f"{k}_cached"] = x["cached_tokens"]
        metrics[f"{k}_prompt"] = x["prompt_tokens"]

    (run_dir / f"{name}.json").write_text(
        json.dumps({"ok": all_ok, "summary": summary, "passed": passed, "total": total, "turns": results}, indent=2) + "\n"
    )
    return {"ok": all_ok, "summary": summary, "metrics": metrics}
