"""Gemini Voice Design narration for an explainroo project. Copy into the project folder
(next to script.md) and edit PERSONA, STYLE and DISPLAY_NAME.

--design creates the male persona once and stores its voice id, so every later
take uses the same voice. --scenes writes one WAV per script scene into
assets/narration/, which explainroo reads as a per-scene recording.
An exit-code marker lets a watcher tell done from failed.
"""

from __future__ import annotations

import argparse
import base64
import json
import re
import sys
from pathlib import Path

from google import genai

HERE = Path(__file__).resolve().parent
VOICE_FILE = HERE / "assets" / "voice" / "voice.json"
OUT_DIR = HERE / "assets" / "narration"
MARKER = HERE / "assets" / "voice" / "gen_voice.exit"
MODEL = "gemini-3.8-flash-tts"

PERSONA = (
    "A calm, confident data engineer in his late thirties with a neutral American "
    "accent. Mid-low pitch, warm but precise, clear consonants, a measured "
    "conference-talk pace. Quietly enthusiastic about well-built systems, never salesy."
)
STYLE = "clear, measured technical walkthrough for experienced database engineers"
DISPLAY_NAME = "Architecture Narrator"


_CLIENT: genai.Client | None = None


def client() -> genai.Client:
    # One long-lived client: a temporary one is garbage-collected mid-request,
    # which closes its HTTP connection. Voice Design lives on v1beta.
    global _CLIENT
    if _CLIENT is None:
        _CLIENT = genai.Client(http_options={"api_version": "v1beta"})
    return _CLIENT


def design() -> str:
    voice = client().voices.create(
        store=True,
        voice={
            "model": MODEL,
            "type": "prompted",
            "display_name": DISPLAY_NAME,
            "gender": "male",
            "language_code": "en-US",
            "prompted": {"input": PERSONA},
        },
    )
    VOICE_FILE.parent.mkdir(parents=True, exist_ok=True)
    VOICE_FILE.write_text(json.dumps({"id": voice.id, "persona": PERSONA}, indent=2))
    if voice.sample_audio and voice.sample_audio.data:
        (VOICE_FILE.parent / "preview.wav").write_bytes(base64.b64decode(voice.sample_audio.data))
    return voice.id


def spoken_scenes(script: str) -> dict[str, str]:
    """Return scene id -> the text the voice must say, matching script.md word for word."""
    scenes: dict[str, str] = {}
    current = None
    for line in script.splitlines():
        head = re.match(r"^##\s+([\w-]+)", line)
        if head:
            current = head.group(1)
            scenes[current] = ""
            continue
        if current is None or line.startswith(">") or not line.strip():
            continue
        text = re.sub(r"\[#[\w-]+\]\s*", "", line)
        text = re.sub(r"\[pause [\d.]+\]\s*", "", text)
        text = re.sub(r"\{[^|}]*\|([^}]*)\}", r"\1", text)
        text = text.replace("*", "")
        scenes[current] = (scenes[current] + " " + text).strip()
    return {k: v for k, v in scenes.items() if v}


def synthesize(voice_id: str, only: list[str] | None) -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    scenes = spoken_scenes((HERE / "script.md").read_text(encoding="utf-8"))
    c = client()
    for scene_id, text in scenes.items():
        if only and scene_id not in only:
            continue
        interaction = c.interactions.create(
            model=MODEL,
            input=[{
                "type": "user_input",
                "content": [{
                    "type": "text",
                    "text": text,
                    "annotations": [{"type": "speech_metadata", "style": STYLE}],
                }],
            }],
            response_format={"type": "audio"},
            generation_config={"speech_config": [{"voice": voice_id}]},
        )
        audio = interaction.output_audio
        if audio is None or not audio.data:
            raise RuntimeError(f"no audio returned for scene {scene_id}")
        (OUT_DIR / f"{scene_id}.wav").write_bytes(base64.b64decode(audio.data))
        print(f"{scene_id}: {len(text.split())} words -> {scene_id}.wav", flush=True)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--design", action="store_true")
    ap.add_argument("--scenes", nargs="*", help="scene ids to (re)make; none means all")
    args = ap.parse_args()
    MARKER.parent.mkdir(parents=True, exist_ok=True)
    MARKER.unlink(missing_ok=True)
    try:
        if args.design or not VOICE_FILE.exists():
            print(f"designed voice {design()}", flush=True)
        voice_id = json.loads(VOICE_FILE.read_text())["id"]
        if args.scenes is not None:
            synthesize(voice_id, args.scenes or None)
    except Exception as exc:  # noqa: BLE001 - the marker must record any failure
        MARKER.write_text(f"failed {type(exc).__name__}: {exc}")
        raise
    MARKER.write_text("done 0")
    return 0


if __name__ == "__main__":
    sys.exit(main())
