"""Read-only search over everything Antigravity has done: conversations, artifacts, projects.

    agy_search.py recent [N]          latest N conversations (default 20)
    agy_search.py search <words...>   full-text search of conversation bodies and artifacts
    agy_search.py show <id-prefix>    one conversation: metadata, artifacts, transcript paths
    agy_search.py artifacts [N]       newest N Markdown artifacts (default 30)
    agy_search.py projects            Antigravity projects, scratch projects, workspaces

Opens Antigravity's database read-only, so it is safe while Antigravity is running.
"""

from __future__ import annotations

import json
import re
import sqlite3
import sys
from pathlib import Path

HOME = Path.home()
AGY = HOME / ".gemini" / "antigravity"
DB = AGY / "conversation_summaries.db"
BRAIN = AGY / "brain"
SCRATCH = AGY / "scratch"
PROJECTS = HOME / ".gemini" / "config" / "projects"


def connect() -> sqlite3.Connection:
    # mode=ro keeps Antigravity's live WAL database untouched.
    return sqlite3.connect(f"file:{DB.as_posix()}?mode=ro", uri=True)


def clip(text: str, width: int) -> str:
    text = re.sub(r"\s+", " ", text or "").strip()
    return text if len(text) <= width else text[: width - 1] + "…"


def artifacts_of(conv_id: str) -> list[Path]:
    folder = BRAIN / conv_id
    return sorted(folder.glob("*.md")) if folder.is_dir() else []


def recent(n: int) -> None:
    rows = connect().execute(
        "select conversation_id, title, preview, last_user_input_time, workspace_uris, project_id, step_count "
        "from conversation_summaries where nesting_depth = 0 order by last_user_input_time desc limit ?", (n,))
    for cid, title, preview, when, ws, proj, steps in rows:
        print(f"{when[:16]}  {cid}  {clip(title or preview, 70)}")
        extra = [x for x in (clip(ws, 60), proj if proj not in ("", "outside-of-project") else "") if x]
        if extra or artifacts_of(cid):
            arts = ", ".join(p.name for p in artifacts_of(cid))
            print(f"    {' | '.join(extra)}{'  artifacts: ' + arts if arts else ''}  ({steps} steps)")


def fts_query(words: list[str]) -> str:
    # Quote every term so punctuation in the query can't break FTS5 syntax.
    return " AND ".join('"' + w.replace('"', '""') + '"' for w in words)


def search(words: list[str]) -> None:
    con = connect()
    seen: set[str] = set()
    print("== Conversations")
    # snippet() can't sit under GROUP BY, so take the best-ranked chunks and dedupe here.
    rows = con.execute(
        "select conversation_id, title, snippet(conversations_fts, -1, '[', ']', '…', 14) "
        "from conversations_fts where conversations_fts match ? order by rank limit 300", (fts_query(words),))
    for cid, title, snip in rows:
        if cid in seen:
            continue
        seen.add(cid)
        if len(seen) > 25:
            break
        meta = con.execute("select last_user_input_time, title, preview from conversation_summaries "
                           "where conversation_id=?", (cid,)).fetchone()
        when = (meta[0] or "")[:10] if meta else "(unindexed)"
        label = title or (meta and (meta[1] or meta[2])) or ""
        print(f"{when:<10}  {cid}  {clip(label, 60)}\n    {clip(snip, 200)}")
    print("== Artifacts")
    needles = [w.lower() for w in words]
    hits = 0
    for path in sorted(BRAIN.glob("*/*.md"), key=lambda p: p.stat().st_mtime, reverse=True):
        text = path.read_text(encoding="utf-8", errors="replace")
        low = text.lower()
        if all(w in low for w in needles):
            i = low.find(needles[0])
            print(f"{path}\n    {clip(text[max(0, i - 60): i + 140], 200)}")
            hits += 1
            if hits >= 25:
                break
    if not seen and not hits:
        print("no matches; try fewer or shorter words")


def show(prefix: str) -> None:
    con = connect()
    row = con.execute(
        "select conversation_id, title, preview, last_user_input_time, workspace_uris, project_id, step_count, "
        "status, parent_conversation_id from conversation_summaries where conversation_id like ? limit 2",
        (prefix + "%",)).fetchall()
    if len(row) != 1:
        print("no unique match for that id prefix" if not row else "prefix matches several; give more characters")
        return
    cid, title, preview, when, ws, proj, steps, status, parent = row[0]
    print(f"id: {cid}\ntitle: {title or preview}\nlast input: {when}\nsteps: {steps}  status: {status}")
    print(f"workspace: {ws or '-'}\nproject: {proj or '-'}\nparent: {parent or '-'}")
    folder = BRAIN / cid
    print(f"artifact folder: {folder}")
    for p in artifacts_of(cid):
        print(f"  artifact: {p}")
    logs = folder / ".system_generated" / "logs"
    for name in ("transcript.jsonl", "transcript_full.jsonl"):
        if (logs / name).is_file():
            print(f"  transcript: {logs / name}")
    scratch = folder / "scratch"
    if scratch.is_dir():
        print(f"  scratch: {scratch}")


def artifacts(n: int) -> None:
    paths = sorted(BRAIN.glob("*/*.md"), key=lambda p: p.stat().st_mtime, reverse=True)[:n]
    con = connect()
    for p in paths:
        t = con.execute("select title, preview from conversation_summaries where conversation_id=?",
                        (p.parent.name,)).fetchone()
        print(f"{p}\n    from: {clip((t[0] or t[1]) if t else '?', 80)}")


def projects() -> None:
    print("== Antigravity projects (~/.gemini/config/projects)")
    for f in sorted(PROJECTS.glob("*.json")):
        data = json.loads(f.read_text(encoding="utf-8"))
        res = data.get("projectResources") or {}
        print(f"{data.get('name') or f.stem}  [{data.get('id', f.stem)}]  {clip(json.dumps(res), 120) if res else ''}")
    print("== Scratch projects (~/.gemini/antigravity/scratch)")
    for d in sorted(p for p in SCRATCH.iterdir() if p.is_dir()):
        print(d)
    print("== Workspaces opened in Antigravity conversations")
    rows = connect().execute(
        "select workspace_uris, count(*), max(last_user_input_time) from conversation_summaries "
        "where workspace_uris != '' group by workspace_uris order by 3 desc")
    for ws, count, last in rows:
        print(f"{last[:10]}  {count:>3} convs  {clip(ws, 110)}")


def main(argv: list[str]) -> int:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if len(argv) < 2:
        print(__doc__)
        return 2
    cmd, rest = argv[1], argv[2:]
    if cmd == "recent":
        recent(int(rest[0]) if rest else 20)
    elif cmd == "search" and rest:
        search(rest)
    elif cmd == "show" and rest:
        show(rest[0])
    elif cmd == "artifacts":
        artifacts(int(rest[0]) if rest else 30)
    elif cmd == "projects":
        projects()
    else:
        print(__doc__)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
