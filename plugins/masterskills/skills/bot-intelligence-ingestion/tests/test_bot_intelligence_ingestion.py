"""Comprehensive unit and CLI tests for bot-intelligence-ingestion scripts."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = SKILL_DIR / "scripts"
ASSETS_DIR = SKILL_DIR / "assets"
EXPECTED_DIR = SKILL_DIR / "expected_outputs"

if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import audit_evidence
import check_policy_drift


class TestAuditEvidence(unittest.TestCase):
    """Tests for scripts/audit_evidence.py."""

    def test_sample_trading_bundle_matches_expected_output(self) -> None:
        proc = subprocess.run(
            [
                sys.executable,
                str(SCRIPTS_DIR / "audit_evidence.py"),
                str(ASSETS_DIR / "sample_trading_bot.json"),
                "--json",
            ],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        actual = json.loads(proc.stdout)
        expected = json.loads(
            (EXPECTED_DIR / "audit_evidence_sample.json").read_text(encoding="utf-8")
        )
        self.assertEqual(actual, expected)

    def test_embedded_sample_runs_cleanly_without_args(self) -> None:
        proc = subprocess.run(
            [sys.executable, str(SCRIPTS_DIR / "audit_evidence.py"), "--output", "json"],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        data = json.loads(proc.stdout)
        self.assertEqual(data["readiness"], "READY")

    def test_detects_ghost_entities_and_blocks(self) -> None:
        claims = [
            {
                "claim_id": "c-1",
                "source_id": "guide-1",
                "tier": 3,
                "rule_key": "policy.item",
                "value": "ghost_item",
                "entity_ids": ["ghost_item"],
                "status": "VERIFIED",
            }
        ]
        report = audit_evidence.audit_evidence(claims, {"real_item"}, "test-bot")
        self.assertEqual(report["readiness"], "BLOCKED")
        self.assertEqual(len(report["ghost_entities"]), 1)
        self.assertEqual(report["ghost_entities"][0]["missing_entity_ids"], ["ghost_item"])

    def test_detects_authority_precedence_and_same_tier_tie_conflicts(self) -> None:
        claims = [
            {
                "claim_id": "c-1",
                "source_id": "api-spec",
                "tier": 1,
                "rule_key": "fee.bps",
                "value": 5,
                "entity_ids": [],
                "status": "VERIFIED",
            },
            {
                "claim_id": "c-2",
                "source_id": "blog-post",
                "tier": 3,
                "rule_key": "fee.bps",
                "value": 10,
                "entity_ids": [],
                "status": "VERIFIED",
            },
            {
                "claim_id": "c-3",
                "source_id": "replay-a",
                "tier": 2,
                "rule_key": "retry.limit",
                "value": 2,
                "entity_ids": [],
                "status": "VERIFIED",
            },
            {
                "claim_id": "c-4",
                "source_id": "replay-b",
                "tier": 2,
                "rule_key": "retry.limit",
                "value": 4,
                "entity_ids": [],
                "status": "VERIFIED",
            },
        ]
        report = audit_evidence.audit_evidence(claims, set(), "conflict-bot")
        self.assertEqual(report["readiness"], "BLOCKED")
        by_key = {c["rule_key"]: c for c in report["conflicts"]}
        self.assertEqual(by_key["fee.bps"]["resolution"], "AUTHORITY_PRECEDENCE")
        self.assertEqual(by_key["fee.bps"]["recommended_value"], 5)
        self.assertEqual(by_key["retry.limit"]["resolution"], "MANUAL_TIE_BREAK_REQUIRED")
        self.assertIsNone(by_key["retry.limit"]["recommended_value"])

    def test_rejects_boolean_tier_duplicate_claim_id_and_empty_claims(self) -> None:
        empty_report = audit_evidence.audit_evidence([], set(), "empty-bot")
        self.assertEqual(empty_report["readiness"], "BLOCKED")
        self.assertIn("No claims found in input", empty_report["blocking_reasons"])

        bad_claims = [
            {
                "claim_id": "dup",
                "source_id": "s1",
                "tier": True,  # bool is a subclass of int in Python; must be rejected
                "rule_key": "k1",
                "value": 1,
                "entity_ids": [],
                "status": "VERIFIED",
            },
            {
                "claim_id": "dup",
                "source_id": "s2",
                "tier": 1,
                "rule_key": "k2",
                "value": 2,
                "entity_ids": [],
                "status": "BAD_STATUS",
            },
        ]
        report = audit_evidence.audit_evidence(bad_claims, set(), "schema-bot")
        self.assertEqual(report["readiness"], "BLOCKED")
        self.assertTrue(any("tier must be 1, 2, or 3" in e for e in report["schema_errors"]))
        self.assertTrue(any("Duplicate claim_id" in e for e in report["schema_errors"]))
        self.assertTrue(any("status must be one of" in e for e in report["schema_errors"]))

    def test_external_ground_truth_override_and_corrupt_jsonl(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            jsonl_file = tmp_path / "claims.jsonl"
            jsonl_file.write_text(
                json.dumps(
                    {
                        "type": "claim",
                        "claim_id": "x-1",
                        "source_id": "log-1",
                        "tier": 2,
                        "rule_key": "route.kind",
                        "value": "fast",
                        "entity_ids": ["fast_lane"],
                        "status": "VERIFIED",
                    }
                )
                + "\n",
                encoding="utf-8",
            )
            gt_file = tmp_path / "catalog.json"
            gt_file.write_text(json.dumps({"items": [{"id": "fast_lane"}]}), encoding="utf-8")

            ok = subprocess.run(
                [
                    sys.executable,
                    str(SCRIPTS_DIR / "audit_evidence.py"),
                    str(jsonl_file),
                    "--ground-truth",
                    str(gt_file),
                    "--json",
                ],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(ok.returncode, 0, ok.stderr)
            self.assertEqual(json.loads(ok.stdout)["readiness"], "READY")

            corrupt = tmp_path / "corrupt.jsonl"
            corrupt.write_text("{not valid json\n", encoding="utf-8")
            bad = subprocess.run(
                [sys.executable, str(SCRIPTS_DIR / "audit_evidence.py"), str(corrupt)],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(bad.returncode, 1)
            self.assertIn("Invalid JSON on line 1", bad.stderr)

            unknown_type = tmp_path / "unknown_type.jsonl"
            unknown_type.write_text('{"type": "claims", "claim_id": "c1"}\n', encoding="utf-8")
            bad_type = subprocess.run(
                [sys.executable, str(SCRIPTS_DIR / "audit_evidence.py"), str(unknown_type)],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(bad_type.returncode, 1)
            self.assertIn("unknown JSONL record type", bad_type.stderr)

    def test_missing_ground_truth_blocks_when_entity_ids_referenced(self) -> None:
        claims = [
            {
                "claim_id": "c-1",
                "source_id": "s-1",
                "tier": 1,
                "rule_key": "policy.x",
                "value": 1,
                "entity_ids": ["entity_a"],
                "status": "VERIFIED",
            }
        ]
        report = audit_evidence.audit_evidence(claims, set(), "no-gt-bot")
        self.assertEqual(report["readiness"], "BLOCKED")
        self.assertTrue(
            any("no ground_truth_entities provided" in r for r in report["blocking_reasons"])
        )

    def test_rejects_blank_source_id_rule_key_and_whitespace_padded_duplicates(self) -> None:
        blank_report = audit_evidence.audit_evidence(
            [
                {
                    "claim_id": "c-1",
                    "source_id": "   ",
                    "tier": 1,
                    "rule_key": "",
                    "value": 5,
                    "status": "VERIFIED",
                }
            ],
            set(),
            "blank-bot",
        )
        self.assertEqual(blank_report["readiness"], "BLOCKED")
        self.assertTrue(any("source_id must be a non-empty string" in e for e in blank_report["schema_errors"]))
        self.assertTrue(any("rule_key must be a non-empty string" in e for e in blank_report["schema_errors"]))

        padded_report = audit_evidence.audit_evidence(
            [
                {
                    "claim_id": "c-1",
                    "source_id": "s1",
                    "tier": 1,
                    "rule_key": "fee.bps",
                    "value": 5,
                    "entity_ids": [" real_item "],
                    "status": "VERIFIED",
                },
                {
                    "claim_id": " c-1 ",
                    "source_id": "s2",
                    "tier": 1,
                    "rule_key": " fee.bps ",
                    "value": 99,
                    "entity_ids": ["real_item"],
                    "status": "VERIFIED",
                },
            ],
            {"real_item"},
            "padded-bot",
        )
        self.assertEqual(padded_report["readiness"], "BLOCKED")
        self.assertTrue(any("Duplicate claim_id" in e for e in padded_report["schema_errors"]))
        self.assertEqual(len(padded_report["conflicts"]), 1)
        self.assertEqual(padded_report["ghost_entities"], [])

    def test_stale_only_blocks_while_stale_entities_do_not_require_ground_truth(self) -> None:
        stale_only = audit_evidence.audit_evidence(
            [
                {
                    "claim_id": "c-1",
                    "source_id": "s1",
                    "tier": 3,
                    "rule_key": "old.rule",
                    "value": 1,
                    "entity_ids": [],
                    "status": "STALE",
                }
            ],
            set(),
            "stale-bot",
        )
        self.assertEqual(stale_only["readiness"], "BLOCKED")
        self.assertIn("No VERIFIED claims found in input", stale_only["blocking_reasons"])

        mixed = audit_evidence.audit_evidence(
            [
                {
                    "claim_id": "c-1",
                    "source_id": "s1",
                    "tier": 1,
                    "rule_key": "active.threshold",
                    "value": 10,
                    "entity_ids": [],
                    "status": "VERIFIED",
                },
                {
                    "claim_id": "c-2",
                    "source_id": "s2",
                    "tier": 3,
                    "rule_key": "old.entity_rule",
                    "value": "old",
                    "entity_ids": ["retired_entity"],
                    "status": "STALE",
                },
            ],
            set(),
            "mixed-bot",
        )
        self.assertEqual(mixed["readiness"], "READY")

    def test_utf8_bom_and_null_bot_system_handled_cleanly(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            bom_path = Path(tmp) / "bom_bundle.json"
            payload = dict(audit_evidence.SAMPLE_BUNDLE)
            payload["bot_system"] = None
            bom_path.write_text(json.dumps(payload), encoding="utf-8-sig")

            proc = subprocess.run(
                [sys.executable, str(SCRIPTS_DIR / "audit_evidence.py"), str(bom_path), "--json"],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(proc.returncode, 0, proc.stderr)
            report = json.loads(proc.stdout)
            self.assertEqual(report["readiness"], "READY")
            self.assertEqual(report["bot_system"], "bom_bundle")


class TestCheckPolicyDrift(unittest.TestCase):
    """Tests for scripts/check_policy_drift.py."""

    def test_sample_trading_bundle_matches_expected_output(self) -> None:
        proc = subprocess.run(
            [
                sys.executable,
                str(SCRIPTS_DIR / "check_policy_drift.py"),
                str(ASSETS_DIR / "sample_trading_bot.json"),
                "--json",
            ],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        actual = json.loads(proc.stdout)
        expected = json.loads(
            (EXPECTED_DIR / "check_policy_drift_sample.json").read_text(encoding="utf-8")
        )
        self.assertEqual(actual, expected)

    def test_detects_split_brain_unverified_unwired_and_missing_invariants(self) -> None:
        bundle = {
            "bot_system": "broken-bot",
            "safety_invariants": ["zero_spend", "rate_limit"],
            "claims": [
                {"claim_id": "c-1", "status": "UNVERIFIED"},
                {"claim_id": "c-2", "status": "VERIFIED"},
            ],
            "proposals": [
                {
                    "proposal_id": "p-1",
                    "rule_key": "policy.alpha",
                    "target_module": "src/policy.py",
                    "status": "APPROVED",
                    "evidence_ids": ["c-1"],
                    "preserves_invariants": ["zero_spend"],
                    "test_ref": "",
                },
                {
                    "proposal_id": "p-2",
                    "rule_key": "policy.unwired",
                    "target_module": "src/missing.py",
                    "status": "APPROVED",
                    "evidence_ids": ["c-2"],
                    "preserves_invariants": ["zero_spend", "rate_limit"],
                    "test_ref": "tests/test_missing.py::test_x",
                },
            ],
            "implemented_rules": [
                {"rule_key": "policy.alpha", "module": "src/policy.py", "symbol": "ALPHA"},
                {"rule_key": "policy.alpha", "module": "src/executor.py", "symbol": "ALPHA"},
                {"rule_key": "policy.orphan", "module": "src/legacy.py", "symbol": "ORPHAN"},
            ],
        }
        report = check_policy_drift.evaluate_policy_drift(bundle)
        self.assertEqual(report["status"], "DRIFT_DETECTED")
        self.assertEqual(len(report["unverified_promotions"]), 1)
        self.assertEqual(len(report["split_brain_rules"]), 1)
        self.assertEqual(len(report["unimplemented_proposals"]), 1)
        self.assertEqual(len(report["untested_proposals"]), 1)
        self.assertEqual(len(report["unbacked_rules"]), 1)
        self.assertEqual(report["missing_invariants"][0]["missing_invariants"], ["rate_limit"])

    def test_target_dir_scan_catches_missing_symbol_split_brain_and_path_escape(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            src = root / "bot_src"
            src.mkdir()
            (src / "policy.py").write_text("STOP_LOSS_PCT = 0.02\n", encoding="utf-8")
            (src / "executor.py").write_text("STOP_LOSS_PCT = 0.05\n", encoding="utf-8")

            bundle = {
                "bot_system": "live-scan-bot",
                "safety_invariants": [],
                "claims": [{"claim_id": "c-1", "status": "VERIFIED"}],
                "proposals": [
                    {
                        "proposal_id": "p-1",
                        "rule_key": "risk.stop_loss",
                        "target_module": "policy.py",
                        "status": "APPROVED",
                        "evidence_ids": ["c-1"],
                        "preserves_invariants": [],
                        "test_ref": "tests/test_risk.py::test_sl",
                    },
                    {
                        "proposal_id": "p-2",
                        "rule_key": "risk.escape",
                        "target_module": "../outside.py",
                        "status": "APPROVED",
                        "evidence_ids": ["c-1"],
                        "preserves_invariants": [],
                        "test_ref": "tests/test_risk.py::test_esc",
                    },
                ],
                "implemented_rules": [
                    {"rule_key": "risk.stop_loss", "module": "policy.py", "symbol": "STOP_LOSS_PCT"},
                    {"rule_key": "risk.escape", "module": "../outside.py", "symbol": "SECRET"},
                ],
            }
            report = check_policy_drift.evaluate_policy_drift(bundle, target_dir=src.resolve())
            self.assertEqual(report["status"], "DRIFT_DETECTED")
            issues = [f["issue"] for f in report["target_dir_findings"]]
            self.assertTrue(any("Possible split-brain definition" in i for i in issues))
            self.assertTrue(any("escapes target_dir" in i for i in issues))

    def test_rejected_proposal_and_duplicate_claim_id_fail_closed(self) -> None:
        bundle = {
            "bot_system": "fail-closed-bot",
            "safety_invariants": [],
            "claims": [
                {"claim_id": "dup-1", "status": "UNVERIFIED"},
                {"claim_id": "dup-1", "status": "VERIFIED"},
            ],
            "proposals": [
                {
                    "proposal_id": "p-dup",
                    "rule_key": "policy.dup",
                    "target_module": "src/dup.py",
                    "status": "APPROVED",
                    "evidence_ids": ["dup-1"],
                    "preserves_invariants": [],
                    "test_ref": "tests/test_dup.py::test_dup",
                },
                {
                    "proposal_id": "p-rej",
                    "rule_key": "policy.rejected",
                    "target_module": "src/rej.py",
                    "status": "REJECTED",
                    "evidence_ids": ["dup-1"],
                    "preserves_invariants": [],
                    "test_ref": "tests/test_rej.py::test_rej",
                },
            ],
            "implemented_rules": [
                {"rule_key": "policy.dup", "module": "src/dup.py", "symbol": "DUP"},
                {"rule_key": "policy.rejected", "module": "src/rej.py", "symbol": "REJ"},
            ],
        }
        report = check_policy_drift.evaluate_policy_drift(bundle)
        self.assertEqual(report["status"], "DRIFT_DETECTED")
        self.assertTrue(
            any("DUPLICATE_ID" in item["reason"] for item in report["unverified_promotions"])
        )
        self.assertTrue(
            any(item["rule_key"] == "policy.rejected" for item in report["unbacked_rules"])
        )

    def test_empty_bundle_and_malformed_proposals_rules_fail_schema_check(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            unrelated = Path(tmp) / "unrelated.json"
            unrelated.write_text(json.dumps({"unrelated": 123}), encoding="utf-8-sig")
            proc = subprocess.run(
                [sys.executable, str(SCRIPTS_DIR / "check_policy_drift.py"), str(unrelated), "--json"],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(proc.returncode, 1)
            report = json.loads(proc.stdout)
            self.assertEqual(report["status"], "DRIFT_DETECTED")
            self.assertIn("No proposals or implemented_rules found in input", report["schema_errors"])

        bad_bundle = {
            "bot_system": "typo-bot",
            "safety_invariants": ["zero_spend"],
            "claims": [
                {"claim_id": "c-1", "status": "VERIFIED"},
                {"claim_id": " c-1 ", "status": "UNVERIFIED"},
            ],
            "proposals": [
                {
                    "proposal_id": "p-1",
                    "rule_key": "k.one",
                    "status": "APPROVD",
                    "evidence_ids": ["c-1"],
                },
                {
                    "proposal_id": "p-1",
                    "rule_key": "k.two",
                    "status": "APPROVED",
                    "target_module": "",
                    "evidence_ids": ["c-1"],
                    "preserves_invariants": ["zero_spend"],
                    "test_ref": "tests/t.py::t1",
                },
            ],
            "implemented_rules": [{"rule": "wrong_key_name", "file": "src/x.py"}],
        }
        drift = check_policy_drift.evaluate_policy_drift(bad_bundle)
        self.assertEqual(drift["status"], "DRIFT_DETECTED")
        self.assertTrue(any("status must be one of" in e for e in drift["schema_errors"]))
        self.assertTrue(any("Duplicate proposal_id" in e for e in drift["schema_errors"]))
        self.assertTrue(any("non-empty target_module" in e for e in drift["schema_errors"]))
        self.assertTrue(any("implemented_rule[0]: rule_key" in e for e in drift["schema_errors"]))
        self.assertTrue(any("DUPLICATE_ID" in item["reason"] for item in drift["unverified_promotions"]))

    def test_ast_and_multilang_target_dir_scan_avoids_false_positives_and_catches_comment_only(
        self,
    ) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp)
            (src / "policy.py").write_text(
                "def compute_score(x: int) -> int:\n    return x\n\nMAX_RETRIES: int = 3\n",
                encoding="utf-8",
            )
            (src / "caller.py").write_text(
                "from policy import compute_score, MAX_RETRIES\n\n"
                "class Consumer:\n"
                "    def __init__(self, MAX_RETRIES: int = 3) -> None:\n"
                "        self.retries = MAX_RETRIES\n\n"
                "def run() -> None:\n"
                '    """\n    MAX_RETRIES: documented in docstring\n    """\n'
                "    compute_score(42)\n"
                "    helper(\n"
                "        MAX_RETRIES=5,\n"
                "    )\n"
                "    if (\n"
                "        MAX_RETRIES == 3\n"
                "    ):\n"
                "        pass\n",
                encoding="utf-8",
            )
            (src / "comment_only.py").write_text(
                "# TODO: define STOP_LOSS_PCT later\n", encoding="utf-8"
            )
            (src / "config.ts").write_text(
                "export const RATE_LIMIT = 60;\n", encoding="utf-8"
            )
            (src / "consumer.ts").write_text(
                "// const RATE_LIMIT = 999;\n/* RATE_LIMIT: 10 */\nconsole.log(RATE_LIMIT);\n",
                encoding="utf-8",
            )

            clean_bundle = {
                "bot_system": "ast-clean-bot",
                "safety_invariants": [],
                "claims": [{"claim_id": "c-1", "status": "VERIFIED"}],
                "proposals": [
                    {
                        "proposal_id": "p-1",
                        "rule_key": "r.score",
                        "target_module": "policy.py",
                        "status": "APPROVED",
                        "evidence_ids": ["c-1"],
                        "preserves_invariants": [],
                        "test_ref": "tests/t.py::t1",
                    },
                    {
                        "proposal_id": "p-2",
                        "rule_key": "r.retries",
                        "target_module": "policy.py",
                        "status": "APPROVED",
                        "evidence_ids": ["c-1"],
                        "preserves_invariants": [],
                        "test_ref": "tests/t.py::t2",
                    },
                    {
                        "proposal_id": "p-3",
                        "rule_key": "r.rate",
                        "target_module": "config.ts",
                        "status": "APPROVED",
                        "evidence_ids": ["c-1"],
                        "preserves_invariants": [],
                        "test_ref": "tests/t.ts::t3",
                    },
                ],
                "implemented_rules": [
                    {"rule_key": "r.score", "module": "policy.py", "symbol": "compute_score"},
                    {"rule_key": "r.retries", "module": "policy.py", "symbol": "MAX_RETRIES"},
                    {"rule_key": "r.rate", "module": "config.ts", "symbol": "RATE_LIMIT"},
                ],
            }
            clean_report = check_policy_drift.evaluate_policy_drift(
                clean_bundle, target_dir=src.resolve()
            )
            self.assertEqual(clean_report["status"], "CLEAN", clean_report)

            comment_bundle = {
                "bot_system": "comment-only-bot",
                "safety_invariants": [],
                "claims": [{"claim_id": "c-1", "status": "VERIFIED"}],
                "proposals": [
                    {
                        "proposal_id": "p-sl",
                        "rule_key": "r.sl",
                        "target_module": "comment_only.py",
                        "status": "APPROVED",
                        "evidence_ids": ["c-1"],
                        "preserves_invariants": [],
                        "test_ref": "tests/t.py::t_sl",
                    }
                ],
                "implemented_rules": [
                    {"rule_key": "r.sl", "module": "comment_only.py", "symbol": "STOP_LOSS_PCT"}
                ],
            }
            comment_report = check_policy_drift.evaluate_policy_drift(
                comment_bundle, target_dir=src.resolve()
            )
            self.assertEqual(comment_report["status"], "DRIFT_DETECTED")
            self.assertTrue(
                any("not found in comment_only.py" in f["issue"] for f in comment_report["target_dir_findings"])
            )


if __name__ == "__main__":
    unittest.main()
