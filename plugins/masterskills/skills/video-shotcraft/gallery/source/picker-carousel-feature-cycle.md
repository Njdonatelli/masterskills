---
name: picker-carousel-feature-cycle
summary: Vertical mobile picker holds a center pill fixed while rows brake via outQuint into stops with distance-based opacity, size, and gray falloff
use: Feature-by-feature list showcases, "pick one" UI demos, and mobile wheel picker controls
duration: ~3.6s (108f@30fps)
energy: Medium (five evenly paced beats locking on every snap)
---

## Intent
Show physical choice by holding the focus pill fixed while list rows scroll through and brake into place.
Each row must **pause completely for several frames** after snapping, because constant rolling feels like a loading wheel.
Three synced falloffs (opacity, font size, and gray tint by distance from center) lock eyes onto the middle row.

## Core Motion
- Viewport `300×170px` (`5` rows × `rowH 34`), with the white focus pill fixed at row 3 (`top: rowH*2`, `1px #E3E3E6`, soft shadow).
- Split `t 0.05→0.95` evenly into `STEPS=5` (`~0.65s` each: `~0.42s` slide + `~0.23s` stop) via `outQuint(min(1, local/(1−HOLD)))` (`HOLD=5/14`).
- Scroll the entire list via `translateY(rowH*2 − pos*rowH)` while keeping the focus pill completely motionless.
- Apply distance falloff (`d = |i − pos|`): `opacity 1→0.55` (`d<=1`) and `0.55→0.18` (`1<d<=2`), `fontSize 17→14px` (`d/2`), and tint `INK / MID / #B9B9BE`.
- Scale row icon opacity via `max(0, 1 − d*1.6)` so icons appear only inside the centered active row.
- Trigger subtle pill breathing `scaleY 1 + sin(min(1, land/0.6)·π)*0.06` solely inside the `HOLD` rest window.
- Apply `mask-image` alpha fade across the top and bottom `26%` edges so entering and exiting rows vanish smoothly.

## Parameter Table
| Parameter | Typical Value | Tuning Notes |
|------|--------|----------|
| Row height / count | `rowH 34px × 5` rows, focus on row 3 | Always use an odd number of visible rows so the focus row centers cleanly. |
| Step count | `STEPS=5` linearly across `t 0.05→0.95` | Five beats fit `3.6s` cleanly. Seven beats compress each step to `0.46s` and rush reading. |
| Hold window | `HOLD = 5/14` (`~0.357`, `~0.23s` stop per step) | **Core rule**: dropping `HOLD` to zero destroys the magnetic snap feel. |
| Snap easing | `outQuint` applied to `local/(1−HOLD)` | Strong `outQuint` braking feels magnetic, whereas `outCubic` feels soft. |
| Opacity curve | `1 → 0.55` (`d<=1`) `→ 0.18` (`d<=2`) | Keeping neighbors at `0.55` shows context above and below. `0.3` isolates too starkly. |
| Font size scale | `17→14px` via `min(1, d/2)` | Subtle size shift adds depth beyond plain opacity fading. |
| Icon fade | `max(0, 1 − d·1.6)` | Restricting icons to the focus slot highlights the active row. |
| Pill breath | `scaleY 1→1.06→1` within `0.6·HOLD` | Values above `0.06` make the pill itself look restless instead of fixed. |

## Known Pitfalls
- Keep the focus pill strictly free of `translateY` motion, and keep `scaleY` centered so the fixed-slot effect holds.
- Hardcode `rowH` to a fixed pixel height instead of `auto` so live `fontSize` falloff never causes layout jitter.
- Mask edges with alpha `mask-image` instead of solid color blocks, which show seams over gradients or glowing orbs.
- Anchor the `24×24` dark app icon (`video-shotcraft` white mark) via `margin:-12px 0 0 -186px`. Update `-186px` if viewport width changes.
- Demo `ITEMS` list `7` `video-shotcraft` feature names (`"Shot recipe cards"`, etc.). Shrink font size instead of wrapping lines past `300px`.

## Reference Code
demos/interaction/picker-carousel-feature-cycle/
(PickerCarouselFeatureCycle.tsx)
