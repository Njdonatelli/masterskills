# Ingestion Pipeline & Cross-Domain Adaptation

This reference specifies how to classify external content sources, normalize extracted claims into a durable JSON/JSONL ledger, cache raw extractions, and adapt the workflow to any bot architecture.

## 1. Source Authority Tiers

Never treat all content equally. Assign every ingested artifact an explicit authority tier before extracting claims:

| Tier | Category | Examples | Role in Pipeline |
|---|---|---|---|
| **Tier 1** | Ground Truth | Live APIs, protocol schemas, compiled game/app data, binaries, production config, deterministic telemetry | Authoritative baseline; overrides lower tiers on factual conflicts |
| **Tier 2** | Empirical Evidence | Recorded replays, session videos, backtest logs, A/B run outputs, incident postmortems | Proves what works in practice under real latency, state, and opponent/market conditions |
| **Tier 3** | Expert Heuristics | Guides, wikis, practitioner commentary, playbooks, community discussions, docs | High-leverage hypothesis generator; never trusted without Tier 1/2 confirmation |

## 2. Caching Raw Extractions

Video understanding, document scraping, and large log scans are expensive. Separate **extraction** from **synthesis**:

1. Write one normalized JSON object per extracted claim to an append-only `.jsonl` ledger (or a unified `.json` bundle).
2. Store exact provenance (`source_id`, `tier`, `evidence_ref` with timestamp, line number, or URL fragment) so downstream audits never need to re-parse raw media.
3. Preserve superseded claims by setting `"status": "STALE"` instead of deleting them; `audit_evidence.py` ignores `STALE` claims during active conflict detection while retaining audit history.

## 3. Canonical Claim & Proposal Schema

```json
{
  "bot_system": "domain-bot-name",
  "ground_truth_entities": ["entity_a", "entity_b"],
  "safety_invariants": ["spend_cap_enforced", "rate_limit_enforced"],
  "claims": [
    {
      "claim_id": "c-001",
      "source_id": "video-session-12",
      "tier": 2,
      "rule_key": "policy.cooldown_seconds",
      "value": 30,
      "entity_ids": ["entity_a"],
      "status": "VERIFIED",
      "evidence_ref": "sessions/12.jsonl#t=04:15"
    }
  ],
  "proposals": [
    {
      "proposal_id": "p-001",
      "rule_key": "policy.cooldown_seconds",
      "target_layer": "policy",
      "target_module": "src/policy/timing.py",
      "status": "APPROVED",
      "evidence_ids": ["c-001"],
      "preserves_invariants": ["spend_cap_enforced", "rate_limit_enforced"],
      "test_ref": "tests/test_timing.py::test_cooldown_seconds"
    }
  ],
  "implemented_rules": [
    {
      "rule_key": "policy.cooldown_seconds",
      "module": "src/policy/timing.py",
      "symbol": "COOLDOWN_SECONDS"
    }
  ]
}
```

## 4. Mapping Any Bot Architecture to Four Decision Layers

Every bot intelligence engine decomposes into four layers. Place each proposal in the lowest layer that fixes the root cause:

| Layer | Responsibility | Typical Fixes |
|---|---|---|
| **1. Sensors / Perception** | OCR, DOM parsing, market feeds, API polling, event ingestion | Fix misread fields, stale caches, missing event hooks |
| **2. State & Ground-Truth Catalog** | Entity definitions, constraints, transition rules, schemas, compiled data builders | Fix missing/misclassified entities, broken merge/compile steps, wrong cost formulas |
| **3. Policy / Scoring / Planner** | Ranking, optimization, heuristics, state machines, model weights | Update weights, priorities, thresholds, action selection rules |
| **4. Executor / Actuators** | Order routing, UI gestures, API writes, retries, safety locks | Harden idempotency, rate limits, rollback, spend/risk guards |

**Data-first rule:** If a bot makes bad decisions because Layer 1 misreads state or Layer 2 holds a broken catalog, fix Layer 1 or Layer 2 first. Never add Layer 3 heuristics to compensate for corrupt ground truth.

## 5. Cross-Domain Adaptation Matrix

| Bot Domain | Tier 1 Ground Truth | Tier 2 Empirical | Tier 3 Heuristics | Primary KPI |
|---|---|---|---|---|
| **Game Bot** | Extracted assets, item/unit tables, state API | Gameplay replays, video VODs, match logs | Wikis, top-player guides, patch notes | Win rate, score/round, decision latency |
| **Trading / Execution Bot** | Exchange API spec, fee schedules, tick/lot rules | Orderbook replays, fill telemetry, slippage logs | Desk playbooks, research papers, market commentary | Net PnL, Sharpe, fill rate, max drawdown |
| **Support / Triage Bot** | Ticketing schema, SLA policies, product API docs | Resolved ticket logs, CSAT outcomes, escalation traces | Runbooks, internal wikis, senior-rep guides | First-contact resolution, escalation accuracy |
| **Web / Ops Automation Bot** | Target API/DOM contracts, IAM permissions, quotas | Run logs, failure screenshots, retry traces | Vendor docs, community workarounds | Task completion rate, error rate, cost/run |

## 6. Authoritative References

- Sutton, R. S., & Barto, A. G. — *Reinforcement Learning: An Introduction* (MIT Press) — state representation, policy, and environment dynamics separation.
- Russell, S., & Norvig, P. — *Artificial Intelligence: A Modern Approach* (Pearson) — rational bot architecture (sensors, internal state, decision policy, actuators).
- Kleppmann, M. — *Designing Data-Intensive Applications* (O'Reilly) — single source of truth, derived data pipelines, and immutable event logs.
- Sculley, D., et al. — *Hidden Technical Debt in Machine Learning Systems* (NeurIPS) — data dependencies, pipeline jungles, and correction cascades.
- Humble, J., & Farley, D. — *Continuous Delivery* (Addison-Wesley) — deterministic verification gates and reproducible build artifacts.
