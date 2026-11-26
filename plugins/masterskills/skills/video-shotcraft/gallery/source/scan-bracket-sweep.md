---
name: scan-bracket-sweep
summary: A document pops to center, corner brackets clamp onto it, and a trailing scan beam sweeps five passes over the static page
use: Parsing or check progress shots, document scan features, and mid-pipeline upload-to-scan scenes
duration: ~5.0s (150f@30fps)
energy: Medium-low (calm mechanical rhythm driven by repeated sweep breathing)
---

## Intent
Show viewers that a machine reads a document line by line.
Corner brackets lock the target first to mark the active page, then a light beam sweeps five passes across it.
Keep the **document completely still** after settling, because any sheet motion blurs scanning with loading.

## Core Motion
- Document scales `0.86→1` over `seg(0→0.11, outCubic)` while `dp*3` opacity peaks early so it appears solid before lock.
- Four `34px` L brackets stagger `i*0.022` (`0.055` span each), moving `8px` inward via `overshoot` (`~8%` past rest).
- Scan window `t 0.17→0.95` splits linearly into `5` passes, each using `inOutSine` with a `12%` end pause (`local=(raw-pi)/0.88`).
- The beam pairs a `1.2px` indigo core, `10px` glow, and up to `82px` `SCAN .2→0` `multiply` trail shrinking to zero at turns.
- Rows beneath the beam brighten softly (`9%` `SCAN` tint with Gaussian decay) while the document stays motionless.
- Clip the beam stack inside `overflow:hidden` matching the `10px` corners, ramping opacity `0.16→0.20` and `0.93→0.99`.

## Parameter Table
| Parameter | Typical Value | Tuning Notes |
|------|--------|----------|
| Doc entry | `scale 0.86→1`, `t 0→0.11 outCubic` | Values below `0.8` feel like distant flight instead of a clean UI pop. |
| Corner brackets | `34px` arms, `1.6px` round stroke, `-7px` inset, `0.022` stagger / `0.055` span | Zero stagger looks like a static border. `0.022` reads clearly as sequential drops. |
| Pass count | `PASSES=5` across `t 0.17→0.95` linear | Three passes feel too brief, while seven passes inside `5s` rush every sweep. |
| Per-pass curve | `inOutSine` + `12%` pause at each turn | Removing the turn pause turns reading into continuous swinging. |
| Scan beam | `1.2px` core + glow + `<=82px` `SCAN .2→0` (`multiply`) trail | Lines thicker than `4px` read as mask edges, and dark gray trails look dirty. |
| Trail flip | Downward `top:-tail` / upward `top:0` + flipped gradient + speed-scaled `tail` | Flipping only one puts the trail ahead of the beam. Fixed lengths jump on turns. |
| Clip layer | `overflow:hidden` matching `10px` doc corners | Letting light spill outside turns document scanning into screen wiping. |

## Known Pitfalls
- Clip the scan beam strictly inside the document box and rounded corners so the scan applies only to that sheet.
- Update both trail `top` offset and gradient direction on every reversal. Missing either puts the trail ahead of the beam.
- Re-scale the `34px` bracket arms and `-7px` inset for real screenshots so arms stay under `1/4` of the short side.
- Edit only two theme tokens to re-skin: `INK` (brackets and text) and `SCAN` (core, glow, trail, and row tint).

## Reference Code
demos/effects/scan-bracket-sweep/
(ScanBracketSweep.tsx)
