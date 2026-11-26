# JianYing (CapCut CN) Export: Finished Film to Editable JianYing Draft

Export a Remotion timeline as an editable `JianYing (CapCut CN)` project draft. Users can edit caption text, font size, and color inside `JianYing (CapCut CN)`. They can also change shot speed, reorder shots, grade color, and replace SFX or BGM. Per-frame procedural shot animations exceed `JianYing (CapCut CN)`'s clip-and-keyframe model and remain baked into the plate video.

**When to trigger**: After delivering the final video in any mode, mention `JianYing (CapCut CN)` export once as wrap-up item 3. Users can edit captions, speed, and audio there. Execute this workflow when requested. If the user asks to export a JianYing project explicitly, start immediately without confirming again.

**Platform prerequisites**: Verified on `JianYing Pro` `11.2` for macOS (`jianying-export/mac_draft.py`). Windows support (`windows_draft.py`) follows upstream library paths without physical-machine testing, so run a smoke test on first use (see §6). Opening a plaintext draft upgrades and encrypts it inside `JianYing (CapCut CN)`. Treat export as a **one-way conversion**. To revise exported structure, edit the export script and reinstall idempotently instead of reading back edited drafts.

## 1. Layering Principle: Editable vs. Baked

| Layer | Representation in JianYing | What Users Can Edit |
|---|---|---|
| In-shot motion (camera, particles, 3D, element choreography) | Baked into plate video | Whole-segment speed and color only |
| Shot boundaries | Plate split per shot (one file, separate `source_timerange`) | Speed, reorder, delete |
| Screen-space captions and narration | JianYing native text track | Full text, font size, and color edits |
| SFX / BGM | JianYing audio tracks (with volume) | Full parameter and clip edits |
| User-named standalone elements (logo, counters, etc.) | Optional picture-in-picture layer | Position, size, opacity |

Bake brand motion moments (title reveals, logo lockups, custom typography) by default. Converting them into JianYing text removes tuned entrance motion. Split them only when the user explicitly requests editable text and accepts the trade-off.

## 2. Plate Render

Add a `plate` inputProp to the Remotion project and render a clean plate **without captions, SFX, or BGM**. Gate caption components with `getInputProps()` instead of passing props through every layer:

```tsx
// Top of caption component
import { getInputProps } from 'remotion';
const { plate } = getInputProps() as { plate?: boolean };
if (plate) return null;
```

```tsx
// Central audio gating in Root
{bgm && !plate && <Audio src={staticFile('audio/bgm.mp3')} volume={0.72} />}
{!plate && SFX.map(...)}
```

```bash
npx remotion render src/index.ts <CompId> out/plate.mp4 \
  --props='{"bgm":false,"plate":true}'
```

After rendering, extract sample frames with `ffmpeg -ss` and compare against the original video. Confirm captions disappear while all other visuals match frame by frame.

## 3. Timeline Data Extraction

Extract three tables from project constants (`SHOTS` in `theme.ts`, `CAPTIONS` and `SFX` in `Main.tsx`). **Recompute the beat grid precisely in Python** rather than copying rounded frame numbers from comments:

```python
FPS = 30
BEAT0, BEAT_T = 0.0538, 0.47609        # Exact match with theme.ts
def beatF(n): return round((BEAT0 + n * BEAT_T) * FPS)
def f2us(f): return round(f * 1_000_000 / FPS)   # frames -> microseconds
```

- **Shot table** `(name, from_f, to_f)`: Copy `SHOTS` definitions, including boundaries anchored to real transients off integer beats.
- **Caption table** `(zh, en, from_f, to_f)`: Copy caption component arguments and **merge identical consecutive captions into one segment** to preserve cross-shot continuity.
- **SFX table** `(file, target_beat, peak_sec, volume)`: Copy Root's frame-anchor table. `JianYing (CapCut CN)` plays audio directly at timeline positions. **Omit Remotion's output audio lag compensation** (which fixes Remotion's encoding offset in `sound-design.md` §4.6 and does not affect JianYing): `start_f = beatF(beat) - round(peak_sec * FPS)`. Copy explicit truncation durations for long clips (such as keeping `impact` reverb tails).

**Microsecond boundary rule**: Compute each segment `Timerange` by rounding start and end frames separately before subtracting (`Timerange(f2us(f0), f2us(f1) - f2us(f0))`). Rounding start and duration separately creates `1µs` gaps or overlaps that trigger `SegmentOverlap` errors in `pyJianYingDraft`.

## 4. Track Construction (`pyJianYingDraft` 0.3.x)

Environment: `python3.11 -m venv .venv && pip install pyJianYingDraft`. Cover frame extraction requires `ffmpeg`. Track-building skeleton (distilled from verified `synapse-promo-v2`):

```python
import pyJianYingDraft as draft

folder = draft.DraftFolder(STAGING)          # Stage locally first; installation is a separate step
script = folder.create_draft(NAME, 1920, 1080, fps=FPS, allow_replace=True)
script.append_track(draft.TrackSpec(draft.TrackType.video, name="Plate"))
script.append_track(draft.TrackSpec(draft.TrackType.audio, name="BGM"))
script.append_track(draft.TrackSpec(draft.TrackType.text, name="CaptionsEN"))
script.append_track(draft.TrackSpec(draft.TrackType.text, name="CaptionsZH"))

# Plate segments: identical source and target ranges allow per-shot speed and reordering
plate = draft.VideoMaterial(PLATE)
for _name, f0, f1 in SHOTS:
    rng = draft.Timerange(f2us(f0), f2us(f1) - f2us(f0))
    script.add_segment(draft.VideoSegment(plate, rng, source_timerange=rng),
                       "Plate")

# SFX: Remotion mixes overlapping audio automatically, whereas JianYing forbids same-track overlap
sfx_segs = []
for file, beat, peak_sec, volume in SFX:
    mat = draft.AudioMaterial(os.path.join(SFX_DIR, file))
    start_f = max(0, beatF(beat) - round(peak_sec * FPS))
    dur_us = min(f2us(trim_frames), mat.duration, f2us(TOTAL_F - start_f))
    sfx_segs.append((f2us(start_f), dur_us, mat, volume))
lanes, placed = [], []
for start, dur, mat, volume in sorted(sfx_segs):
    lane = next((i for i, end in enumerate(lanes) if end <= start), len(lanes))
    if lane == len(lanes): lanes.append(0)
    lanes[lane] = start + dur
    placed.append((lane, start, dur, mat, volume))
for i in range(len(lanes)):
    script.append_track(draft.TrackSpec(draft.TrackType.audio, name=f"SFX{i+1}"))
for lane, start, dur, mat, volume in placed:
    script.add_segment(draft.AudioSegment(mat, draft.Timerange(start, dur),
                                          volume=volume), f"SFX{lane+1}")

# Single BGM segment (copy volume from Root)
bgm = draft.AudioMaterial(BGM)
script.add_segment(draft.AudioSegment(
    bgm, draft.Timerange(0, min(bgm.duration, f2us(TOTAL_F))), volume=0.72),
    "BGM")

# Split bilingual captions onto two tracks because each text segment allows one font size only
for zh, en, f0, f1 in CAPTIONS:
    rng = draft.Timerange(f2us(f0), f2us(f1) - f2us(f0))
    script.add_segment(draft.TextSegment(zh, rng, **ZH_STYLE), "CaptionsZH")
    script.add_segment(draft.TextSegment(en, rng, **EN_STYLE), "CaptionsEN")
script.save()
```

**Caption style conversion** (calibrated on Mac `11.2`):

- JianYing `TextStyle(size=…)` approximates **percentage of canvas height**: `size=15` renders near `150px` at `1080p`. Divide CSS pixel size by `10.8` to approximate JianYing `size` (`64px` -> `6.0`).
- `ClipSettings(transform_y=t)` normalizes by half-height, where `screen_y = 540 × (1 − t)`: bottom captions sit near `t ≈ −0.70` (`y≈915`) or `−0.825` (`y≈985`).
- Create scrim backgrounds with `TextBackground(color="#FFFFFF", alpha=0.82, round_radius=0.35)`. Colors use `0–1` floating-point RGB tuples (`#2C2C2C` -> `(0.173,)*3`).
- Omit font parameters to use JianYing's default font. Remind users they can adjust fonts inside JianYing after export because converted sizes and positions are approximations.

## 5. Install into the JianYing Draft Library

```python
import mac_draft                      # Mac. Use windows_draft on Windows
info = mac_draft.macify(draft_dir, DRAFT_NAME)   # Mac compatibility fixes + media bundling
bak = mac_draft.install(draft_dir, DRAFT_NAME, info)
```

`mac_draft.py` enforces three macOS rules (read its docstring before editing):
- Name the entry file `draft_info.json`.
- Register every media file in `draft_materials(type 0)` inside meta (otherwise JianYing reports missing media).
- Copy all media inside draft `Resources/` under `~/Movies` because sandbox rules block outside paths.

Mac `platform` metadata requires device fingerprints (`device_id`, etc.). `mac_draft.py` reads them automatically from an existing plaintext draft in the library. **Brand-new machines often lack plaintext legacy drafts, causing `macify` to halt with an error** because we have not tested loading fingerprintless drafts. Follow the error prompt to pass `donor_draft` or experimentally pass `allow_missing_fingerprint=True`. Record any test results in module comments.

Windows: Call `windows_draft.install(draft_dir, DRAFT_NAME)`. Windows has no draft registry, so restart `JianYing (CapCut CN)` if the draft list does not refresh.

**Users must quit `JianYing (CapCut CN)` completely before installation** (`Cmd+Q`. JianYing ignores `osascript` quit commands, and never force-kill it). Install scripts check for running instances automatically. Uninstall with `mac_draft.uninstall(<name>)`.

## 6. Verification

1. Script self-check: Read installed `draft_info.json` to check track counts, segment counts, and durations. Confirm every registered media path passes `os.path.exists` inside the draft folder.
2. Three user checks: Play the full timeline to check continuity and SFX sync. Double-click captions to edit text, size, and color. Change playback speed on any plate segment.
3. First run on a new machine or JianYing version: Run `jianying-export/smoke_test.py` (minimal three-track draft injection). Confirm it opens without corruption or missing-media warnings before exporting a full film.
4. Delivery note: Saving inside `JianYing (CapCut CN)` encrypts the draft one-way. Edit export script parameters and reinstall to revise caption styles or shot splits.
5. **Privacy**: Mac drafts store local machine identifiers (`device_id`, `hard_disk_id`, `mac_address`) inside `platform`. **Never send self-contained draft folders directly to others.** Deliver rendered videos externally. Re-export drafts directly on any recipient machine.
