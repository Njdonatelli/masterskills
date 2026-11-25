---
name: steep-tilt-glide
summary: A tall upright page stands at a steep 60° side perspective and glides sideways across a fixed camera with speed ghosting, aerial landings, and dark-to-bright reveal
use: Wide multi-section UI tours on dark neon themes, pairing as the lateral glide counterpart to grazing flyover shots
duration: 4s (120f) single shot; lengthen for wider pages
energy: Medium-high (strong perspective and steady motion at an even pace)
tags: ui-entrance
---

## Intent
Stand the page up like an angled wall.
The camera stays fixed while a steep `60°` perspective brings the right edge close and sends the left edge toward a vanishing point.
The **object moves while the camera stays still**: `perspective`, `origin`, and `rotY` stay constant, and only local `translateX` glides sideways.
If the camera moves, the shot becomes a camera trick instead of a self-presenting interface.
User reviews tuned the angle through three passes (`-45°` -> `-53°` -> `-60°`).

## Core Motion
- Locked camera constants: `perspective 1100`, `origin 30% 58%`, `rotateY(-60°)` + `rotateZ(-2°)`, and `transformOrigin left top`.
- Page surface: an extra-wide panel (`6200×2400` content coordinates) glides along local X from `+60` to `-4100` using `bezier(0.3,0.12,0.72,0.9)`.
  The curve starts gently, runs near-linear across the middle, and keeps non-zero end slope so motion never stalls early.
- Speed ghosting: three fading trails project past positions (`f-1.6`, `f-3.2`, `f-4.8`) with opacity proportional to glide speed.
- Aerial landings: `FloatWrap` lifts elements `230–280px` with matching soft shadows and drops them in staggered waves along the glide.
- Brightness reveal: the panel starts dimmed (`0.7`), brightens to full over `~1.4s`, and clears a left-edge shadow gradient.

## Parameter Table
| Parameter | Typical Value | Tuning Notes |
|------|--------|----------|
| Tilt angle | `rotateY -60°` (user-locked value) | Reviews rejected `-45°` and `-53°` as too shallow. Angles steeper than `-70°` crush text readability. |
| Motion model | Locked camera, moving page | **Core rule**: moving the camera broke user intent. Keep the camera fixed and slide the page along its 3D plane. |
| Glide curve | Bezier with non-zero end slope | Mid-shot stalls failed v4 QA. Pure `linear` loses the soft opening breath. |
| Speed trails | Three trails (`f-1.6/-3.2/-4.8`), opacity tied to speed | Constant-opacity ghosts read as double-vision artifacts. |
| Page width | At least 3 screens wide | Narrow pages cross the frame in under 2 seconds and cut the shot short. |
| Aerial landings | Staggered drops + height-linked shadows | Follows the exact tour timing rules used in `graze-face-tour`. |

## Known Pitfalls
- Parameters come from placeholder tuning and are not final. Verify them with real assets on first live use.
- Keep tilt angles within `55–65°` when tuning for real layouts. Leaving that range turns this into a different shot type.
- Choose between this card (moving page, fixed camera) and `graze-face-tour` (moving camera, static page) per segment.
- Hand-coding ultra-wide mockups takes heavy effort. Use real stitched wide screenshots with the same glide logic in live projects.

## Reference Code
demos/camera/steep-tilt-glide/
(SteepTiltGlide.tsx)
Source clip: clickup-30.mp4
