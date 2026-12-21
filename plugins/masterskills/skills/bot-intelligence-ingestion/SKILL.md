---
name: bot-intelligence-ingestion
description: "Turns videos, guides, and logs into better bot decisions. Checks every claim against real data first, so the bot never learns made-up rules. For building or tuning any bot."
license: MIT
metadata:
  version: 1.0.0
  category: Bot Engineering
---

# Bot Intelligence Ingestion

> **TLDR;ELI5:** Like a fact-checker for a game bot's brain: it reads tips from videos and guides, but only trusts the ones the real game data backs up.

## Description

Analyze unstructured external content (videos, transcripts, wikis, guides, telemetry logs, replays) alongside runtime ground truth to create or refine any bot's intelligence engine without hallucinated mechanics, split-brain rules, or spec-vs-code drift.

## Features

- **Authority-tiered ingestion** — Separates Tier 1 ground truth (APIs, schemas, binaries, catalogs), Tier 2 empirical evidence (replays, videos, telemetry), and Tier 3 heuristics (guides, wikis).
- **Ground-truth verification gate** — Detects ghost entity IDs, schema errors, and cross-source contradictions with deterministic precedence (`Tier 1 > Tier 2 > Tier 3`).
- **Drift & split-brain auditing** — Flags duplicate rule definitions across modules, unwired proposals, missing test links, and dropped safety invariants.
- **Zero-dependency CLI scripts** — Stdlib-only Python validators emitting human-readable text or JSON for CI integration.

## Usage

Run both scripts against a JSON bundle or JSONL stream before and after editing bot intelligence:

```bash
python scripts/audit_evidence.py <bundle.json|claims.jsonl> [--ground-truth catalog.json] [--json]
python scripts/check_policy_drift.py <bundle.json|stream.jsonl> [--target-dir <bot_src>] [--json]
```

## Examples

```bash
# Audit extracted trading-bot claims against ground truth
python scripts/audit_evidence.py assets/sample_trading_bot.json --json

# Verify proposals have SSOT wiring, tests, and preserved safety invariants
python scripts/check_policy_drift.py assets/sample_trading_bot.json --json
```

## Workflows

Execute all six stages in order. Never skip ground-truth verification.

1. **Ingest & classify sources** — Tag each source Tier 1, 2, or 3 and cache normalized claims in JSON/JSONL with exact provenance (`source_id`, `evidence_ref`).
2. **Verify against ground truth** — Tag each claim `VERIFIED`, `CONFLICT`, `UNVERIFIED`, or `STALE`. Run `scripts/audit_evidence.py`. Hard rule: never code logic against `UNVERIFIED` or `CONFLICT` entities; fix ground truth or reject the claim first.
3. **Map the decision surface** — Trace `sensors -> state/catalog -> policy/planner -> executor`. Assign one Single Source of Truth (SSOT) per rule class and inspect catalog/data compilers so rebuilds never drop verified fields.
4. **Synthesize & prune proposals** — Consolidate evidence into atomic, falsifiable proposals declaring `evidence_ids`, `target_layer`, `target_module`, `preserves_invariants`, and `test_ref`. Prefer config/table updates over custom code branches.
5. **Implement surgically** — Apply one atomic upgrade at a time in the SSOT layer. Keep data/sensor fixes decoupled from policy changes. Add deterministic regression tests for positive behavior, boundaries, and entity parity.
6. **Audit drift & evaluate KPIs** — Run `scripts/check_policy_drift.py` (with `--target-dir <src>` for live source verification). Measure before/after KPIs with explicit sample sizes (`k / n`) on replays or bounded live runs before keeping the change.

## Hard guardrails

- **No unverified promotions** — Block any proposal backed by `UNVERIFIED`, `CONFLICT`, or `STALE` claims.
- **Single source of truth** — Reject duplicate rule definitions across modules; split-brain logic drifts silently.
- **Invariant preservation** — Every upgrade must explicitly preserve non-negotiable safety limits (spend caps, rate limits, risk ceilings, irreversibility locks).
- **Data-first fixes** — Fix broken sensors, schemas, or catalogs before adding policy heuristics to work around them.

## Output contract

Deliver four artifacts per ingestion cycle:

```text
1. Evidence ledger   (JSON/JSONL claims with authority tier + verification status)
2. Audit report      (audit_evidence.py output: ghost IDs, conflicts, READY/BLOCKED)
3. Drift report      (check_policy_drift.py output: split-brain, unwired rules, invariants)
4. Evaluation delta  (before/after KPIs + sample size + regression results + KEEP/TUNE/REVERT)
```

## References

- Ingestion architecture, authority tiers, caching, and cross-domain mapping: [references/ingestion-pipeline.md](references/ingestion-pipeline.md)
- Ground-truth verification, conflict resolution, and adversarial drift auditing: [references/verification-and-drift.md](references/verification-and-drift.md)
- Replay/live KPI evaluation, statistical gates, and safety guardrails: [references/evaluation-and-guardrails.md](references/evaluation-and-guardrails.md)
