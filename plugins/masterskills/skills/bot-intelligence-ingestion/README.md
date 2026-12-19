# Bot Intelligence Ingestion

A domain-agnostic skill and stdlib-only Python validation toolkit for turning external content (videos, transcripts, wikis, guides, telemetry logs, replays, and runtime ground truth) into verified, maintainable intelligence upgrades for any bot system.

## Why This Skill Exists

Bot intelligence upgrades commonly fail in four predictable ways:

1. **Unverified external claims** — Strategy guides, videos, or commentary cite stale mechanics, wrong entity IDs, or misread UI/API values that contradict live ground truth.
2. **Split-brain policies** — The same threshold, allowlist, or heuristic gets defined in two modules (for example, a planner and an executor), causing silent divergence.
3. **Spec-vs-implementation drift** — Approved intelligence proposals get documented or half-wired without active code paths or regression tests.
4. **Silent guardrail regressions** — Optimizing a bot's win rate, yield, or throughput accidentally weakens budget caps, rate limits, or safety checks.

This skill establishes a repeatable six-stage workflow backed by two zero-dependency Python CLI scripts that enforce evidence verification and policy-drift gates automatically.

## Directory Layout

```text
bot-intelligence-ingestion/
├── SKILL.md                              # Concise workflow & guardrails
├── README.md                             # Overview, usage, and CLI reference
├── scripts/
│   ├── audit_evidence.py                 # Ground-truth & cross-source conflict auditor
│   └── check_policy_drift.py             # Split-brain, spec-drift & invariant checker
├── references/
│   ├── ingestion-pipeline.md             # 6-stage workflow & cross-domain mapping
│   ├── verification-and-drift.md         # Ground-truth rules & adversarial audit guide
│   └── evaluation-and-guardrails.md      # KPI gating, statistical tests & safety locks
├── assets/
│   ├── sample_trading_bot.json           # Clean sample bundle (trading/execution bot)
│   ├── sample_support_bot.jsonl          # Clean JSONL stream (support/triage bot)
│   └── ingestion_template.md             # Copyable markdown intake checklist
├── expected_outputs/
│   ├── audit_evidence_sample.json        # Expected JSON output for sample bundle
│   ├── check_policy_drift_sample.json    # Expected drift report for sample bundle
│   └── pipeline_report_sample.md         # Sample end-to-end evaluation summary
└── tests/
    └── test_bot_intelligence_ingestion.py # Automated unittest/pytest suite
```

## Installation & Requirements

- **Python 3.10+** (standard library only; zero external packages required).
- Works across game-playing bots, trading/execution bots, support/triage bots, web-automation bots, and control/scheduling bots.

## Usage

### 1. Audit Extracted Evidence Against Ground Truth

```bash
# Run on a unified JSON bundle or JSONL stream
python scripts/audit_evidence.py assets/sample_trading_bot.json

# Emit machine-readable JSON for CI gates
python scripts/audit_evidence.py assets/sample_trading_bot.json --json

# Override ground truth with an external catalog/schema file
python scripts/audit_evidence.py claims.jsonl --ground-truth catalog.json --json
```

**Checks performed:**
- Required field & schema validation (`claim_id`, `source_id`, `tier`, `rule_key`, `value`, `status`).
- Ghost entity detection against ground-truth entity catalogs.
- Cross-source conflict detection with automatic authority-tier precedence (`Tier 1 > Tier 2 > Tier 3`) and same-tier tie escalation.
- Readiness gate (`READY` vs `BLOCKED`, exit code `0` vs `1`).

### 2. Check Proposals for Drift, Split-Brain Rules, and Safety Invariants

```bash
# Validate a bundle's proposals and implemented rules
python scripts/check_policy_drift.py assets/sample_trading_bot.json

# Machine-readable JSON output
python scripts/check_policy_drift.py assets/sample_trading_bot.json --json

# Also scan a live bot source directory for unwired rules or split-brain definitions
python scripts/check_policy_drift.py bundle.json --target-dir path/to/bot/src --json
```

**Checks performed:**
- Proposal and implemented-rule schema validation (required fields, unique `proposal_id`, allowed statuses `DRAFT`/`APPROVED`/`IMPLEMENTED`/`REJECTED`, non-empty bundle check).
- Unverified promotion blocking (`APPROVED`/`IMPLEMENTED` proposals backed by `UNVERIFIED`, `CONFLICT`, `STALE`, or duplicate claims).
- Split-brain rule detection (same `rule_key` defined in more than one module, plus AST-backed Python, JSON parsing, and comment-stripped JS/TS/YAML/TOML scanning with `--target-dir`).
- Spec-vs-implementation drift (`APPROVED` proposals missing implementation bindings or test references; orphan implemented rules without evidence).
- Safety invariant preservation (every declared bot invariant must be preserved by approved proposals).

### 3. Run the Test Suite

```bash
python -m unittest discover -s tests -v
```

## Exit Codes

| Code | Meaning |
|------|---------|
| `0` | Gate passed (`READY` / `CLEAN`) |
| `1` | Gate failed (`BLOCKED` / `DRIFT_DETECTED`) or input error |
| `2` | Invalid CLI arguments (from `argparse`) |
