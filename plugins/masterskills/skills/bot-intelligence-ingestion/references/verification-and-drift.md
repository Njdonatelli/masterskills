# Ground-Truth Verification & Adversarial Drift Auditing

This reference details how to verify ingested claims against ground truth, resolve conflicting sources, prevent split-brain intelligence, and run an adversarial audit before shipping bot upgrades.

## 1. Ground-Truth Verification Protocol

Before writing or modifying any bot decision rule, run `scripts/audit_evidence.py` and verify four conditions:

1. **Entity existence (zero ghost IDs)** — Every entity, action, symbol, or state identifier referenced in a claim must exist in the bot's Tier 1 ground-truth catalog or runtime schema. A single typo or obsolete ID creates dead rules that silently never fire.
2. **Compiler & rebuild integrity** — If the bot compiles a derived catalog from multiple upstream sources, inspect the builder code. Verify that re-running the compiler preserves all verified fields and does not overwrite manual patches or silently drop categories.
3. **Freshness check** — Compare extracted claims against the current environment version, API revision, or patch notes. Mark superseded rules `STALE` rather than deleting them so provenance remains traceable.
4. **Status gating** — Only claims tagged `VERIFIED` may back an `APPROVED` or `IMPLEMENTED` proposal. Claims tagged `UNVERIFIED` or `CONFLICT` must block promotion.

## 2. Conflict Resolution Matrix

When multiple active (non-`STALE`) sources disagree on the same `rule_key`, apply deterministic precedence:

| Conflicting Sources | Resolution Rule | Action Required |
|---|---|---|
| Tier 1 vs Tier 2 or Tier 3 | **Tier 1 wins** | Mark lower-tier claim `STALE` or `CONFLICT` with reason; keep Tier 1 value |
| Tier 2 vs Tier 3 | **Tier 2 wins** (if sample size & recency valid) | Verify environment version matches; mark Tier 3 commentary `STALE` |
| Tier 1 vs Tier 1 | **Manual escalation** | Bug in ground-truth extraction or schema drift between environments; halt and inspect |
| Tier 2 vs Tier 2 | **Context split or test** | Check whether claims apply to different regimes/modes; if same regime, run controlled replay/A/B test |
| Tier 3 vs Tier 3 | **Do not guess** | Gather Tier 1 or Tier 2 evidence; reject both until verified |

## 3. The Four Structural Failure Modes

Run `scripts/check_policy_drift.py` (with `--target-dir <src>` when checking live code) to catch these recurring defects:

### A. Split-Brain Intelligence
- **Symptom:** The same threshold, priority table, or allowlist exists in two files (for example, `planner.py` and `executor.py`, or `config.json` and hardcoded defaults in `policy.py`).
- **Failure:** One copy gets updated during ingestion while the other keeps executing legacy logic.
- **Fix:** Consolidate into one Single Source of Truth (SSOT) module or data table and import/read from it everywhere.

### B. Spec-vs-Implementation Drift
- **Symptom:** A synthesis document or proposal claims a rule is "implemented", yet the symbol is unused, never wired into the active decision loop, or gated behind an unreachable branch.
- **Fix:** Require every `APPROVED` proposal to bind to a verified `(module, symbol)` pair and a behavior-verifying `test_ref` that fails if the rule is removed.

### C. Ghost Identifiers & Unbacked Rules
- **Symptom:** Rules reference identifiers absent from ground truth, or legacy code carries hardcoded overrides with no evidence trail.
- **Fix:** Add automated catalog-parity tests asserting every ID referenced in policy/strategy tables exists in Tier 1 ground truth.

### D. Premature Heuristic Complexity
- **Symptom:** Adding bespoke `if/elif` branches for rare one-off observations from a single video or article.
- **Fix:** Apply a simplicity bar: prefer declarative data/weight updates over new control-flow branches, and require either Tier 1 confirmation or multi-sample Tier 2 evidence before adding conditional logic.

## 4. Adversarial Audit Checklist

Before merging any intelligence update, challenge the diff from three hostile viewpoints:

1. **Saboteur (Runtime Breakage):** What happens if the sensor returns null, stale, or out-of-range values for this new rule? Can the bot loop infinitely, deadlock, or thrash actions?
2. **Maintainer (Clarity & SSOT):** Is the rule defined in exactly one place? Can a newcomer trace why this threshold exists from `evidence_ids` without re-reading raw videos or threads?
3. **Safety Auditor (Trust & Blast Radius):** Could an external input (untrusted web text, opponent behavior, API anomaly) exploit the new heuristic to trigger spend, rate-limit bans, data loss, or irreversible actions?

## 5. Authoritative References

- Parnas, D. L. — *On the Criteria to Be Used in Decomposing Systems into Modules* (CACM) — single responsibility and information hiding to prevent split-brain logic.
- Meyer, B. — *Applying Design by Contract* (IEEE Computer) — explicit preconditions, invariants, and verifiable contracts between components.
- Breck, E., et al. — *The ML Test Score: A Rubric for ML Production Readiness and Technical Debt Reduction* (IEEE BigData) — data, schema, and model/policy parity tests.
- Hunt, A., & Thomas, D. — *The Pragmatic Programmer* (Addison-Wesley) — Don't Repeat Yourself (DRY) as single authoritative representation of knowledge.
- OWASP Foundation — *OWASP Top 10 & Automated Threat Handbook* — input validation, trust boundaries, and abuse-case auditing.
