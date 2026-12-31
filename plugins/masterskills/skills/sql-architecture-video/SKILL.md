---
name: sql-architecture-video
description: "Make an explainroo SQL architecture video"
---

# SQL Architecture Video

> **TLDR;ELI5:** A short narrated tour of a database, like a home walkthrough video that shows the plumbing and wiring with real code and real numbers.

## Overview

A 3 to 4 minute narrated deep dive that proves database skill: schema, constraints, indexes, search, triggers, migrations and tests, shown as real code and real numbers. Built with explainroo, narrated by a Gemini Voice Design persona. First made for the Palladium Codex (`C:\Users\nicol\.gemini\antigravity\scratch\palladium-codex-video\videos\codex-architecture\`); open that project as the worked example.

**REQUIRED SUB-SKILLS:** explainroo (commands, scene API), gemini-api-dev (fetch the Voice Design page before editing `gen_voice.py`).

## Defaults (decided with Nick, 2026-12-08)

| Choice | Default |
|---|---|
| Audience | SQL database engineers and data analysts |
| Length, size | 3:00 to 4:00, 16:9 at 1080p, `--theme studio`, `"watermark": false`, `"captions": true` |
| Voice | Gemini Voice Design, male, `gemini-3.8-flash-tts`; script writing on the strongest model |
| Content | Structure only: no proprietary prose, scanned pages or copyrighted art on screen |

## Scene arc

One scene per `##`, each with a `{chapter="..."}`: the problem, architecture (pipeline boxes), data integrity (FKs, CHECKs, a real constraint failure in `s.terminal`), domain model (row counts as a `tally`), versioning and migrations, search (FTS, ranking, input sanitizing), one distinctive design idea, a demo recording, performance (real `EXPLAIN QUERY PLAN` or timing), shipping (allowlists, tests passing), and a summary that states how you design data.

## Steps

1. **Collect facts.** Run every count, query plan, error and test run against the live database and repo. Put the source and date in a `>` note in `script.md`. Never estimate a number.
2. **Write `script.md`.** Write counts above 100 as digits (`2,667`, `292`). Small numbers can be words. On-screen text is code, data and labels. It never repeats the narration, because the captions carry it.
3. **Make the voice.** Copy `gen_voice.py` into the project. Edit `PERSONA`, `STYLE` and `DISPLAY_NAME`. Then run `python gen_voice.py --design --scenes hook`, listen, and run `--scenes` for the rest. Set `"voice": {"provider": "recording", "src": "assets/narration/"}`, then run `explainroo voice`.
4. **Fit the length.** If it runs over the target, copy the WAVs to `assets/narration_raw/`. Then speed them up from there; 1.06 is the most that still sounds natural. Recordings and holds keep their own speed, so 1.06 saves less than 6%. Cut words for the rest, regenerate only the scenes you changed, and run `explainroo voice` again. PowerShell, from the project folder:

   ```powershell
   Get-ChildItem assets\narration_raw\*.wav | ForEach-Object { ffmpeg -v error -y -i $_.FullName -filter:a atempo=1.06 "assets\narration\$($_.Name)" }
   ```
5. **Record the demo.** Write `recordings/<name>.json` and choose the viewport from what `check` suggests for the frame size, never 1920x1080. Use `zoom` steps so the app text plays at 24 px or larger.
6. **Write `scenes.js`.** Paste in `scene_helpers.js` (F, heading, note, code, tally). Every SQL snippet is copied from the repo. If you shorten one, add a comment inside it saying what was cut.
7. **Check and look.** Run `check` until it shows 0 errors, then `still` and `sheet`, and look at the images.
8. **Render and verify.** Run the render under `watch.sh`, then `verify`. A 250 s video rendered in 336 s, so set a deadline of 1200 s and a stall limit of 600 s.
9. **Deliver.** Send the MP4. If it's over 30 MiB, also send a phone copy under 28 MiB (below). Report the paths, length, verify result, any accepted warnings, and what nobody has watched yet.

## Quick reference

| Problem | Fix |
|---|---|
| Speech check can't confirm a long spoken number | Write it as digits in `script.md` and regenerate that scene. A `heard` form for "two thousand six hundred sixty-seven" never matches |
| Speech check mishears a term (SQLite → "sequelite") | `"heard": {"SQLite": ["sequelite"]}`. The key is the exact word or phrase from the script |
| Acronym spoken badly | `{FTS5\|F, T, S five}`, `{bm25\|B, M, twenty-five}`. Change the spoken half, then regenerate that scene's WAV |
| "Quiet stretch" hint | Add an element on a cue in that stretch. Extra lines inside a terminal don't count |
| Code highlight should change over time | Pass `s.code` an array of `{code, at, highlight}` steps. There is no `highlightAt` |
| Recording text under 24 px | Re-record at the viewport `check` names |
| Voice Design call fails or the connection drops | Use `api_version: "v1beta"` and one long-lived client (already in `gen_voice.py`) |

**Phone copy (PowerShell, Git Bash or Bash), for a 250 s video:**

```
ffmpeg -i out/video.mp4 -vf scale=1280:-2 -c:v libx264 -b:v 800k -maxrate 900k -bufsize 1800k -c:a aac -b:a 96k -movflags +faststart out/video_phone.mp4
```

For other lengths, set `-b:v` to `(28 * 8192 / seconds) - 110`, in kbit/s. Tested on the Codex video (249.6 s): 19.8 MiB, code still sharp at 720p.

## Common mistakes

- Numbers spelled out "for the voice". Gemini reads digits fine, and words break the speech check.
- A new voice design on every run. `--design` runs once, and the id stays in `assets/voice/voice.json`.
- Using `targetSeconds` to shorten. It only adds holds when the video is short.
- Waiting on a render without a watcher. Use `watch.sh` (four exits: done, failed, stalled, deadline), and prove it on a short job first.
- Calling it done without a listen. `verify` can flag a word that's buried under a sound effect, so play that timestamp.
