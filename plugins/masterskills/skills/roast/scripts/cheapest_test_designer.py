#!/usr/bin/env python3
"""cheapest_test_designer.py — Turn the riskiest assumption into a concrete, time-boxed test.

The single most important output of `/roast` is the cheapest test: the smallest, fastest thing the
user can do to validate the riskiest assumption BEFORE building anything. This tool maps the risk
category the panel surfaced to a concrete, time-boxed experiment with an explicit pass/fail signal,
so the Judge proposes a falsifiable test instead of "go talk to some users."

Risk categories (the riskiest assumption usually falls into exactly one):
    demand          — will anyone want/use this at all?
    price           — will they pay (commercial) or is the cost/quota worth it (internal)?
    feasibility     — can the thing actually be delivered reliably?
    differentiation — why this over the incumbent, current tool, or doing nothing?
    channel         — can you reach the buyer affordably or trigger it reliably in daily workflow?
    retention       — will they come back / keep using it after novelty fades?

Modes:
    commercial  — default; lean-startup / demand-testing templates (smoke test, pre-sale, concierge)
    internal    — non-SaaS templates for internal tools, skills, scripts, and workflow bets

NO LLM CALLS. Deterministic lookup keyed by risk category and mode.

Usage:
    python cheapest_test_designer.py --risk demand
    python cheapest_test_designer.py --risk price --price 99
    python cheapest_test_designer.py --mode internal --risk differentiation
    python cheapest_test_designer.py --sample
    python cheapest_test_designer.py --sample --output-format json
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from typing import Any

VALID_MODES = ("commercial", "internal")

COMMERCIAL_TESTS: dict[str, dict[str, str]] = {
    "demand": {
        "name": "Smoke-test landing page + paid traffic",
        "do": (
            "Stand up a one-page site stating the promise and a single email-capture CTA. "
            "Send $50-100 of targeted ads (or one post to where the buyer already gathers) at it."
        ),
        "cost": "$50-100 + a few hours",
        "pass": "Visitor->email signup >= 10-15% AND cost-per-signup below your target CAC.",
        "fail": "<5% signup, or signups cost more than the customer is worth. The pull isn't there.",
        "time": "24-48 hours",
    },
    "price": {
        "name": "Pre-sell before you build",
        "do": (
            "Ask for the money now. A real payment link, a paid pilot, or a counter-signed LOI "
            "with a number on it. A fake pricing page that measures 'Buy' clicks is the weak "
            "version; an actual charge is the strong one."
        ),
        "cost": "$0-50 (Stripe link / form)",
        "pass": "At least one real prepayment or signed commitment from a stranger (not a friend).",
        "fail": "Lots of 'I'd totally use this' and zero wallets out. Interest is not demand.",
        "time": "48 hours of outreach",
    },
    "feasibility": {
        "name": "Concierge / Wizard-of-Oz",
        "do": (
            "Deliver the outcome by hand for 1-3 real users with no product behind it. You are "
            "the algorithm. Prove the value is real and the work is doable before automating it."
        ),
        "cost": "Your time only",
        "pass": "You can deliver the promised outcome manually and the user finds it worth paying for.",
        "fail": "Even by hand the outcome is weak, or it takes so long the economics can never work.",
        "time": "1-2 days per user",
    },
    "differentiation": {
        "name": "5 head-to-head buyer interviews",
        "do": (
            "Talk to 5 people who currently use the incumbent or do nothing. Ask what they use, "
            "what they hate, and what would make them switch. Show your wedge and watch the reaction."
        ),
        "cost": "$0-50 in incentives",
        "pass": "A repeated, specific reason to switch that the incumbent structurally can't copy fast.",
        "fail": "They shrug, or 'good enough' keeps winning. A feature is not a wedge.",
        "time": "1-2 days to schedule + run",
    },
    "channel": {
        "name": "Single-channel reachability spike",
        "do": (
            "Pick ONE channel (cold email batch, one community post, one creator DM) and run it "
            "once. Measure whether you can get the exact buyer to respond at a sane cost."
        ),
        "cost": "$0-100",
        "pass": "A repeatable reply/click rate that implies you can reach buyers below CAC at scale.",
        "fail": "Crickets, or the only way to reach them is a channel you can't afford to repeat.",
        "time": "24-48 hours",
    },
    "retention": {
        "name": "One-week concierge retention probe",
        "do": (
            "Deliver the value manually to a handful of users for a week and watch unprompted "
            "repeat use. The question isn't 'did they try it' — it's 'did they come back.'"
        ),
        "cost": "Your time only",
        "pass": "Users return without being nudged, or ask for the next session themselves.",
        "fail": "One-and-done. Novelty, not habit. A leaky bucket no growth can outrun.",
        "time": "5-7 days (lightweight)",
    },
}

INTERNAL_TESTS: dict[str, dict[str, str]] = {
    "demand": {
        "name": "3-run manual trigger log",
        "do": (
            "Run the proposed workflow by hand (or with a single prompt) on the next 3 real "
            "occasions the problem occurs. Log whether you reach for it vs bypassing it."
        ),
        "cost": "$0 + 1-2 hours",
        "pass": "Used unprompted on >= 2 of 3 real tasks and removes measurable friction or errors.",
        "fail": "Bypassed in favor of existing habits, or no real trigger appears within 48 hours.",
        "time": "24-48 hours",
    },
    "price": {
        "name": "Budgeted A/B cost-vs-baseline shootout",
        "do": (
            "Run 3 real tasks through the proposed approach vs your current baseline; measure "
            "wall-clock time, API/OAuth quota, and maintenance overhead side by side."
        ),
        "cost": "$0-10 in API/quota + 1-2 hours",
        "pass": "Delivers >= 1 concrete win on >= 2 of 3 tasks inside your time/quota ceiling.",
        "fail": "Costs more time or quota than baseline without a decision-changing quality upgrade.",
        "time": "24-48 hours",
    },
    "feasibility": {
        "name": "Thin vertical-slice prototype on real inputs",
        "do": (
            "Build the smallest end-to-end slice (no polish, no config layer) and run it on 3 real "
            "messy inputs from your actual workspace, including 1 known edge case."
        ),
        "cost": "Your time only (2-4 hours)",
        "pass": "Completes all 3 real inputs end-to-end with deterministic checks and no manual rescue.",
        "fail": "Breaks on real data, hits platform limits, or needs brittle manual workarounds.",
        "time": "24-48 hours",
    },
    "differentiation": {
        "name": "3-decision head-to-head shootout vs current tool",
        "do": (
            "Pick 3 real items from your backlog and run both the proposed approach and your best "
            "existing alternative (current skill, script, or 1-shot prompt) on the same inputs."
        ),
        "cost": "$0 + 1-2 hours",
        "pass": "Surfaces >= 1 action-changing blind spot missed by the baseline on >= 2 of 3 cases.",
        "fail": "Baseline matches or beats it on >= 2 of 3 cases — keep the baseline, skip the build.",
        "time": "24-48 hours",
    },
    "channel": {
        "name": "Zero-friction trigger placement test",
        "do": (
            "Wire one minimal entry point (alias, hook, or checklist line) directly into where you "
            "already work and track real invocations over 3 normal sessions."
        ),
        "cost": "$0 + 30 minutes",
        "pass": "Invoked naturally in >= 2 of 3 sessions without needing an external reminder.",
        "fail": "Forgotten or skipped because context-switching costs too much friction.",
        "time": "24-48 hours",
    },
    "retention": {
        "name": "One-week daily-driver probe",
        "do": (
            "Use the minimal version in normal work for 5-7 days without forcing it; log every "
            "unprompted invocation vs fallback to your old habit."
        ),
        "cost": "Your time only",
        "pass": "Still reached for unprompted on days 5-7 and you would notice immediately if deleted.",
        "fail": "Abandoned after day 2 once setup novelty fades — archive it.",
        "time": "5-7 days (lightweight)",
    },
}

TESTS = COMMERCIAL_TESTS
TESTS_BY_MODE: dict[str, dict[str, dict[str, str]]] = {
    "commercial": COMMERCIAL_TESTS,
    "internal": INTERNAL_TESTS,
}

ALIASES: dict[str, str] = {
    "willingness-to-pay": "price",
    "wtp": "price",
    "pricing": "price",
    "cost": "price",
    "quota": "price",
    "want": "demand",
    "market": "demand",
    "pull": "demand",
    "build": "feasibility",
    "technical": "feasibility",
    "delivery": "feasibility",
    "moat": "differentiation",
    "competition": "differentiation",
    "competitor": "differentiation",
    "distribution": "channel",
    "reach": "channel",
    "acquisition": "channel",
    "churn": "retention",
    "repeat": "retention",
}


def _fmt_price(price: float) -> str:
    if price == int(price):
        return f"${int(price)}"
    fixed = f"{price:.2f}"
    if float(fixed) == price:
        return f"${fixed}"
    return f"${price:.6f}".rstrip("0").rstrip(".")


def _price_feedback(key: str, price: float | None, mode: str) -> tuple[str, str]:
    if price is None:
        return "", ""
    price_str = _fmt_price(price)
    if key != "price":
        warning = (
            f"--price {price_str} was provided, but risk category is '{key}' (not 'price'); "
            "price only parameterizes the 'price' test."
        )
        return "", warning
    if mode == "internal" and price == 0:
        return (
            "Cash budget is $0: track time and API/OAuth quota as the real cost ceiling "
            "against your current baseline.",
            "",
        )
    if mode == "internal":
        return (
            f"Cap experiment spend at {price_str} (cash or API credits). If it cannot beat "
            f"your baseline inside {price_str}, stop before scaling.",
            "",
        )
    if price == 0:
        return (
            "Price is $0: you cannot test willingness-to-pay with a free offer. Test a real "
            "commitment instead (workflow migration, data import, or refundable deposit), or "
            "switch to --risk demand / --mode internal.",
            "",
        )
    return (
        f"Charge the real number: {price_str}. If a stranger won't pay {price_str} today, "
        "discounting later won't save it — fix the value, not the price.",
        "",
    )


def design(risk: str, price: float | None = None, *, mode: str = "commercial") -> dict[str, Any]:
    if mode not in VALID_MODES:
        return {"error": f"unknown mode '{mode}'", "valid_modes": list(VALID_MODES)}

    if price is not None:
        if isinstance(price, bool) or not isinstance(price, (int, float)):
            return {"error": f"invalid price '{price}': must be a finite number >= 0"}
        price = float(price)
        if not math.isfinite(price) or price < 0:
            return {"error": f"invalid price '{price}': must be a finite number >= 0"}
        if price == 0:
            price = 0.0

    key = risk.strip().lower()
    key = ALIASES.get(key, key)
    catalog = TESTS_BY_MODE[mode]
    if key not in catalog:
        return {
            "error": f"unknown risk category '{risk}'",
            "valid": sorted(catalog.keys()),
            "aliases": ALIASES,
        }

    t = dict(catalog[key])
    note, warning = _price_feedback(key, price, mode)

    return {
        "mode": mode,
        "risk_category": key,
        "test": t["name"],
        "what_to_do": t["do"],
        "cost": t["cost"],
        "pass_signal": t["pass"],
        "fail_signal": t["fail"],
        "time_box": t["time"],
        "note": note,
        "warning": warning,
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
    if "error" in r:
        if "valid" in r:
            return f"error: {r['error']}\nvalid categories: {', '.join(r['valid'])}"
        if "valid_modes" in r:
            return f"error: {r['error']}\nvalid modes: {', '.join(r['valid_modes'])}"
        return f"error: {r['error']}"

    out: list[str] = []
    out.append(f"Cheapest Test — risk: {r['risk_category'].upper()} ({r['mode']} mode)")
    out.append("=" * 60)
    out.append(f"  Test: {r['test']}")
    out.append(f"  Time box: {r['time_box']}   Cost: {r['cost']}")
    out.append("")
    out.append("  Do this:")
    for line in _wrap(r["what_to_do"], 56):
        out.append(f"    {line}")
    out.append("")
    out.append("  PASS if:")
    for line in _wrap(r["pass_signal"], 56):
        out.append(f"    {line}")
    out.append("  FAIL if:")
    for line in _wrap(r["fail_signal"], 56):
        out.append(f"    {line}")
    if r["note"]:
        out.append("")
        for line in _wrap(r["note"], 58):
            out.append(f"  {line}")
    if r["warning"]:
        out.append("")
        for line in _wrap(f"Warning: {r['warning']}", 58):
            out.append(f"  {line}")
    return "\n".join(out)


def main(argv: list[str]) -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument(
        "--risk",
        help="Riskiest assumption category: "
        "demand | price | feasibility | differentiation | channel | retention",
    )
    p.add_argument("--price", type=float, help="Intended price or budget cap >= 0 (sharpens the price test)")
    p.add_argument("--mode", choices=VALID_MODES, default="commercial", help="Test template mode (default: commercial)")
    p.add_argument("--sample", action="store_true", help="Run the embedded sample")
    p.add_argument("--output-format", choices=["human", "json"], default="human")
    args = p.parse_args(argv)

    if args.sample:
        risk, price = "price", 99.0
    elif args.risk:
        risk, price = args.risk, args.price
    else:
        p.print_help()
        print("\nerror: provide --risk <category> or --sample", file=sys.stderr)
        return 2

    result = design(risk, price, mode=args.mode)
    if args.output_format == "json":
        print(json.dumps(result, indent=2))
    else:
        print(render_human(result))
    return 0 if "error" not in result else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
