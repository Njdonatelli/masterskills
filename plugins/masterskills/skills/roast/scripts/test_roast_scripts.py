#!/usr/bin/env python3
"""Unit and 100k-grid invariant tests for /roast v2 scripts (stdlib unittest + pytest compatible)."""

from __future__ import annotations

import io
import itertools
import json
import sys
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import brief_builder  # noqa: E402
import cheapest_test_designer  # noqa: E402
import verdict_synthesizer  # noqa: E402

VERDICT_RANK = {"KILL": 0, "RESHAPE": 1, "GO": 2}


def _run_cli(module, argv: list[str]) -> tuple[int, str, str]:
    stdout_buf, stderr_buf = io.StringIO(), io.StringIO()
    with redirect_stdout(stdout_buf), redirect_stderr(stderr_buf):
        code = module.main(argv)
    return code, stdout_buf.getvalue(), stderr_buf.getvalue()


def _find_monotonicity_violation(
    verdicts: dict[tuple[int, int, int, int, int], int],
) -> tuple[tuple[int, int, int, int, int], tuple[int, int, int, int, int]] | None:
    for combo, rank in verdicts.items():
        for idx, val in enumerate(combo):
            if val == 10:
                continue
            higher = (*combo[:idx], val + 1, *combo[idx + 1 :])
            if verdicts[higher] < rank:
                return combo, higher
    return None


class TestVerdictSynthesizer(unittest.TestCase):
    def test_default_and_grounded_weights(self) -> None:
        self.assertAlmostEqual(sum(verdict_synthesizer.DEFAULT_WEIGHTS.values()), 1.0, places=9)
        self.assertAlmostEqual(sum(verdict_synthesizer.GROUNDED_CUSTOMER_WEIGHTS.values()), 1.0, places=9)
        self.assertEqual(
            verdict_synthesizer.DEFAULT_WEIGHTS,
            {
                "investigator": 0.30,
                "critic": 0.25,
                "analyst": 0.20,
                "customer": 0.15,
                "champion": 0.10,
            },
        )
        self.assertEqual(verdict_synthesizer.GROUNDED_CUSTOMER_WEIGHTS["customer"], 0.30)

        default_res = verdict_synthesizer.synthesize(**verdict_synthesizer.SAMPLE)
        grounded_res = verdict_synthesizer.synthesize(
            **verdict_synthesizer.SAMPLE, customer_grounded=True
        )
        self.assertEqual(default_res["composite_score"], 5.60)
        self.assertFalse(default_res["customer_grounded"])
        self.assertEqual(grounded_res["composite_score"], 5.65)
        self.assertTrue(grounded_res["customer_grounded"])

    def test_centered_lift_and_drag_fixes_champion_blame_bug(self) -> None:
        # Bug 1 regression: sample previously reported biggest_drag = champion (8/10).
        res = verdict_synthesizer.synthesize(**verdict_synthesizer.SAMPLE)
        self.assertEqual(res["dominant_factor"], "analyst")
        self.assertEqual(res["biggest_drag"], "critic")

        # Audit panel scores (3, 8, 5, 6, 5) previously reported dominant_factor = customer (5/10).
        audit_res = verdict_synthesizer.synthesize(
            critic=3, champion=8, analyst=5, investigator=6, customer=5
        )
        self.assertEqual(audit_res["composite_score"], 5.10)
        self.assertEqual(audit_res["dominant_factor"], "champion")
        self.assertEqual(audit_res["biggest_drag"], "critic")

        # Unanimous high / low / neutral boundary cases must not mislabel lift or drag.
        all_high = verdict_synthesizer.synthesize(8, 8, 8, 8, 8)
        self.assertEqual(all_high["dominant_factor"], "investigator")
        self.assertIsNone(all_high["biggest_drag"])

        all_low = verdict_synthesizer.synthesize(2, 2, 2, 2, 2)
        self.assertIsNone(all_low["dominant_factor"])
        self.assertEqual(all_low["biggest_drag"], "investigator")

        all_neutral = verdict_synthesizer.synthesize(5.5, 5.5, 5.5, 5.5, 5.5)
        self.assertIsNone(all_neutral["dominant_factor"])
        self.assertIsNone(all_neutral["biggest_drag"])

    def test_kill_gates_fire_above_4_5_and_investigator_veto_works(self) -> None:
        # Compound severe failure: customer=1 + critic=2 with composite 5.55 must KILL.
        res = verdict_synthesizer.synthesize(
            critic=2, champion=9, analyst=8, investigator=8, customer=1
        )
        self.assertGreaterEqual(res["composite_score"], 4.5)
        self.assertEqual(res["verdict"], "KILL")
        self.assertTrue(res["gate_downgraded_kill"])
        self.assertEqual(set(res["severe_gates"]), {"critic", "customer"})

        # Investigator veto gate <= 2 downgrades a >= 7.0 composite from GO to RESHAPE.
        inv_veto = verdict_synthesizer.synthesize(
            critic=9, champion=10, analyst=9, investigator=2, customer=9
        )
        self.assertEqual(inv_veto["composite_score"], 7.00)
        self.assertEqual(inv_veto["verdict"], "RESHAPE")
        self.assertTrue(inv_veto["gate_downgraded_go"])
        self.assertTrue(any("MARKET-CONTRADICTION GATE" in g for g in inv_veto["gates_triggered"]))

        # Analyst <= 2 with 4.5 <= composite < 5.5 triggers KILL (previously omitted).
        analyst_kill = verdict_synthesizer.synthesize(
            critic=6, champion=8, analyst=2, investigator=6, customer=6
        )
        self.assertEqual(analyst_kill["composite_score"], 5.40)
        self.assertEqual(analyst_kill["verdict"], "KILL")
        self.assertTrue(analyst_kill["gate_downgraded_kill"])

        # Investigator <= 2 with 4.5 <= composite < 5.5 triggers KILL.
        inv_kill = verdict_synthesizer.synthesize(
            critic=7, champion=8, analyst=6, investigator=2, customer=6
        )
        self.assertEqual(inv_kill["composite_score"], 5.25)
        self.assertEqual(inv_kill["verdict"], "KILL")
        self.assertTrue(inv_kill["gate_downgraded_kill"])

    def test_confidence_excludes_forced_bull_champion(self) -> None:
        # Unanimous 4-seat KILL with forced-bull Champion=8 must be high confidence, not low.
        res = verdict_synthesizer.synthesize(
            critic=2, champion=8, analyst=2, investigator=3, customer=2
        )
        self.assertEqual(res["verdict"], "KILL")
        self.assertEqual(res["confidence"], "high")
        self.assertEqual(res["confidence_spread"], 1.0)
        self.assertEqual(res["score_spread"], 6.0)
        self.assertIsNotNone(res["tension"])

        # Gate-downgraded GO can genuinely reach medium confidence (not forced to low).
        downgraded_med = verdict_synthesizer.synthesize(
            critic=7, champion=10, analyst=7, investigator=8, customer=3
        )
        self.assertEqual(downgraded_med["composite_score"], 7.00)
        self.assertEqual(downgraded_med["verdict"], "RESHAPE")
        self.assertTrue(downgraded_med["gate_downgraded_go"])
        self.assertEqual(downgraded_med["confidence"], "medium")

    def test_strict_validation_rejects_nan_inf_out_of_range_and_bool(self) -> None:
        bad_values = [float("nan"), float("inf"), float("-inf"), 0.0, 0.99, 10.01, -5.0, True, False]
        for bad in bad_values:
            with self.subTest(bad=bad):
                self.assertRaises(ValueError, verdict_synthesizer.synthesize, bad, 5, 5, 5, 5)

        code, _, err = _run_cli(
            verdict_synthesizer,
            ["--critic", "nan", "--champion", "8", "--analyst", "7", "--investigator", "5", "--customer", "6"],
        )
        self.assertEqual(code, 2)
        self.assertIn("finite", err)

        code_oor, _, err_oor = _run_cli(
            verdict_synthesizer,
            ["--critic", "11", "--champion", "8", "--analyst", "7", "--investigator", "5", "--customer", "6"],
        )
        self.assertEqual(code_oor, 2)
        self.assertIn("between 1 and 10", err_oor)

    def test_float_display_matches_calculation(self) -> None:
        res = verdict_synthesizer.synthesize(
            critic=3.5, champion=8.5, analyst=6.25, investigator=5.5, customer=4.75
        )
        rendered = verdict_synthesizer.render_human(res)
        self.assertIn("Critic 3.5", rendered)
        self.assertIn("Champion 8.5", rendered)
        self.assertIn("Analyst 6.25", rendered)
        self.assertIn("Investigator 5.5", rendered)
        self.assertIn("Customer 4.75", rendered)
        self.assertIn("scored 8.5", rendered)
        self.assertIn("scored 3.5", rendered)
        self.assertIn("a 5-point split", rendered)

        # Fractional score just above a gate must not display as the gated integer.
        just_above = verdict_synthesizer.synthesize(
            critic=2.004, champion=8, analyst=8, investigator=8, customer=8
        )
        self.assertEqual(just_above["gates_triggered"], [])
        self.assertIn("Critic 2.004", verdict_synthesizer.render_human(just_above))

        # 8-point split uses "an 8-point split".
        eight_split = verdict_synthesizer.synthesize(2, 10, 5, 5, 5)
        self.assertIn("an 8-point split", eight_split["tension"])

    def test_fractional_thresholds_do_not_round_across_boundaries(self) -> None:
        # Raw composite 6.996 < 7.0 must stay RESHAPE, not round up to 7.00 GO.
        near_go = verdict_synthesizer.synthesize(
            critic=6, champion=10, analyst=7, investigator=8, customer=4.64
        )
        self.assertEqual(near_go["composite_score"], 6.996)
        self.assertEqual(near_go["verdict"], "RESHAPE")
        self.assertIn("Composite: 6.996/10", verdict_synthesizer.render_human(near_go))

        # Raw composite 5.496 < 5.5 with critic=2 must trigger KILL, not escape via rounding.
        near_kill = verdict_synthesizer.synthesize(
            critic=2, champion=10, analyst=6, investigator=6, customer=6.64
        )
        self.assertEqual(near_kill["composite_score"], 5.496)
        self.assertEqual(near_kill["verdict"], "KILL")
        self.assertTrue(near_kill["gate_downgraded_kill"])

        # Raw composite 4.496 < 4.5 must stay KILL.
        near_reshape = verdict_synthesizer.synthesize(
            critic=4, champion=5, analyst=4, investigator=5, customer=4.64
        )
        self.assertEqual(near_reshape["composite_score"], 4.496)
        self.assertEqual(near_reshape["verdict"], "KILL")

        # Raw spread 3.996 < 4 must not trigger tension; core spread 2.004 > 2 must stay medium.
        near_spread = verdict_synthesizer.synthesize(
            critic=4.0, champion=7.996, analyst=5.0, investigator=6.004, customer=5.0
        )
        self.assertIsNone(near_spread["tension"])
        self.assertEqual(near_spread["confidence"], "medium")

        # Tiny positive centered delta must stay non-zero in centered_contributions when dominant.
        tiny_lift = verdict_synthesizer.synthesize(5.501, 5.5, 5.5, 5.5, 5.5)
        self.assertEqual(tiny_lift["dominant_factor"], "critic")
        self.assertGreater(tiny_lift["centered_contributions"]["critic"], 0.0)

    def _assert_centered_bounds(
        self, combo: tuple[int, int, int, int, int], res: dict[str, object]
    ) -> None:
        dom = res["dominant_factor"]
        drg = res["biggest_drag"]
        scores = res["scores"]
        if dom is None:
            self.assertTrue(all(v <= 5.5 for v in combo))
        else:
            self.assertGreater(scores[dom], 5.5)
        if drg is None:
            self.assertTrue(all(v >= 5.5 for v in combo))
        else:
            self.assertLess(scores[drg], 5.5)

    def _check_100k_grid(self, customer_grounded: bool) -> None:
        verdicts: dict[tuple[int, int, int, int, int], int] = {}
        single_severe_kills = {seat: 0 for seat in verdict_synthesizer.CORE_SEATS}
        compound_high_kills = 0
        go_veto_confidences: set[str] = set()

        for combo in itertools.product(range(1, 11), repeat=5):
            res = verdict_synthesizer.synthesize(*combo, customer_grounded=customer_grounded)
            verdicts[combo] = VERDICT_RANK[res["verdict"]]
            self._assert_centered_bounds(combo, res)

            if res["gate_downgraded_kill"] and len(res["severe_gates"]) == 1:
                single_severe_kills[res["severe_gates"][0]] += 1
            elif res["gate_downgraded_kill"] and res["composite_score"] >= 5.5:
                compound_high_kills += 1
            if res["gate_downgraded_go"]:
                go_veto_confidences.add(res["confidence"])

        violation = _find_monotonicity_violation(verdicts)
        self.assertIsNone(violation, f"Monotonicity violated: {violation}")
        for seat, count in single_severe_kills.items():
            self.assertGreater(count, 0, f"Dead single-seat KILL gate for {seat}")
        self.assertGreater(compound_high_kills, 0, "Dead compound severe KILL gate")
        self.assertIn("low", go_veto_confidences)
        if not customer_grounded:
            self.assertIn("medium", go_veto_confidences)

    def test_exhaustive_100k_grid_invariants_both_weight_modes(self) -> None:
        self._check_100k_grid(customer_grounded=False)
        self._check_100k_grid(customer_grounded=True)

    def test_cli_json_roundtrip(self) -> None:
        code, out, err = _run_cli(
            verdict_synthesizer, ["--sample", "--customer-grounded", "--output-format", "json"]
        )
        self.assertEqual(code, 0)
        self.assertEqual(err, "")
        payload = json.loads(out)
        self.assertTrue(payload["customer_grounded"])
        self.assertEqual(payload["composite_score"], 5.65)


class TestBriefBuilder(unittest.TestCase):
    def test_skill_md_money_example_is_not_thin(self) -> None:
        res = brief_builder.build(
            idea="AI that drafts grant applications for small nonprofits from a 10-min intake call",
            who="1-3 person nonprofits with no grant writer",
            money="$99/mo SaaS",
            edge="I ran a nonprofit for 8 years",
            constraints="bootstrapped, first dollar in 30 days",
        )
        self.assertTrue(res["ready"])
        self.assertEqual(res["thin_fields"], [])
        self.assertIn("READY — all 4 load-bearing inputs present", res["readiness"])

        # Truly thin 1-word money input still flags as thin.
        thin = brief_builder.build(
            idea="AI that drafts grant applications for small nonprofits",
            who="1-3 person nonprofits with no grant writer",
            money="SaaS",
            edge="I ran a nonprofit for 8 years",
        )
        self.assertEqual(thin["thin_fields"], ["money"])

    def test_trailing_periods_stripped_no_double_dot(self) -> None:
        res = brief_builder.build(
            idea="Local CLI helper for weekly reviews.",
            who="Solo engineers with busy backlogs..",
            money="$19/mo subscription.",
            edge="Built three similar tools already!",
            constraints="Ship in 48 hours?",
        )
        self.assertNotIn("..", res["brief"])
        self.assertNotIn("!.", res["brief"])
        self.assertNotIn("?.", res["brief"])
        self.assertIn("The idea: Local CLI helper for weekly reviews.", res["brief"])
        self.assertIn("The founder's edge: Built three similar tools already!", res["brief"])
        self.assertIn("Constraints: Ship in 48 hours?", res["brief"])

        # Dots-only required fields must count as missing instead of silently vanishing.
        dots_only = brief_builder.build(
            idea="...",
            who="Solo engineers with busy backlogs . ",
            money="$19/mo subscription",
            edge="Built three similar tools already",
        )
        self.assertFalse(dots_only["ready"])
        self.assertEqual(dots_only["missing_required"], ["idea"])
        self.assertIn("Target buyer: Solo engineers with busy backlogs.", dots_only["brief"])

        # Multiple thin fields use plural grammar.
        plural_thin = brief_builder.build("AI", "founders", "SaaS", "me")
        self.assertIn("idea, who, money, edge are very short", plural_thin["readiness"])

    def test_internal_mode_does_not_require_money(self) -> None:
        res = brief_builder.build(
            idea="Local git pre-commit complexity gate for Python scripts",
            who="Solo developer maintaining internal skills",
            money="",
            edge="Already maintain the shared test harness",
            mode="internal",
        )
        self.assertEqual(res["mode"], "internal")
        self.assertTrue(res["ready"])
        self.assertEqual(res["missing_required"], [])
        self.assertNotIn("How it makes money", res["brief"])
        self.assertIn("Target user:", res["brief"])

        # Optional money in internal mode renders as Cost / value.
        with_cost = brief_builder.build(
            idea="Local git pre-commit complexity gate for Python scripts",
            who="Solo developer maintaining internal skills",
            money="$0 cash, 2 hours build",
            edge="Already maintain the shared test harness",
            mode="internal",
        )
        self.assertIn("Cost / value: $0 cash, 2 hours build.", with_cost["brief"])

    def test_constraints_only_cli_returns_not_ready_without_exit_2(self) -> None:
        code, out, err = _run_cli(
            brief_builder, ["--constraints", "bootstrapped, 30 days", "--output-format", "json"]
        )
        self.assertEqual(code, 0)
        self.assertEqual(err, "")
        payload = json.loads(out)
        self.assertFalse(payload["ready"])
        self.assertEqual(payload["missing_required"], ["idea", "who", "money", "edge"])
        self.assertEqual(payload["brief"], "Constraints: bootstrapped, 30 days.")

        # Truly empty invocation still exits 2.
        empty_code, _, empty_err = _run_cli(brief_builder, [])
        self.assertEqual(empty_code, 2)
        self.assertIn("error:", empty_err)


class TestCheapestTestDesigner(unittest.TestCase):
    def test_price_zero_is_not_dropped(self) -> None:
        res = cheapest_test_designer.design("price", 0.0)
        self.assertNotIn("error", res)
        self.assertIn("$0", res["note"])
        self.assertEqual(res["warning"], "")

        internal_zero = cheapest_test_designer.design("price", 0.0, mode="internal")
        self.assertIn("$0", internal_zero["note"])

    def test_negative_and_nonfinite_price_rejected(self) -> None:
        for bad_price in (-50.0, -0.01, float("nan"), float("inf"), float("-inf"), True, "bad"):
            with self.subTest(bad_price=bad_price):
                res = cheapest_test_designer.design("price", bad_price)
                self.assertIn("error", res)

        code, out, _ = _run_cli(
            cheapest_test_designer, ["--risk", "price", "--price", "-50", "--output-format", "json"]
        )
        self.assertEqual(code, 1)
        self.assertIn("invalid price", json.loads(out)["error"])

    def test_price_formatting_avoids_negative_zero_and_scientific_notation(self) -> None:
        neg_zero = cheapest_test_designer.design("demand", -0.0)
        self.assertNotIn("$-0", neg_zero["warning"])
        self.assertIn("$0", neg_zero["warning"])

        large = cheapest_test_designer.design("price", 1_000_000.0)
        self.assertIn("$1000000", large["note"])
        self.assertNotIn("e+", large["note"])

        cents = cheapest_test_designer.design("price", 99.5)
        self.assertIn("$99.50", cents["note"])

        bad_mode = cheapest_test_designer.design("demand", mode="bogus")
        self.assertIn("valid modes:", cheapest_test_designer.render_human(bad_mode))

    def test_price_on_non_price_risk_emits_warning(self) -> None:
        res = cheapest_test_designer.design("demand", 99.0)
        self.assertNotIn("error", res)
        self.assertEqual(res["note"], "")
        self.assertIn("demand", res["warning"])
        self.assertIn("$99", res["warning"])

        human = cheapest_test_designer.render_human(res)
        self.assertIn("Warning:", human)

    def test_retention_header_does_not_say_48_hour(self) -> None:
        res = cheapest_test_designer.design("retention")
        human = cheapest_test_designer.render_human(res)
        self.assertNotIn("48-Hour", human)
        self.assertIn("5-7 days (lightweight)", human)
        self.assertIn("RETENTION", human)

    def test_internal_mode_covers_all_risks_and_aliases(self) -> None:
        for risk in ("demand", "price", "feasibility", "differentiation", "channel", "retention"):
            with self.subTest(risk=risk):
                comm = cheapest_test_designer.design(risk, mode="commercial")
                intr = cheapest_test_designer.design(risk, mode="internal")
                self.assertEqual(intr["mode"], "internal")
                self.assertNotEqual(comm["test"], intr["test"])
                self.assertNotIn("Stripe", intr["cost"])

        alias_res = cheapest_test_designer.design("quota", 10.0, mode="internal")
        self.assertEqual(alias_res["risk_category"], "price")
        self.assertIn("$10", alias_res["note"])


if __name__ == "__main__":
    unittest.main()
