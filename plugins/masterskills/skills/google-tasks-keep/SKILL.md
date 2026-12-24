---
name: google-tasks-keep
description: "Sync Google Tasks, Keep, and Second Brain"
---

# Google Tasks & Google Keep Sync

> **TLDR;ELI5:** Like one shared fridge whiteboard: a change on your phone's to-do list shows up in your notes, and the other way round.

Use this skill whenever Nick asks to view, add, update, complete, or sync tasks/notes across **Antigravity**, **Second Brain**, **Google Tasks**, and **Google Keep**.

## Live MCP Server (`google-tasks-keep`)

Wired in `C:\Users\nicol\.gemini\config\mcp_config.json` (reuses existing Google Tasks OAuth and Windows Credential Manager for Google Keep):

- `gtasks_keep_status` — verify Google Tasks & Google Keep connection status
- `gtasks_list_lists` / `gtasks_list_tasks` — read open/completed Google Tasks
- `gtasks_create_task` — create a task (defaults to `Home & Year OS`, immediately syncs Second Brain)
- `gtasks_update_task` / `gtasks_complete_task` / `gtasks_reopen_task` — edit, complete, or reopen tasks (never deletes)
- `gkeep_list_notes` / `gkeep_create_note` / `gkeep_update_note` — read, create, and update Google Keep notes & checklists
- `sync_google_now` — force an immediate two-way sync

## Second Brain Synced Files

- Vault folder: `C:\Users\nicol\Documents\Second Brain\03 Areas\Tasks and Keep\`
  - `Google Tasks.md` — check `- [x]` or add `- [ ] New task 📅 YYYY-MM-DD` under any list heading (`Morning 3`, `Home & Year OS`, `Inbox`, `Default`).
  - `Google Keep.md` — check/uncheck or add `- [ ]` items in synced checklists, or add `### Title` blocks under `## New Notes (Synced to Keep)`.
- Private local mirror (never pushed to GitHub): `C:\Users\nicol\Private\Synced Tasks and Keep\`
  - Any task/note matching `Life OS` sensitive terms or credentials is automatically routed here by `privacy_guard.py` so `lifeos_lint.py` stays at 0 leaks.

## Background Sync, Auto-Sort & Keep Auth

- Windows Scheduled Task: `AgenticOS - Google Tasks & Keep Sync` runs every **15 minutes** (`C:\Users\nicol\.agentic-os\google-tasks-keep-sync\run-sync.ps1`).
- Deterministic auto-categorizer & sorter (`task_sorter.py` + `category_rules.json`) runs automatically during every task sync (pass `--no-autosort` to skip):
  - Protects `Morning 3` and all `#year-os`, `#intake`, `#top3`, `#daily-goal`, `#pin` tasks so the 9pm routine never breaks.
  - Routes untagged tasks from `Inbox`, `Default`, and `Home & Year OS` into 6 category lists (`Auto & Cars`, `Home & Errands`, `Family & Kids`, `Health & Personal`, `Finance & Admin`, `Work & Job Search`), and sorts non-protected lists by due date, priority `[P1]`–`[P4]`, and title.
- Manual sync from terminal: `C:\Users\nicol\scoop\apps\python\current\python.exe C:\Users\nicol\.agentic-os\google-tasks-keep-sync\sync_engine.py`
- One-time Google Keep Master Token setup (stored in Windows Credential Manager via `keyring`): `powershell -ep Bypass -f $HOME\setup_gkeep_auth.ps1`
