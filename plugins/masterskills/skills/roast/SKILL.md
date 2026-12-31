---
name: roast
description: "Stress-test ideas to GO, RESHAPE, or KILL"
argument-hint: "[the idea to roast]"
license: MIT
metadata:
  version: 2.0.1
  build_pattern: "Path-B persona skill — 2-stage adversarial panel + deterministic verdict tools"
  distinct_from: "grill-me (interrogates a plan, no verdict); adversarial-reviewer (hostile PR/diff review, not idea validation); step-back-reflect (mid-thread direction audit)"
---

# Roast — 5-Angle Idea Panel → One Verdict

> **TLDR;ELI5:** Like pitching to five blunt friends, a skeptic, a fan, a numbers nerd, a detective, and a grounded buyer, before a judge makes the call.

> **Portability:** Reasoning-led skill with 3 zero-dep stdlib Python tools. No external APIs or LLM calls inside scripts. Works in Antigravity, Claude Code CLI, and cloud/web sandboxes. The panel does the depth; the Judge does the call.

## What this does

Most AI assistants default to agreeing with you. `/roast` is the opposite. It convenes five independent reviewers — **The Critic, The Champion, The Analyst, The Investigator, and The Customer** — who attack and stress-test an idea from non-overlapping angles, then a Judge synthesizes everything into one honest **GO / RESHAPE / KILL** verdict and a falsifiable cheapest test.

Use it before sinking time or money into a commercial offer (`--mode commercial`, default) or an internal tool, skill, or workflow bet (`--mode internal`).

## Step 1 — Frame the idea

If `$ARGUMENTS` contains the idea, start there. Ask only what hasn't already been provided, in one tight batch (3-4 questions max):

1. **The idea** in one or two sentences (what it is, what it does).
2. **Who it's for** — target buyer (`commercial`) or target user/operator (`internal`).
3. **Money / cost** — price + business model (required for `commercial`; optional cost/quota/ROI for `internal`).
4. **Your edge** — relevant skills, audience, or existing assets you already have.
5. **Constraints** *(optional)* — budget, timeline, quota ceiling, or time-to-first-dollar.

If the user says "just run it" or gives enough already, skip the questions and proceed. One round, then run the panel.

Assemble the shared brief with `scripts/brief_builder.py` before spending subagent calls:

```bash
# Commercial offer (default). In PowerShell 5.1, single-quote dollar amounts ('$99/mo SaaS')
# so $99 is not expanded as an empty PowerShell variable.
python scripts/brief_builder.py \
  --idea "AI that drafts grant applications for small nonprofits from a 10-min intake call" \
  --who "1-3 person nonprofits with no grant writer" \
  --money '$99/mo SaaS' --edge "I ran a nonprofit for 8 years" \
  --constraints "bootstrapped, first dollar in 30 days"

# Internal tool / skill / workflow bet (money is optional)
python scripts/brief_builder.py --mode internal \
  --idea "Local pre-commit complexity gate for Python skills" \
  --who "Solo engineer maintaining 30 agent skills" \
  --edge "Already maintain the shared test harness and CI scripts" \
  --constraints "must finish in <2 hours, zero external deps"
```

Paste the resulting brief verbatim into every panelist's prompt so all five judge the exact same premise.

## Step 2 — Run the 2-stage grounded panel (4 parallel + 1 grounded)

Why 2 stages instead of 5 blind seats: role-played customers hallucinate willingness-to-pay when ungrounded in real competitor pricing. Running **The Investigator** in Stage 2a and feeding its verified market prices into **The Customer** in Stage 2b anchors the buyer to real alternatives while preserving independence across the first four lenses.

Every panelist returns: a one-line stance, their 3-5 sharpest points, the single most important thing the user must hear, and a **1-10 score** on their own dimension (**1 = walk away / fatal flaw, 10 = no-brainer / survives every test**).

### Stage 2a — Launch 4 independent seats in parallel (one single turn)

**1. The Critic — "What kills this?"**
> You are The Critic on an idea panel. Assume this idea fails. Find the fatal flaws, the fastest way it dies, and the load-bearing assumptions that are probably wrong. Be ruthless and specific. No hedging, no "but it could work." Attack the weakest points. Return a 1-10 score where **1 = fatal flaw / walk away** and **10 = survives every attack / rock-solid** (do NOT invert the scale). THE BRIEF: [brief]

**2. The Champion — "What's the 10x upside?"**
> You are The Champion on an idea panel. Make the strongest possible case FOR this idea. Find the biggest upside, the 10x version, and the adjacent leverage the founder isn't seeing. Be specific about where real money or time-savings compound. Return a 1-10 score (1 = tiny upside, 10 = massive asymmetric upside). THE BRIEF: [brief]

**3. The Analyst — "Does the logic actually hold?" (no web)**
> You are The Analyst on an idea panel. Use NO outside research and NO web. Reason purely from first principles: does the core mechanism make sense, do the incentives line up, does the math hold in theory? Return a 1-10 score (1 = broken in principle, 10 = airtight logic). THE BRIEF: [brief]

**4. The Investigator — "What does the real market say?" (web search)**
> You are The Investigator on an idea panel. Use web search. Bring real-world evidence: existing competitors or open-source alternatives, demand signals, verified pricing, and whether real-world precedent validates or contradicts the premise. Cite what you find, including competitor names and exact prices so The Customer can compare them. Return a 1-10 score (1 = market contradicts this, 10 = strongly validated wedge). THE BRIEF: [brief]

### Stage 2b — Launch The Customer grounded with Investigator's market facts

**5. The Customer — "Would I actually pay / switch?"**
> You are The Customer on an idea panel. Role-play the exact target buyer (or internal user/operator in `internal` mode) described in the brief, in first person. Compare this offer directly against the real alternatives and prices found by The Investigator below — including "keep doing nothing." Would you actually pay (or switch workflows) today? What is your real objection? Be an honest, skeptical buyer, not a cheerleader. Return a 1-10 score (1 = hard pass, 10 = paying/switching today). THE BRIEF: [brief] REAL ALTERNATIVES & PRICES (from Investigator): [investigator competitor/price summary]

### Seat Routing & Cross-Model Diversity (Target `< 2.0x` AG OAuth Quota)

- **Default local routing (`1.31x-1.73x` vs 1x `N2`):** Run **Critic** + **Analyst** on Claude Max OAuth (`$0` Antigravity OAuth), **Champion** + **Customer** on `H1`, and **Investigator** + **Judge** either as Host `N2` running Investigator search before reading Stage 2a outputs (`1.31x-1.51x`) or `H2` Investigator + `N2` Judge (`1.73x`). Never burn `xhigh` or `Argon` on panel seats.
- **Exact lean `claude -p` invocation (saves `-98.9%` Max tokens, ~10-13s parallel):** Invoke via Python `subprocess.run` (avoids PowerShell 5.1 stripping empty `""` args) with `--tools "" --no-session-persistence --disable-slash-commands --strict-mcp-config --setting-sources "" --system-prompt "..." --effort medium --model sonnet`. This preserves Claude Max OAuth (unlike `--bare`) while eliminating `CLAUDE.md` and `SessionStart` hook injection (`CLAUDE_OFFLOAD_API_KEY` is optional).
- **Cloud / no-CLI & quick-triage fallback:** Spawning 5 native cloud subagents hits `3.46x` (`> 3x` ceiling); in cloud-only runtimes or obvious Gate-fail internal ideas, run `/grill-me` + a web-grounded 1-shot pre-mortem (`1.0x`) instead, reserving `/roast` for commercial, legal/platform-rule, or sunk-cost bets.

## Step 3 — Call the verdict

Once all five return, YOU act as the Judge. **Do not average the scores.** Run them through `scripts/verdict_synthesizer.py` so the call is reproducible weighting + non-compensatory gates, then resolve the panel's real tension in prose:

```bash
python scripts/verdict_synthesizer.py \
  --critic 4 --champion 8 --analyst 7 --investigator 5 --customer 6
```

- **Default weights (synthetic Customer):** `Investigator 0.30 · Critic 0.25 · Analyst 0.20 · Customer 0.15 · Champion 0.10`.
- **Grounded Customer opt-in (`--customer-grounded`):** Pass `--customer-grounded` **only** when the Customer score reflects real buyer interviews or observed willingness-to-pay (not LLM role-play alone); this elevates Customer to `0.30` (`Customer 0.30 · Critic 0.25 · Investigator 0.20 · Analyst 0.15 · Champion 0.10`).
- **Four hard veto gates (never GO if triggered):** `customer <= 3` (Demand), `critic <= 2` (Fatal Flaw), `analyst <= 2` (Broken Logic), `investigator <= 2` (Market Contradiction).
- **Severe-gate KILL rules:** Any single core seat (`investigator`, `critic`, `analyst`, `customer`) `<= 2` with composite `< 5.5`, OR `>= 2` core seats `<= 2` at any composite, forces `KILL`.
- **Centered lift/drag & trimmed confidence:** Lift/drag uses `w_i * (s_i - 5.5)`; confidence uses the 4 core seats (excluding forced-bull Champion) so unanimous core KILLs are not mislabeled `low` confidence.

Fold in the **money / effort read** yourself, then design the cheapest falsifiable test from the single riskiest assumption:

```bash
# Commercial offer
python scripts/cheapest_test_designer.py --risk price --price 99

# Internal tool / workflow bet
python scripts/cheapest_test_designer.py --mode internal --risk differentiation
```

Output the verdict in this exact shape:

```
## THE VERDICT: GO / RESHAPE / KILL
Confidence: [low / medium / high]

**The call in one line:** [the decision, plainly]

**Why:** [2-3 sentences resolving the panel's tension]

**Biggest risk:** [the single thing most likely to kill it]
**Biggest upside:** [the strongest reason to do it]

**Money read:** [price or quota/time cost, time-to-first-value, can they ship fast]

**The cheapest test:** [smallest, fastest falsifiable test, cost, time box, and PASS/FAIL line]

**If RESHAPE:** [the specific pivot that fixes the fatal flaw while keeping the upside]
```

Then list the five panel scores in one line: `Critic X/10 · Champion X/10 · Analyst X/10 · Investigator X/10 · Customer X/10`.

## Tooling

| Script | Role |
|---|---|
| `scripts/brief_builder.py` | Normalizes inputs into one shared brief (`--mode commercial\|internal`); flags missing/thin fields before convening the panel. |
| `scripts/verdict_synthesizer.py` | Epistemically weighted call (`--customer-grounded` opt-in), 4 veto gates + severe-gate KILL rules, centered lift/drag, trimmed confidence → GO / RESHAPE / KILL. |
| `scripts/cheapest_test_designer.py` | Maps riskiest assumption (`demand\|price\|feasibility\|differentiation\|channel\|retention`) + `--mode commercial\|internal` to a falsifiable test with pass/fail signals. |
| `scripts/test_roast_scripts.py` | Zero-dep `unittest` + `pytest` suite verifying all invariants including exhaustive 100k-grid monotonicity. |

## References

- [`references/adversarial_panel_canon.md`](references/adversarial_panel_canon.md) — why a diverse 2-stage grounded panel beats one polite reviewer
- [`references/verdict_synthesis_method.md`](references/verdict_synthesis_method.md) — epistemic weighting, 4 veto gates, severe-gate KILL rules, centered lift/drag, and trimmed confidence
- [`references/cheapest_test_canon.md`](references/cheapest_test_canon.md) — falsifiable commercial & internal experiments before building

## Assets

- [`assets/roast_brief_worksheet.md`](assets/roast_brief_worksheet.md) — fillable brief worksheet (`commercial` & `internal`)
- [`assets/example_roast_verdict.md`](assets/example_roast_verdict.md) — full worked roast (brief → 5 scores → tension → verdict → cheapest test)

## Rules

- Every reviewer stays in character. None hedges or softens. The value is in the friction.
- The Judge must make an actual call. "It depends" is not a verdict. Pick GO, RESHAPE, or KILL and own it.
- **Do not average the scores.** Run `verdict_synthesizer.py` and resolve the tension it names.
- The cheapest test is the most important output — always specify the concrete PASS and FAIL line.
- Keep the final verdict skimmable. The panel does the depth; the Judge does the decision.

## Anti-Patterns To Reject

- Softening a KILL to spare feelings ("there's definitely something here…").
- Passing `--customer-grounded` for unverified LLM role-play instead of real buyer evidence.
- Letting forced-bull Champion override a landed Critic flaw, broken Analyst logic, or market contradiction.
- Ending on vague advice ("go validate it") without a measurable pass/fail threshold.
- Running the panel on a one-line brief so all five argue past each other.

## Distinct From (don't reach for the wrong tool)

- **`grill-me`** — interrogates a plan one tough question at a time to reach shared understanding. It does not issue a GO/RESHAPE/KILL verdict. Roast judges; grill-me clarifies.
- **`adversarial-reviewer`** — 3-persona hostile code review for PRs and branch diffs. Use it on code changes; use `roast` before building.
- **`step-back-reflect`** — mid-thread check on direction, bias, and plan drift during an active task.

---

**Version:** 2.0.1
**Build pattern:** Path-B persona skill — 2-stage grounded adversarial panel + deterministic verdict tooling.
