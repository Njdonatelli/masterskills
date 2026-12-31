#!/usr/bin/env python3
"""Unit tests for compare_offers.py landed-cost, tax, and reward math."""

from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import compare_offers as co


class TestCompareOffers(unittest.TestCase):
    """Verify California tax, post-tax card rewards, private-party used, and sorting."""

    def test_card_rewards_apply_to_charged_total_and_exec_to_pretax(self) -> None:
        """Costco Exec 2% is pre-tax; credit card 2% is on full charged total."""
        offer = {
            "retailer": "Costco San Marcos",
            "item": "Air Purifier",
            "price": 200.00,
            "instant_savings": 20.00,
            "shipping": 10.00,
            "tax_preset": "san-marcos",  # 7.75%
        }
        res = co.evaluate_offer(
            offer,
            default_tax_rate=co.DEFAULT_TAX_RATE,
            costco_exec=True,
            default_card_reward_pct=2.0,
        )
        # Subtotal: 180.00; San Marcos tax 7.75%: 13.95; charged total: 203.95
        self.assertEqual(res.subtotal, 180.00)
        self.assertEqual(res.tax_rate, 0.0775)
        self.assertEqual(res.tax, 13.95)
        self.assertEqual(res.landed_cost, 203.95)
        # Exec 2% on $180.00 = $3.60; Card 2% on $203.95 = $4.08
        self.assertEqual(res.exec_reward, 3.60)
        self.assertEqual(res.card_reward, 4.08)
        self.assertEqual(res.rewards_value, 7.68)
        self.assertEqual(res.net_cost, 196.27)

    def test_private_party_cash_used_has_zero_tax_and_zero_card_rewards(self) -> None:
        """Cash private-party listings default to 0% sales tax and 0% card rewards."""
        offer = {
            "retailer": "Craigslist Oceanside",
            "item": "Used Desk",
            "price": 120.00,
            "drive_cost": 6.50,
            "private_party": True,
        }
        res = co.evaluate_offer(
            offer,
            default_tax_rate=0.0825,
            costco_exec=True,
            default_card_reward_pct=2.0,
        )
        self.assertTrue(res.private_party)
        self.assertEqual(res.seller_tier, "private")
        self.assertEqual(res.tax, 0.0)
        self.assertEqual(res.landed_cost, 126.50)
        self.assertEqual(res.exec_reward, 0.0)
        self.assertEqual(res.card_reward, 0.0)
        self.assertEqual(res.net_cost, 126.50)

    def test_drive_cost_excluded_from_card_rewards_on_retail_pickup(self) -> None:
        """Opportunity/fuel drive_cost adds to landed cost but earns no card cashback."""
        offer = {
            "retailer": "Best Buy Vista",
            "item": "Monitor",
            "price": 100.00,
            "drive_cost": 10.00,
            "tax_preset": "vista",
        }
        res = co.evaluate_offer(
            offer,
            default_tax_rate=0.0825,
            costco_exec=False,
            default_card_reward_pct=2.0,
        )
        # Charged to card: $108.25 -> 2% = $2.17; landed incl drive: $118.25
        self.assertEqual(res.tax, 8.25)
        self.assertEqual(res.landed_cost, 118.25)
        self.assertEqual(res.card_reward, 2.17)
        self.assertEqual(res.net_cost, 116.08)

    def test_default_sort_ranks_by_landed_not_delayed_cashback(self) -> None:
        """Default sort orders by checkout landed cost, keeping cashback separate."""
        a = co.evaluate_offer(
            {"retailer": "Store A", "price": 100.0, "card_reward_pct": 0.0},
            0.0825,
            False,
            0.0,
        )
        b = co.evaluate_offer(
            {"retailer": "Store B", "price": 101.0, "card_reward_pct": 5.0},
            0.0825,
            False,
            0.0,
        )
        ranked_landed = co.sort_results([b, a], "landed")
        self.assertEqual(ranked_landed[0].retailer, "Store A")

        ranked_net = co.sort_results([b, a], "net")
        self.assertEqual(ranked_net[0].retailer, "Store B")

    def test_out_of_stock_sorts_last_and_unknown_preset_raises(self) -> None:
        """Out-of-stock items always rank after in-stock items; bad preset fails cleanly."""
        oos = co.evaluate_offer(
            {"retailer": "Cheap OOS", "price": 50.0, "in_stock": False},
            0.0825,
            False,
            0.0,
        )
        instock = co.evaluate_offer(
            {"retailer": "Available", "price": 90.0, "in_stock": True},
            0.0825,
            False,
            0.0,
        )
        ranked = co.sort_results([oos, instock], "landed")
        self.assertEqual(ranked[0].retailer, "Available")

        with self.assertRaises(ValueError):
            co.evaluate_offer(
                {"retailer": "Bad", "price": 10.0, "tax_preset": "mars"},
                0.0825,
                False,
                0.0,
            )

    def test_cli_stdin_json_roundtrip(self) -> None:
        """CLI accepts stdin JSON and outputs valid JSON ranked by landed cost."""
        payload = json.dumps(
            {
                "tax_preset": "oceanside",
                "offers": [
                    {
                        "retailer": "Amazon",
                        "item": "Kettle",
                        "price": 50.00,
                        "seller_tier": "1P",
                        "price_history": "Near 90d avg",
                    },
                    {
                        "retailer": "OfferUp Local",
                        "item": "Kettle (used)",
                        "price": 30.00,
                        "drive_cost": 5.00,
                        "channel": "used_private",
                    },
                ],
            }
        )
        proc = subprocess.run(
            [
                sys.executable,
                str(SCRIPT_DIR / "compare_offers.py"),
                "-",
                "--card-reward-pct",
                "2.0",
                "--format",
                "json",
            ],
            input=payload,
            capture_output=True,
            text=True,
            check=True,
        )
        out = json.loads(proc.stdout)
        self.assertEqual(len(out), 2)
        self.assertEqual(out[0]["retailer"], "OfferUp Local")
        self.assertEqual(out[0]["landed_cost"], 35.0)
        self.assertEqual(out[0]["tax"], 0.0)
        self.assertEqual(out[1]["retailer"], "Amazon")
        self.assertEqual(out[1]["landed_cost"], 54.12)
        self.assertEqual(out[1]["card_reward"], 1.08)


if __name__ == "__main__":
    unittest.main()
