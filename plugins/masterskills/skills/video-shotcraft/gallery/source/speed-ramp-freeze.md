---
name: speed-ramp-freeze
summary: Non-linear frame-number remapping freezes a flowing stream instantaneously for marker annotation before thawing ahead to recover elapsed time.
use: Stopping continuous card streams or pans to call attention to one key detail in tutorials or product reviews.
duration: 158f total for freeze-annotate (approx. 5.3s, including a >=45f frozen hold)
energy: Medium-high (speed contrast acts as the primary rhythmic beat)
---

## Intent
Constant-speed streams feel like slideshows (Rule R2), whereas non-stop fast motion hides details (Rule R3). Remap output frame indices non-linearly. Motion flows evenly, freezes instantaneously at slope `0` for annotation, and accelerates through thaw to catch up.

## Motion Core
- Drive underlying content evenly at `26px/source-frame` and remap output frames (`1` flow, `0` freeze, `smootherstep` thaw). Link directional blur (`Polish` `SpeedBlur`, omitted under `8px/f`) to remapped speed so frozen frames render raw. Never use `CameraMotionBlur`, which tints UI textures.
- Freeze instantaneously at slope `0` with zero ease-in. Show four pause cues: `3f` white flash, corner brackets, `LIVE->PAUSED` swap, and lifted card (`3-5%` scale) as neighbors dim. Draw an accent super-ellipse (`10f`, `1.08` turns), `6f` shaft, and `3f` arrowhead with `feTurbulence` jitter (`scale 6`). Add `68px` note, underline, and signature.
- Thaw (`22f` via `smootherstep` starting with `ease-in`) advances across one card width at average slope `>1` to recover freeze duration. Fade ink annotations out over `8f`, leaving one comment pin on the target card corner as it exits.
- Rasterize `600px` cards at `2x` resolution so any chosen frozen card downsamples sharply at center.

## Parameters
| Parameter | Typical Value | Tuning Notes |
|---|---|---|
| Freeze hold | At least `45f` | Shorter holds deny viewers reading time (Rule R3). |
| Thaw recovery | `smootherstep` `22f` across one card (`avg slope >1`) | Slow thaws drag pacing. Zero recovery makes the freeze feel like dead air. |
| Marker stroke | `10f` draw + `feTurbulence` jitter `scale 6` | Slow strokes look like loading spinners. Zero jitter looks sterile and mechanical. |
| Pause signals | `3f` flash + brackets + `PAUSED` badge | Without clear pause signals, viewers mistake freezes for playback hangs. |

## Known Pitfalls
- Pin SFX cues strictly to output frames instead of source frames, because motion runs on output timeline time. Add marker foley on freeze in production (Rule S4).
- Limit freeze-annotate shots to max 2 times per `30s` film for pacing restraint.
- Demo tuning used placeholder assets. Verify parameters with real captures on first production use.

## Reference Implementation
`demos/rhythm/speed-ramp-freeze/FreezeAnnotateReal.tsx`
