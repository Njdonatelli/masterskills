---
name: claude-api-offload
description: "Send prompts to leftover Anthropic API credits via the claude-api-workers MCP or claude-api.ps1, without touching Claude Max OAuth. Use to burn credits or get a second opinion."
---

# Claude API Token Offload (Antigravity -> Anthropic API)

> **TLDR;ELI5:** Like spending a leftover gift card before it expires, while your main membership stays untouched.

Use this skill when Nick asks to **burn remaining Claude API credits**, **reroute prompts to Claude API**, **save Antigravity quota using Claude**, or get a second opinion from Claude (`haiku`, `sonnet`, `opus`, `fable`) without touching his Claude Max OAuth subscription.

## 1. Preferred Path: `claude-api-workers` MCP Server

Call tools on the `claude-api-workers` MCP server (`C:\Users\nicol\.agentic-os\claude-api-workers\mcp_server.py`) via `call_mcp_tool`:

- **`claude_worker_status`** — Zero-cost health check (verifies `CLAUDE_OFFLOAD_API_KEY`, confirms global `ANTHROPIC_API_KEY` is unset so Max OAuth stays isolated, checks `claude.exe` and indexed skills).
- **`run_claude_api`** — Direct Anthropic Messages REST call (`POST https://api.anthropic.com/v1/messages`, `anthropic-version: 2026-10-21`, zero CLI startup). Best for synthesis, drafting, code review, critique, classification, or structured analysis.
  - Default: `model: "claude-sonnet-5-5"` (aliases: `haiku`, `sonnet`, `opus`, `fable`), `effort: "medium"`.
  - Pass `skills: ["<skill-name>", ...]` to inject local Antigravity `SKILL.md` files into `system`.
- **`run_claude_cli`** — Full headless `claude -p --bare` agent loop with a hard USD cap (`--max-budget-usd`, default `$1.50`). `--bare` skips OAuth and keychain completely so it strictly bills API credits. Best for multi-file codebase reads, refactoring, debugging, and workspace edits.
  - Default: `model: "sonnet"`, `effort: "medium"`, `mode: "plan"` (read-only). Pass `mode: "acceptEdits"` for scoped edits, or `mode: "auto"` only when autonomous command execution is explicitly requested.
- **`claude_usage_summary`** — Zero-cost readout of cumulative calls, tokens, and USD spent from `C:\Users\nicol\.agentic-os\claude-api-workers\usage_log.jsonl`.

## 2. Shell Fallback (Before MCP Reload)

Run the PowerShell wrapper via `run_command`:

```powershell
pwsh -f C:\Users\nicol\.agentic-os\claude-api-workers\claude-api.ps1 -Status
```

Headless prompt on API credits:

```powershell
pwsh -f C:\Users\nicol\.agentic-os\claude-api-workers\claude-api.ps1 -Prompt "<task>" -Model sonnet -Effort medium -Mode plan -MaxBudgetUsd 1.50
```

Claude Code runs from `C:\Users\nicol` by default (Nick's rule, 2026-12-11), in both the script and the `run_claude_cli` MCP tool. Pass `-Cwd` / `cwd` only when Nick names a different folder. For extra project folders, use the MCP tool's `add_dirs` instead.

## 3. Model Routing Guide (Standard API Rates)

- **Ultra-cheap / bulk triage (`$0.10 / $0.50` per MTok <100k):** `haiku` (`claude-haiku-5-5`)
- **Default coding, analysis, writing (`$2 / $10` per MTok):** `sonnet` (`claude-sonnet-5-5`), `effort: "medium"`
- **Hard architecture, deep debugging (`$4 / $20` per MTok):** `opus` (`claude-opus-5-5`), `effort: "medium"` or `"high"`
- **Extreme reasoning (`$8 / $40` per MTok):** `fable` (`claude-fable-5-2`) — use explicitly, never as a default.

## 4. Credential & OAuth Isolation Rules

- Store the Anthropic Console key in Windows User env var **`CLAUDE_OFFLOAD_API_KEY`** (via `pwsh -f $HOME\.agentic-os\claude-api-workers\set-key.ps1` after copying the key to clipboard).
- **Never set global `ANTHROPIC_API_KEY`** in Windows User/Machine env — that hijacks interactive `claude` sessions away from Nick's Claude Max OAuth subscription.
- Never echo raw `sk-ant-...` keys in chat, logs, git repos, or the Second Brain vault.
- When remaining Anthropic API credits are exhausted, set `"disabled": true` on `claude-api-workers` in `C:\Users\nicol\.gemini\config\mcp_config.json`.
