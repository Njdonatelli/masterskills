# Evaluation Gates & Safety Guardrails

This reference defines how to verify that an intelligence upgrade genuinely improves bot performance without breaking safety invariants or overfitting to anecdotal content.

## 1. Three-Tier Validation Ladder

Promote changes through progressively realistic environments. Do not jump directly from external commentary to unconstrained live execution:

1. **Deterministic Unit & Parity Tests (Mandatory)**
   - Positive test: the bot selects the improved action under the target state.
   - Negative / boundary test: the rule does NOT fire outside its intended precondition (prevents over-triggering).
   - Ground-truth parity test: every entity ID, enum, or config key referenced by the rule resolves cleanly against Tier 1 ground truth.
2. **Offline Replay / Backtest / Simulation (Strongly Recommended)**
   - Run the updated intelligence against a fixed benchmark set of historical states, replays, or recorded scenarios.
   - Compare before vs after on identical inputs to isolate intelligence delta from environment variance.
   - Measure latency/CPU overhead alongside decision quality so slow heuristics do not cause timeouts.
3. **Controlled Live Verification (Canary / Bounded Run)**
   - Run under strict caps (time box, iteration cap, zero-spend or tiny notional limit, shadow mode when available).
   - Capture structured telemetry logs so live results feed back into Tier 2 empirical evidence for the next cycle.

## 2. Guarding Against False Signal & Overfitting

External content (highlight reels, viral strategy videos, cherry-picked trades) suffers from severe survivorship bias:

- **Minimum sample discipline:** Treat a single highlight clip or post as a hypothesis, not proof. Require either deterministic Tier 1 mechanics confirmation or multi-trial empirical lift before locking in a heuristic.
- **Confidence over point estimates:** Track win-rate/success-rate counts (`k / n`), not percentages alone. A jump from 60% to 75% over 8 trials is noise; report sample size alongside every KPI delta.
- **Regime stratification:** Evaluate performance across distinct operating regimes (early vs late state, low vs high volatility, normal vs degraded latency) so an upgrade for one regime does not quietly wreck another.
- **Pre-declared rollback criteria:** Define the exact metric regression or failure threshold that triggers an immediate revert before starting a live evaluation run.

## 3. Non-Negotiable Safety Invariants

Declare all hard bot guardrails in `safety_invariants` inside the ingestion bundle and enforce them with `scripts/check_policy_drift.py`:

| Invariant Class | Examples | Verification Pattern |
|---|---|---|
| **Financial / Resource Caps** | Zero real-money or premium-currency spend, max position size, daily API budget ceiling | Pre/post balance assertion + hard blocker in Layer 4 executor |
| **Action Rate & Concurrency** | Single bot instance per target, max requests/minute, backoff on errors | Process lock + token-bucket assertion in executor tests |
| **Irreversibility Locks** | Never delete account/data, never auto-submit external legal/financial commitments without confirmation | Explicit deny-list + integration test verifying blocked call |
| **Fail-Safe Degradation** | Unknown UI state, schema change, or timeout triggers safe pause/abort instead of blind retries | Fault-injection test with malformed sensor payload |

## 4. Keep / Tune / Revert Decision Rubric

After running verification and evaluation, record one explicit verdict:

- **KEEP:** All unit/parity tests pass, `audit_evidence.py` reports `READY`, `check_policy_drift.py` reports `CLEAN`, safety invariants are intact, and target KPI improves (or matches with lower complexity/latency).
- **TUNE:** Directionally positive on core scenarios, but boundary regressions or latency spikes appear; narrow preconditions or move hardcoded thresholds into declarative config.
- **REVERT:** No measurable lift, regression on secondary regimes, or any safety invariant breach. Record the failed hypothesis as Tier 2 empirical evidence so future cycles do not re-implement the same dead end.

## 5. Authoritative References

- Kohavi, R., Tang, D., & Xu, Y. — *Trustworthy Online Controlled Experiments* (Cambridge University Press) — sample size, guardrail metrics, and avoiding false positives.
- Beyer, B., et al. — *Site Reliability Engineering* (O'Reilly) — error budgets, canarying, invariant monitoring, and automated rollback discipline.
- Sculley, D., et al. — *Machine Learning: The High-Interest Credit Card of Technical Debt* (Google Research) — measuring feedback loops and avoiding silent regression.
- Leveson, N. G. — *Engineering a Safer World* (MIT Press) — safety constraints and system-theoretic hazard enforcement.
- Beck, K. — *Test-Driven Development: By Example* (Addison-Wesley) — behavior-focused regression suites that lock in verified specifications.
