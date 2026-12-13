"""Stage an agent skill folder for upload to the Gemini App (gemini.google.com/customize/skills).

Gemini accepts only PDF, CSV, PY, TXT and MD. Accepted files are copied as-is; every other
file is wrapped in a fenced Markdown block as `<name>.md` so its content survives the upload.
"""
from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

ACCEPTED = {".md", ".txt", ".py", ".csv", ".pdf"}
FENCE_LANG = {".js": "javascript", ".mjs": "javascript", ".ts": "typescript", ".toml": "toml",
              ".yaml": "yaml", ".yml": "yaml", ".json": "json", ".cmd": "bat", ".ps1": "powershell",
              ".sh": "bash", ".html": "html", ".css": "css"}
BATCH_SIZE = 10
# 1013 timeouts showed up at ~550 KB single files and on big total bundles; flag anything larger.
LARGE_BYTES = 300 * 1024


def stage(src: Path, dest: Path) -> list[Path]:
    if not (src / "SKILL.md").is_file():
        sys.exit(f"No SKILL.md in {src}")
    if dest.exists():
        shutil.rmtree(dest)
    staged: list[Path] = []
    for f in sorted(p for p in src.rglob("*") if p.is_file()):
        rel = f.relative_to(src)
        if f.suffix.lower() in ACCEPTED:
            target = dest / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(f, target)
        else:
            target = dest / rel.parent / (rel.name + ".md")
            target.parent.mkdir(parents=True, exist_ok=True)
            try:
                body = f.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                print(f"SKIP binary: {rel}")
                continue
            lang = FENCE_LANG.get(f.suffix.lower(), "text")
            target.write_text(
                f"# {rel.as_posix()}\n\nOriginal file `{rel.as_posix()}`, wrapped as Markdown for "
                f"Gemini upload. Strip the fence to restore it.\n\n````{lang}\n{body}\n````\n",
                encoding="utf-8")
        staged.append(target)
    return staged


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("src", type=Path, help="Skill folder containing SKILL.md")
    ap.add_argument("--dest-root", type=Path,
                    default=Path(r"C:\Users\nicol\.gemini\antigravity\scratch\gemini-upload"))
    a = ap.parse_args()
    dest = a.dest_root / a.src.name
    files = stage(a.src.resolve(), dest)
    total = sum(p.stat().st_size for p in files)
    print(f"Staged {len(files)} files, {total / 1024:.0f} KB -> {dest}")
    for p in files:
        if p.stat().st_size > LARGE_BYTES:
            print(f"LARGE ({p.stat().st_size // 1024} KB, may fail with 1013): {p.relative_to(dest)}")
    groups: dict[str, list[str]] = {}
    for p in files:
        if p.name == "SKILL.md" and p.parent == dest:
            continue
        groups.setdefault(str(p.parent), []).append(p.name)
    print("\nAdd-files batches (folder, then File name box text):")
    for folder, names in groups.items():
        for i in range(0, len(names), BATCH_SIZE):
            print(f"\n{folder}\n" + " ".join(f'"{n}"' for n in names[i:i + BATCH_SIZE]))


if __name__ == "__main__":
    main()
