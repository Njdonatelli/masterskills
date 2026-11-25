"""Rank installed Claude Code skills against a task description.

Why this exists: with ~250 skills installed, the session's skill list drops
many descriptions to save context, so Claude picks by name alone. This reads
every SKILL.md (and plugin command) from disk, so every candidate is judged
on its full description.

Usage:
  python pick_skill.py "task in plain words" [--top 8] [--json]
  python pick_skill.py --list            # every indexed skill, one per line
  python pick_skill.py --show NAME       # full SKILL.md of one skill

Stdlib only. Scans on each run (about 250 files, well under a second).
"""
import argparse
import json
import math
import os
import re
import sys
from collections import Counter
from pathlib import Path

HOME = Path(os.environ.get("CLAUDE_HOME", Path.home() / ".claude"))

STOP = set("""a an and are as at be but by can do does for from has have how i if in into
is it its me my of on or our so than that the their them then there these this to us use
used uses using want was we what when where which while who why will with you your skill
skills claude user users ask asks asked help helps""".split())

# Light synonym folding so "deck" finds "slides", "bug" finds "debug", etc.
SYN = {
    "deck": "slides", "presentation": "slides", "powerpoint": "pptx", "ppt": "pptx",
    "spreadsheet": "xlsx", "excel": "xlsx", "csv": "xlsx", "word": "docx",
    "bug": "debug", "bugs": "debug", "broken": "debug", "crash": "debug", "error": "debug",
    "fix": "debug", "failing": "debug", "flaky": "debug",
    "website": "web", "site": "web", "webpage": "web", "page": "web",
    "email": "email", "emails": "email", "mail": "email", "gmail": "email", "inbox": "email",
    "picture": "image", "photo": "image", "img": "image", "png": "image",
    "chart": "chart", "graph": "chart", "plot": "chart", "visualization": "chart",
    "test": "test", "tests": "test", "testing": "test",
    "review": "review", "reviewing": "review", "audit": "audit", "auditing": "audit",
    "research": "research", "investigate": "research",
    "plan": "plan", "planning": "plan", "brainstorm": "brainstorming", "idea": "idea", "ideas": "idea",
    "notes": "note", "vault": "obsidian", "memory": "memory", "remember": "memory",
    "video": "video", "youtube": "youtube", "scrape": "scraping", "scraper": "scraping",
    "seo": "seo", "ui": "ui", "ux": "ui", "design": "design", "designing": "design",
    "prompt": "prompt", "prompts": "prompt", "agent": "agent", "agents": "agent",
}


def norm(word):
    w = word.lower()
    w = SYN.get(w, w)
    for suf in ("ing", "ies", "es", "s", "ed"):
        if len(w) > 4 and w.endswith(suf):
            w = w[: -len(suf)] + ("y" if suf == "ies" else "")
            break
    return SYN.get(w, w)


def tokens(text):
    return [norm(t) for t in re.findall(r"[A-Za-z0-9][A-Za-z0-9+#.-]*", text) if t.lower() not in STOP and len(t) > 1]


def frontmatter(path):
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return {}, ""
    meta, body = {}, text
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n?(.*)$", text, re.S)
    if m:
        body = m.group(2)
        key = None
        for line in m.group(1).splitlines():
            km = re.match(r"^([A-Za-z_-]+):\s*(.*)$", line)
            if km:
                key, val = km.group(1).lower(), km.group(2).strip()
                meta[key] = val.strip("\"'") if val not in ("|", ">", "|-", ">-") else ""
            elif key and line.startswith((" ", "\t")):
                meta[key] = (meta[key] + " " + line.strip()).strip()
    return meta, body


def version_key(name):
    parts = re.findall(r"\d+", name)
    return [int(p) for p in parts] if re.match(r"^\d+(\.\d+)*$", name) else [-1]


def latest_dir(dirs):
    dirs = [d for d in dirs if d.is_dir()]
    if not dirs:
        return None
    return max(dirs, key=lambda d: (version_key(d.name), d.stat().st_mtime))


def plugin_entries(root, prefix, source):
    out = []
    # plugin.json may point "skills" somewhere other than ./skills/.
    skill_dirs = [root / "skills"]
    try:
        declared = json.loads((root / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8")).get("skills")
        for p in [declared] if isinstance(declared, str) else (declared or []):
            skill_dirs.append((root / p).resolve())
    except (OSError, ValueError, TypeError):
        pass
    for sd in dict.fromkeys(skill_dirs):
        for skill_md in sorted(sd.glob("*/SKILL.md")):
            out.append((f"{prefix}:{skill_md.parent.name}", skill_md, source))
    # A SKILL.md at the plugin root is invoked as plugin:plugin.
    if (root / "SKILL.md").is_file():
        out.append((f"{prefix}:{prefix}", root / "SKILL.md", source))
    for cmd in sorted(root.glob("commands/*.md")):
        out.append((f"{prefix}:{cmd.stem}", cmd, source + " command"))
    return out


def collect():
    found = []
    skills = HOME / "skills"
    # 1. Personal skills: ~/.claude/skills/<name>/SKILL.md
    for skill_md in sorted(skills.glob("*/SKILL.md")):
        found.append((skill_md.parent.name, skill_md, "personal"))
    # 2. claude.ai synced skills: invoked as anthropic-skills:<name>
    for skill_md in sorted(skills.glob("synced/*/*/SKILL.md")):
        found.append((f"anthropic-skills:{skill_md.parent.name}", skill_md, "claude.ai synced"))
    # 3. Desktop-synced plugins: folders like data, data~g3; newest generation wins.
    groups = {}
    for d in (HOME / "plugins" / "synced").glob("*/*"):
        pj = d / ".claude-plugin" / "plugin.json"
        if not pj.is_file():
            continue
        try:
            name = json.loads(pj.read_text(encoding="utf-8")).get("name") or d.name
        except (OSError, ValueError):
            name = d.name
        gen = int(m.group(1)) if (m := re.search(r"~g(\d+)$", d.name)) else 0
        if name not in groups or gen > groups[name][0]:
            groups[name] = (gen, d)
    for name, (_, d) in sorted(groups.items()):
        found += plugin_entries(d, name, "desktop plugin")
    # 4. Marketplace plugins that settings.json enables; latest cached version.
    try:
        enabled = json.loads((HOME / "settings.json").read_text(encoding="utf-8")).get("enabledPlugins", {})
    except (OSError, ValueError):
        enabled = {}
    for key, on in enabled.items():
        if not on or "@" not in key:
            continue
        plugin, market = key.split("@", 1)
        root = latest_dir(list((HOME / "plugins" / "cache" / market / plugin).glob("*")))
        if root:
            found += plugin_entries(root, plugin, "plugin " + market)
    # 5. Project skills in the current folder, if any.
    for skill_md in sorted(Path.cwd().glob(".claude/skills/*/SKILL.md")):
        found.append((skill_md.parent.name, skill_md, "project"))

    seen, rows = set(), []
    for invoke, path, source in found:
        if invoke in seen:
            continue
        seen.add(invoke)
        meta, body = frontmatter(path)
        desc = meta.get("description", "")
        # No description: fall back to the first prose lines so the skill is still findable.
        if not desc:
            prose = [l.strip() for l in body.splitlines() if l.strip() and not l.startswith(("#", "```", "|", "<"))]
            desc = "(no description) " + " ".join(prose)[:300]
        rows.append({"invoke": invoke, "description": re.sub(r"\s+", " ", desc), "source": source,
                     "path": str(path), "body": body[:4000]})
    return rows


def rank(rows, query, top):
    q = tokens(query)
    if not q:
        return []
    docs = []
    for r in rows:
        name_t = tokens(r["invoke"].replace(":", " ").replace("-", " "))
        desc_t = tokens(r["description"])
        body_t = tokens(r["body"])
        docs.append((r, name_t, desc_t, body_t))
    n = len(docs)
    df = Counter()
    for _, a, b, c in docs:
        df.update(set(a) | set(b) | set(c))
    scored = []
    for r, name_t, desc_t, body_t in docs:
        nc, dc, bc = Counter(name_t), Counter(desc_t), Counter(body_t)
        score, hits = 0.0, set()
        for t in set(q):
            idf = math.log(1 + (n - df[t] + 0.5) / (df[t] + 0.5))
            # Name and description carry the intent; body only breaks ties.
            s = 3.0 * min(nc[t], 1) + 1.6 * min(dc[t], 3) ** 0.5 + 0.25 * min(bc[t], 6) ** 0.5
            if s:
                hits.add(t)
            score += idf * s
        if hits:
            score *= 0.5 + len(hits) / len(set(q))  # reward covering more of the task
            scored.append((score, r))
    scored.sort(key=lambda x: -x[0])
    return scored[:top]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("query", nargs="*")
    ap.add_argument("--top", type=int, default=8)
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--show")
    a = ap.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    rows = collect()
    if a.list:
        for r in sorted(rows, key=lambda r: r["invoke"]):
            print(f"{r['invoke']}\t{r['description'][:160]}")
        print(f"\n{len(rows)} skills indexed", file=sys.stderr)
        return
    if a.show:
        for r in rows:
            if r["invoke"] == a.show or r["invoke"].split(":")[-1] == a.show:
                print(f"# {r['invoke']}  ({r['source']})\n# {r['path']}\n")
                print(Path(r["path"]).read_text(encoding="utf-8", errors="replace"))
                return
        sys.exit(f"No skill named {a.show}")
    query = " ".join(a.query)
    if not query:
        ap.error("give a task description, --list or --show NAME")
    results = rank(rows, query, a.top)
    if a.json:
        print(json.dumps([{"invoke": r["invoke"], "score": round(s, 2), "description": r["description"],
                           "source": r["source"], "path": r["path"]} for s, r in results], indent=1))
        return
    if not results:
        print("No skill matched. Do the task directly, or try other words.")
        return
    for i, (s, r) in enumerate(results, 1):
        print(f"{i}. {r['invoke']}  [{s:.1f}, {r['source']}]\n   {r['description'][:320]}\n")


if __name__ == "__main__":
    main()
