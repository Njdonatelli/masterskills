# Bot Intelligence Ingestion Intake Template

Use this template to plan and track one ingestion cycle for any bot system.

## 1. Bot & Scope
- **Bot system:** `<name>`
- **Target KPIs:** `<win_rate / net_pnl / resolution_rate / latency>`
- **Non-negotiable safety invariants:** `<zero_spend, rate_limit, max_risk, no_destructive_action>`

## 2. Source Inventory
| Source ID | Type (API/Replay/Video/Guide) | Authority Tier (1/2/3) | Cached Extraction Path |
|---|---|---|---|
| `<src-001>` | `<type>` | `<1/2/3>` | `<path/to/ledger.jsonl>` |

## 3. Ground-Truth Audit Gate
- Command: `python scripts/audit_evidence.py <bundle.json> --json`
- Readiness: `READY` / `BLOCKED`
- Ghost entities resolved: `<count>`
- Conflicts resolved: `<count>`

## 4. Decision Surface & SSOT Map
| Rule Key | Target Layer (Sensors/Catalog/Policy/Executor) | SSOT Module & Symbol | Test Reference |
|---|---|---|---|
| `<rule.key>` | `<layer>` | `<src/path.py :: SYMBOL>` | `<tests/test_x.py::test_y>` |

## 5. Drift & Evaluation Gate
- Command: `python scripts/check_policy_drift.py <bundle.json> --target-dir <src> --json`
- Drift status: `CLEAN` / `DRIFT_DETECTED`
- Before vs After KPI (with sample size `k / n`): `<before> -> <after>`
- Final verdict: `KEEP` / `TUNE` / `REVERT`
