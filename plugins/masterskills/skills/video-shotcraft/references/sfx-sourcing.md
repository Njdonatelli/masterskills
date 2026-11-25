# Freesound SFX Sourcing

Fetch and replace SFX directly from [Freesound](https://freesound.org) instead of using a shared local SFX library.
User-specified audio files still take priority. BGM follows its own selection workflow in [sound-design.md](sound-design.md) §2.
This module covers search, download, and attribution logging. Frame anchoring, mixing, and output lag compensation follow `sound-design.md`.

## 1. Translate Visuals into Audio Requirements

Record each cue's target shot and action, sound source or material, target duration, attack and tail shape, timbre, and license requirement.
For example, a sliding paper card needs: `paper slide`, `0.2–0.8s`, dry, single hit, no long tail, `CC0`.
Prioritize matching the physical sound source before comparing duration, recording notes, and popularity. Avoid searching abstract moods or bare `click` keywords alone.

- For single clicks or slides, skip long recordings containing multiple actions unless you can cleanly trim the exact hit.
- Use download counts and rating counts as secondary sorting signals only. A `4.4` score with many ratings beats a `4.9` score from `6` ratings. Quote actual metrics when recommending files, mark missing values unknown, and never invent stats.
- Check uploader descriptions for clues about the sound source, equipment, and processing. Prefer clear, accurate physical sources. Expensive microphones do not guarantee quality, and mouth or built-in mic recordings are judged by project fit rather than auto-rejected.
- Separate real UI object Foley from synthetic alert tones in accordance with `aesthetic-rules.md` `S1` and `S4`.

## 2. Search

The script uses Python 3.9+ standard library modules with no Freesound API key required. Downloading and audio analysis require `ffmpeg` and `ffprobe`.
Run commands from the skill root directory. Quote paths containing spaces, and use the script's absolute path when running from another location.

```bash
python3 assets/scripts/sfx-source.py search "paper slide" --max-duration 1 --limit 5 --output /path/to/video/audio-search.json
python3 assets/scripts/sfx-source.py search "short cinematic impact" --license by --max-duration 3 --pages 2
```

JSON output includes ID, title, author, asset page URL, preview URL, description, duration, downloads, rating, and rating count.
Preserve search relevance ordering while applying local license and duration filters. Cap `--pages` at `3` pages. Narrow search keywords instead of scraping extra pages. Search results aid comparison only and do not serve as download license proof.

Default license filter is `cc0`. Passing `by` allows both `CC0` and `CC BY`. Commercial product videos exclude `BY-NC`, `Sampling+`, and unknown licenses.
When the user accepts attribution, pass `--license by` without asking on each individual sound.

## 3. Download to the Active Video Project

Replace IDs with candidates returned by search. The `get` subcommand also accepts known IDs directly without relying on a global cache.

```bash
python3 assets/scripts/sfx-source.py get fs:12345 fs:67890 --out-dir /path/to/video/public/audio/sfx
```

Pass `--license by` to `get` when allowing `CC BY` assets. Before downloading, the script fetches each asset page again, verifies the exact license URL and version, and runs bounded concurrent downloads. It never edits network proxies or swaps audio sources automatically.

Outputs created in `--out-dir`:

- `fs-<id>.mp3`: Freesound's high-quality **lossy MP3 preview**, not the uploader's original WAV.
- `audio-manifest.json`: Source URL, author, asset page, license URL and version, preview flag, download timestamp, SHA-256 hash, modification log, and measured audio analysis.
- `FREESOUND-CREDITS.md`: Deliverable attribution and source checklist. Place `CC BY` credits in publication descriptions or video credits rather than leaving them solely in project files. Document edits such as trimming, speed changes, or normalization under `changes`.

Repeated downloads check file hashes and refuse to overwrite modified or untracked files with matching names. Run at most one `get` process per output directory at a time. When partial downloads fail, successful items stay in the manifest, the command exits non-zero, and you retry only failed IDs based on item results.
Adjust queries when no candidates match. If the site times out, rate-limits requests, or changes markup, stop automatic calls to that source and report the exact failure.
You can provide asset page URLs for manual download and record matching metadata fields afterward. Never treat an HTML error page as an audio file.

When lossless source quality is explicitly required, download the original file through Freesound's authenticated flow on the asset page.
Never convert a preview MP3 to WAV and label it as original lossless audio. Record the true file type, source URL, and SHA-256 hash, then re-analyze the file.

## 4. Analyze, Audition, and Wire

`get` decodes files automatically with `ffprobe` and `ffmpeg`, recording format, sample rate, channels, duration, sample peak, overall RMS, 10ms RMS energy peak, and `-40dB` relative active regions. These numbers are not LUFS, true peak, or exact action start times.
For multi-action recordings, identify the correct hit peak manually instead of applying the file-wide maximum peak to every cue.

Analyze processed files separately:

```bash
python3 assets/scripts/sfx-source.py analyze /path/to/video/public/audio/sfx/fs-12345.mp3 --output /path/to/video/audio-analysis.json
```

Update the manifest filename, SHA-256 hash, `analysis`, and `changes` after editing a file. Record original and processed peak timestamps separately. Audition candidates in a browser or inside the timeline segment to inspect timbre, noise floor, tail decay, and BGM blend.
When tools provide metadata and measurements only, mark the selection as "not auditioned" and never present download counts, waveforms, or `ffmpeg` stats as listening feedback.
In autonomous creation, select candidates from evidence and proceed. When the user asks to audition options, provide asset pages or local audio previews.

Next, register local files in the central SFX table, derive `from` from `SHOTS` or `beatF`, and compensate asset peak lag and output lag per `sound-design.md` §4.6. Store downloaded files inside the project instead of referencing remote URLs.
The workbench displays project audio files. After adding downloads, re-run `node workbench/scripts/open.mjs <project-dir>` to refresh the index.

## 5. Template and Delivery

Historical files in `template/public/audio/` remain solely for running and validating the reference template as-is. Never use them as an asset pool for new projects.
When adapting the template to a new product, preserve the SFX action roles and frame-anchor structure, source replacement sounds from Freesound, and re-measure alignment peaks.
If the user explicitly requests keeping the original template sounds, honor that request and verify licensing from template attribution logs.
Full history prior to removing the shared SFX folder lives in Git history. BGM licensing remains in `assets/audio/ATTRIBUTION.md`.

Deliver audio files, `audio-manifest.json`, `FREESOUND-CREDITS.md`, and the SFX timeline table. Follow item `A10` in [final-review.md](final-review.md) for final inspection.

Sourcing concepts reference [vibe-motion/sound](https://github.com/vibe-motion/sound) (commit `01f81d6`).
This repository implements its CLI independently without importing external scripts or personal Clash proxy settings.
