"""Unit tests for scripts/sync_skills.py."""
from __future__ import annotations

import os
import stat
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sync_skills


def _write_skill(root: Path, name: str, body: str = "---\nname: test\ndescription: short\n---\n") -> Path:
    skill_dir = root / name
    skill_dir.mkdir(parents=True, exist_ok=True)
    (skill_dir / "SKILL.md").write_text(body, encoding="utf-8")
    return skill_dir


def _make_junction(link: Path, target: Path) -> None:
    if os.name == "nt":
        subprocess.run(
            ["cmd", "/c", "mklink", "/J", str(link), str(target)],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
    else:
        link.symlink_to(target, target_is_directory=True)


class TestSyncSkills(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.tmp = Path(self._tmp.name)
        self.local = self.tmp / "local_skills"
        self.repo = self.tmp / "repo_skills"
        self.builtin = self.tmp / "builtin"
        self.local.mkdir()
        self.repo.mkdir()
        self.builtin.mkdir()

    def tearDown(self) -> None:
        # Ensure read-only files created in tests do not block TemporaryDirectory cleanup
        for root, dirs, files in os.walk(self.tmp):
            for name in files + dirs:
                p = Path(root) / name
                if not p.is_symlink():
                    try:
                        os.chmod(p, stat.S_IWRITE | stat.S_IREAD)
                    except OSError:
                        pass
        self._tmp.cleanup()

    def _run_main(self, argv: list[str]) -> int:
        with (
            mock.patch.object(sync_skills, "LOCAL_SKILLS", self.local),
            mock.patch.object(sync_skills, "REPO_SKILLS", self.repo),
            mock.patch.object(sync_skills, "BUILTIN_SKILLS_ROOT", self.builtin),
        ):
            return sync_skills.main(argv)

    def test_pull_removes_readonly_git_packfiles_and_strips_junk(self) -> None:
        src = _write_skill(self.local, "gbro-collage-broll", "v2\n")
        (src / ".git" / "objects" / "pack").mkdir(parents=True)
        src_pack = src / ".git" / "objects" / "pack" / "pack-123.idx"
        src_pack.write_bytes(b"pack")
        os.chmod(src_pack, stat.S_IREAD)
        (src / "scripts" / "__pycache__").mkdir(parents=True)
        (src / "scripts" / "__pycache__" / "mod.cpython-315.pyc").write_bytes(b"pyc")
        (src / "scripts" / "tool.py").write_text("print(1)\n", encoding="utf-8")
        (src / "scripts" / "stray.pyc").write_bytes(b"pyc")

        # Pre-existing repo copy with read-only .git packfile (the exact WinError 5 failure mode)
        dst = _write_skill(self.repo, "gbro-collage-broll", "v1\n")
        (dst / ".git" / "objects" / "pack").mkdir(parents=True)
        dst_pack = dst / ".git" / "objects" / "pack" / "pack-old.idx"
        dst_pack.write_bytes(b"oldpack")
        os.chmod(dst_pack, stat.S_IREAD)

        rc = self._run_main(["pull", "--apply"])
        self.assertEqual(rc, 0)
        self.assertEqual((dst / "SKILL.md").read_text(encoding="utf-8"), "v2\n")
        self.assertTrue((dst / "scripts" / "tool.py").is_file())
        self.assertFalse((dst / ".git").exists())
        self.assertFalse((dst / "scripts" / "__pycache__").exists())
        self.assertFalse((dst / "scripts" / "stray.pyc").exists())
        # Subsequent diff reports clean even while source still holds .git and __pycache__
        self.assertFalse(sync_skills.differs(src, dst, ignore_right=False))

    def test_pull_strips_stale_repo_pycache_even_when_skill_md_matches(self) -> None:
        src = _write_skill(self.local, "roast", "same\n")
        dst = _write_skill(self.repo, "roast", "same\n")
        (dst / "scripts" / "__pycache__").mkdir(parents=True)
        (dst / "scripts" / "__pycache__" / "x.pyc").write_bytes(b"stale")

        self.assertTrue(sync_skills.differs(src, dst, ignore_right=False))
        self.assertEqual(self._run_main(["pull", "--apply"]), 0)
        self.assertFalse((dst / "scripts" / "__pycache__").exists())
        self.assertFalse(sync_skills.differs(src, dst, ignore_right=False))

    def test_pull_skips_builtin_junctions_and_push_protects_them(self) -> None:
        builtin_skill = _write_skill(self.builtin, "antigravity_guide", "builtin-long-desc\n")
        _make_junction(self.local / "antigravity_guide", builtin_skill)
        _write_skill(self.local, "normal-skill", "normal-v2\n")

        # Existing curated repo copy of antigravity_guide must not be overwritten by builtin junction
        _write_skill(self.repo, "antigravity_guide", "curated-short-desc\n")
        _write_skill(self.repo, "normal-skill", "normal-v1\n")

        self.assertEqual(self._run_main(["pull", "--apply"]), 0)
        self.assertEqual((self.repo / "antigravity_guide" / "SKILL.md").read_text(encoding="utf-8"), "curated-short-desc\n")
        self.assertEqual((self.repo / "normal-skill" / "SKILL.md").read_text(encoding="utf-8"), "normal-v2\n")

        # Push must not overwrite or unlink the local builtin junction
        self.assertEqual(self._run_main(["push", "--apply"]), 0)
        self.assertEqual((builtin_skill / "SKILL.md").read_text(encoding="utf-8"), "builtin-long-desc\n")
        self.assertTrue(sync_skills._is_under(self.local / "antigravity_guide", self.builtin))

    def test_pull_preserves_destination_only_without_prune_and_deletes_with_prune(self) -> None:
        _write_skill(self.local, "keep-me", "v1\n")
        _write_skill(self.repo, "keep-me", "v1\n")
        _write_skill(self.repo, "synced-only", "v1\n")

        # Default pull (no --prune) preserves synced-only
        self.assertEqual(self._run_main(["pull", "--apply"]), 0)
        self.assertTrue((self.repo / "synced-only").is_dir())

        # With --prune, synced-only is removed
        self.assertEqual(self._run_main(["pull", "--apply", "--prune"]), 0)
        self.assertFalse((self.repo / "synced-only").exists())

    def test_dry_run_writes_nothing(self) -> None:
        _write_skill(self.local, "new-skill", "hello\n")
        self.assertEqual(self._run_main(["pull"]), 0)
        self.assertFalse((self.repo / "new-skill").exists())

    def test_differs_detects_same_length_content_change_and_file_dir_mismatch(self) -> None:
        src = _write_skill(self.local, "edge", "aaaa\n")
        dst = _write_skill(self.repo, "edge", "bbbb\n")
        # Force identical mtime to verify shallow=False content check
        st = (src / "SKILL.md").stat()
        os.utime(dst / "SKILL.md", (st.st_atime, st.st_mtime))
        self.assertTrue(sync_skills.differs(src, dst))

        # File vs dir mismatch
        (src / "item").write_text("file", encoding="utf-8")
        (dst / "item").mkdir()
        (dst / "SKILL.md").write_text("aaaa\n", encoding="utf-8")
        self.assertTrue(sync_skills.differs(src, dst))

    def test_missing_source_returns_nonzero(self) -> None:
        missing = self.tmp / "does_not_exist"
        with (
            mock.patch.object(sync_skills, "LOCAL_SKILLS", missing),
            mock.patch.object(sync_skills, "REPO_SKILLS", self.repo),
        ):
            self.assertEqual(sync_skills.main(["status"]), 1)

    def test_copy_ignore_matches_is_ignored_for_uppercase_pyc_and_pyc_dir(self) -> None:
        src = _write_skill(self.local, "ignore-edge", "v1\n")
        (src / "scripts").mkdir()
        (src / "scripts" / "MOD.PYC").write_bytes(b"pyc")
        (src / "scripts" / "dir.pyc").mkdir()
        (src / "scripts" / "dir.pyc" / "keep.txt").write_text("keep\n", encoding="utf-8")

        self.assertEqual(self._run_main(["pull", "--apply"]), 0)
        dst = self.repo / "ignore-edge"
        self.assertFalse((dst / "scripts" / "MOD.PYC").exists())
        self.assertTrue((dst / "scripts" / "dir.pyc" / "keep.txt").is_file())
        self.assertFalse(sync_skills.differs(src, dst, ignore_right=False))

    def test_rmtree_force_handles_readonly_regular_file_and_dir_exec_bit(self) -> None:
        target = self.repo / "stray-file"
        target.write_text("readonly\n", encoding="utf-8")
        os.chmod(target, stat.S_IREAD)
        sync_skills.rmtree_force(target)
        self.assertFalse(target.exists())

        # Verify _handle_remove_readonly sets S_IRWXU on parent directory (POSIX safety)
        child_dir = self.tmp / "parent_dir"
        child_dir.mkdir()
        child_file = child_dir / "ro.txt"
        child_file.write_text("x", encoding="utf-8")
        chmod_calls: list[tuple[str, int]] = []
        removed: list[str] = []

        def fake_chmod(p: str, mode: int) -> None:
            chmod_calls.append((p, mode))

        sync_skills._handle_remove_readonly(removed.append, str(child_file), PermissionError())
        with mock.patch("os.chmod", side_effect=fake_chmod):
            sync_skills._handle_remove_readonly(removed.append, str(child_file), PermissionError())
        parent_modes = [m for p, m in chmod_calls if Path(p) == child_dir]
        self.assertEqual(parent_modes, [stat.S_IRWXU])

    def test_dangling_junction_in_source_or_dest_does_not_crash(self) -> None:
        src = _write_skill(self.local, "dangling-skill", "v1\n")
        dst = _write_skill(self.repo, "dangling-skill", "v1\n")
        gone_target = self.tmp / "gone_target"
        gone_target.mkdir()
        _make_junction(src / "broken_link", gone_target)
        _make_junction(dst / "broken_dst_link", gone_target)
        gone_target.rmdir()

        # status must not crash on dangling junction in either tree
        self.assertEqual(self._run_main(["status"]), 0)
        self.assertTrue(sync_skills.differs(src, dst, ignore_right=False))
        # pull --apply strips dangling link from dest and converges cleanly
        self.assertEqual(self._run_main(["pull", "--apply"]), 0)
        self.assertFalse((dst / "broken_dst_link").exists())
        self.assertFalse((dst / "broken_link").exists())
        self.assertFalse(sync_skills.differs(src, dst, ignore_right=False))


if __name__ == "__main__":
    unittest.main()
