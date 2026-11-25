---
name: rename-session
description: Rename the current session based on a concise summary of the entire conversation. Use when the user asks to rename, retitle, or auto-title this session, chat, or conversation, or invokes /rename-session.
---

# Rename Session

Summarizes the entire conversation (not just the opening prompt) and updates the current session title on disk for Antigravity or Claude Code.

## Steps

1. **Read the full conversation.**
   - If the session is short and uncompacted, summarize directly from context.
   - If the session is long or was compacted, inspect the full transcript first so early topics are not dropped:

     ```powershell
     # Antigravity (pass Conversation ID from system prompt)
     python C:\Users\nicol\.claude\skills\rename-session\rename_session.py --platform antigravity --id "<conversation-id>" --inspect

     # Claude Code (auto-detects active session JSONL)
     python C:\Users\nicol\.claude\skills\rename-session\rename_session.py --platform claude --inspect
     ```

2. **Draft the title from the whole conversation.**
   - **Length:** 3 to 7 words, max 60 characters.
   - **Style:** Title Case, concrete subject + outcome (e.g., `Kitchen Frame Touch Fix & Video Filter`, `Session Rename Skill Build`).
   - **Avoid:** generic openers (`Chat about`, `Help with`, `Session on`), quotes, newlines, or trailing periods.
   - Capture the full arc if the conversation pivoted (e.g., `Gate Check & Session Rename Skill`), not just the first message.

3. **Apply the rename.**

   ```powershell
   # Antigravity
   python C:\Users\nicol\.claude\skills\rename-session\rename_session.py --platform antigravity --id "<conversation-id>" --title "<new title>"

   # Claude Code
   python C:\Users\nicol\.claude\skills\rename-session\rename_session.py --platform claude --title "<new title>"
   ```

   - **Antigravity** updates `~/.gemini/antigravity/annotations/<id>.pbtxt` (`title`), `conversation_summaries.db` (`title`, `preview`, `raw_summary`), and `conversations_fts` (`title`).
   - **Claude Code** appends `{"type":"custom-title","customTitle":"...","sessionId":"..."}` to the active session `.jsonl` under `~/.claude/projects/`.

4. **Report the result in one line.**
   - State `old_title -> new_title`, platform, and session ID.
   - In **Claude Code**, also show `/rename <new title>` if the user wants the live terminal header refreshed immediately before the next resume.

## Flags

- `--platform {auto,antigravity,claude}` — target platform (`auto` checks `--id`, `CLAUDECODE`, then Antigravity).
- `--id <uuid>` — explicit session/conversation ID (always pass in Antigravity from `Conversation ID:` in `<user_information>`).
- `--inspect` — dump all user/assistant turns from the transcript as JSON.
- `--title "<text>"` — write the new title.
- `--dry-run` — preview the rename without modifying files.
