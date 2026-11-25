---
name: windhawk
description: Manage Windhawk (Windows customization mods) through windhawk-cli. Use when the user asks to list, find, install, update, enable, disable, remove, or configure Windhawk mods, change Windhawk app settings, back up Windhawk data, or update Windhawk itself.
---

# Windhawk via windhawk-cli

Windhawk 2.0 ships `windhawk-cli.exe` in `C:\Program Files\Windhawk` (on the user PATH as `windhawk-cli`).
If `windhawk-cli` does not resolve in the current shell, use the full path `"C:\Program Files\Windhawk\windhawk-cli.exe"`.

## Rules

- Add `--json` when you need to parse output. It works after the subcommand: `windhawk-cli mod list --json`.
  JSON shape: `{"schemaVersion":1,"success":true,"data":{...}}`.
- Read commands run without elevation. Run them directly.
- Write commands need administrator rights (Windhawk stores state in HKLM and %ProgramData%).
  Without elevation they fail with `Access is denied` and `hint: run this command as administrator` (exit code 11 or 12).
  Run every write through the elevated wrapper, which raises one UAC prompt per call and relays output and exit code:
  ```powershell
  & "$env:USERPROFILE\.claude\tools\windhawk\wh-elevated.ps1" mod disable windows-animations
  ```
  Batch related writes into as few calls as possible (for example one `mod settings set` with several `key=value` pairs) so the user sees fewer UAC prompts.
- Before a write, read the current state (`mod settings get <id> --json`, `mod config get <id>`), so the change is reversible. Tell the user the old value.
- Confirm with the user before `mod remove`, `mod settings write` (replaces all settings), `mod user-config delete`, `data import`, and `update run`. Never pass `--yes` for these without that confirmation.
- Mod changes apply live; no restart of Windhawk is needed. If a change does not show, restart Windhawk with `"C:\Program Files\Windhawk\windhawk.exe" -restart -tray-only`.

## Read commands (no elevation)

| Task | Command |
|---|---|
| Installed mods | `windhawk-cli mod list [--enabled\|--disabled\|--update-available]` |
| Installed mod details, README, settings schema | `windhawk-cli mod show <id>` |
| Current settings of a mod | `windhawk-cli mod settings get <id>` |
| Default settings of a mod | `windhawk-cli mod settings defaults <id>` |
| Runtime options of `$dynamicSelect` settings | `windhawk-cli mod settings options <id>` |
| Mod config (include/exclude processes, logging, arch) | `windhawk-cli mod config get <id>` |
| Per-user config state | `windhawk-cli mod user-config status <id>` |
| Search the online repository | `windhawk-cli repo list --json` then filter by id/name/description |
| Repository mod details | `windhawk-cli repo show <id>` |
| Published versions | `windhawk-cli repo versions <id>` |
| App settings | `windhawk-cli app settings get` |
| Windhawk update status | `windhawk-cli update status` |
| Metadata of a local `.wh.cpp` | `windhawk-cli source meta <file> [--strict]` |
| Inspect a backup archive | `windhawk-cli data inspect <archive>` |

`repo list` prints a harmless `failed to write user profile` warning when not elevated.

## Write commands (through wh-elevated.ps1)

| Task | Arguments to the wrapper |
|---|---|
| Install from repository | `mod install <id> [version] [--disabled]` |
| Install local source | `mod install --file <path.wh.cpp> [--strict]` (id becomes `local@<file-stem>`) |
| Update one mod | `mod update <id>` |
| Enable / disable | `mod enable <id>` / `mod disable <id>` |
| Change settings (atomic, validated) | `mod settings set <id> key=value [key=value ...]` |
| Replace all settings | `mod settings write <id> <json>` (confirm first) |
| Change config field | `mod config set <id> <field> [values...]` |
| Recompile installed mod | `mod compile <id>` |
| Remove mod | `mod remove <id> --yes` (confirm first) |
| Per-user config | `mod user-config enable\|disable\|delete <id> [--yes]` |
| App setting | `app settings set <key> <value>` |
| Export backup | `data export --out <archive>` |
| Update Windhawk | `update run --yes` (confirm first) |

Several writes in one UAC prompt: write a JSON array of argument arrays to a file and run `wh-elevated.ps1 -Batch <file>`.
`mod remove` only works on mods the CLI lists. Orphan registry keys under `HKLM\SOFTWARE\Windhawk\Engine\Mods` with no source need `reg delete` in an admin terminal, which Nick runs himself.
The wrapper is allowed in `~/.claude/settings.json` (2026-11-17), so it runs without a tool prompt; Nick still answers the UAC prompt.

Nested setting keys use dot paths as shown by `mod settings get` (for example `TaskbarHeight=48`).

## Exit codes

`0` success. On any non-zero code, read stderr: `hint: run this command as administrator` means rerun through the wrapper; otherwise show the stderr text to the user.
