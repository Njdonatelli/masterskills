#!/usr/bin/env python3
"""verdict_synthesizer.py — Collapse the 5-angle panel scores into one GO / RESHAPE / KILL verdict.

The `/roast` skill convenes five reviewers — Critic, Champion, Analyst, Investigator, Customer —
each returning a 1-10 score on their own dimension (1 = walk away, 10 = no-brainer). The Judge is
told NOT to simply average them. This tool encodes reproducible weighting and non-compensatory gates:

  1. Weighted composite (empirical evidence and survival count most; the bull counts least):
        Default (synthetic Customer):
            investigator 0.30 | critic 0.25 | analyst 0.20 | customer 0.15 | champion 0.10
        With --customer-grounded (real buyer interviews / observed WTP):
            customer 0.30 | critic 0.25 | investigator 0.20 | analyst 0.15 | champion 0.10

  2. Hard gates (non-compensatory vetoes; gates only downgrade, never upgrade):
        - customer     <= 3 -> DEMAND GATE: no buyer. Cannot be GO.
        - critic       <= 2 -> FATAL-FLAW GATE: the attack landed. Cannot be GO.
        - analyst      <= 2 -> BROKEN-LOGIC GATE: mechanism fails in theory. Cannot be GO.
        - investigator <= 2 -> MARKET-CONTRADICTION GATE: market disproves premise. Cannot be GO.
        Severe-gate KILL overrides (core seats = investigator, critic, analyst, customer):
        - 1 core seat <= 2 with sub-neutral composite (< 5.5) -> KILL
        - >= 2 core seats <= 2 -> KILL regardless of composite

  3. Centered lift/drag: w_i * (s_i - 5.5) prevents unequal weights from blaming a high-scoring
     Champion as drag or crediting a below-neutral seat as lift.

  4. Tension & confidence: tension uses all 5 seats so Champion-vs-Critic splits surface to the
     Judge; confidence uses the 4 core seats (excluding forced-bull Champion) so unanimous 4-seat
     KILLs are not stamped low confidence.

NO LLM CALLS. Pure arithmetic + thresholds. The Judge still writes the prose; this fixes the call.

Usage:
    python verdict_synthesizer.py --critic 4 --champion 8 --analyst 7 --investigator 5 --customer 6
    python verdict_synthesizer.py --sample --customer-grounded
    python verdict_synthesizer.py --sample --output-format json
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from typing import Any

NEUTRAL_MIDPOINT = 5.5
EPS = 1e-9

DEFAULT_WEIGHTS: dict[str, float] = {
    "investigator": 0.30,
    "critic": 0.25,
    "analyst": 0.20,
    "customer": 0.15,
    "champion": 0.10,
}

GROUNDED_CUSTOMER_WEIGHTS: dict[str, float] = {
    "customer": 0.30,
    "critic": 0.25,
    "investigator": 0.20,
    "analyst": 0.15,
    "champion": 0.10,
}

WEIGHTS = DEFAULT_WEIGHTS
SEAT_ORDER = ("critic", "champion", "analyst", "investigator", "customer")
CORE_SEATS = ("investigator", "critic", "analyst", "customer")

PANEL_LABEL: dict[str, str] = {
    "critic": "The Critic (what kills this)",
    "champion": "The Champion (the 10x upside)",
    "analyst": "The Analyst (does the logic hold)",
    "investigator": "The Investigator (what the market says)",
    "customer": "The Customer (would I actually pay)",
}


def _validate_score(name: str, value: float) -> float:
    if isinstance(value, bool):
        raise ValueError(f"{name} must be a finite number in [1, 10], got {value!r}")
    num = float(value)
    if not math.isfinite(num):
        raise ValueError(f"{name} must be a finite number in [1, 10], got {value!r}")
    if not (1.0 <= num <= 10.0):
        raise ValueError(f"{name} must be between 1 and 10, got {num:g}")
    return num


def _fmt(value: float) -> str:
    cleaned = 0.0 if value == 0 else value
    return f"{cleaned:.6f}".rstrip("0").rstrip(".")


def _fmt_composite(value: float) -> str:
    if round(value, 2) == value:
        return f"{value:.2f}"
    return _fmt(value)


def synthesize(
    critic: float,
    champion: float,
    analyst: float,
    investigator: float,
    customer: float,
    *,
    customer_grounded: bool = False,
) -> dict[str, Any]:
    scores = {
        "critic": _validate_score("critic", critic),
        "champion": _validate_score("champion", champion),
        "analyst": _validate_score("analyst", analyst),
        "investigator": _validate_score("investigator", investigator),
        "customer": _validate_score("customer", customer),
    }
    weights = GROUNDED_CUSTOMER_WEIGHTS if customer_grounded else DEFAULT_WEIGHTS

    raw_composite = sum(scores[k] * weights[k] for k in SEAT_ORDER)
    composite = round(raw_composite, 4)

    gates: list[str] = []
    if scores["customer"] <= 3:
        gates.append("DEMAND GATE — the Customer would not pay. No upside survives a missing buyer.")
    if scores["critic"] <= 2:
        gates.append("FATAL-FLAW GATE — the Critic's attack landed. A load-bearing assumption is broken.")
    if scores["analyst"] <= 2:
        gates.append("BROKEN-LOGIC GATE — the Analyst found the mechanism doesn't hold even in theory.")
    if scores["investigator"] <= 2:
        gates.append("MARKET-CONTRADICTION GATE — the Investigator found the real market contradicts the premise.")

    if raw_composite >= 7.0 - EPS:
        verdict = "GO"
    elif raw_composite >= 4.5 - EPS:
        verdict = "RESHAPE"
    else:
        verdict = "KILL"

    gate_downgraded_go = False
    if gates and verdict == "GO":
        verdict = "RESHAPE"
        gate_downgraded_go = True

    severe_seats = [seat for seat in CORE_SEATS if scores[seat] <= 2]
    gate_downgraded_kill = False
    if verdict != "KILL" and (
        len(severe_seats) >= 2 or (len(severe_seats) == 1 and raw_composite < NEUTRAL_MIDPOINT - EPS)
    ):
        verdict = "KILL"
        gate_downgraded_kill = True

    hi_key = max(SEAT_ORDER, key=lambda k: scores[k])
    lo_key = min(SEAT_ORDER, key=lambda k: scores[k])
    raw_spread = scores[hi_key] - scores[lo_key]
    spread = round(raw_spread, 6)
    tension = None
    if raw_spread >= 4.0 - EPS:
        spread_str = _fmt(spread)
        article = "an" if spread_str.startswith("8") else "a"
        tension = (
            f"{PANEL_LABEL[hi_key]} scored {_fmt(scores[hi_key])} but "
            f"{PANEL_LABEL[lo_key]} scored {_fmt(scores[lo_key])} — {article} {spread_str}-point split. "
            "The Judge must resolve this, not average it away."
        )

    # Confidence excludes forced-bull Champion so an advocate seat cannot blur unanimous core verdicts.
    core_vals = [scores[k] for k in CORE_SEATS]
    raw_conf_spread = max(core_vals) - min(core_vals)
    confidence_spread = round(raw_conf_spread, 6)
    if raw_conf_spread <= 2.0 + EPS:
        confidence = "high"
    elif raw_conf_spread <= 5.0 + EPS:
        confidence = "medium"
    else:
        confidence = "low"

    if verdict == "GO":
        headline = (
            "The panel cleared it: demand is real, the attack didn't land, and the logic holds. "
            "Ship the cheapest test to confirm the single riskiest assumption, then build."
        )
    elif verdict == "KILL":
        headline = (
            "The panel could not save this in its current form. The weak dimension is structural, "
            "not cosmetic. Kill it or re-aim the same energy at a problem with a real buyer."
        )
    elif gate_downgraded_go:
        headline = (
            "Strong on paper, but a single dimension vetoed the GO. Fix the gated weakness "
            "before anything else — the rest of the upside is downstream of it."
        )
    else:
        headline = (
            "Promising but unproven. The pivot that fixes the weakest dimension while keeping "
            "the upside is the whole game. De-risk, reshape, then re-roast."
        )

    contributions = {k: round(scores[k] * weights[k], 6) for k in SEAT_ORDER}
    # Iterate in weight-descending order so exact centered ties break toward the higher-weight seat.
    centered_raw = {k: weights[k] * (scores[k] - NEUTRAL_MIDPOINT) for k in weights}
    centered_contributions = {
        k: (0.0 if abs(centered_raw[k]) <= EPS else round(centered_raw[k], 6)) for k in SEAT_ORDER
    }
    top_key = max(centered_raw, key=centered_raw.__getitem__)
    bot_key = min(centered_raw, key=centered_raw.__getitem__)
    dominant = top_key if centered_raw[top_key] > EPS else None
    drag = bot_key if centered_raw[bot_key] < -EPS else None

    return {
        "scores": {k: scores[k] for k in SEAT_ORDER},
        "weights": dict(weights),
        "customer_grounded": customer_grounded,
        "contributions": contributions,
        "centered_contributions": centered_contributions,
        "dominant_factor": dominant,
        "biggest_drag": drag,
        "composite_score": composite,
        "verdict": verdict,
        "confidence": confidence,
        "gates_triggered": gates,
        "severe_gates": severe_seats,
        "gate_downgraded_go": gate_downgraded_go,
        "gate_downgraded_kill": gate_downgraded_kill,
        "tension": tension,
        "score_spread": spread,
        "confidence_spread": confidence_spread,
        "headline": headline,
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
    mode_tag = "grounded customer" if r.get("customer_grounded") else "default weights"
    out.append(f"Roast Verdict Synthesis (5-angle panel -> one call; {mode_tag})")
    out.append("=" * 64)
    s = r["scores"]
    out.append(
        f"  Critic {_fmt(s['critic'])} · Champion {_fmt(s['champion'])} · "
        f"Analyst {_fmt(s['analyst'])} · Investigator {_fmt(s['investigator'])} · "
        f"Customer {_fmt(s['customer'])}"
    )
    out.append(
        "  Centered lift/drag: "
        + " | ".join(
            f"{k} {'+' if v > 0 else ''}{_fmt(v)}" for k, v in r["centered_contributions"].items()
        )
    )
    out.append(
        f"  Composite: {_fmt_composite(r['composite_score'])}/10   "
        f"(lift: {r['dominant_factor'] or 'none'}, drag: {r['biggest_drag'] or 'none'})"
    )
    out.append("")
    out.append(f"  VERDICT: {r['verdict']}    Confidence: {r['confidence']}")
    out.append("")
    for line in _wrap(r["headline"], 60):
        out.append(f"  {line}")
    if r["gates_triggered"]:
        out.append("")
        out.append("  Gates triggered (these veto a GO and can force KILL):")
        for g in r["gates_triggered"]:
            for j, line in enumerate(_wrap(g, 56)):
                out.append(f"    {'- ' if j == 0 else '  '}{line}")
    if r["tension"]:
        out.append("")
        out.append("  Real tension to resolve:")
        for line in _wrap(r["tension"], 58):
            out.append(f"    {line}")
    out.append("")
    out.append("  Reminder: this fixes the CALL. The Judge still writes the prose,")
    out.append("  the money read, and the cheapest test.")
    return "\n".join(out)


SAMPLE: dict[str, float] = dict(critic=4, champion=8, analyst=7, investigator=5, customer=6)


def main(argv: list[str]) -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--critic", type=float, help="Critic score 1-10 (high = survives the attack)")
    p.add_argument("--champion", type=float, help="Champion score 1-10 (high = big upside)")
    p.add_argument("--analyst", type=float, help="Analyst score 1-10 (high = logic holds)")
    p.add_argument("--investigator", type=float, help="Investigator score 1-10 (high = market agrees)")
    p.add_argument("--customer", type=float, help="Customer score 1-10 (high = would pay)")
    p.add_argument(
        "--customer-grounded",
        action="store_true",
        help="Opt-in 0.30 Customer weight when backed by real buyer evidence (not role-play alone)",
    )
    p.add_argument("--sample", action="store_true", help="Run the embedded sample")
    p.add_argument("--output-format", choices=["human", "json"], default="human")
    args = p.parse_args(argv)

    if args.sample:
        vals = SAMPLE
    elif all(
        v is not None
        for v in (args.critic, args.champion, args.analyst, args.investigator, args.customer)
    ):
        vals = dict(
            critic=args.critic,
            champion=args.champion,
            analyst=args.analyst,
            investigator=args.investigator,
            customer=args.customer,
        )
    else:
        p.print_help()
        print(
            "\nerror: provide all five scores "
            "(--critic --champion --analyst --investigator --customer) or --sample",
            file=sys.stderr,
        )
        return 2

    try:
        result = synthesize(**vals, customer_grounded=args.customer_grounded)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.output_format == "json":
        print(json.dumps(result, indent=2))
    else:
        print(render_human(result))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
