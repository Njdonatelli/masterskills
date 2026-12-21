---
name: claude-code-handoff
description: "Hand a task to Claude Code on Nick's Max subscription, packing up the current Antigravity chat, files, and workspace so it starts with full context. Use to delegate or hand off work."
---

# Claude Code Handoff (Antigravity -> Claude Code)

> **TLDR;ELI5:** Like writing a handover note for a coworker taking your shift, then passing it to them along with the job.

Send a prompt along with current Antigravity session context (transcript tail, artifacts, workspace, and extra files) to local **Claude Code** (`C:\Users\nicol\.local\bin\claude.exe`) using Nick's **Claude Max OAuth** subscription.

> **Do not confuse with `claude-api-offload`:** This skill uses Claude Code OAuth (no `--bare`, no `ANTHROPIC_API_KEY`). Use `claude-api-offload` only when explicitly burning Anthropic API credits.

## Quick Start

Run the bundled PowerShell helper via `run_command`:

```powershell
pwsh -NoProfile -File "C:\Users\nicol\.gemini\config\skills\claude-code-handoff\scripts\send_to_claude_code.ps1" `
  -ConversationId "<conversation-id>" `
  -Prompt "<your prompt for Claude Code>" `
  -Workspace "<workspace-path>"
```

Claude Code always runs from `C:\Users\nicol` (Nick's rule, 2026-12-11). Pass the active workspace as `-Workspace` so it is named in the bundle. Do not pass `-Cwd` unless Nick names a different folder.

## Parameters

- **`-ConversationId`** (required): Current Antigravity conversation ID (used to locate `C:\Users\nicol\.gemini\antigravity\brain\<id>\`).
- **`-Prompt`** (required): Task or question to send to Claude Code.
- **`-Cwd`** (optional): Working directory for Claude Code. Defaults to `C:\Users\nicol`; override only when Nick asks.
- **`-Workspace`** (optional): Antigravity workspace path written into the bundle (defaults to the current directory).
- **`-Mode`** (optional):
  - `headless` (default): Runs `claude -p` and returns Claude Code's reply directly to stdout.
  - `interactive`: Opens a new PowerShell window running `claude` in `-Cwd` (default `C:\Users\nicol`) with the handoff bundle pre-loaded as the opening prompt.
- **`-PermissionMode`** (optional, headless only): `plan` (default, read-only), `acceptEdits`, or `default`.
- **`-Model`** (optional): `sonnet` (default), `opus`, or `haiku`.
- **`-MaxTranscriptLines`** (optional): Number of recent `transcript.jsonl` entries to include (default `40`).
- **`-ExtraFiles`** (optional): String array of additional file paths to reference in the handoff bundle.

## Workflow

1. **Gather context automatically:** The script reads:
   - Recent turns from `brain\<id>\.system_generated\logs\transcript.jsonl`
   - Markdown artifacts in `brain\<id>\` (excluding `.system_generated` and `scratch`)
   - Active workspace path (`-Workspace`) and any `-ExtraFiles`
2. **Write handoff bundle:** Saves a self-contained bundle to `brain\<id>\scratch\claude_code_handoff_<timestamp>.md`.
3. **Invoke Claude Code (OAuth):** Clears `ANTHROPIC_API_KEY` in the child environment so `claude.exe` authenticates via Claude Max OAuth, then sends the prompt instructing Claude Code to read the bundle file first.
4. **Return result:** In `headless` mode, capture stdout and summarize or act on Claude Code's response. In `interactive` mode, report the handoff bundle path so Nick can continue in the new terminal.

## Guardrails

- Default to `-PermissionMode plan` in headless mode unless Nick explicitly asks Claude Code to edit files (`acceptEdits`).
- Never pass `ANTHROPIC_API_KEY` or `--bare` in this skill; keep OAuth and API-credit billing strictly separated.
- If the conversation is huge, lower `-MaxTranscriptLines` or write a concise summary into `-Prompt` rather than dumping megabytes of raw logs.
