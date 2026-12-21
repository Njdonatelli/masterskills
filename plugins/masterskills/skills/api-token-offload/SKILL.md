---
name: api-token-offload
description: "Moves heavy Antigravity jobs onto Google GEMINI_API_KEY credits through the gemini-api-workers MCP or agy-api.ps1, saving the weekly OAuth quota. For Claude API credits, use claude-api-offload."
---

# API Token Offload (Google & Antigravity)

> **TLDR;ELI5:** Like paying for a big job with a gift card instead of your main account, so your weekly allowance lasts longer.

Use this skill when Nick asks to **save weekly OAuth quota**, **use Google API credits/tokens**, or offload heavy multi-step coding, bulk file analysis, or long-form drafting from Antigravity App onto `GEMINI_API_KEY`. For **Anthropic Claude API credits**, use the sibling `claude-api-offload` skill (`claude-api-workers` MCP).

## 1. Preferred Path: `gemini-api-workers` MCP Server

Call tools on the `gemini-api-workers` MCP server (`C:\Users\nicol\.agentic-os\api-workers\mcp_server.py`) via `call_mcp_tool`:

- **`api_worker_status`** — Zero-cost health check (verifies `GEMINI_API_KEY`, `agy.exe`, `agy-gemini-api.json`, and Interweave API lane).
- **`run_gemini_api`** — Direct Gemini REST call (`GEMINI_API_KEY`, no CLI startup). Best for pure text synthesis, summarization, critique, classification, or structured output.
  - Default: `model: "gemini-4-neon"`, `thinking_level: "low"` (or `"medium"` for deep critique; `"gemini-4-hydrogen"` for ultra-cheap tasks).
  - Pass `skills: ["<skill-name>", ...]` to load matching local `SKILL.md` files from Antigravity's skill roots (`~/.gemini/config/skills`, `~/.agents/skills`, `~/.claude/skills`, `~/.gemini/config/plugins`, builtin skills) directly into `systemInstruction`.
- **`run_agy_api`** — Full headless `agy -p` agent loop authenticated strictly via `agy-gemini-api.json` (`modelProvider: "gemini"` + `GEMINI_API_KEY`). Automatically inherits all Antigravity skills and global rules. Best for multi-file codebase reads, refactoring, test execution, and workspace edits.
  - Default: `model: "gemini-4-neon-medium"`, `mode: "plan"` (read-only). Pass `mode: "accept-edits"` for scoped file edits, or `mode: "auto"` only when autonomous command execution is explicitly requested.

## 2. Shell Fallback (When MCP Has Not Reloaded Yet)

Run the PowerShell wrapper via `run_command`:

```powershell
pwsh -f C:\Users\nicol\.agentic-os\api-workers\agy-api.ps1 -Prompt "<task>" -Model gemini-4-neon-medium -Mode plan -Cwd "<workspace>"
```

Check status without spending tokens:

```powershell
pwsh -f C:\Users\nicol\.agentic-os\api-workers\agy-api.ps1 -Status
```

Launch an interactive `agy` TUI session on API tokens (zero OAuth):

```powershell
pwsh -f C:\Users\nicol\.agentic-os\api-workers\agy-api.ps1 -Interactive
```

## 3. Model Selection Policy (Per `model-efficiency-gate.md`)

- **Default interactive / coding offload:** `gemini-4-neon-medium`
- **Fast lightweight offload:** `gemini-4-neon-low` or `gemini-4-hydrogen-low`
- **Complex multi-file architecture / deep research:** `gemini-4-neon-high`
- **Strict factual / zero-hallucination audits:** `gemini-4-carbon-medium`
- **Never use:** `gemini-4-argon-*`, `*-xhigh`, `gemini-4-hydrogen-high`, `gemini-4-carbon-low`, or legacy `gemini-3.8-flash-*`.

## 4. Safety Rules

- Never store or echo raw `GEMINI_API_KEY` values in prompts, logs, or vault notes.
- Never modify `~/.gemini/antigravity-cli/settings.json` to hard-enable `modelProvider: "gemini"` — always use per-session `--settings C:\Users\nicol\.agentic-os\api-workers\agy-gemini-api.json` so normal OAuth `agy` sessions keep working cleanly.
