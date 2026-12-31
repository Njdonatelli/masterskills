"""Unit tests for scripts/build_manifest.py."""
from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_manifest


class TestBuildManifest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        self.config_path = self.root / "marketplace.config.json"
        self.plugin_dir = self.root / "plugins" / "masterskills"
        (self.plugin_dir / "skills").mkdir(parents=True)
        self.config_path.write_text(
            json.dumps(
                {
                    "name": "masterskills",
                    "version": "2.1.0",
                    "owner": {"name": "Tester", "url": "https://example.com"},
                    "homepage": "https://example.com",
                    "repository": "https://example.com",
                    "license": "MIT",
                    "description": "Test marketplace.",
                    "plugins": [
                        {
                            "name": "masterskills",
                            "source": "./plugins/masterskills",
                            "description": "Curated skills.",
                            "category": "productivity",
                            "keywords": ["skills"],
                        }
                    ],
                },
                indent=2,
            )
            + "\n",
            encoding="utf-8",
        )

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def _add_skill(self, name: str, description: str) -> None:
        d = self.plugin_dir / "skills" / name
        d.mkdir(parents=True, exist_ok=True)
        (d / "SKILL.md").write_text(
            f"---\nname: {name}\ndescription: {description}\n---\n# {name}\n",
            encoding="utf-8",
        )

    def _run(self, argv: list[str]) -> int:
        with (
            mock.patch.object(build_manifest, "ROOT", self.root),
            mock.patch.object(build_manifest, "CONFIG", self.config_path),
        ):
            return build_manifest.main(argv)

    def test_bump_patch_version_helper(self) -> None:
        self.assertEqual(build_manifest.bump_patch_version("2.1.0"), "2.1.1")
        self.assertEqual(build_manifest.bump_patch_version("2.1.9"), "2.1.10")
        with self.assertRaises(ValueError):
            build_manifest.bump_patch_version("2.1")

    def test_bump_patch_updates_config_and_manifests(self) -> None:
        self._add_skill("roast", "Stress-test ideas to GO, RESHAPE, or KILL")
        self.assertEqual(self._run(["--bump-patch"]), 0)

        cfg = json.loads(self.config_path.read_text(encoding="utf-8"))
        mkt = json.loads((self.root / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
        plg = json.loads((self.plugin_dir / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
        self.assertEqual(cfg["version"], "2.1.1")
        self.assertEqual(mkt["metadata"]["version"], "2.1.1")
        self.assertEqual(mkt["plugins"][0]["version"], "2.1.1")
        self.assertEqual(plg["version"], "2.1.1")

    def test_bump_patch_does_not_mutate_config_on_validation_error(self) -> None:
        self._add_skill("too-long", "x" * 201)
        self.assertEqual(self._run(["--bump-patch"]), 1)

        cfg = json.loads(self.config_path.read_text(encoding="utf-8"))
        self.assertEqual(cfg["version"], "2.1.0")
        self.assertFalse((self.root / ".claude-plugin" / "marketplace.json").exists())
        self.assertFalse((self.plugin_dir / ".claude-plugin" / "plugin.json").exists())


if __name__ == "__main__":
    unittest.main()
