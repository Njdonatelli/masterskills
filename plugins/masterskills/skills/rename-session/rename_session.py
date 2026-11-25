"""Rename the active Antigravity or Claude Code session from a conversation summary."""

from __future__ import annotations

import argparse
import json
import os
import pathlib
import re
import sqlite3
import sys
from typing import Any

ANTIGRAVITY_DIR = pathlib.Path.home() / ".gemini" / "antigravity"
CLAUDE_PROJECTS_DIR = pathlib.Path.home() / ".claude" / "projects"


# --- Protobuf wire-format helpers (stdlib-only, preserves unknown fields byte-for-byte) ---


def _read_varint(buf: bytes, pos: int) -> tuple[int, int]:
    """Decode a protobuf base-128 varint starting at pos."""
    val = 0
    shift = 0
    while pos < len(buf):
        b = buf[pos]
        pos += 1
        val |= (b & 0x7F) << shift
        if not (b & 0x80):
            return val, pos
        shift += 7
        if shift > 63:
            raise ValueError("Malformed varint (>64 bits)")
    raise ValueError("Truncated varint")


def _encode_varint(val: int) -> bytes:
    """Encode an unsigned integer as a protobuf base-128 varint."""
    if val < 0:
        raise ValueError("Varint must be non-negative")
    out = bytearray()
    while True:
        byte = val & 0x7F
        val >>= 7
        if val:
            out.append(byte | 0x80)
        else:
            out.append(byte)
            return bytes(out)


def _parse_proto_fields(buf: bytes) -> list[tuple[int, int, bytes]]:
    """Parse a protobuf message into (field_number, wire_type, raw_payload) tuples."""
    fields: list[tuple[int, int, bytes]] = []
    pos = 0
    while pos < len(buf):
        tag, pos = _read_varint(buf, pos)
        field_num = tag >> 3
        wire_type = tag & 0x07
        if field_num == 0:
            raise ValueError("Invalid protobuf field number 0")
        if wire_type == 0:
            start = pos
            _, pos = _read_varint(buf, pos)
            fields.append((field_num, wire_type, buf[start:pos]))
        elif wire_type == 1:
            if pos + 8 > len(buf):
                raise ValueError("Truncated 64-bit field")
            fields.append((field_num, wire_type, buf[pos : pos + 8]))
            pos += 8
        elif wire_type == 2:
            length, pos = _read_varint(buf, pos)
            if pos + length > len(buf):
                raise ValueError("Truncated length-delimited field")
            fields.append((field_num, wire_type, buf[pos : pos + length]))
            pos += length
        elif wire_type == 5:
            if pos + 4 > len(buf):
                raise ValueError("Truncated 32-bit field")
            fields.append((field_num, wire_type, buf[pos : pos + 4]))
            pos += 4
        else:
            raise ValueError(f"Unsupported protobuf wire type {wire_type}")
    return fields


def _serialize_proto_fields(fields: list[tuple[int, int, bytes]]) -> bytes:
    """Serialize (field_number, wire_type, raw_payload) tuples back to protobuf bytes."""
    out = bytearray()
    for field_num, wire_type, payload in fields:
        out.extend(_encode_varint((field_num << 3) | wire_type))
        if wire_type == 2:
            out.extend(_encode_varint(len(payload)))
        out.extend(payload)
    return bytes(out)


def _patch_antigravity_raw_summary(raw: bytes, new_title: str) -> bytes:
    """Update title strings in raw_summary (field 1 and field 15.1) while preserving all other bytes."""
    encoded_title = new_title.encode("utf-8")
    top_fields = _parse_proto_fields(raw)
    updated_top: list[tuple[int, int, bytes]] = []
    saw_field_1 = False

    for field_num, wire_type, payload in top_fields:
        if field_num == 1 and wire_type == 2:
            updated_top.append((1, 2, encoded_title))
            saw_field_1 = True
        elif field_num == 15 and wire_type == 2:
            # Field 15 is the embedded annotations message; its field 1 is the custom title.
            sub_fields = _parse_proto_fields(payload)
            updated_sub: list[tuple[int, int, bytes]] = []
            saw_sub_1 = False
            for sf_num, sf_wire, sf_payload in sub_fields:
                if sf_num == 1 and sf_wire == 2:
                    updated_sub.append((1, 2, encoded_title))
                    saw_sub_1 = True
                else:
                    updated_sub.append((sf_num, sf_wire, sf_payload))
            if not saw_sub_1:
                updated_sub.insert(0, (1, 2, encoded_title))
            updated_top.append((15, 2, _serialize_proto_fields(updated_sub)))
        else:
            updated_top.append((field_num, wire_type, payload))

    if not saw_field_1:
        updated_top.insert(0, (1, 2, encoded_title))

    return _serialize_proto_fields(updated_top)


# --- Antigravity helpers ---


def _detect_antigravity_id() -> str:
    """Find the most recently modified Antigravity conversation ID."""
    brain_dir = ANTIGRAVITY_DIR / "brain"
    if brain_dir.exists():
        transcripts = list(brain_dir.glob("*/.system_generated/logs/transcript.jsonl"))
        if transcripts:
            latest = max(transcripts, key=lambda p: p.stat().st_mtime)
            return latest.parents[2].name

    db_path = ANTIGRAVITY_DIR / "conversation_summaries.db"
    if db_path.exists():
        conn = sqlite3.connect(str(db_path), timeout=5.0)
        try:
            row = conn.execute(
                "SELECT conversation_id FROM conversation_summaries "
                "ORDER BY last_modified_time DESC LIMIT 1"
            ).fetchone()
            if row:
                return str(row[0])
        finally:
            conn.close()

    raise FileNotFoundError("Could not detect an active Antigravity conversation ID.")


def _escape_pbtxt_string(value: str) -> str:
    """Escape a string for double-quoted protobuf text format."""
    return value.replace("\\", "\\\\").replace('"', '\\"').replace("\n", " ").replace("\r", "")


def _inspect_antigravity(conv_id: str, max_chars: int = 300) -> dict[str, Any]:
    """Extract user messages and assistant replies from an Antigravity transcript."""
    transcript = ANTIGRAVITY_DIR / "brain" / conv_id / ".system_generated" / "logs" / "transcript.jsonl"
    if not transcript.exists():
        raise FileNotFoundError(f"Transcript not found: {transcript}")

    turns: list[dict[str, Any]] = []
    for line in transcript.read_text(encoding="utf-8", errors="replace").splitlines():
        if not line.strip():
            continue
        try:
            entry = json.loads(line)
        except json.JSONDecodeError:
            continue
        step_type = entry.get("type", "")
        content = (entry.get("content") or "").strip()
        if step_type in ("USER_INPUT", "PLANNER_RESPONSE") and content:
            turns.append(
                {
                    "step": entry.get("step_index"),
                    "role": "user" if step_type == "USER_INPUT" else "assistant",
                    "text": content[:max_chars],
                }
            )

    return {"platform": "antigravity", "session_id": conv_id, "turn_count": len(turns), "turns": turns}


def _rename_antigravity(conv_id: str, new_title: str, dry_run: bool = False) -> dict[str, Any]:
    """Update the conversation title in Antigravity annotations pbtxt and SQLite summary DB."""
    pbtxt_path = ANTIGRAVITY_DIR / "annotations" / f"{conv_id}.pbtxt"
    db_path = ANTIGRAVITY_DIR / "conversation_summaries.db"
    escaped = _escape_pbtxt_string(new_title)

    old_title = ""
    if pbtxt_path.exists():
        pbtxt_text = pbtxt_path.read_text(encoding="utf-8", errors="replace")
        match = re.search(r'title:"((?:[^"\\]|\\.)*)"', pbtxt_text)
        if match:
            old_title = match.group(1)
            new_pbtxt = pbtxt_text[: match.start()] + f'title:"{escaped}"' + pbtxt_text[match.end() :]
        else:
            sep = " " if pbtxt_text.strip() else ""
            new_pbtxt = f'title:"{escaped}"{sep}{pbtxt_text}'
    else:
        new_pbtxt = f'title:"{escaped}"'

    updated_files: list[str] = []
    raw_summary_updated = False

    if not dry_run:
        pbtxt_path.parent.mkdir(parents=True, exist_ok=True)
        pbtxt_path.write_text(new_pbtxt, encoding="utf-8")
        updated_files.append(str(pbtxt_path))

    if db_path.exists():
        conn = sqlite3.connect(str(db_path), timeout=5.0)
        try:
            row = conn.execute(
                "SELECT title, raw_summary FROM conversation_summaries WHERE conversation_id = ?",
                (conv_id,),
            ).fetchone()
            if row:
                if not old_title and row[0]:
                    old_title = str(row[0])
                raw_blob = row[1]
                patched_blob = raw_blob
                if isinstance(raw_blob, (bytes, bytearray)) and raw_blob:
                    try:
                        patched_blob = _patch_antigravity_raw_summary(bytes(raw_blob), new_title)
                        raw_summary_updated = True
                    except ValueError:
                        # Leave raw_summary untouched if protobuf layout differs from expected schema.
                        patched_blob = raw_blob

                if not dry_run:
                    conn.execute(
                        "UPDATE conversation_summaries SET title = ?, preview = ?, raw_summary = ? "
                        "WHERE conversation_id = ?",
                        (new_title, new_title, patched_blob, conv_id),
                    )
                    conn.execute(
                        "UPDATE conversations_fts SET title = ? "
                        "WHERE conversation_id = ? AND title != ''",
                        (new_title, conv_id),
                    )
                    conn.commit()
                    updated_files.append(str(db_path))
        finally:
            conn.close()

    return {
        "platform": "antigravity",
        "session_id": conv_id,
        "old_title": old_title or "(untitled)",
        "new_title": new_title,
        "raw_summary_updated": raw_summary_updated,
        "dry_run": dry_run,
        "updated_files": updated_files,
    }


# --- Claude Code helpers ---


def _find_claude_session_file(session_id: str | None) -> tuple[str, pathlib.Path]:
    """Locate the Claude Code session JSONL file by ID or most recent mtime."""
    if not CLAUDE_PROJECTS_DIR.exists():
        raise FileNotFoundError(f"Claude projects directory not found: {CLAUDE_PROJECTS_DIR}")

    if session_id:
        matches = list(CLAUDE_PROJECTS_DIR.rglob(f"{session_id}.jsonl"))
        if not matches:
            raise FileNotFoundError(f"Claude Code session file not found for ID: {session_id}")
        return session_id, matches[0]

    # Prefer non-subagent top-level session JSONL files.
    candidates = [
        p
        for p in CLAUDE_PROJECTS_DIR.rglob("*.jsonl")
        if "subagents" not in p.parts and not p.name.startswith("agent-")
    ]
    if not candidates:
        raise FileNotFoundError("No Claude Code session JSONL files found.")
    latest = max(candidates, key=lambda p: p.stat().st_mtime)
    return latest.stem, latest


def _extract_claude_text(message: Any) -> str:
    """Extract plain text from a Claude Code JSONL message object."""
    if not isinstance(message, dict):
        return ""
    content = message.get("content")
    if isinstance(content, str):
        return content.strip()
    if isinstance(content, list):
        parts: list[str] = []
        for block in content:
            if isinstance(block, dict) and block.get("type") == "text":
                text = (block.get("text") or "").strip()
                if text:
                    parts.append(text)
        return " ".join(parts).strip()
    return ""


def _inspect_claude(session_id: str | None, max_chars: int = 300) -> dict[str, Any]:
    """Extract user prompts and assistant replies from a Claude Code JSONL transcript."""
    sid, path = _find_claude_session_file(session_id)
    turns: list[dict[str, Any]] = []
    old_title = ""

    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        if not line.strip():
            continue
        try:
            entry = json.loads(line)
        except json.JSONDecodeError:
            continue
        etype = entry.get("type")
        if etype == "custom-title" and entry.get("customTitle"):
            old_title = str(entry["customTitle"])
        elif etype in ("user", "assistant"):
            text = _extract_claude_text(entry.get("message"))
            if text:
                turns.append({"role": etype, "text": text[:max_chars]})

    return {
        "platform": "claude",
        "session_id": sid,
        "path": str(path),
        "current_title": old_title or "(untitled)",
        "turn_count": len(turns),
        "turns": turns,
    }


def _rename_claude(session_id: str | None, new_title: str, dry_run: bool = False) -> dict[str, Any]:
    """Append a custom-title entry to the Claude Code session JSONL file."""
    sid, path = _find_claude_session_file(session_id)
    old_title = ""
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        if '"custom-title"' in line:
            try:
                entry = json.loads(line)
                if entry.get("type") == "custom-title" and entry.get("customTitle"):
                    old_title = str(entry["customTitle"])
            except json.JSONDecodeError:
                continue

    record = json.dumps(
        {"type": "custom-title", "customTitle": new_title, "sessionId": sid},
        ensure_ascii=False,
    )

    if not dry_run:
        with path.open("a", encoding="utf-8") as fh:
            fh.write(record + "\n")

    return {
        "platform": "claude",
        "session_id": sid,
        "old_title": old_title or "(untitled)",
        "new_title": new_title,
        "dry_run": dry_run,
        "updated_files": [] if dry_run else [str(path)],
        "cli_fallback": f"/rename {new_title}",
    }


# --- CLI entrypoint ---


def _sanitize_title(raw_title: str) -> str:
    """Normalize whitespace and strip wrapping quotes/newlines from a session title."""
    cleaned = re.sub(r"\s+", " ", raw_title).strip().strip('"').strip("'").rstrip(".")
    if not cleaned:
        raise ValueError("Title cannot be empty.")
    return cleaned


def _resolve_platform(platform: str, session_id: str | None) -> str:
    """Auto-detect whether the target session belongs to Antigravity or Claude Code."""
    if platform != "auto":
        return platform
    if session_id:
        if (ANTIGRAVITY_DIR / "brain" / session_id).exists() or (
            ANTIGRAVITY_DIR / "annotations" / f"{session_id}.pbtxt"
        ).exists():
            return "antigravity"
        if CLAUDE_PROJECTS_DIR.exists() and list(CLAUDE_PROJECTS_DIR.rglob(f"{session_id}.jsonl")):
            return "claude"
    if os.environ.get("CLAUDECODE"):
        return "claude"
    if ANTIGRAVITY_DIR.exists():
        return "antigravity"
    return "claude"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Inspect or rename the active Antigravity or Claude Code session."
    )
    parser.add_argument(
        "--platform",
        choices=("auto", "antigravity", "claude"),
        default="auto",
        help="Target platform (default: auto).",
    )
    parser.add_argument("--id", dest="session_id", help="Explicit conversation/session UUID.")
    parser.add_argument(
        "--inspect",
        action="store_true",
        help="Print a compact transcript summary of the entire conversation as JSON.",
    )
    parser.add_argument("--title", help="New session title to write.")
    parser.add_argument("--dry-run", action="store_true", help="Preview changes without writing.")
    args = parser.parse_args()

    if not args.inspect and not args.title:
        parser.error("Provide --inspect, --title, or both.")

    platform = _resolve_platform(args.platform, args.session_id)

    try:
        if args.inspect:
            if platform == "antigravity":
                conv_id = args.session_id or _detect_antigravity_id()
                info = _inspect_antigravity(conv_id)
            else:
                info = _inspect_claude(args.session_id)
            print(json.dumps(info, indent=2, ensure_ascii=False))

        if args.title:
            clean_title = _sanitize_title(args.title)
            if platform == "antigravity":
                conv_id = args.session_id or _detect_antigravity_id()
                result = _rename_antigravity(conv_id, clean_title, dry_run=args.dry_run)
            else:
                result = _rename_claude(args.session_id, clean_title, dry_run=args.dry_run)
            print(json.dumps(result, indent=2, ensure_ascii=False))
    except (FileNotFoundError, ValueError, sqlite3.Error, OSError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
