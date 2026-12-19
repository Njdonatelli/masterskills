#!/usr/bin/env python3
"""Check bot-intelligence proposals for split-brain rules, spec drift, and invariants.

Deterministic, stdlib-only gate for JSON bundles or JSONL streams. Validates
proposal/rule schemas and detects unverified claim promotions, duplicate rule
definitions across modules, unwired approved proposals, missing test references,
and dropped safety invariants. Optionally scans a bot source directory via
--target-dir using Python AST, JSON parsing, and comment-stripped JS/TS/YAML/TOML.

Examples:
    python check_policy_drift.py
    python check_policy_drift.py assets/sample_trading_bot.json --json
    python check_policy_drift.py bundle.json --target-dir path/to/bot/src --output json
"""

import argparse
import ast
import json
import re
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any

PROMOTED_STATUSES: set[str] = {"APPROVED", "IMPLEMENTED"}
VALID_PROPOSAL_STATUSES: set[str] = {"DRAFT", "APPROVED", "IMPLEMENTED", "REJECTED"}
KNOWN_JSONL_TYPES: set[str] = {"claim", "ground_truth", "proposal", "implemented_rule", "safety_invariant"}
ALLOWED_EXTENSIONS: set[str] = {".py", ".ts", ".js", ".json", ".yaml", ".yml", ".toml"}
IGNORED_DIRS: set[str] = {".git", ".venv", "venv", "node_modules", "__pycache__", "tests", "test"}

SAMPLE_BUNDLE: dict[str, Any] = {
    "bot_system": "sample-order-execution-bot",
    "safety_invariants": ["max_order_notional_cap", "rate_limit_enforced"],
    "claims": [{
        "claim_id": "c-001", "source_id": "exchange-api-spec", "tier": 1,
        "rule_key": "order.default_type", "value": "limit_order", "status": "VERIFIED",
    }],
    "proposals": [{
        "proposal_id": "p-001", "rule_key": "order.default_type", "target_layer": "policy",
        "target_module": "policy/orders.py", "status": "APPROVED", "evidence_ids": ["c-001"],
        "preserves_invariants": ["max_order_notional_cap", "rate_limit_enforced"],
        "test_ref": "tests/test_orders.py::test_default_order_type",
    }],
    "implemented_rules": [
        {"rule_key": "order.default_type", "module": "policy/orders.py", "symbol": "DEFAULT_ORDER_TYPE"}
    ],
}


def validate_path(raw_path: str, expect_dir: bool = False) -> Path:
    """Resolve and validate an existing file or directory path."""
    if not raw_path or chr(0) in raw_path:
        raise ValueError("Path is empty or contains invalid characters")
    resolved = Path(raw_path).resolve()
    if not resolved.exists():
        raise FileNotFoundError(f"Path not found: {resolved}")
    if expect_dir != resolved.is_dir() or (not expect_dir and not resolved.is_file()):
        raise ValueError(f"Path is not a {'directory' if expect_dir else 'file'}: {resolved}")
    return resolved


def _non_empty_str(val: Any) -> str:
    """Return stripped string or empty string for non-string/blank values."""
    return val.strip() if isinstance(val, str) else ""


def _require_list(value: Any, label: str, elem_type: type) -> list[Any]:
    """Validate that a field is a list of dicts or non-empty strings."""
    if not isinstance(value, list):
        raise TypeError(f"Field '{label}' must be a list")
    if elem_type is str:
        if not all(_non_empty_str(x) for x in value):
            raise TypeError(f"Field '{label}' must be a list of non-empty strings")
        return [x.strip() for x in value]
    if not all(isinstance(x, dict) for x in value):
        raise TypeError(f"Field '{label}' must be a list of JSON objects")
    return value


def _parse_jsonl_bundle(text: str, file_path: Path) -> dict[str, Any]:
    """Assemble typed JSONL records into a unified bundle dict."""
    bundle: dict[str, Any] = {
        "bot_system": file_path.stem, "safety_invariants": [],
        "claims": [], "proposals": [], "implemented_rules": [],
    }
    for line_no, raw_line in enumerate(text.splitlines(), start=1):
        line = raw_line.strip()
        if not line:
            continue
        try:
            record = json.loads(line)
        except json.JSONDecodeError as exc:
            raise ValueError(f"Invalid JSON on line {line_no}: {exc.msg}") from exc
        if not isinstance(record, dict):
            raise TypeError(f"Line {line_no} must be a JSON object")
        rec_type = record.get("type", "claim")
        if rec_type not in KNOWN_JSONL_TYPES:
            raise ValueError(f"Line {line_no}: unknown JSONL record type {rec_type!r}")
        if rec_type in {"claim", "proposal", "implemented_rule"}:
            bundle[f"{rec_type}s"].append(record)
        elif rec_type == "safety_invariant":
            bundle["safety_invariants"].extend(_require_list(record.get("invariants", []), "invariants", str))
        elif rec_type == "ground_truth" and _non_empty_str(record.get("bot_system")):
            bundle["bot_system"] = _non_empty_str(record.get("bot_system"))
    bundle["safety_invariants"] = list(dict.fromkeys(bundle["safety_invariants"]))
    return bundle


def load_bundle(file_path: Path) -> dict[str, Any]:
    """Load bundle data from JSON or JSONL into a normalized dictionary."""
    text = file_path.read_text(encoding="utf-8-sig").strip()
    if not text:
        raise ValueError(f"Input file is empty: {file_path}")
    if file_path.suffix.lower() == ".jsonl":
        return _parse_jsonl_bundle(text, file_path)

    data = json.loads(text)
    if not isinstance(data, dict):
        raise TypeError("JSON root must be an object containing bundle keys")
    bot_name = _non_empty_str(data.get("bot_system")) or file_path.stem
    invariants = list(dict.fromkeys(_require_list(data.get("safety_invariants", []), "safety_invariants", str)))
    return {
        "bot_system": bot_name,
        "safety_invariants": invariants,
        "claims": _require_list(data.get("claims", []), "claims", dict),
        "proposals": _require_list(data.get("proposals", []), "proposals", dict),
        "implemented_rules": _require_list(data.get("implemented_rules", []), "implemented_rules", dict),
    }


def _validate_proposal(prop: dict[str, Any], idx: int, seen_ids: set[str]) -> list[str]:
    """Validate required fields and allowed status on one proposal entry."""
    norm_pid = _non_empty_str(prop.get("proposal_id"))
    label = f"proposal '{norm_pid}'" if norm_pid else f"proposal[{idx}]"
    errors: list[str] = []
    if not norm_pid:
        errors.append(f"{label}: proposal_id must be a non-empty string")
    elif norm_pid in seen_ids:
        errors.append(f"Duplicate proposal_id detected: '{norm_pid}'")
    else:
        seen_ids.add(norm_pid)

    if not _non_empty_str(prop.get("rule_key")):
        errors.append(f"{label}: rule_key must be a non-empty string")
    status = prop.get("status")
    if not isinstance(status, str) or status not in VALID_PROPOSAL_STATUSES:
        errors.append(f"{label}: status must be one of {sorted(VALID_PROPOSAL_STATUSES)}")
        return errors
    if status not in PROMOTED_STATUSES:
        return errors
    if not _non_empty_str(prop.get("target_module")):
        errors.append(f"{label}: promoted proposal requires a non-empty target_module")
    preserved = prop.get("preserves_invariants", [])
    if not isinstance(preserved, list) or not all(_non_empty_str(x) for x in preserved):
        errors.append(f"{label}: preserves_invariants must be a list of non-empty strings")
    return errors


def validate_drift_schema(
    proposals: list[dict[str, Any]], implemented_rules: list[dict[str, Any]]
) -> list[str]:
    """Validate bundle presence and schema of proposals and implemented rules."""
    if not proposals and not implemented_rules:
        return ["No proposals or implemented_rules found in input"]
    errors: list[str] = []
    seen_pids: set[str] = set()
    for idx, prop in enumerate(proposals):
        errors.extend(_validate_proposal(prop, idx, seen_pids))
    for idx, rule in enumerate(implemented_rules):
        label = f"implemented_rule[{idx}]"
        for field in ("rule_key", "module"):
            if not _non_empty_str(rule.get(field)):
                errors.append(f"{label}: {field} must be a non-empty string")
        symbol = rule.get("symbol")
        if symbol is not None and not _non_empty_str(symbol):
            errors.append(f"{label}: symbol must be a non-empty string when provided")
    return errors


def _describe_bad_ref(eid: Any, claims_by_id: dict[str, dict[str, Any]]) -> str | None:
    """Return error description for one evidence_id, or None if VERIFIED."""
    norm_eid = _non_empty_str(eid)
    if not norm_eid:
        return f"{eid!r} (invalid_id)"
    claim = claims_by_id.get(norm_eid)
    if claim is None:
        return f"{norm_eid} (missing)"
    return None if claim.get("status") == "VERIFIED" else f"{norm_eid} ({claim.get('status')})"


def check_unverified_promotions(
    proposals: list[dict[str, Any]], claims_by_id: dict[str, dict[str, Any]]
) -> list[dict[str, Any]]:
    """Flag approved/implemented proposals lacking verified backing claims."""
    issues: list[dict[str, Any]] = []
    for prop in proposals:
        if prop.get("status") not in PROMOTED_STATUSES:
            continue
        pid = _non_empty_str(prop.get("proposal_id")) or "unknown"
        evidence_ids = prop.get("evidence_ids")
        if not isinstance(evidence_ids, list) or not evidence_ids:
            issues.append({"proposal_id": pid, "reason": "No evidence_ids listed"})
            continue
        bad_refs = [msg for eid in evidence_ids if (msg := _describe_bad_ref(eid, claims_by_id))]
        if bad_refs:
            issues.append({"proposal_id": pid, "reason": f"Non-verified backing evidence: {', '.join(bad_refs)}"})
    return issues


def _modules_by_rule(implemented_rules: list[dict[str, Any]]) -> dict[str, set[str]]:
    """Group normalized module paths by rule_key."""
    grouped: dict[str, set[str]] = defaultdict(set)
    for rule in implemented_rules:
        key, mod = _non_empty_str(rule.get("rule_key")), _non_empty_str(rule.get("module"))
        if key and mod:
            grouped[key].add(mod.replace("\\", "/"))
    return grouped


def check_split_brain_rules(implemented_rules: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Flag rule keys implemented across more than one distinct module."""
    return [{"rule_key": k, "modules": sorted(m)} for k, m in sorted(_modules_by_rule(implemented_rules).items()) if len(m) > 1]


def check_spec_drift(
    proposals: list[dict[str, Any]], implemented_rules: list[dict[str, Any]]
) -> tuple[list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]]]:
    """Detect unwired proposals, missing test references, and unbacked rules."""
    impl_by_rule = _modules_by_rule(implemented_rules)
    proposal_keys = {
        k for p in proposals
        if p.get("status") in PROMOTED_STATUSES and (k := _non_empty_str(p.get("rule_key")))
    }
    unimplemented: list[dict[str, Any]] = []
    untested: list[dict[str, Any]] = []
    for prop in proposals:
        if prop.get("status") not in PROMOTED_STATUSES:
            continue
        pid = _non_empty_str(prop.get("proposal_id")) or "unknown"
        key = _non_empty_str(prop.get("rule_key"))
        target_mod = _non_empty_str(prop.get("target_module")).replace("\\", "/")
        mods = impl_by_rule.get(key, set())
        if not key or not mods or (target_mod and target_mod not in mods):
            unimplemented.append({
                "proposal_id": pid, "rule_key": key or "(unspecified)",
                "expected_module": target_mod or "(unspecified)", "found_modules": sorted(mods),
            })
        if not _non_empty_str(prop.get("test_ref")):
            untested.append({"proposal_id": pid, "rule_key": key or "(unspecified)"})
    unbacked = [{"rule_key": k, "modules": sorted(m)} for k, m in sorted(impl_by_rule.items()) if k not in proposal_keys]
    return unimplemented, untested, unbacked


def check_safety_invariants(
    proposals: list[dict[str, Any]], safety_invariants: list[str]
) -> list[dict[str, Any]]:
    """Verify every promoted proposal explicitly preserves all declared safety invariants."""
    if not safety_invariants:
        return []
    required = set(safety_invariants)
    violations: list[dict[str, Any]] = []
    for prop in proposals:
        if prop.get("status") not in PROMOTED_STATUSES:
            continue
        preserved = prop.get("preserves_invariants", [])
        preserved_set = {_non_empty_str(x) for x in preserved} - {""} if isinstance(preserved, list) else set()
        if missing := sorted(required - preserved_set):
            violations.append({"proposal_id": _non_empty_str(prop.get("proposal_id")) or "unknown", "missing_invariants": missing})
    return violations


def _collect_source_files(target_dir: Path) -> list[Path]:
    """Collect non-test source files safely contained within target_dir."""
    files: list[Path] = []
    for path in target_dir.rglob("*"):
        if any(part in IGNORED_DIRS for part in path.relative_to(target_dir).parts):
            continue
        if path.is_file() and path.suffix.lower() in ALLOWED_EXTENSIONS:
            resolved = path.resolve()
            if resolved.is_relative_to(target_dir):
                files.append(resolved)
    return sorted(files)


def _extract_assign_defs(node: ast.Assign | ast.AnnAssign, defs: set[str]) -> None:
    """Collect assigned names and dict literal keys from an AST assignment node."""
    stack: list[ast.AST] = list(node.targets) if isinstance(node, ast.Assign) else [node.target]
    while stack:
        tgt = stack.pop()
        if isinstance(tgt, ast.Name):
            defs.add(tgt.id)
        elif isinstance(tgt, (ast.Tuple, ast.List)):
            stack.extend(tgt.elts)
    if isinstance(node.value, ast.Dict):
        defs.update(k.value.strip() for k in node.value.keys if isinstance(k, ast.Constant) and _non_empty_str(k.value))


def _walk_py_stmts(stmts: list[ast.stmt], defs: set[str]) -> None:
    """Walk module/class-level Python statements without descending into function bodies."""
    for node in stmts:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            defs.add(node.name)
            continue
        if isinstance(node, ast.ClassDef):
            defs.add(node.name)
            _walk_py_stmts(node.body, defs)
            continue
        if isinstance(node, (ast.Assign, ast.AnnAssign)):
            _extract_assign_defs(node, defs)
            continue
        if isinstance(node, ast.If):
            _walk_py_stmts(node.body + node.orelse, defs)
        elif isinstance(node, ast.Try):
            _walk_py_stmts(node.body + node.orelse + node.finalbody + [s for h in node.handlers for s in h.body], defs)


def _collect_mapping_keys(obj: Any, keys: set[str]) -> None:
    """Recursively collect string keys from parsed JSON structures."""
    if isinstance(obj, dict):
        for key, val in obj.items():
            if _non_empty_str(key):
                keys.add(key.strip())
            _collect_mapping_keys(val, keys)
    elif isinstance(obj, list):
        for item in obj:
            _collect_mapping_keys(item, keys)


def _index_source_file(path: Path) -> tuple[set[str] | None, str, str]:
    """Return (structured_defs_or_None, cleaned_text, ext) for one source file."""
    ext = path.suffix.lower()
    text = path.read_text(encoding="utf-8-sig", errors="ignore")
    if ext == ".py":
        try:
            defs: set[str] = set()
            _walk_py_stmts(ast.parse(text).body, defs)
            return defs, "", ext
        except SyntaxError:
            pass
    if ext == ".json":
        try:
            keys: set[str] = set()
            _collect_mapping_keys(json.loads(text), keys)
            return keys, "", ext
        except (json.JSONDecodeError, ValueError):
            pass
    cleaned = (
        re.sub(r"//[^\n]*", "", re.sub(r"/\*.*?\*/", "", text, flags=re.DOTALL))
        if ext in {".js", ".ts"}
        else re.sub(r"(?m)^\s*#[^\n]*$", "", text)
    )
    return None, cleaned, ext


def _entry_defines_symbol(entry: tuple[set[str] | None, str, str], symbol: str) -> bool:
    """Return True if an indexed source file defines the given symbol."""
    structured_defs, cleaned_text, ext = entry
    if structured_defs is not None:
        return symbol in structured_defs
    esc = re.escape(symbol)
    if ext in {".js", ".ts"}:
        decl = rf"(?:^|[\s;])(?:export\s+(?:default\s+)?)?(?:async\s+)?(?:function|class|const|let|var|type|interface|enum)\s+{esc}\b"
        prop = rf"^\s*(?!case\b)['\"]?{esc}['\"]?\s*:(?!:)"
        return bool(re.search(decl, cleaned_text, re.MULTILINE) or re.search(prop, cleaned_text, re.MULTILINE))
    if ext in {".yaml", ".yml"}:
        return bool(re.search(rf"^\s*['\"]?{esc}['\"]?\s*:", cleaned_text, re.MULTILINE))
    pat = rf"^\s*(?:(?:async\s+)?def\s+{esc}\s*\(|class\s+{esc}\b|['\"]?{esc}['\"]?\s*=(?!=))"
    return bool(re.search(pat, cleaned_text, re.MULTILINE))


def _scan_single_rule(
    target_dir: Path,
    file_index: dict[Path, tuple[set[str] | None, str, str]],
    rule: dict[str, Any],
) -> list[dict[str, Any]]:
    """Verify one implemented rule is defined in its declared file without split-brain copies."""
    mod = _non_empty_str(rule.get("module")).replace("\\", "/")
    rule_key = _non_empty_str(rule.get("rule_key"))
    symbol = _non_empty_str(rule.get("symbol")) or rule_key
    if not mod or not symbol:
        return []

    expected_file = (target_dir / mod).resolve()
    if not expected_file.is_relative_to(target_dir):
        return [{"rule_key": rule_key, "issue": f"Module path escapes target_dir: {mod}"}]
    if not expected_file.is_file():
        return [{"rule_key": rule_key, "issue": f"Declared module missing: {mod}"}]

    expected_entry = file_index.get(expected_file) or _index_source_file(expected_file)
    findings: list[dict[str, Any]] = []
    if not _entry_defines_symbol(expected_entry, symbol):
        findings.append({"rule_key": rule_key, "issue": f"Definition '{symbol}' not found in {mod}"})

    other_defs = [
        str(src.relative_to(target_dir)).replace("\\", "/")
        for src, entry in file_index.items()
        if src != expected_file and _entry_defines_symbol(entry, symbol)
    ]
    if other_defs:
        findings.append({"rule_key": rule_key, "issue": f"Possible split-brain definition of '{symbol}' also in: {', '.join(other_defs)}"})
    return findings


def scan_target_directory(target_dir: Path, implemented_rules: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Verify declared implemented rules are defined in target_dir without duplicates."""
    file_index = {src: _index_source_file(src) for src in _collect_source_files(target_dir)}
    return [f for rule in implemented_rules for f in _scan_single_rule(target_dir, file_index, rule)]


def _index_claims(claims: list[dict[str, Any]]) -> dict[str, dict[str, Any]]:
    """Index claims by normalized ID; fail closed if duplicate claim_ids exist."""
    indexed: dict[str, dict[str, Any]] = {}
    for claim in claims:
        norm_cid = _non_empty_str(claim.get("claim_id"))
        if not norm_cid:
            continue
        indexed[norm_cid] = {"claim_id": norm_cid, "status": "DUPLICATE_ID"} if norm_cid in indexed else claim
    return indexed


def evaluate_policy_drift(
    bundle: dict[str, Any], target_dir: Path | None = None
) -> dict[str, Any]:
    """Run all schema, drift, split-brain, provenance, and safety-invariant checks."""
    claims_by_id = _index_claims(bundle["claims"])
    proposals, implemented = bundle["proposals"], bundle["implemented_rules"]
    schema_errors = validate_drift_schema(proposals, implemented)
    unverified = check_unverified_promotions(proposals, claims_by_id)
    split_brain = check_split_brain_rules(implemented)
    unimplemented, untested, unbacked = check_spec_drift(proposals, implemented)
    invariant_gaps = check_safety_invariants(proposals, bundle["safety_invariants"])
    code_findings = scan_target_directory(target_dir, implemented) if target_dir else []
    buckets = (schema_errors, unverified, split_brain, unimplemented, untested, unbacked, invariant_gaps, code_findings)
    total = sum(len(x) for x in buckets)
    return {
        "bot_system": bundle["bot_system"],
        "status": "CLEAN" if total == 0 else "DRIFT_DETECTED",
        "summary": {
            "proposals_checked": len(proposals), "implemented_rules_checked": len(implemented),
            "safety_invariants_checked": len(bundle["safety_invariants"]), "total_findings": total,
        },
        "schema_errors": schema_errors, "unverified_promotions": unverified,
        "split_brain_rules": split_brain, "unimplemented_proposals": unimplemented,
        "untested_proposals": untested, "unbacked_rules": unbacked,
        "missing_invariants": invariant_gaps, "target_dir_findings": code_findings,
    }


def render_text_report(report: dict[str, Any]) -> str:
    """Format policy drift report as human-readable text."""
    s = report["summary"]
    lines = [
        "=" * 68, f"POLICY DRIFT REPORT — {report['bot_system']}", "=" * 68,
        f"Status            : {report['status']}",
        f"Proposals Checked : {s['proposals_checked']}  |  Rules Checked: {s['implemented_rules_checked']}",
        f"Safety Invariants : {s['safety_invariants_checked']}  |  Total Findings: {s['total_findings']}",
    ]
    if report["schema_errors"]:
        lines.extend(["\nSCHEMA ERRORS:"] + [f"  - {e}" for e in report["schema_errors"]])
    for key, title in (
        ("unverified_promotions", "UNVERIFIED PROMOTIONS"), ("split_brain_rules", "SPLIT-BRAIN RULES"),
        ("unimplemented_proposals", "UNIMPLEMENTED PROPOSALS"), ("untested_proposals", "UNTESTED PROPOSALS"),
        ("unbacked_rules", "UNBACKED IMPLEMENTED RULES"), ("missing_invariants", "MISSING SAFETY INVARIANTS"),
        ("target_dir_findings", "TARGET DIRECTORY FINDINGS"),
    ):
        if report[key]:
            lines.append(f"\n{title}:")
            lines.extend(f"  - {json.dumps(item, sort_keys=True)}" for item in report[key])
    return "\n".join(lines)


def main() -> int:
    """CLI entry point."""
    parser = argparse.ArgumentParser(
        description="Check bot intelligence proposals for drift, split-brain rules, and invariants.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    parser.add_argument("input_path", nargs="?", help="JSON bundle or JSONL stream")
    parser.add_argument("--target-dir", dest="target_dir", help="Bot source directory to scan")
    parser.add_argument("--output", choices=("text", "json"), default="text", help="Output format")
    parser.add_argument("--json", action="store_true", help="Shorthand for --output json")
    args = parser.parse_args()
    output_mode = "json" if args.json else args.output
    try:
        bundle = load_bundle(validate_path(args.input_path)) if args.input_path else dict(SAMPLE_BUNDLE)
        target_dir = validate_path(args.target_dir, expect_dir=True) if args.target_dir else None
        report = evaluate_policy_drift(bundle, target_dir)
    except (FileNotFoundError, OSError, ValueError, TypeError, KeyError, json.JSONDecodeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    print(json.dumps(report, indent=2) if output_mode == "json" else render_text_report(report))
    return 0 if report["status"] == "CLEAN" else 1


if __name__ == "__main__":
    sys.exit(main())
