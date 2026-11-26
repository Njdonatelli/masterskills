---
name: tension-camera-moves
summary: Two emotional camera moves: bullet-time freezes time while orbiting the subject, and pull-back-isolation dims neighbors outward to leave one card lit
use: Emotional beats for awe or closing focus, balancing large stunt moves with subtle motion and strong mood
duration: 5–6s per style (150–170f), use at most two styles per film (once each)
energy: A High / B Low settle
---

## Intent
Unlike `space-camera-moves` stunts, these two moves stay physically restrained and put weight into mood.
Style A (`bullet-time-freeze-orbit`) pauses time so viewers inspect a climax: a growing chart and flying sparks freeze mid-air while the camera orbits.
Style B (`pull-back-isolation`) isolates one final metric: the camera widens from a glowing hero card as neighbor cards dim outward to black.
Choose between them during storyboarding based on what the viewer must feel in that beat.

## Two-Style Guide
| Style | Method | Use |
|----|------|------|
| A `bullet-time-freeze-orbit` | Freeze a growing chart and rising sparks with trails intact. Orbit `52°` around `rotateY` and return, then resume time. | Peak chart or data reveal worth pausing the clock |
| B `pull-back-isolation` | Widen from a glowing hero card. Dim 8 neighbor cards in outward distance rings until only the hero shines. | Closing finale focused on one final takeaway or metric |

## Parameter Table
| Parameter | Typical Value | Tuning Notes |
|------|--------|----------|
| A Dual clocks | Drive content via `eff` (`8f smooth` brake -> `52f` freeze -> `8f` resume), and drive camera via real frame `f` | **Core rule**: keep content completely still while the camera orbits. Hard stops ruin the speed-ramp feel. |
| A Orbit rig | `perspective 1800`, `preserve-3d` stage: `rotateY 0→-52°` (`26f smooth`), `12f` drift, `0°` (`22f swift`), `+6° rotateX`, `160px` push | Orbiting under `50°` hides side depth, while past `70°` flattens the panel. Add floor and dot depth props so orbit reads clearly. |
| A Frozen trails | Compute spark tail length and counter blur from the content clock speed | Freeze motion trails during the pause so viewers see a paused instant instead of static art. |
| B Widen move | `scale 2.2→0.62` over `110f` (`Easing.out(cubic)`), anchored at hero center, `2.2×` CSS zoom | Hero fills the first `20f`, needing no extra start hold. `2.2×` zoom keeps text sharp (Q2). |
| B Card dim | Sort 8 neighbors by `hypot` distance (`f30`, every `8f`, `16f` fade): `opacity→0`, `brightness→0.3`, `blur 5px`, `scale 0.97`. Darken stage `60–110f`. | Dimming near-to-far reads as light dying outward. Random order looks like a render bug. |
| B Hero glow | Raise two cool-white `box-shadow` layers over `60–100f` alongside a top rim highlight | The glow shows why the hero stays lit as the stage turns dark. |
| End hold | Hold `>=30f` after motion stops (`A` keeps soft glow breath, `B` holds full stop `110–150f`) | Follow R1. Style B closes the film, so leave `40f+` for a screen-space closing line. |

## Known Pitfalls
- Parameters come from placeholder tuning and are not final. Verify them with real assets on first live use.
- Never stack Style A with `speed-ramp-freeze` or `impact-feedback` on one shot because overlapping time remaps collide. Use Style A for a camera orbit, and use `speed-ramp-freeze` for screen callouts.
- Never place `outro-group-photo-launch` right after Style B because isolating and gathering conflict.

## Reference Code
demos/camera/tension-camera-moves/
(BulletTimeFreezeOrbit.tsx / PullBackIsolation.tsx)
