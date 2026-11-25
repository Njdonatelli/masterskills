---
name: second-brain
description: Read and write Nick's shared second brain, the Obsidian vault at C:\Users\nicol\Documents\Second Brain that every AI agent on this machine shares. Use when a task needs facts about Nick, his business, projects, goals or past decisions, when you need to know what other agents did, or when asked to remember, log or hand off something.
---

# Second Brain

The vault at `C:\Users\nicol\Documents\Second Brain` is the system of record for everything agents know about Nick and his work. This skill holds no facts of its own, so it cannot go stale: it tells you where to read.

## Before you write anything about Nick or in his name

Read `04 Resources\About Nick.md` first, every time. It is the single source for his identity, businesses, priorities and working preferences. Its "Gaps" section lists what nobody has verified; do not guess those.

## To find something

1. `Home.md`
2. The `_index.md` of the folder it points to
3. The note

Search only when the maps do not answer.

## Before starting anything new

Before you help Nick start anything new (a repo, project, tool or app install, product, channel, course, subscription, account or build that is not on this week's `C:\Users\nicol\GitHub\daily-log\GOALS.md`, today's Morning 3 Todoist filter, or the 13-Week Calendar), apply `02 Projects\Year Operating System\Gate.md` in the vault. A pass starts tomorrow, not now; a fail goes to `Parking Lot.md` in that folder. Job-search work, finishing and a 30-minute break-fix are not new. Only Nick can override, by typing 'override'; log it under Overrides there.

## To know what happened

Read yesterday's and today's `Agentic OS\Memories\YYYY-MM-DD.md`. Act on "For other agents".

## To write

Follow `Agentic OS\AI Memory Protocol.md`: session entry template, append only, no secrets, never at the vault root (use `00 Inbox`), and say what you did not check. Prefer the `vault_guard.py` CLI seam over raw PowerShell `Add-Content` (which can inject ASCII control bytes from double-quoted here-strings):

```powershell
python C:\Users\nicol\.claude\hooks\vault_guard.py write --agent "<Agent>" --topic "<topic>" --done "<done>" --not-checked "<unchecked>" --for-agents "<handoff>"
python C:\Users\nicol\.claude\hooks\vault_guard.py index "<rel_folder_or_note>" --summary "<1-line summary>"
python C:\Users\nicol\.claude\hooks\vault_guard.py brief
```

## To check the vault

```powershell
pwsh -File "C:\Users\nicol\.agentic-os\second-brain-nightly\lint-vault.ps1"
```

Expected last line: `All checks passed.`
