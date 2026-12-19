#!/usr/bin/env python3
"""Audit extracted bot-intelligence evidence against ground truth and flag conflicts.

Deterministic, stdlib-only validator for JSON bundles or JSONL claim streams.
Checks schema validity, ghost entity IDs, authority-tier conflicts, and
readiness gates before any bot decision logic is modified.

Examples:
    python audit_evidence.py
    python audit_evidence.py assets/sample_trading_bot.json --json
    python audit_evidence.py claims.jsonl --ground-truth catalog.json --output json
"""

import argparse
import json
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any

VALID_TIERS: set[int] = {1, 2, 3}
VALID_STATUSES: set[str] = {"VERIFIED", "UNVERIFIED", "CONFLICT", "STALE"}
KNOWN_JSONL_TYPES: set[str] = {
    "claim",
    "ground_truth",
    "proposal",
    "implemented_rule",
    "safety_invariant",
}
REQUIRED_FIELDS: tuple[str, ...] = ("claim_id", "source_id", "tier", "rule_key", "value", "status")

SAMPLE_BUNDLE: dict[str, Any] = {
    "bot_system": "sample-order-execution-bot",
    "ground_truth_entities": ["limit_order", "market_order", "stop_loss"],
    "claims": [
        {
            "claim_id": "c-001",
            "source_id": "exchange-api-spec",
            "tier": 1,
            "rule_key": "order.default_type",
            "value": "limit_order",
            "entity_ids": ["limit_order"],
            "status": "VERIFIED",
            "evidence_ref": "api/orders.json#L12",
        },
        {
            "claim_id": "c-002",
            "source_id": "replay-batch-04",
            "tier": 2,
            "rule_key": "risk.stop_loss_enabled",
            "value": True,
            "entity_ids": ["stop_loss"],
            "status": "VERIFIED",
            "evidence_ref": "replays/batch_04.jsonl#L88",
        },
    ],
}


def validate_input_path(raw_path: str) -> Path:
    """Resolve and validate that an input file path exists and is a regular file."""
    if not raw_path or chr(0) in raw_path:
        raise ValueError("Input path is empty or contains invalid characters")
    resolved = Path(raw_path).resolve()
    if not resolved.exists():
        raise FileNotFoundError(f"File not found: {resolved}")
    if not resolved.is_file():
        raise ValueError(f"Path is not a file: {resolved}")
    return resolved


def _require_dict_list(value: Any, label: str) -> list[dict[str, Any]]:
    """Validate that a field is a list of JSON objects."""
    if not isinstance(value, list) or not all(isinstance(item, dict) for item in value):
        raise TypeError(f"Field '{label}' must be a list of JSON objects")
    return value


def _extract_dict_entity_id(entry: dict[str, Any]) -> str | None:
    """Return the first non-empty string entity identifier from a dict entry."""
    for key in ("id", "entity_id", "key", "name"):
        val = entry.get(key)
        if isinstance(val, str) and val.strip():
            return val.strip()
    return None


def extract_entity_ids(raw: Any) -> set[str]:
    """Normalize entity catalog structures (list of strings/dicts or dict) into IDs."""
    if raw is None:
        return set()
    if isinstance(raw, dict):
        for key in ("ground_truth_entities", "entities", "items"):
            if key in raw:
                return extract_entity_ids(raw[key])
        return {str(k).strip() for k in raw if str(k).strip()}
    if not isinstance(raw, list):
        raise TypeError("Ground-truth entities must be a list or JSON object")

    ids: set[str] = set()
    for entry in raw:
        if isinstance(entry, str) and entry.strip():
            ids.add(entry.strip())
        elif isinstance(entry, dict):
            found = _extract_dict_entity_id(entry)
            if found:
                ids.add(found)
    return ids


def _parse_jsonl_line(line: str, line_no: int) -> dict[str, Any]:
    """Parse one non-empty JSONL line into a dict."""
    try:
        record = json.loads(line)
    except json.JSONDecodeError as exc:
        raise ValueError(f"Invalid JSON on line {line_no}: {exc.msg}") from exc
    if not isinstance(record, dict):
        raise TypeError(f"Line {line_no} must be a JSON object")
    return record


def _parse_jsonl(text: str, file_path: Path) -> tuple[list[dict[str, Any]], set[str], str]:
    """Parse newline-delimited JSON records into claims and ground-truth IDs."""
    claims: list[dict[str, Any]] = []
    entities: set[str] = set()
    bot_name = file_path.stem

    for line_no, raw_line in enumerate(text.splitlines(), start=1):
        line = raw_line.strip()
        if not line:
            continue
        record = _parse_jsonl_line(line, line_no)
        rec_type = record.get("type", "claim")
        if rec_type not in KNOWN_JSONL_TYPES:
            raise ValueError(f"Line {line_no}: unknown JSONL record type {rec_type!r}")
        if rec_type == "ground_truth":
            entities.update(extract_entity_ids(record.get("entities", [])))
            raw_bot = record.get("bot_system")
            if isinstance(raw_bot, str) and raw_bot.strip():
                bot_name = raw_bot.strip()
        elif rec_type == "claim":
            claims.append(record)
    return claims, entities, bot_name


def load_bundle_or_jsonl(file_path: Path) -> tuple[list[dict[str, Any]], set[str], str]:
    """Load claims and optional ground-truth entities from JSON or JSONL."""
    text = file_path.read_text(encoding="utf-8-sig").strip()
    if not text:
        raise ValueError(f"Input file is empty: {file_path}")
    if file_path.suffix.lower() == ".jsonl":
        return _parse_jsonl(text, file_path)

    data = json.loads(text)
    if isinstance(data, list):
        return _require_dict_list(data, "root"), set(), file_path.stem
    if not isinstance(data, dict):
        raise TypeError("JSON root must be an object or a list of claim objects")

    claims = _require_dict_list(data.get("claims", []), "claims")
    entities = extract_entity_ids(data.get("ground_truth_entities", []))
    raw_bot = data.get("bot_system")
    bot_name = raw_bot.strip() if isinstance(raw_bot, str) and raw_bot.strip() else file_path.stem
    return claims, entities, bot_name


def _is_valid_tier(tier: Any) -> bool:
    """Return True if tier is integer 1, 2, or 3 (excluding bool)."""
    return isinstance(tier, int) and not isinstance(tier, bool) and tier in VALID_TIERS


def _validate_single_claim(
    claim: dict[str, Any], idx: int, seen_ids: set[str]
) -> list[str]:
    """Validate one claim object and return schema error strings."""
    cid = claim.get("claim_id")
    norm_cid = cid.strip() if isinstance(cid, str) else ""
    label = f"claim '{norm_cid}'" if norm_cid else f"claim[{idx}]"
    missing = [f for f in REQUIRED_FIELDS if f not in claim or claim[f] is None]
    if missing:
        return [f"{label}: missing required field(s): {', '.join(missing)}"]

    errors: list[str] = []
    if not norm_cid:
        errors.append(f"{label}: claim_id must be a non-empty string")
    elif norm_cid in seen_ids:
        errors.append(f"Duplicate claim_id detected: '{norm_cid}'")
    else:
        seen_ids.add(norm_cid)

    for str_field in ("source_id", "rule_key"):
        val = claim[str_field]
        if not isinstance(val, str) or not val.strip():
            errors.append(f"{label}: {str_field} must be a non-empty string")

    if not _is_valid_tier(claim["tier"]):
        errors.append(f"{label}: tier must be 1, 2, or 3 (got {claim['tier']!r})")
    if not isinstance(claim["status"], str) or claim["status"] not in VALID_STATUSES:
        errors.append(f"{label}: status must be one of {sorted(VALID_STATUSES)}")
    eids = claim.get("entity_ids", [])
    if not isinstance(eids, list) or not all(isinstance(e, str) and e.strip() for e in eids):
        errors.append(f"{label}: entity_ids must be a list of non-empty strings")
    return errors


def validate_claims_schema(claims: list[dict[str, Any]]) -> list[str]:
    """Validate required fields, types, allowed enums, and unique claim IDs."""
    errors: list[str] = []
    seen_ids: set[str] = set()
    for idx, claim in enumerate(claims):
        errors.extend(_validate_single_claim(claim, idx, seen_ids))
    return errors


def find_ghost_entities(
    claims: list[dict[str, Any]], ground_truth: set[str]
) -> tuple[list[dict[str, Any]], bool]:
    """Detect active claim entity_ids missing from ground truth."""
    active_claims = [c for c in claims if c.get("status") != "STALE"]
    has_refs = any(
        isinstance(c.get("entity_ids"), list) and c["entity_ids"] for c in active_claims
    )
    if has_refs and not ground_truth:
        return [], True

    ghosts: list[dict[str, Any]] = []
    for claim in active_claims:
        eids = claim.get("entity_ids", [])
        if not isinstance(eids, list):
            continue
        missing = sorted({
            e.strip() for e in eids if isinstance(e, str) and e.strip() and e.strip() not in ground_truth
        })
        if missing:
            ghosts.append({
                "claim_id": str(claim.get("claim_id", "unknown")).strip(),
                "rule_key": str(claim.get("rule_key", "unknown")).strip(),
                "missing_entity_ids": missing,
            })
    return ghosts, False


def _summarize_conflict(rule_key: str, by_val: dict[str, list[dict[str, Any]]]) -> dict[str, Any]:
    """Build a conflict entry using authority-tier precedence (Tier 1 > 2 > 3)."""
    candidates: list[dict[str, Any]] = []
    for canonical_val, items in sorted(by_val.items()):
        tiers = [item["tier"] for item in items if _is_valid_tier(item.get("tier"))]
        candidates.append({
            "value": json.loads(canonical_val),
            "best_tier": min(tiers) if tiers else 99,
            "claim_ids": [str(i.get("claim_id", "unknown")) for i in items],
        })

    candidates.sort(key=lambda c: c["best_tier"])
    top_tier = candidates[0]["best_tier"]
    top_group = [c for c in candidates if c["best_tier"] == top_tier]
    is_unique = len(top_group) == 1
    return {
        "rule_key": rule_key,
        "resolution": "AUTHORITY_PRECEDENCE" if is_unique else "MANUAL_TIE_BREAK_REQUIRED",
        "recommended_value": top_group[0]["value"] if is_unique else None,
        "candidates": candidates,
    }


def detect_conflicts(claims: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Detect contradictory active claims sharing a rule_key and recommend resolution."""
    by_rule: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for claim in claims:
        rule_key = claim.get("rule_key")
        if claim.get("status") != "STALE" and isinstance(rule_key, str) and rule_key.strip():
            by_rule[rule_key.strip()].append(claim)

    conflicts: list[dict[str, Any]] = []
    for rule_key, group in sorted(by_rule.items()):
        by_val: dict[str, list[dict[str, Any]]] = defaultdict(list)
        for item in group:
            by_val[json.dumps(item.get("value"), sort_keys=True, allow_nan=False)].append(item)
        if len(by_val) >= 2:
            conflicts.append(_summarize_conflict(rule_key, by_val))
    return conflicts


def _collect_counts(
    claims: list[dict[str, Any]],
) -> tuple[dict[str, int], dict[str, int], list[str]]:
    """Count claims by verification status and authority tier."""
    status_counts = {status: 0 for status in sorted(VALID_STATUSES)}
    tier_counts = {"1": 0, "2": 0, "3": 0}
    unverified_ids: list[str] = []

    for claim in claims:
        status = claim.get("status")
        if status in status_counts:
            status_counts[status] += 1
        if status in {"UNVERIFIED", "CONFLICT"}:
            unverified_ids.append(str(claim.get("claim_id", "unknown")))
        tier = claim.get("tier")
        if _is_valid_tier(tier):
            tier_counts[str(tier)] += 1
    return status_counts, tier_counts, unverified_ids


def _build_blocking_reasons(
    claims: list[dict[str, Any]],
    status_counts: dict[str, int],
    schema_errors: list[str],
    missing_gt: bool,
    ghost_entities: list[dict[str, Any]],
    conflicts: list[dict[str, Any]],
    unverified_ids: list[str],
) -> list[str]:
    """Assemble human-readable reasons blocking promotion."""
    checks = (
        (not claims, "No claims found in input"),
        (bool(claims) and status_counts["VERIFIED"] == 0, "No VERIFIED claims found in input"),
        (bool(schema_errors), f"{len(schema_errors)} schema error(s)"),
        (missing_gt, "Claims reference entity_ids but no ground_truth_entities provided"),
        (bool(ghost_entities), f"{len(ghost_entities)} claim(s) reference ghost entity IDs"),
        (bool(conflicts), f"{len(conflicts)} unresolved cross-source conflict(s)"),
        (bool(unverified_ids), f"{len(unverified_ids)} unverified or conflicting claim(s)"),
    )
    return [msg for failed, msg in checks if failed]


def audit_evidence(
    claims: list[dict[str, Any]], ground_truth: set[str], bot_system: str
) -> dict[str, Any]:
    """Run all evidence verification checks and return a structured report."""
    schema_errors = validate_claims_schema(claims)
    ghost_entities, missing_gt = find_ghost_entities(claims, ground_truth)
    conflicts = detect_conflicts(claims)
    status_counts, tier_counts, unverified_ids = _collect_counts(claims)
    blocking = _build_blocking_reasons(
        claims, status_counts, schema_errors, missing_gt, ghost_entities, conflicts, unverified_ids
    )
    return {
        "bot_system": bot_system,
        "readiness": "READY" if not blocking else "BLOCKED",
        "summary": {
            "total_claims": len(claims),
            "ground_truth_count": len(ground_truth),
            "status_counts": status_counts,
            "tier_counts": tier_counts,
        },
        "blocking_reasons": blocking,
        "schema_errors": schema_errors,
        "ghost_entities": ghost_entities,
        "conflicts": conflicts,
        "unverified_claim_ids": unverified_ids,
    }


def render_text_report(report: dict[str, Any]) -> str:
    """Format an evidence audit report as human-readable text."""
    s = report["summary"]
    lines = [
        "=" * 68,
        f"EVIDENCE AUDIT REPORT — {report['bot_system']}",
        "=" * 68,
        f"Readiness : {report['readiness']}",
        (
            f"Claims    : {s['total_claims']} (Tier 1: {s['tier_counts']['1']}, "
            f"Tier 2: {s['tier_counts']['2']}, Tier 3: {s['tier_counts']['3']})"
        ),
        (
            f"Statuses  : VERIFIED={s['status_counts']['VERIFIED']}, "
            f"UNVERIFIED={s['status_counts']['UNVERIFIED']}, "
            f"CONFLICT={s['status_counts']['CONFLICT']}, STALE={s['status_counts']['STALE']}"
        ),
        f"Ground GT : {s['ground_truth_count']} known entities",
    ]
    if report["blocking_reasons"]:
        lines.extend(["\nBLOCKING REASONS:"] + [f"  - {r}" for r in report["blocking_reasons"]])
    if report["schema_errors"]:
        lines.extend(["\nSCHEMA ERRORS:"] + [f"  - {e}" for e in report["schema_errors"]])
    if report["ghost_entities"]:
        lines.append("\nGHOST ENTITIES:")
        lines.extend(
            f"  - {g['claim_id']} ({g['rule_key']}): {', '.join(g['missing_entity_ids'])}"
            for g in report["ghost_entities"]
        )
    if report["conflicts"]:
        lines.append("\nCONFLICTS:")
        lines.extend(
            f"  - {c['rule_key']}: {c['resolution']} (recommended={c['recommended_value']!r})"
            for c in report["conflicts"]
        )
    return "\n".join(lines)


def build_parser() -> argparse.ArgumentParser:
    """Build CLI argument parser."""
    parser = argparse.ArgumentParser(
        description="Audit extracted bot-intelligence claims against ground truth.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    parser.add_argument("input_path", nargs="?", help="JSON bundle or JSONL claims file")
    parser.add_argument("--ground-truth", dest="ground_truth", help="External catalog JSON file")
    parser.add_argument("--output", choices=("text", "json"), default="text", help="Output format")
    parser.add_argument("--json", action="store_true", help="Shorthand for --output json")
    return parser


def main() -> int:
    """CLI entry point."""
    args = build_parser().parse_args()
    output_mode = "json" if args.json else args.output

    try:
        if args.input_path:
            claims, entities, bot_name = load_bundle_or_jsonl(validate_input_path(args.input_path))
        else:
            claims = list(SAMPLE_BUNDLE["claims"])
            entities = set(SAMPLE_BUNDLE["ground_truth_entities"])
            bot_name = str(SAMPLE_BUNDLE["bot_system"])

        if args.ground_truth:
            gt_path = validate_input_path(args.ground_truth)
            entities = extract_entity_ids(json.loads(gt_path.read_text(encoding="utf-8-sig")))

        report = audit_evidence(claims, entities, bot_name)
    except (FileNotFoundError, OSError, ValueError, TypeError, KeyError, json.JSONDecodeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    print(json.dumps(report, indent=2) if output_mode == "json" else render_text_report(report))
    return 0 if report["readiness"] == "READY" else 1


if __name__ == "__main__":
    sys.exit(main())
