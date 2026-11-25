# music-beat-sync — Beat Analysis and Sync Method for BGM

For videos with strong-beat BGM, **align every transition and key animation to a beat**. This guide defines the reproducible workflow from receiving a track to keeping final cut errors within `≤3` frames. In production tests, a `70s`, `18`-shot, `131.97` BPM promo video kept all cut errors `≤2.2f` (the perception threshold is `~3f`).

## Contents

- When to Enable
- Beat Grid Measurement
- Drum Classification and Energy Structure
- Grid Verification and Artifacts
- Timeline Authoring by Beat Number
- Post-Render Verification
- Tool Notes

## 0. When to Enable

In Phase 0, check whether the user selected a music track.
- Selected: Follow this guide. Analyze the rhythm first, then anchor each storyboard cut and animation to a beat number.
- Not selected: Defer BGM selection to Phase 6 (see `pipeline.md`). Time the motion timeline to content pacing instead of forcing beat sync.

**Hard rule: music first.** Do not design the storyboard until the beat grid passes verification. When durations mismatch, adjust timing parameters rather than deleting user copy. Record all timestamps as floating-point seconds throughout analysis. **Convert timestamps to frames only at the final step before entering Remotion.** Rounding early compounds errors across the pipeline.

## 1. Beat Grid Measurement (Do Not Trust the `beat_track` Tempo Scalar)

Run this one-off script with `uv run --with librosa --with scipy --python 3.11`:

```python
import numpy as np, librosa

y, sr = librosa.load("bgm.mp3", sr=None, mono=True)
tempo, beats = librosa.beat.beat_track(y=y, sr=sr, tightness=400, units="time")

# Critical step: fit a least-squares uniform grid to beats for true BPM and phase.
# The beat_track tempo scalar can drift by 2%+ (measured 129.2 vs true 131.97),
# while its beat timestamp sequence stays accurate. Fit line t_i = t0 + i*T:
i = np.arange(len(beats))
A = np.vstack([i, np.ones_like(i)]).T
(T, t0), *_ = np.linalg.lstsq(A, beats, rcond=None)
bpm = 60.0 / T
residual = beats - (t0 + i * T)
print(f"BPM={bpm:.2f}  t0={t0:.4f}s  T={T:.5f}s  residual±{np.abs(residual).max()*1000:.0f}ms")
```

Acceptance standard: A residual `≤ ±15ms` (within half a frame) confirms programmed drums and a reliable grid. Large residuals indicate tempo changes and require piecewise fitting.

**Check half-time and double-time ambiguity**: Beat detectors often jump between `2x` and `0.5x` (for example, reporting `70` BPM as `140`). Judge by the drum data in the next section rather than by ear. Under a valid grid, kicks land mostly on integer beats. If half the kicks land on integer beats and half land on half-beats, the grid is likely twice too fast. Compute §3 scores for `0.5x`, `1x`, and `2x` candidates. Select the candidate with the highest coverage.

**Separate the drum stem for dense mixes**: Heavy vocals or bass bury drum attacks and cause `beat_track` and `onset` to drift. Light method: extract percussive components with `librosa.effects.hpss`. Heavy method: isolate the full drum track with `Demucs` (see §6). Run all subsequent drum detection on the drum stem, never on the full mix.

## 2. Drum Classification and Energy Structure (What Anchors to Which Beat)

### 2a. Three-Class Transient Detection

Different drum parts drive different animations. Measure each frequency band separately on the drum stem or `hpss` percussive signal:

| Category | Frequency Band | Driven Animation |
|---|---|---|
| kick | `40–160 Hz` | Impact / slam / rapid shrink (frame hit) |
| snare | `150–500 Hz` body + `1–3 kHz` attack (both required) | Swap / flash cut / layout switch (change subject) |
| hihat | `6–14 kHz` | Micro-motion density (dense hi-hats permit dense micro-motion, sparse hi-hats require restraint) |

```python
from scipy.signal import butter, sosfilt
def band_env(y, sr, lo, hi):
    sos = butter(4, [lo, hi], btype="band", fs=sr, output="sos")
    env = librosa.onset.onset_strength(y=sosfilt(sos, y), sr=sr)
    return env, librosa.times_like(env, sr=sr)

kick_env, times = band_env(y, sr, 40, 160)
# List env energy at each integer beat and sort to find strongest hits:
for n in range(int((times[-1]-t0)/T)):
    t = t0 + n*T
    e = kick_env[np.argmin(np.abs(times - t))]
    # Record (beat n, energy e) and select top entries as slam candidates
```

Store hits as a `{t seconds, s strength, k category}` list for storyboard lookup.

**Treat the hit list as a candidate pool, not a trigger.** Never match every detected kick with a frame impact. Strong drum tracks (such as tech-house) place a kick on almost every beat. Triggering an impact on every beat creates rhythmic camera shake (reported by users; see `aesthetic-rules.md` `R4`). Use `kick` to impact mapping only to select the strongest §2b hits (`2–3` spots across the video). Use remaining kicks only as **timing** cues for cuts and element animations, not frame-wide motion amplitude.

### 2b. RMS Energy Curve and Structure Table

Extract the full-track energy curve with `librosa.feature.rms` and combine it with drum density to locate section boundaries.
Deliver two outputs to the design spec:

- **Music structure table**: Record which beat full energy starts and which beats hold breakdowns or quiet gaps. Match the storyboard energy curve to this table. Place brand pause holds inside breakdowns. Layer parallel animations during high-energy sections, and reduce low-energy sections to `1–2` layers.
- **Strongest hit beat list**: Anchor the video's `2–3` largest slams (opening statement, climax, ending) strictly to these beats.

**Common mistake (verified in production)**: Anchoring the largest slam to `b52.5` (between beats) while the strongest kick hit integer beat `b52` caused a `+5.75f` post-render error. Strong-beat accents almost always sit on integer beats. Never place half-beat anchors by ear without `env` data support.

## 3. Grid Verification and Artifacts (Verify Before Storyboarding)

Align each candidate grid (`0.5x`, `1x`, `2x`) to nearest real drum transients and compute four metrics:

| Metric | Meaning | Threshold |
|---|---|---|
| match | Fraction of grid beats hitting a real transient | `≥98%` |
| mean_abs_ms | Mean absolute alignment error | `<10ms` |
| drift | Linear regression slope of residuals over time | `<5ms` total |
| first beat validity | Whether grid beat 0 lands on a real musical attack | Required |

Select the winning grid by score. Save **all candidates and the selection rationale** in analysis artifacts. When uncertain, render a synthesized click track per candidate over the original audio to listen. Always decide by metrics rather than by ear.

Archive analysis outputs with the project as the audit trail for every cut:

```text
analysis/
  beat_data.json    # bpm, t0, T, beats[], hits[{t,s,k}], rms[], sections[]
  grid_drift.json   # match, error, drift per candidate grid and winning reason
  click_*.wav       # candidate click tracks (optional, for listening review)
```

Store timestamps in `beat_data.json` as floating-point seconds without pre-rounding. Downstream code depends only on the `bpm`, `beats`, `hits`, `rms`, and `sections` fields.

## 4. Author the Timeline by Beat Number, Not Frame Number

Define grid constants in the Remotion project. Express every shot boundary and animation keyframe using `beatF()`:

```ts
export const FPS = 30;
export const SOURCE_BEAT0 = 0.2244;       // Source audio t0 in seconds, matching beat_data.json
export const BEAT_INT = 0.45465;          // T in seconds
export const OUTPUT_AUDIO_OFFSET_SEC = 0; // Measured render output audio lag (§5b)
export const beatT = (n: number) =>
  SOURCE_BEAT0 + OUTPUT_AUDIO_OFFSET_SEC + n * BEAT_INT;        // beat -> seconds
export const beatF = (n: number) => Math.round(beatT(n) * FPS); // beat -> frame

export const SHOTS = {
  s0_open:  { from: 0,        to: beatF(8) },
  s1_slam:  { from: beatF(8), to: beatF(16) },
  // Every shot boundary uses beatF(integer beat); internal shot motion uses localBeat:
};
export const localBeat = (shot: {from: number}, n: number) => beatF(n) - shot.from;
```

Benefits: Changing tracks or sections shifts the whole video by editing two constants. The SFX frame table also uses `beatF(n)` so audio and visuals share one source of truth. Separate source analysis from render offsets. Never edit `SOURCE_BEAT0`, and place output lag solely in `OUTPUT_AUDIO_OFFSET_SEC`.

**Anchor binding rules** (grid vs. real transients):

- Dense regular cuts (every beat or every two beats): Use `beatF(n)` from the winning grid.
- Sparse accents and isolated holds: **Anchor to real transients**, not grid interpolation points. Minor grid drift becomes visible on isolated accents.
- Ending hold: Anchor to the last real transient confirmed by `RMS` silence so the cut misses the reverb tail.
- Video clips and SFX: Align by **internal peak**, not file start: `asset start = target beat time − (peak time − trim offset)`. Locate peaks using audio energy envelopes or FFmpeg frame differences.

Design rules:
- Size shot durations in beats (`4` or `8` beats per shot). Accelerated passages can step by half-beats or quarter-beats (such as `CUT_BEATS = [48, 49.5, 50.5, 51, 51.25]`).
- Map step-by-step shots (sequential checklist rows, mosaic tiles) directly to beat numbers.
- Restrain SFX when BGM drums are dense. Anchor only unique visual actions, place `2–3` major slams, and yield other beats to BGM drums.
- **Enforce a hard cap on full-frame impacts** (full-frame scale pumps, camera shake, flash frames, or negative frames acting on the whole frame or camera layer). Limit them to `≤3` instances per video, match the §2b strongest hit list, and space adjacent instances by `≥16` beats. Limit beat-pump bursts to `≤4` beats per burst and `≤1` burst per video, followed by full hold time (card parameter tables define minimums). Count **one technique use** as one slot (`1` card application `=` `1` slot). Cards with multiple internal flashes (rapid flash or multi-cut sequences) count as one slot rather than per frame. Card parameter tables and per-video limits still govern their internal structure.
- **Apply beat animations to hero element layers by default** (cards, titles, numbers). Keep the full frame and camera layer still on regular beats. "One action per beat" means content progression (checklist items, mosaic cells), not frame amplitude pulses.
- Drive continuous structural motion (morphs, camera moves, pose changes) with continuous frame functions. Trigger impact events (appearances, swaps, flashes, shrink hits) on their exact target frame. Simultaneous multi-layer hits form accents. Any `1–2` frame offset must be intentional design, never rounding drift.

## 5. Post-Render Verification (Mandatory Closed Loop)

### 5a. Report Both Errors Separately

- **Audio ground-truth error**: Distance in seconds between designed cut times and real transients. This metric tests the analysis pipeline. Thresholds: mean `<5ms`, all within `±33ms`, and `90%` within `±15ms`.
- **Visual quantization error**: Rounding error created when `beatF()` snaps seconds to the nearest renderable frame. This metric tests whether FPS is high enough. Record this error for each anchor.

Frame rate sets the maximum rounding error: `±16.7ms` at `30fps`, `±8.3ms` at `60fps`, and `±4.2ms` at `120fps`. **Never claim `<5ms` visual precision for `30fps` exports.** If quantization error exceeds tolerance, increase the frame rate instead of modifying audio analysis.

### 5b. Extract and Verify Rendered Audio

```bash
ffmpeg -i out/promo.mp4 -vn -acodec pcm_s16le /tmp/render-audio.wav
```

Run step 1 grid fitting on the extracted audio instead of the source track so encoding and alignment offsets are tested together. Compare **designed cut frame numbers against nearest measured beat frames** and output an error table:

| Judgment | Error |
|---|---|
| Pass | `≤3f` (perception threshold) |
| Ideal | `≤1.5f` |
| Must fix | Any cut `>3f` |

Return to step 4 to adjust beat numbers or frame offsets for failing anchors. Re-render and re-test until every row passes.

**Investigate systematic directional bias before editing individual anchors.** If every cut lags by the same `+N` frames in one direction, the cause is almost always output-chain audio lag (such as AAC encoder priming, typically `≈1.28f` at `48kHz`, see `sound-design.md` §4.6) rather than faulty beat analysis. Diagnose by running normalized cross-correlation between the original BGM file and the rendered audio. **Store output offset in a dedicated constant instead of writing it into source analysis values.** Keep `t0` in `beat_data.json` as the pure audit baseline. Mixing render offsets into `t0` causes double compensation when changing codecs or re-analyzing tracks. Separate them in code:

```ts
export const SOURCE_BEAT0 = 0.2244;          // Source t0 matching beat_data.json (never add render offset)
export const OUTPUT_AUDIO_OFFSET_SEC = 0.0427; // Measured output audio lag per pipeline (sound-design.md §4.6)
export const beatT = (n: number) => SOURCE_BEAT0 + OUTPUT_AUDIO_OFFSET_SEC + n * BEAT_INT;
```

All cuts align together through `beatT`. **Never edit beat numbers per anchor to compensate for render lag.** Share the same constant for SFX compensation as defined in `sound-design.md` §4.6. A `2–3` frame error causes more harm than slight mistiming. Viewers fail to hear drum alignment and read intentional beat motion as random jitter.

## 6. Tool Notes

- Librosa outside system Python: `uv run --with librosa --with scipy --python 3.11 script.py`.
- When vocals or dense mixes make `beat_track` drift: extract percussive audio with `librosa.effects.hpss` first. If still noisy, isolate drums with Demucs (`uvx --from demucs demucs --two-stems=drums -n htdemucs bgm.mp3 -o analysis/`), then run §1 and §2 on `drums.wav`.
- Cross-check uncertain BPM values: use `madmom` RNN+DBN and `Essentia` `RhythmExtractor2013` as second and third checks. When results disagree, vote by §3 transient coverage rather than guessing.
- Tempo-changing tracks (DJ transitions, `accelerando`): confirm tempo shift points first with a local `librosa` tempogram (~`5s` window), then fit each energy section with its own `t0` and `T`.
