---
name: antigravity-ide
description: "Control the Antigravity IDE and its agy agent from a Claude Code terminal: open files at a line, show diffs, manage extensions, run agy prompts, check MCP and skill parity."
---

# Antigravity IDE from Claude Code

> **TLDR;ELI5:** A remote control for the Antigravity editor, so the terminal agent can open files, show changes side by side, and keep both apps' tools in sync.

Two separate apps are installed. Commands here target the editor unless they say `agy`.

- **Antigravity IDE** (the editor, VS Code base 1.107): CLI `antigravity-ide`, on PATH.
- **Antigravity** (the agent manager): CLI `agy`, on PATH.

## The link between them

Claude Code's extension (`anthropic.claude-code`) is installed in Antigravity IDE. Run `claude` in the IDE's built-in terminal, or pick **Claude Code** from the terminal's `+` menu. Claude Code connects to the IDE by itself; `/ide` shows or picks the connection. Connected, Claude Code sees the open file and selection, reads the IDE's diagnostics and shows its edits as diffs in the editor. A live IDE writes a lock file in `~/.claude/ide/` with `"ideName": "Antigravity IDE"`; no lock file means the IDE window is closed or the extension is off.

## Editor commands (PowerShell or Git Bash)

Add `-r` so a command reuses the open window instead of opening a new one.

```powershell
antigravity-ide -r -g "C:\path\file.py:42"
```
Opens the file at line 42.

```powershell
antigravity-ide -r -d "C:\path\old.txt" "C:\path\new.txt"
```
Shows a side-by-side diff.

```powershell
antigravity-ide -a "C:\path\folder"
```
Adds a folder to the last active window. `--remove` takes it out.

```powershell
antigravity-ide -r -w "C:\path\notes.md"
```
Opens a file and waits until Nick closes its tab: use it when he must edit something before you go on.

```powershell
antigravity-ide --list-extensions --show-versions
```
```powershell
antigravity-ide --install-extension publisher.name
```
Installing an extension is new software: apply the Gate first.

## Antigravity agent commands

```powershell
agy -p "prompt" --output-format json
```
Runs one Antigravity turn and prints the result. It spends Antigravity quota and its agent acts on the machine; ask Nick before a prompt that changes files.

```powershell
agy mcp list
```
```powershell
agy plugin list
```
```powershell
agy conversations list
```

## Parity with Antigravity

Claude Code mirrors Antigravity's MCP servers, plugin skills and rules through `~/.claude/tools/antigravity/sync_antigravity.py`. Antigravity is the source of truth.

```powershell
python "$env:USERPROFILE\.claude\tools\antigravity\sync_antigravity.py" check
```
Lists every difference and changes nothing. A SessionStart hook runs the quiet form and reports drift.

Only Nick runs `apply` and `undo`, in his own terminal: they change Claude Code's MCP servers and denied-server list, so auto mode refuses them from a session. MCP changes load in the next session.

Mirrored stdio servers start through `agy_mcp_launch.py <name>`, which reads command, args and env from `~/.gemini/config/mcp_config.json` at every start. Tokens stay in Antigravity's file only, so never copy them into `~/.claude.json`.
