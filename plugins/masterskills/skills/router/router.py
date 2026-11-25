#!/usr/bin/env python3
"""Deterministic first-pass task router for the `router` skill.

Classifies a task description into a model tier (haiku / sonnet / opus / fable)
and an effort level (low / medium / high / max), with a one-line reason.

Usage:
    python router.py "task text"                      # route one task
    python router.py "task text" --opus-failures 2    # escalation input
    python router.py --test tests.json                # run the test table
"""
import argparse
import json
import re
import sys

TIERS = ["haiku", "sonnet", "opus", "fable"]

# Each signal: (regex, weight). Patterns match on lowercased text with word boundaries.
SIGNALS = {
    "haiku": [
        (r"\b(typo|spelling|grammar)\b", 3),
        (r"\b(readme|docstring|changelog|comment|docs?|documentation)\b", 2),
        (r"\b(format|reformat|prettier|black|lint fix|indent(ation)?)\b", 3),
        (r"\b(rename|move|copy|delete) (a |the |this )?(file|folder|directory)\b", 3),
        (r"\bboilerplate|scaffold|stub|template\b", 2),
        (r"\b(syntax error|missing (semicolon|bracket|paren|colon|comma))\b", 3),
        (r"\b(summari[sz]e|read|scan|grep|tail|parse|analy[sz]e)\b.*\b(logs?|output)\b", 3),
        (r"\blog analysis\b", 3),
        (r"\b(bump|update) (the )?version\b", 2),
        (r"\badd (unit )?tests? for\b", 1),
    ],
    "sonnet": [
        (r"\b(implement|build|add) (a |an |the )?(feature|endpoint|component|page|form|command|flag|option)\b", 3),
        (r"\b(endpoint|rest api|graphql|api route|handler|controller)\b", 2),
        (r"\bimplement\b", 1),
        (r"\b(review|code review)\b", 2),
        (r"\b(refactor|clean ?up|extract (a |the )?(function|method|class|hook))\b", 2),
        (r"\b(debug|fix (the |this |a )?bug|failing test|stack ?trace|exception|traceback|error)\b", 2),
        (r"\b(security scan|vulnerabilit(y|ies)|audit dependencies)\b", 2),
        (r"\b(optimi[sz]e|speed up|re-?render(s|ing)?)\b", 1),
        (r"\b(component|hook|function|class|module|script)\b", 1),
        (r"\b(write|add) (unit |integration )?tests\b", 1),
    ],
    "opus": [
        (r"\b(architect(ure)?|system design|design (a|the|our) (system|service|platform|schema))\b", 4),
        (r"\b(multi-file|across (the )?(codebase|repo|services|modules|files)|entire (codebase|repo)|whole (codebase|repo))\b", 3),
        (r"\b(redesign|re-?architect|migrate|migration|rewrite)\b", 3),
        (r"\b(performance|latency|throughput|scal(ing|ability)|bottleneck|profiling|profile (the|this|it|cpu|memory))\b", 2),
        (r"\b(research|compare (approaches|options|frameworks)|trade-?offs?|evaluate)\b", 2),
        (r"\b(critical|production|prod|outage|incident|data loss|sev ?[012])\b", 3),
        (r"\b(plan|strategy|roadmap)\b", 1),
    ],
    "fable": [
        (r"\b(intermittent|flaky in prod|nondeterministic|non-deterministic|heisenbug|sporadic)\b", 3),
        (r"\b(race condition|deadlock|memory corruption|memory leak|heap corruption|use-after-free)\b", 3),
        (r"\b(root cause (is )?unknown|no one knows why|can'?t reproduce|cannot reproduce|unexplained)\b", 3),
        (r"\b(investigat(e|ion)|forensic|post-?mortem|deep dive)\b", 2),
        (r"\b(reverse[- ]engineer|undocumented (binary|protocol|format))\b", 3),
    ],
}

# Safety: any hit floors the tier at opus.
SAFETY = re.compile(
    r"\b(prod(uction)?|migration|drop table|delete (all|every)|rm -rf|force[- ]push|"
    r"auth(entication|orization)?|secrets?|credentials?|payments?|billing|pii|encryption|"
    r"permissions?|irreversible)\b"
)

# Complexity: file-count and scope hints.
FILE_COUNT = re.compile(r"\b(\d+|two|three|four|five|six|seven|eight|nine|ten|several|many|multiple) files\b")
WORDNUM = {"two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7,
           "eight": 8, "nine": 9, "ten": 10, "several": 4, "many": 8, "multiple": 3}
SINGLE_FILE = re.compile(r"\b(this|one|a single|the) (file|line|function)\b|\bin (test_|src/)?\S+\.(py|js|ts|tsx|go|rs|md|json|ya?ml)\b")

DOC_ONLY = re.compile(r"\b(typo|spelling|grammar|readme|docstring|changelog|comments?|docs|documentation)\b")

EFFORT = {"haiku": "low", "sonnet": "medium", "opus": "high", "fable": "max"}
SONNET_HIGH = re.compile(r"\b(debug|failing test|stack ?trace|traceback|exception|fix (the |this |a )?bug)\b")
OPUS_HIGH_ONLY = re.compile(r"\b(review|summari[sz]e|evaluate)\b")


def score(text):
    t = text.lower()
    scores, hits = {}, {}
    for tier, pats in SIGNALS.items():
        s, h = 0, []
        for pat, w in pats:
            m = re.search(pat, t)
            if m:
                s += w
                h.append(m.group(0))
        scores[tier], hits[tier] = s, h
    return t, scores, hits


def route(text, opus_failures=0):
    t, scores, hits = score(text)
    reasons = []

    # Escalation rule: Opus failed the coherence check twice on this task.
    if opus_failures >= 2:
        return {"model": "fable", "effort": "max",
                "reason": f"Opus failed coherence check {opus_failures}x on this task; escalate to Fable."}

    files = 0
    m = FILE_COUNT.search(t)
    if m:
        files = int(m.group(1)) if m.group(1).isdigit() else WORDNUM[m.group(1)]

    total = sum(scores.values())
    if total == 0:
        sm = SAFETY.search(t)
        why = f"safety-sensitive ('{sm.group(0)}')" if sm else "no task-type signal; unclear request"
        return {"model": "opus", "effort": "high", "reason": f"{why} -> Opus fallback."}

    # Fable needs a hard-investigation signal plus investigation framing, not just one buzzword.
    if scores["fable"] >= 5 or (scores["fable"] >= 3 and re.search(r"\b(investigat|why|root cause|figure out)", t)):
        return {"model": "fable", "effort": "max",
                "reason": f"Difficult investigation ({', '.join(hits['fable'])})."}

    # Pick highest-scoring tier among haiku/sonnet/opus; ties go to the more capable tier.
    order = ["haiku", "sonnet", "opus"]
    best = max(order, key=lambda k: (scores[k], order.index(k)))
    if scores[best] == 0:
        best = "opus"
    reasons.append(f"{best} signals: {', '.join(hits[best]) or 'fallback'}")

    # Complexity bumps.
    if files >= 3 and TIERS.index(best) < TIERS.index("opus"):
        best = "opus"
        reasons.append(f"{files} files touched -> opus")
    elif files == 2 and best == "haiku":
        best = "sonnet"
        reasons.append("2 files -> at least sonnet")

    # Haiku only when nothing heavier is present.
    if best == "haiku" and scores["sonnet"] >= 3 and not SINGLE_FILE.search(t):
        best = "sonnet"
        reasons.append("non-trivial code work outweighs doc/format signal")

    # Safety floor. Doc/comment-only edits never change behavior, so they skip it.
    sm = SAFETY.search(t)
    # A bare code noun ("function", "module") scores sonnet 1; any code action verb scores more.
    doc_only = best == "haiku" and DOC_ONLY.search(t) and scores["sonnet"] <= 1 and scores["opus"] == 0
    if sm and not doc_only and TIERS.index(best) < TIERS.index("opus"):
        best = "opus"
        reasons.append(f"safety-sensitive ('{sm.group(0)}') -> opus floor")

    effort = EFFORT[best]
    if best == "sonnet" and SONNET_HIGH.search(t):
        effort = "high"
    if best == "opus" and not sm and OPUS_HIGH_ONLY.search(t) and scores["opus"] < 4:
        effort = "medium"

    return {"model": best, "effort": effort, "reason": "; ".join(reasons)}


def run_tests(path):
    with open(path, encoding="utf-8") as f:
        cases = json.load(f)
    fails = 0
    print(f"{'#':>2}  {'expect':<14} {'got':<14} ok  prompt")
    for i, c in enumerate(cases, 1):
        r = route(c["prompt"], c.get("opus_failures", 0))
        exp = f"{c['model']}/{c['effort']}"
        got = f"{r['model']}/{r['effort']}"
        ok = exp == got
        fails += not ok
        print(f"{i:>2}  {exp:<14} {got:<14} {'Y' if ok else 'N'}   {c['prompt'][:70]}")
        if not ok:
            print(f"      reason: {r['reason']}")
    print(f"\n{len(cases) - fails}/{len(cases)} pass")
    return fails


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("task", nargs="?")
    ap.add_argument("--opus-failures", type=int, default=0)
    ap.add_argument("--test")
    a = ap.parse_args()
    if a.test:
        sys.exit(1 if run_tests(a.test) else 0)
    if not a.task:
        ap.error("task text or --test required")
    print(json.dumps(route(a.task, a.opus_failures)))


if __name__ == "__main__":
    main()
