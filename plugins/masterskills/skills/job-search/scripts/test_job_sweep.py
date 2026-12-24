"""Unit tests for job_sweep.py (offline, zero live network calls)."""

from __future__ import annotations

from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import job_sweep


class TestJobSweep(unittest.TestCase):
    def test_match_tracks_includes_target_and_blocks_senior(self) -> None:
        all_tracks = set(job_sweep.TRACK_PATTERNS.keys())
        self.assertIn("gis", job_sweep.match_tracks("GIS Analyst", all_tracks))
        self.assertIn("it_support", job_sweep.match_tracks("Technical Support Specialist", all_tracks))
        self.assertIn("ops_automation", job_sweep.match_tracks("Junior Talent Operations Specialist", all_tracks))
        self.assertEqual(job_sweep.match_tracks("Senior GIS Analyst", all_tracks), [])
        self.assertEqual(job_sweep.match_tracks("GIS Analyst III", all_tracks), [])
        self.assertEqual(job_sweep.match_tracks("IT Support Manager", all_tracks), [])
        self.assertEqual(job_sweep.match_tracks("Customer Support Specialist (Bilingual Spanish)", all_tracks), [])
        self.assertEqual(job_sweep.match_tracks("GIS Tree Trimmer / Arborist", all_tracks), [])
        self.assertEqual(job_sweep.match_tracks("Field Operations Hazmat Technician", all_tracks), [])

    def test_early_shift_and_ca_exclusion_blockers(self) -> None:
        self.assertTrue(job_sweep.has_early_shift("Shift: 7:00 AM - 4:00 PM EST"))
        self.assertTrue(job_sweep.has_early_shift("Workday starts at 6am CST."))
        self.assertTrue(job_sweep.has_early_shift("4:30 AM PT start"))
        self.assertFalse(job_sweep.has_early_shift("Our workday starts at 8am ET."))
        self.assertFalse(job_sweep.has_early_shift("Shift: Sunday - Thursday, 8:30am - 5pm CST"))
        self.assertFalse(job_sweep.has_early_shift("Hours: 5:00 AM PT - 1:30 PM PT"))

        early = job_sweep.quick_screen_body("Remote US role. Hours 7:00am - 3:30pm ET. 1 year experience.")
        self.assertTrue(early["hard_block"])

        keeper_trap = job_sweep.quick_screen_body(
            "100% remote position from select locations (Central, Mountain or Eastern Time Zones)."
        )
        self.assertTrue(keeper_trap["hard_block"])

        vultr_trap = job_sweep.quick_screen_body("Remote US, excluding California, Colorado, and New York.")
        self.assertTrue(vultr_trap["hard_block"])

        ca_ok = job_sweep.quick_screen_body("Remote US, 8:00 AM ET start, California applicants welcome.")
        self.assertFalse(ca_ok["hard_block"])

    def test_check_location_local_and_remote_rules(self) -> None:
        self.assertEqual(job_sweep.check_location("Solana Beach, CA", mode="all"), "local")
        self.assertEqual(job_sweep.check_location("Oceanside, California", mode="local"), "local")
        self.assertIsNone(job_sweep.check_location("Oceanside, California", mode="remote"))
        self.assertEqual(job_sweep.check_location("Remote - US", mode="all"), "remote")
        self.assertEqual(job_sweep.check_location("United States", mode="remote", is_remote=True), "remote")
        self.assertIsNone(job_sweep.check_location("Remote - EMEA", mode="all", is_remote=True))
        self.assertIsNone(job_sweep.check_location("Remote - Canada", mode="all", is_remote=True))
        self.assertIsNone(job_sweep.check_location("Toronto (Remote)", mode="all", is_remote=True))
        self.assertIsNone(job_sweep.check_location("Austin, TX (Remote)", mode="all", is_remote=True))
        self.assertEqual(job_sweep.check_location("Austin, TX / Remote US", mode="all", is_remote=True), "remote")
        self.assertIsNone(job_sweep.check_location("San Francisco, CA", mode="all", workplace_type="Hybrid"))

    def test_quick_screen_body_blocks_hard_requirements(self) -> None:
        ok = job_sweep.quick_screen_body("Compensation $65,000 - $80,000. $60 phone stipend. 1-2 years of GIS or support experience.")
        self.assertFalse(ok["hard_block"])
        self.assertEqual(ok["pays"], ["$65,000 - $80,000"])

        yr_block = job_sweep.quick_screen_body("Requires at least 4+ years of enterprise IT experience.")
        self.assertTrue(yr_block["hard_block"])

        clr_block = job_sweep.quick_screen_body("Must hold an active Top Secret / TS/SCI clearance.")
        self.assertTrue(clr_block["hard_block"])

        sat_block = job_sweep.quick_screen_body("Required: hands-on multispectral and SAR imagery processing.")
        self.assertTrue(sat_block["hard_block"])

    def test_extract_applied_companies_from_goals(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "GOALS.md"
            p.write_text(
                "   - Applied Dec 15: GIS analyst (Stantec GIS Analyst, Solana Beach CA)\n"
                "   - Applied Dec 15: talent operations specialist (GitLab Junior Talent Operations Specialist)\n",
                encoding="utf-8",
            )
            skip = job_sweep.extract_applied_companies(p)
            self.assertIn("stantec", skip)
            self.assertIn("gitlab", skip)

    def test_scan_ashby_filters_onsite_outside_sd_and_returns_remote(self) -> None:
        sample = {
            "jobs": [
                {
                    "id": "111",
                    "title": "Product Support Specialist",
                    "location": "Remote - US",
                    "isRemote": True,
                    "workplaceType": "Remote",
                    "publishedAt": "2026-12-15T10:00:00Z",
                    "descriptionPlain": "1-2 years support experience. $70,000 - $85,000.",
                    "compensation": {"compensationTierSummary": "$70K - $85K"},
                    "jobUrl": "https://jobs.ashbyhq.com/demo/111",
                },
                {
                    "id": "222",
                    "title": "IT Support Specialist",
                    "location": "New York, NY",
                    "isRemote": False,
                    "workplaceType": "OnSite",
                    "publishedAt": "2026-12-15T10:00:00Z",
                    "descriptionPlain": "1 year experience.",
                    "jobUrl": "https://jobs.ashbyhq.com/demo/222",
                },
            ]
        }
        with patch.object(job_sweep, "fetch_json", return_value=(200, sample)):
            hits = job_sweep.scan_ashby("demo", {"it_support"}, "all")
        self.assertEqual(len(hits), 1)
        self.assertEqual(hits[0]["id"], "111")
        self.assertEqual(hits[0]["pays"], ["$70K - $85K"])


if __name__ == "__main__":
    unittest.main()
