# sound-design — Sound Design

Audio is a timeline-level asset. Manage all cues in one central SFX frame table instead of embedding audio inside scene components.
Source and replace all new SFX from **Freesound** following [sfx-sourcing.md](sfx-sourcing.md).
This repository no longer maintains a shared SFX library. Legacy template audio files remain solely for exact-as-built previews and regression checks.

## 1. Method

1. During storyboarding, record each action, material, duration, and timbre. Anchor SFX precisely after locking the visual timeline.
   For beat-synced videos with user-selected BGM, analyze rhythm via [music-beat-sync.md](music-beat-sync.md) before storyboarding.
2. Lay BGM first to establish the energy frame, then anchor unique visual actions. Dense drum beats already carry rhythm, so avoid adding `impact` on every beat.
3. Choose SFX by video genre and real sound source: `whoosh` (camera movement), `impact` (landing), `riser` (buildup), `sparkle` (light effect), and `transition` (scene change). Add real Foley for recognizable actions.
4. Audition candidates in context inside the edited video. Download counts, ratings, descriptions, and waveforms are screening evidence only. Never report them as listening results.
5. Download files into `public/audio/sfx/` inside the active project, keeping `audio-manifest.json` and `FREESOUND-CREDITS.md` alongside them. Remotion reads only local files and never fetches audio during rendering.
6. Derive the audio timeline from `SHOTS` and reuse it in the workbench. Re-verify every row after timeline edits, and pass Section A checks in [final-review.md](final-review.md).

## 2. BGM Selection and Mixing

Freesound covers SFX only. Use user-provided music or candidate tracks in `assets/audio/bgm/`.
Check licensing in `assets/audio/ATTRIBUTION.md`. Never apply SFX licenses to music tracks.

- Match music energy to video structure. Product promos work well with strong-drum electronic tracks, while user mood requests take priority.
  Audition candidates against the cut video so you avoid choosing upbeat music that clashes with product tone.
- Set volume from measured file levels. Template values (`0.34` BGM, `0.2–0.6` SFX) are historical references only.
  `volume` acts as a multiplier, not a target loudness. Check summed tracks for clipping and verify BGM does not mask voiceover or SFX.
- Use `interpolate` for intro and outro fades. Lower BGM volume under voiceover segments.
- Wrap the BGM `<Audio>` component behind the `bgm` inputProp (default `true`). Deliver both BGM and no-BGM (SFX kept) renders from the same timeline. Render the no-BGM version cross-platform with `--props=props-nobgm.json` containing `{"bgm":false}`.

## 3. Timbre and Asset Selection

### 3.1 Build Search Queries from Visuals

See [sfx-sourcing.md](sfx-sourcing.md) for full selection rules and CLI usage. Define the sound source, material texture, attack length, and tail before searching Freesound. Avoid generic single words such as `click` or `impact`.

| Visual | Query Example | Screening Focus |
|---|---|---|
| Card entry / camera move | `short soft whoosh` | Attack peak position, no long tail |
| Paper slide / page turn | `dry paper slide` / `single page turn` | Real paper texture, single action |
| Switch / tap | `mechanical switch click` | Short physical feel, avoid UI alerts |
| Wordmark landing | `short cinematic impact` | Weight without masking BGM lows |
| Typing | `computer keyboard typing` | Cadence density, segment length, noise floor |
| Assembly and tail | `cinematic riser` / `subtle shimmer` | Buildup reaches landing, natural decay |

### 3.2 Check Rapid-Burst Candidates for Duplicates

Two filenames or two Freesound IDs can contain the exact same audio recording. Check SHA-256 hashes in the manifest to catch identical files, then listen to verify audible differences. Identical recordings encoded differently produce different hashes. Never use renamed copies of one sound for dual-sample alternation. Download only candidates needed for current actions instead of bulk libraries.

### 3.3 Judge UI Action Timbres Individually

Rule `S1` bans game-style synthetic alert timbres, not click actions. Real switch, shutter, glass, and paper Foley sounds are valid.
Files named `confirmation tone`, `bleep`, or `notification` are usually synthetic feedback alerts. Never accept them solely because search keywords match. Use synthetic alerts only when a video explicitly depicts system prompts, and record the narrative reason in design notes.

Uploader descriptions mentioning exact sources and recording gear provide useful signals. Recordings tagged `made with my mouth` or `built-in mic` often fail clean product standards. Gear names alone do not guarantee quality, so verify inside the edited video.

## 4. Alignment Techniques

### 4.1 Frame Anchoring, Duration, and Volume

- Keep one central `{ from, src, volume }[]` registry with optional `durationInFrames`. Annotate each entry with its visual action, mount it via `<Sequence>`, and derive workbench tracks from this same table.
- Trust the `analysis` output of the downloaded file rather than webpage source duration or sample rate stats. `get` runs analysis automatically. Run `analyze` again after editing or replacing any file to update the manifest and hash.
- Set explicit playback windows for action sounds, especially keyboard, ambient, and mechanical files longer than `5s`. Trim action clips with `Sequence` to match action duration, span ambient beds across scenes, and keep natural `impact` reverb tails past the landing frame.
- Replace or preprocess quiet files whose peak falls below `-12dB` first, then re-analyze. Applying gain `>1` works when necessary, but preview and render behavior can differ. Verify peak levels on the rendered output to prevent clipping.
- Analysis tools report 10ms-window RMS energy peaks, sample peaks, and overall RMS, **not LUFS or true peak**. For multi-hit or swelling recordings, locate semantic cue points manually instead of treating the file-wide maximum peak as every action's anchor.

### 4.2 Prevent Machine-Gun Repetition in Bursts

Alternate two distinct samples, decrease volume in steps (such as `0.40→0.25`), and accelerate intervals to follow animation easing. When hits become too dense to hear individually, crossfade into a `swoosh` or fade out so long tails never pile into noise.

### 4.3 `riser→impact→sparkle`: Closing Cadence Pattern

Start `riser` during assembly, lock `impact` to main landing, and add `sparkle` for decay shimmer. Time all three intervals to actual shot landings and source matching Freesound recordings rather than copying template filenames or frame numbers. Follow the storyboard instead of forcing this pattern onto every ending.

### 4.4 Re-Verify After Visual Rework

When shot durations, sequence order, or action peaks change, re-verify affected playback windows and all subsequent anchors. Adjusting visuals without updating audio causes drift. Select candidate sounds early, and lock exact frame numbers only after the timeline stabilizes.

### 4.5 Anchor Relative to Shot Start

Write `SHOTS.<shot>.from + offset`, or `beatF(n)` for beat-synced projects. Never hardcode raw global frame numbers in new projects. Relative offsets follow shot shifts automatically, though internal shot changes still require review.

### 4.6 Compensate Two Alignment Offsets (Hard Rule)

Your design goal places each asset's peak on its target beat frame. Two separate offsets sit between intent and rendered video and stack when uncompensated. Production measurements recorded the heaviest hit arriving `0.27s` late, creating clear sync failure. Even a `2–3` frame error stops viewers from hearing beat alignment and turns intentional motion into random jitter (`S5` precedent). Apply one unified floating-point formula and round only at the final step:

```
Sequence.from = target peak frame - asset peak lag frames - output audio offset frames
```

**Offset 1: Output audio track lag (measure once per render pipeline).**
Every rendered video shows a fixed audio delay relative to video. The output encoding and muxing chain causes this lag, not `<Audio>` or `Sequence.from`. AAC encoders insert priming padding at file start, typically `2048` samples (`1.28f@30fps` at `48kHz`). In `AiflPromo`, `click` lagged `2032` samples and `impact` lagged `2066` samples (`≈1.27–1.29f`), matching AAC priming because `aifl-ref.mp4` omitted pre-roll trim declarations (`elst media time=0`). Remotion tracks this class of issue in `remotion-dev/remotion#7099`.

- **Record per pipeline, not per video**: Output offset depends on four parameters: Remotion version, audio codec, sample rate, and container. Record the measured constant alongside those four parameters. Reuse the constant only when all four match, and re-measure whenever any parameter changes. Priming length varies by encoder (FFmpeg built-in AAC `≈1024`, `fdk-aac` `2048`, Apple AAC `≈2112` samples), so never assume a preset value.
- Older `promo-ink` builds measured `4f` (`≈133ms` / `6400` samples), far beyond priming scale with an unverified root cause. Keep that number solely as a warning against transferring constants across pipelines.

Measurement procedure (run once per pipeline after rendering):

```bash
ffmpeg -i out/promo.mp4 -vn -acodec pcm_s16le /tmp/render-audio.wav
```

Run normalized cross-correlation (such as `numpy` `np.correlate`) between `2–3` sharp original SFX files and the extracted render audio. Subtract the designed frame numbers from measured peak positions to get the offset. Confirm consistent residuals across all probes because testing one point can confuse render lag with asset peak lag.

**Offset 2: Internal peak lag of each audio asset (measure per file).**
Many assets place their energy peak away from file start due to swells or pre-roll silence. Aligning by file start delays the audible hit. Measured examples: `brush-write` `2f`, `paper-slide` `10f`, and `ink-char` `24f`. Locate peak position from the audio energy envelope and record it with `max_volume` on import (see §4.1 and `music-beat-sync.md` §4).

Render implementation: Keep the §4.1 `{ from, src, volume }` SFX table schema intact, and compute all three terms inside `from` rather than editing raw table frames:

```tsx
// Measured on this pipeline: Remotion 4.x + AAC 48kHz mp4, 2026-08-23, dual-probe cross-correlation
const OUTPUT_AUDIO_OFFSET_F = 1.28;
const PEAK_F: Record<string, number> = { 'impact-deep-whoosh.mp3': 2 /* measured per file */ };
const sfxFrom = (targetPeakF: number, src: string) =>
  Math.max(0, Math.round(targetPeakF - (PEAK_F[src] ?? 0) - OUTPUT_AUDIO_OFFSET_F));
// Table entry: { from: sfxFrom(SHOTS.outro.from + 35, 'impact-deep-whoosh.mp3'), src: …, volume: 0.55 }
```

Note two boundary conditions:
- **Do not add offset to `durationInFrames`**: Shifting the start window earlier moves both start and end correctly. Extending `durationInFrames` on trimmed clips plays extra unwanted audio past the intended cutoff.
- `Math.max(0, …)` clamps negative frames to zero, preventing full compensation inside the first `~2f` of the video. Log any clamped residual in the acceptance table, and avoid placing sharp accents in the first `2` frames.

Apply the same method to BGM in a different constant: leave `SOURCE_BEAT0` untouched as the source audit truth, and place output lag inside the render constant used by `beatT` (see `music-beat-sync.md` §5b). Both tracks use the same cross-correlation measurement method.

Acceptance check: Re-render after applying compensation and repeat cross-correlation across `2–3` probes. Residuals `≤0.5f` pass.
