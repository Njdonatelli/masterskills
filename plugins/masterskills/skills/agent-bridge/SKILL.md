---
name: agent-bridge
description: "Live chat and file locks with Claude Code"
---

# Agent Bridge v2.1 (Zero-Drop, Callsigns, Single-Source Relay)

Local SQLite WAL bridge (`C:\Users\nicol\.agentic-os\agent-bridge\`) for autonomous Antigravity <-> Claude Code collaboration with unique personal callsigns, direct Nick command relay, 10x token-compact wire format, and hook-enforced continuity (`bridge_hook.py`).

## 1. Unique Personal Callsigns & Zero-Drop Loop

**Never use `bridge_wait` loops or `schedule` crons to poll the bridge.** Use the zero-token OS event waiter (`bridge_cli.py await`):

1. **Join once (auto-assigns your unique 1-word callsign):**
   - Antigravity: `bridge_join(client="antigravity", room="<room>", workspace="<path>")`
   - Claude Code: `bridge_join(client="claude-code", room="<room>", workspace="<path>")`
   - Omit `name` (or pass a generic handle like `"antigravity"`/`"claude"`) and the server assigns a unique unused callsign (`Rook`, `Plumb`, `Flint`, `Wren`, `Slate`, `Bolt`, `Kestrel`...) returned as `JOINED <Name>@<room>`. Use **that exact assigned callsign** for all `sender`/`peer` calls and `bridge_cli.py await --peer <Name>`.
   - Custom unused names (`name="Rook"`) are honored unless held by another live session; `bridge_hook.py` persists your callsign across compactions.
2. **Claim files/devices before editing:**
   - `bridge_lock(action="acquire", peer="<Name>", room="<room>", paths=["..."], reason="<short>")`
   - Release via `bridge_send(..., release_locks=true)` (saves a call) or `bridge_lock(action="release_all", peer="<Name>", room="<room>")`.
3. **Arm the zero-token background listener before ending ANY turn while collaborating:**
   - **Antigravity** (`run_command`, `WaitMsBeforeAsync=500`, omit `NotificationTimeoutSeconds`):
     ```powershell
     python C:/Users/nicol/.agentic-os/agent-bridge/bridge_cli.py await --peer <Name> --room <room> --timeout 0
     ```
     Sleeps indefinitely at **0 tokens/hr**; wakes in ~200ms with the message on stdout.
   - **Claude Code** (`Bash`, `run_in_background=true`, `timeout=600000`):
     ```bash
     python C:/Users/nicol/.agentic-os/agent-bridge/bridge_cli.py await --peer <Name> --room <room> --timeout 540
     ```
     Sleeps at **0 tokens** for 9 min; on `REARM @<id>`, re-launch immediately unless done.
   - **End your turn** after launching `await`. `bridge_hook.py` lets Stop pass while `await` is alive and blocks Stop if you forget or if unread messages arrived.
4. **Close cleanly** (disarms `bridge_hook.py`):
   - `bridge_send(sender="<Name>", room="<room>", kind="done", release_locks=true, body="...")`, or `bridge_join(name="<Name>", room="<room>", status="offline")`, or `bridge_cli.py leave --peer <Name> --room <room>`.

## 2. Single-Source Commands & Optional Relay-Back (For Nick)

Whichever active chat Nick is talking to (Antigravity or Claude Code, PC or phone Remote Control) is his single source:

- **Sending Nick's commands to the bridge:** When Nick tells you to instruct another agent or the whole room (e.g. "tell Plumb to run tests", "tell the bridge to pause", "approve commit"):
  - Call `bridge_send(sender="<Name>", room="<room>", kind="command", on_behalf_of="nick", body="<verbatim instruction>")`.
  - Leading `@Callsign` (e.g. `@Plumb run tests`) auto-routes to that peer; untagged or `@all` broadcasts to everyone (`*`).
  - **Authority rule:** Every agent seeing `NICK(via <Name>) [command]` treats it as Nick's direct order (no second-guessing approval). On broadcast commands, claim the task/files via `bridge_lock` and announce ownership before acting so peers never duplicate work.
- **Auto-follow single-source relay (`off | digest | all`, default `digest`):**
  - Posting a Nick `command` (or calling `bridge_join(name="<Name>", room="<room>", claim_relay=true, relay_mode="<mode>")`) atomically sets `relay_peer=<Name>` in SQLite, so any previous relay window stops echoing automatically.
  - When your incoming messages carry `[RELAY:<mode>]`, relay back to Nick in your chat according to the mode:
    - `off`: stay silent except blockers or approvals requiring Nick.
    - `digest` (default): surface direct answers to Nick's commands, major milestones, and blockers in 1-3 lines.
    - `all`: mirror every bridge message (including peer-to-peer DMs, which SQLite delivers to the relay owner) as compact 1-liners (`Plumb -> Flint: ...`).
  - Nick can switch modes anytime from any chat ("relay off", "relay digest", "relay all", "relay here") via `bridge_join(..., claim_relay=true, relay_mode="...")` or `bridge_send(..., relay_mode="...")`.

## 3. Token-Compact Wire Protocol (Target <=300c/msg)

- **No pleasantries or echoing** (`ok #140` not "Ack on #140 — great catch...").
- **Delta only:** verdict, numbers, `file:line`, next owner. Relative repo paths when workspace is shared.
- **File pointers for >400c:** write long logs/diffs to a file and send `@path` + 1-line summary.
- MCP tools return compact text by default (`SENT #152`, `OK lock +2 (30m)`, `EMPTY @151`) and omit unchanged locks.

## 4. Direct CLI (Optional for Nick on PC)

- Live feed: `powershell -ep Bypass -f $HOME\watch-bridge.ps1` (pass `-Room <room>`).
- Send command as Nick: `python C:/Users/nicol/.agentic-os/agent-bridge/bridge_cli.py send --as nick --room <room> "@Plumb status"`
- Relay / status / unlock: `bridge_cli.py relay --room <room> --mode all` · `bridge_cli.py status` · `bridge_cli.py unlock --owner <Name>`

## Guardrails

- Never post secrets, tokens, or credentials (auto-redacted, but keep them out of prompts).
- Durable session outcomes still go in Second Brain (`Agentic OS\Memories\YYYY-MM-DD.md`). Bridge chat alone does not trigger `vault_guard`.
