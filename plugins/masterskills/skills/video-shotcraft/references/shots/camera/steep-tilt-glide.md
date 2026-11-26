---
name: steep-tilt-glide
summary: An upright page stands at a steep 60° side angle and glides sideways past a fixed camera with speed trails, aerial landings, and dark-to-bright reveal
use: Wide multi-section UI tours on dark neon themes, pairing as the lateral glide counterpart to grazing flyovers
duration: 4s (120f) single shot, lengthen for wider pages
energy: Medium-high (steep angle and steady motion at an even pace)
tags: ui-entrance
---

## Intent
Stand the page upright like a tilted wall.
The camera stays fixed while a steep `60°` angle brings the right edge close and sends the left edge toward a vanishing point.
The **object moves while the camera stays still**: `perspective`, `origin`, and `rotY` stay constant, and only local `translateX` glides sideways.
If the camera moves, the shot turns into a camera stunt instead of a self-moving interface.
User reviews tuned the angle across three passes (`-45°` -> `-53°` -> `-60°`).

## Core Motion
- Locked camera constants: `perspective 1100`, `origin 30% 58%`, `rotateY(-60°)` + `rotateZ(-2°)`, and `transformOrigin left top`.
- Page panel (`6200×2400` content pixels) glides along local X from `+60` to `-4100` via `bezier(0.3,0.12,0.72,0.9)`.
  The curve opens gently, glides steadily, and keeps non-zero end slope so motion never stalls early.
- Speed trails: three fading echoes project past positions (`f-1.6`, `f-3.2`, `f-4.8`) with opacity tied to glide speed.
- Aerial landings: `FloatWrap` lifts items `230–280px` with soft shadows and lands them in staggered waves along the glide.
- Light reveal: the panel starts dimmed (`0.7`), brightens to `1.0` over `~1.4s`, and clears a left-edge shadow gradient.

## Parameter Table
| Parameter | Typical Value | Tuning Notes |
|------|--------|----------|
| Tilt angle | `rotateY -60°` (user-locked value) | Reviews rejected `-45°` and `-53°` as too shallow. Angles steeper than `-70°` crush text. |
| Motion model | Fixed camera, moving page | **Core rule**: moving the camera broke review. Keep the camera fixed and slide the page in 3D space. |
| Glide curve | Bezier with non-zero end slope | Mid-shot stalls failed v4 QA. Pure `linear` cuts the gentle opening. |
| Speed trails | Three trails (`f-1.6/-3.2/-4.8`), opacity tied to speed | Fixed-opacity ghosts look like double-vision errors. |
| Page width | At least 3 screens wide | Narrow pages cross the viewport in under 2 seconds. |
| Aerial landings | Staggered drops + height-linked shadows | Follows the exact tour timing rules from `graze-face-tour`. |

## Known Pitfalls
- Parameters come from placeholder tuning and are not final. Verify them with real assets on first live use.
- Keep tilt angles within `55–65°` on live layouts. Leaving that range changes the shot's visual identity.
- Pick either this card (moving page, fixed camera) or `graze-face-tour` (moving camera, static page) per segment.
- Building extra-wide mockups by hand takes heavy effort. Use real stitched wide screenshots with the same glide math in live builds.

## Reference Code
demos/camera/steep-tilt-glide/
(SteepTiltGlide.tsx)
Source clip: clickup-30.mp4
