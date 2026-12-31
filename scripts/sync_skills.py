#!/usr/bin/env python3
"""Move skills between this repo and the local ~/.claude/skills directory.

    python scripts/sync_skills.py pull    # ~/.claude/skills  ->  repo   (authoring machine)
    python scripts/sync_skills.py push    # repo  ->  ~/.claude/skills   (bypasses the marketplace)
    python scripts/sync_skills.py status  # report differences, change nothing

`pull` is the normal direction: you edit skills where Claude Code already loads
them, then bring the result into the repo. `push` exists for testing an unreleased
skill locally; the supported install path for other machines is the marketplace.

Add --apply to actually write. Without it, every mode is a dry run.
"""
from __future__ import annotations

import argparse
import filecmp
import os
import shutil
import stat
import sys
from pathlib import Path
from typing import Callable

ROOT = Path(__file__).resolve().parent.parent
REPO_SKILLS = ROOT / "plugins" / "masterskills" / "skills"
LOCAL_SKILLS = Path.home() / ".claude" / "skills"
BUILTIN_SKILLS_ROOT = Path.home() / ".gemini" / "antigravity" / "builtin"

IGNORE_DIR_NAMES = frozenset({".git", "__pycache__", ".pytest_cache", ".mypy_cache"})
IGNORE_FILE_SUFFIXES = frozenset({".pyc", ".pyo"})


def _is_ignored(name: str, is_dir: bool) -> bool:
    if is_dir:
        return name in IGNORE_DIR_NAMES
    return name in IGNORE_DIR_NAMES or Path(name).suffix.lower() in IGNORE_FILE_SUFFIXES


def _copy_ignore(directory: str, entry_names: list[str]) -> set[str]:
    """Single source of truth for copytree ignore semantics (matches _is_ignored)."""
    ignored: set[str] = set()
    for name in entry_names:
        full = os.path.join(directory, name)
        if _is_dangling_symlink(full):
            ignored.add(name)
            continue
        is_dir = os.path.isdir(full)
        if _is_ignored(name, is_dir):
            ignored.add(name)
    return ignored


def _is_dangling_symlink(path: Path | str) -> bool:
    p = Path(path)
    if p.is_symlink():
        return not p.exists()
    if hasattr(p, "is_junction") and p.is_junction():
        return not p.exists()
    return False


def _is_under(path: Path, root: Path) -> bool:
    """Return True if resolved path equals or sits inside resolved root (case-safe on Windows)."""
    try:
        p_norm = os.path.normcase(str(path.resolve()))
        r_norm = os.path.normcase(str(root.resolve()))
    except OSError:
        return False
    return p_norm == r_norm or p_norm.startswith(r_norm + os.sep)


def _handle_remove_readonly(func: Callable[..., object], path: str, _exc: object) -> None:
    """Clear read-only bits (e.g., Windows .git packfiles) and retry removal."""
    try:
        mode = stat.S_IRWXU if os.path.isdir(path) else (stat.S_IWRITE | stat.S_IREAD)
        os.chmod(path, mode)
    except OSError:
        pass
    parent = os.path.dirname(path)
    if parent:
        try:
            os.chmod(parent, stat.S_IRWXU)
        except OSError:
            pass
    func(path)


def rmtree_force(path: Path) -> None:
    """Remove a directory tree, regular file, or symlink/junction even if read-only."""
    if path.is_symlink() or (hasattr(path, "is_junction") and path.is_junction()):
        path.unlink()
        return
    if path.is_file():
        try:
            os.chmod(path, stat.S_IWRITE | stat.S_IREAD)
        except OSError:
            pass
        path.unlink()
        return
    if sys.version_info >= (3, 12):
        shutil.rmtree(path, onexc=_handle_remove_readonly)
    else:
        shutil.rmtree(path, onerror=_handle_remove_readonly)


def names(directory: Path, *, skip_roots: tuple[Path, ...] = ()) -> set[str]:
    if not directory.is_dir():
        return set()
    found: set[str] = set()
    for p in directory.iterdir():
        if not p.is_dir() or not (p / "SKILL.md").is_file():
            continue
        if any(_is_under(p, root) for root in skip_roots):
            continue
        found.add(p.name)
    return found


def _entries(directory: Path, *, ignore_junk: bool) -> dict[str, os.DirEntry[str]]:
    result: dict[str, os.DirEntry[str]] = {}
    with os.scandir(directory) as it:
        for entry in it:
            if ignore_junk and _is_dangling_symlink(entry.path):
                print(f"warn: skipping dangling link: {entry.path}", file=sys.stderr)
                continue
            is_dir = entry.is_dir(follow_symlinks=True)
            if ignore_junk and _is_ignored(entry.name, is_dir):
                continue
            result[entry.name] = entry
    return result


def differs(a: Path, b: Path, *, ignore_right: bool = False) -> bool:
    """Compare skill trees a (source) and b (dest).

    Source always ignores VCS/cache artifacts (.git, __pycache__, *.pyc) and
    dangling symlinks. When ignore_right is False (pull/status targeting repo),
    those artifacts in dest count as diffs so pull --apply strips stale repo
    junk automatically.
    """
    left = _entries(a, ignore_junk=True)
    right = _entries(b, ignore_junk=ignore_right)
    if left.keys() != right.keys():
        return True
    for name, l_entry in left.items():
        r_entry = right[name]
        if _is_dangling_symlink(r_entry.path):
            return True
        l_dir = l_entry.is_dir(follow_symlinks=True)
        r_dir = r_entry.is_dir(follow_symlinks=True)
        if l_dir != r_dir:
            return True
        if l_dir:
            if differs(Path(l_entry.path), Path(r_entry.path), ignore_right=ignore_right):
                return True
        else:
            try:
                if not filecmp.cmp(l_entry.path, r_entry.path, shallow=False):
                    return True
            except OSError:
                return True
    return False


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["pull", "push", "status"])
    parser.add_argument("--apply", action="store_true", help="write changes instead of dry-running")
    parser.add_argument(
        "--prune",
        action="store_true",
        help="also delete skills at the destination that no longer exist at the source",
    )
    args = parser.parse_args(argv)

    is_push = args.mode == "push"
    source, dest = (REPO_SKILLS, LOCAL_SKILLS) if is_push else (LOCAL_SKILLS, REPO_SKILLS)
    if not source.is_dir():
        print(f"source does not exist: {source}")
        return 1

    if is_push:
        protected = (
            {p.name for p in dest.iterdir() if p.is_dir() and _is_under(p, BUILTIN_SKILLS_ROOT)}
            if dest.is_dir()
            else set()
        )
        src_names = names(source) - protected
        dst_names = names(dest) - protected
    else:
        src_names = names(source, skip_roots=(BUILTIN_SKILLS_ROOT,))
        dst_names = names(dest)
    added = sorted(src_names - dst_names)
    removed = sorted(dst_names - src_names)
    changed = sorted(
        n for n in src_names & dst_names if differs(source / n, dest / n, ignore_right=is_push)
    )

    print(f"source      {source}")
    print(f"destination {dest}")
    for label, items in (("new", added), ("changed", changed), ("only at destination", removed)):
        print(f"  {label}: {len(items)}")
        for name in items:
            print(f"    {name}")

    if args.mode == "status":
        return 0
    if not (added or changed or (removed and args.prune)):
        print("\nnothing to do")
        return 0
    if not args.apply:
        print("\ndry run - re-run with --apply to write")
        return 0

    dest.mkdir(parents=True, exist_ok=True)
    for name in added + changed:
        target = dest / name
        if target.exists() or target.is_symlink() or (hasattr(target, "is_junction") and target.is_junction()):
            rmtree_force(target)
        shutil.copytree(source / name, target, ignore=_copy_ignore, ignore_dangling_symlinks=True)
    if args.prune:
        for name in removed:
            rmtree_force(dest / name)

    print(f"\napplied: {len(added)} new, {len(changed)} updated, "
          f"{len(removed) if args.prune else 0} removed")
    if args.mode == "pull":
        print("next: python scripts/build_manifest.py")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
