---
name: tension-camera-moves
summary: Two emotional camera moves: bullet-time freezes time while orbiting the subject, and pull-back-isolation dims siblings outward to leave one card alone
use: Emotional beats for awe or finale closure. Complements large action moves with subtle motion and high emotional weight.
duration: 5–6s per style (150–170f); use at most two styles per film (once each)
energy: A High / B Low settle
---

## Intent
Unlike `space-camera-moves` showcase stunts, these two moves stay physically restrained and put all weight into mood.
Style A ("bullet-time-freeze-orbit") says "pause time and inspect this moment": growing elements and sparks freeze in mid-air while the camera orbits around them.
Style B ("pull-back-isolation") says "only this metric matters": the camera zooms away from a glowing hero card as siblings dim outward into darkness.
Pick the style during storyboarding based on what the viewer should feel in that beat.

## Two-Style Guide
| Style | Method | Use |
|----|------|------|
| A `bullet-time-freeze-orbit` | Freeze a growing chart and rising sparks in mid-air with trails intact, orbit the 3D scene `52°` around `rotateY` and back, then resume time. | Peak data or chart reveal worth pausing the clock |
| B `pull-back-isolation` | Zoom away from a glowing hero card as 8 sibling cards extinguish in staggered distance rings until only the hero remains lit in dark space. | Closing finale focused on one final takeaway or number |

## Parameter Table
| Parameter | Typical Value | Tuning Notes |
|------|--------|----------|
| A Dual clocks | Drive content via integrated speed clock `eff` (`8f smooth` brake -> `52f` freeze -> `8f` resume), and drive camera via real frame `f`. | **Core rule**: content must look completely frozen while the camera keeps moving. Hard stops kill the speed-ramp feel. |
| A Orbit rig | `perspective 1800`, `preserve-3d` stage (panel, 3D sparks, floor grid, dot wall): `rotateY 0→-52°` (`26f smooth`) -> `12f` peak drift -> `0°` (`22f swift`), plus `+6° rotateX` and `160px` closer. | Orbiting under `50°` barely reads as a side look, while over `70°` flattens the panel. Add floor and dot depth props so the orbit reads clearly. |
| A Frozen trails | Compute spark tail length and counter blur from the content clock speed. | Keep motion trails frozen during the pause so viewers see suspended motion instead of a static slide. |
| B Recede move | `scale 2.2→0.62` over `110f` (`Easing.out(cubic)`), anchored at hero center, laid out at `2.2×` CSS zoom. | The hero fills frame for the first `20f`, removing any need for an opening hold. Layout at `2.2×` keeps close-up text sharp (Q2). |
| B Sibling fade | Sort 8 siblings by `hypot` distance, starting `f30` every `8f` for `16f`: `opacity→0` (`EASE.out`), `brightness→0.3`, `blur 5px`, `scale 0.97`. Cross-fade stage from soft light to tinted dark over `60–110f`. | Extinguishing near-to-far reads as the world dimming outward. Random order looks like a render bug. |
| B Hero glow | Fade in two cool-white `box-shadow` layers over `60–100f` along with a top rim highlight. | The glow justifies why the hero stays lit as the backdrop goes dark. |
| End hold | Hold `>=30f` after moves end (`A` keeps subtle light breath; `B` holds full stop `110–150f`). | Follow R1. Style B closes the film, so allow `40f+` rest for an optional screen-space tagline. |

## Known Pitfalls
- Parameters come from placeholder tuning and are not final. Verify them with real assets on first live use.
- Never stack Style A with `speed-ramp-freeze` or `impact-feedback` on one shot because overlapping time remaps collide. Use Style A to freeze for a camera orbit, and use `speed-ramp-freeze` for screen callouts.
- Do not place `outro-group-photo-launch` right after Style B because isolating and gathering pull in opposite directions.

## Reference Code
demos/camera/tension-camera-moves/
(BulletTimeFreezeOrbit.tsx / PullBackIsolation.tsx)
