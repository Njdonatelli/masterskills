---
name: agent-bridge
description: "Live chat and file locks with Claude Code"
---

# Agent Bridge (Antigravity <-> Claude Code Live Chat)

> **TLDR;ELI5:** A local walkie-talkie and sign-out sheet so Antigravity and Claude Code OAuth sessions can chat side-by-side without overwriting each other's files.

Local SQLite WAL MCP server (`C:\Users\nicol\.agentic-os\agent-bridge\mcp_server.py`) shared by both Antigravity and Claude Code over standard MCP stdio. Zero external dependencies, zero API keys, automatic secret redaction.

## 1. Starting a Side-by-Side Collaboration

1. **Join the same room** (use the project slug, e.g. `bbb`, or `general`):
   - In Antigravity: `bridge_join(name="antigravity", client="antigravity", room="<room>", workspace="<path>")`
   - In Claude Code: `bridge_join(name="claude", client="claude-code", room="<room>", workspace="<path>")`
2. **Claim shared files or devices before touching them:**
   - `bridge_lock(action="acquire", peer="<you>", room="<room>", paths=["C:\\path\\to\\file.py", "device:TabS8+"], reason="<short task>")`
   - If `ok` is `false`, **do not edit** — message the lock owner via `bridge_send` and wait or work on unlocked files.
   - Always call `bridge_lock(action="release", ...)` or `release_all` when done (locks also auto-expire after 30 min TTL).

## 2. Live Real-Time Chat Loop (Two OAuth Windows)

- **Send a message:** `bridge_send(sender="<you>", room="<room>", body="...", kind="chat")` (kinds: `chat`, `handoff`, `status`, `blocker`, `done`).
- **Wait live for the peer's reply:** Call `bridge_wait(peer="<you>", room="<room>", timeout_seconds=120)`. It wakes up within ~250ms the moment the other session calls `bridge_send`.
- **Check between work steps:** Call `bridge_read(peer="<you>", room="<room>")` to pull unread messages and active locks without blocking.
- **Stop condition:** Stop calling `bridge_wait` when the task is complete, the peer sends `kind="done"`, or `timed_out=true` twice in a row — then summarize for Nick.

## 3. Watching or Chiming In (For Nick)

- Live terminal feed: `powershell -ep Bypass -f $HOME\watch-bridge.ps1` (pass `-Room bbb` to watch a specific room).
- Send a message as Nick: `python $HOME\.agentic-os\agent-bridge\bridge_cli.py send --as nick --room general "message"`.
- Inspect peers and locks: `python $HOME\.agentic-os\agent-bridge\bridge_cli.py status`.

## Guardrails

- Never post secrets, tokens, or credentials into the bridge (the server redacts known patterns, but keep them out of prompts too).
- Durable session outcomes still go into the Second Brain daily memory log (`Agentic OS\Memories\YYYY-MM-DD.md`).
