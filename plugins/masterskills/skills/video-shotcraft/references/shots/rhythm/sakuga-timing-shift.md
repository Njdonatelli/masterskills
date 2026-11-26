---
name: sakuga-timing-shift
summary: An element steps in 3-frame flipbook intervals (10fps feel), then switches at peak frame to 1-frame motion.
use: Emphatic single-element entrance or KPI sprint contrasting tactile hand-animated steps with rapid continuous acceleration.
duration: 150f (5s)
energy: Medium-high
tags: ui-entrance
---

## Intent
Whereas `speed-ramp-freeze` alters speed and `hit-counter` pauses frames locally, this card changes effective frame rate directly. Drive position via `q = floor(f/3)*3` so the card steps every `3` frames (`10fps` feel). Then switch to raw `f` at the climax frame for `30fps` speed. Contrasting shooting on `3s` against `1s` creates the visual hook.

## Motion Core
- Stepped phase (`0-47f`): drive `X 140->1180` across `16` drawings (`approx. 69px/step`) via `q = Math.floor(f/3)*3`. Lock per-step poses on `q`: `sin(q)` tilt `+/-5 deg`, squash/stretch (`0.97/1.035`), and hop (`-18/-2px`).
- Climax switch (`f48`): flash `2f` `impact` frames (inverted ink stage, focused speed lines). Then switch to `f` (`Easing.out(poly(4))`) to dash left, overshoot `40px`, rebound `6f`, and squash (`0.92/1.07`).
- Drive horizontal velocity stretch (`scaleX approx. 1.3`, `scaleY 0.9`) from positional frame delta during the dash. Render `9` tapered ink speed lines behind the card scaled by velocity, unmounting immediately once speed drops.
- Sync three readouts on switch. Corner badge flips `"ON 3s"` to `"ON 1s"` (`3-koma-uchi` to `1-koma-uchi` in `SakugaTimingShift.tsx`). It adds a `1.25x` pop and boiling underline (`4f` steps until `f108`). Bottom exposure sheet switches from every `3` cells numbered to every cell numbered.
- Visuals: animation paper (`peg holes`, light-blue `field guide`) holding a `video-shotcraft` cel card (`5px` stroke, hard cel shadow, `"30fps · every frame, crafted"`). Advance `2%` gently across the `f74+` hold.

## Parameters
| Parameter | Typical Value | Tuning Notes |
|---|---|---|
| Frame step | `floor(f/3)` (shooting on `3s`) | `/2` feels barely stepped. `/4` or higher looks like playback stutter. |
| Step distance | `approx. 69px` (`1040` total / `15` steps) | Steps under `30px` read as render frame drops instead of `3s` animation. |
| Pose variation | `sin(q)` `+/-5 deg` + alternating squash/stretch + hop | Pure translation steps without pose changes look like broken frame rate instead of cel animation. |
| Switch frame | `f48` (`3:2` stepped-to-dash ratio) | Switch on one exact frame. Blending ruins the timing shift. |
| Dash curve | `Easing.out(poly(4))` + `40px` overshoot + `6f` rebound | Maximize initial dash velocity to contrast against stepped motion. |
| Ending | Hold `70f` after settle (`2%` subtle push only), freeze underline boil at `f108` | Active line boil ruins the static closing hold (same rule as removing `feTurbulence` masks). |

## Known Pitfalls
- Demo tuning used custom animation-paper and cel-card assets. Verify parameters with real assets on first production use.
- The two `impact` frames count toward fullscreen impact budget (Rule R4). Limit strictly to `2f` at the switch frame.
- Never stack with `speed-ramp-freeze` or `hit-counter` in one shot. Only one timing rule may govern a shot.
- Keep step spacing at least `30px` per step, or stepped motion looks like accidental lag. Shorten duration if needed to preserve big steps.
- Show visual or audio switch cues (`ON 3s -> ON 1s` badge, exposure sheet, or beat hit per `sound-design.md` §4.5). Without cues, viewers miss the timing shift.

## Reference Implementation
`demos/rhythm/sakuga-timing-shift/SakugaTimingShift.tsx`
