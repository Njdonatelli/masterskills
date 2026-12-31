#!/usr/bin/env python3
"""brief_builder.py — Assemble the single shared brief every panelist judges.

The `/roast` skill fires five reviewers and pastes the SAME brief into each, so all five judge the
same thing. If the brief is thin, the panel argues past each other and the verdict is noise. This
tool enforces the load-bearing inputs before the panel convenes:

    idea        — what it is, in one or two sentences
    who         — the target buyer (commercial) or target user/operator (internal)
    money       — how it makes money (required in commercial mode; optional cost/ROI in internal mode)
    edge        — the unfair advantage or existing leverage you already have
    constraints — budget / timeline / quota / how fast first dollar is needed (optional)

Modes:
    commercial  — default; requires idea, who, money, edge
    internal    — for non-monetized tools, skills, or workflows; requires idea, who, edge

NO LLM CALLS. String assembly + presence checks.

Usage:
    python brief_builder.py --idea "AI that drafts grant applications for small nonprofits" \\
        --who "1-3 person nonprofits with no grant writer" \\
        --money "$99/mo SaaS" --edge "I ran a nonprofit for 8 years" \\
        --constraints "bootstrapped, need first dollar in 30 days"
    python brief_builder.py --mode internal --idea "Local git pre-commit hook" \\
        --who "solo dev maintaining 4 repos" --edge "already own the CI scripts"
    python brief_builder.py --sample
    python brief_builder.py --sample --output-format json
"""

from __future__ import annotations

import argparse
import json
import sys
from typing import Any

VALID_MODES = ("commercial", "internal")
REQUIRED_BY_MODE: dict[str, list[str]] = {
    "commercial": ["idea", "who", "money", "edge"],
    "internal": ["idea", "who", "edge"],
}
REQUIRED = REQUIRED_BY_MODE["commercial"]
OPTIONAL = ["constraints"]

# Concise price+model strings like "$99/mo SaaS" are 2 tokens and complete; other fields need >= 3.
MIN_WORDS: dict[str, int] = {
    "idea": 3,
    "who": 3,
    "money": 2,
    "edge": 3,
}

LABELS_BY_MODE: dict[str, dict[str, str]] = {
    "commercial": {
        "idea": "The idea",
        "who": "Target buyer",
        "money": "How it makes money",
        "edge": "The founder's edge",
        "constraints": "Constraints",
    },
    "internal": {
        "idea": "The idea",
        "who": "Target user",
        "money": "Cost / value",
        "edge": "Existing leverage",
        "constraints": "Constraints",
    },
}


def _clean_text(value: str) -> str:
    return (value or "").strip().rstrip(". \t\r\n")


def _sentence(label: str, value: str) -> str:
    cleaned = _clean_text(value)
    if not cleaned:
        return ""
    suffix = "" if cleaned[-1] in "!?" else "."
    return f"{label}: {cleaned}{suffix}"


def build(
    idea: str,
    who: str,
    money: str,
    edge: str,
    constraints: str = "",
    *,
    mode: str = "commercial",
) -> dict[str, Any]:
    if mode not in VALID_MODES:
        raise ValueError(f"mode must be one of {', '.join(VALID_MODES)}, got {mode!r}")

    fields = {
        "idea": idea,
        "who": who,
        "money": money,
        "edge": edge,
        "constraints": constraints,
    }
    fields = {k: (v or "").strip() for k, v in fields.items()}
    cleaned = {k: _clean_text(v) for k, v in fields.items()}

    required = REQUIRED_BY_MODE[mode]
    labels = LABELS_BY_MODE[mode]

    missing = [k for k in required if not cleaned[k]]
    weak = [k for k in required if cleaned[k] and len(cleaned[k].split()) < MIN_WORDS[k]]

    parts = [
        _sentence(labels[k], cleaned[k])
        for k in ("idea", "who", "money", "edge", "constraints")
        if cleaned[k]
    ]
    brief = " ".join(part for part in parts if part)

    ready = not missing
    if missing:
        readiness = (
            f"NOT READY — missing {', '.join(missing)}. Ask one batched clarifying question "
            "covering the gaps before convening the panel."
        )
    elif weak:
        verb = "is" if len(weak) == 1 else "are"
        readiness = (
            f"READY (thin) — {', '.join(weak)} {verb} very short. The panel will run, but a sharper "
            "brief yields a sharper verdict."
        )
    else:
        readiness = (
            f"READY — all {len(required)} load-bearing inputs present ({mode} mode). "
            "Convene the panel."
        )

    return {
        "mode": mode,
        "fields": fields,
        "brief": brief,
        "missing_required": missing,
        "thin_fields": weak,
        "ready": ready,
        "readiness": readiness,
    }


def _wrap(text: str, width: int) -> list[str]:
    words, lines, cur = text.split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 > width:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    if cur:
        lines.append(cur)
    return lines


def render_human(r: dict[str, Any]) -> str:
    out: list[str] = []
    out.append(f"Roast Brief (pasted verbatim into all five panelists; {r['mode']} mode)")
    out.append("=" * 60)
    out.append(f"  Status: {r['readiness']}")
    out.append("")
    out.append("  BRIEF:")
    for line in _wrap(r["brief"] or "(empty)", 56):
        out.append(f"    {line}")
    if r["missing_required"]:
        out.append("")
        out.append(f"  Missing: {', '.join(r['missing_required'])}")
    return "\n".join(out)


SAMPLE: dict[str, str] = dict(
    idea="An AI that drafts grant applications for small nonprofits from a 10-minute intake call",
    who="1-3 person nonprofits with no dedicated grant writer",
    money="$99/mo SaaS, annual upsell",
    edge="I ran a nonprofit for 8 years and wrote 40+ grants",
    constraints="bootstrapped, need first paying customer within 30 days",
)


def main(argv: list[str]) -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--idea", help="What it is, in one or two sentences")
    p.add_argument("--who", help="The target buyer (commercial) or user/operator (internal)")
    p.add_argument("--money", help="How it makes money (commercial) or cost/value (optional in internal)")
    p.add_argument("--edge", help="The unfair advantage or leverage you already have")
    p.add_argument("--constraints", default=None, help="Budget / timeline / quota constraints (optional)")
    p.add_argument("--mode", choices=VALID_MODES, default="commercial", help="Brief mode (default: commercial)")
    p.add_argument("--sample", action="store_true", help="Run the embedded sample")
    p.add_argument("--output-format", choices=["human", "json"], default="human")
    args = p.parse_args(argv)

    if args.sample:
        vals = SAMPLE
    elif any(
        v is not None
        for v in (args.idea, args.who, args.money, args.edge, args.constraints)
    ):
        vals = dict(
            idea=args.idea or "",
            who=args.who or "",
            money=args.money or "",
            edge=args.edge or "",
            constraints=args.constraints or "",
        )
    else:
        p.print_help()
        print(
            "\nerror: provide at least one of --idea/--who/--money/--edge/--constraints, or --sample",
            file=sys.stderr,
        )
        return 2

    result = build(**vals, mode=args.mode)
    if args.output_format == "json":
        print(json.dumps(result, indent=2))
    else:
        print(render_human(result))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
