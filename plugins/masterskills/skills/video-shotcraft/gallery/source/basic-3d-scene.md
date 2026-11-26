---
name: basic-3d-scene
summary: impress.js spatial slides: cards sit at varied 3D poses, and the camera flies to each inverse pose before widening to OVERVIEW
use: Spatial storytelling for concepts, roadmaps, or three-step flows. Replaces flat slides when each step needs a new viewpoint.
duration: ~7.5s (225f@30fps, four stops, three flights of 28/32/32f, hold >=30f per stop)
energy: Medium (spatial surprise on each move, calm reading hold at each stop)
---

## Intent
Turn page flips into travel across 3D space.
Each card holds both position and angle (step 2 turns 38° left, and step 3 lies sideways at 90°).
When the camera aligns with a card, the viewer's world turns with it.
That spatial shift marks each new chapter.

## Core Motion
- Core rule: **camera = stepTransform.inverse()**.
  Each stop sets only its own card pose (`x/y/z/rx/ry/rz/s`).
  The camera applies `scale(1/s) rotateZ(-rz) rotateY(-ry) rotateX(-rx) translate3d(-x,-y,-z)` in reverse order.
- The demo uses a dark `graphite` stage (near-monochrome with champagne gold accents).
  Three `video-shotcraft` chapter cards (`Frame`, `Craft`, `Ship`) place a logo and wordmark at top right.
  Cards use **native 1:1 layout** at `1240×700` so aligned text stays sharp at screen pixels.
  Each card carries a `156px` title, `44px` note, and a cropped `560px` thin chapter number.
- Four stops build distinct views: `STEP01` front-on at origin, then `STEP02 (1690,−260,−650)` with `ry−38°`.
  Next comes `STEP03 (2590,830,−850)` with `rz90°`, then `OVERVIEW s=2.7` (`1/2.7` camera scale).
  Compute `OVERVIEW` coordinates backward so the three cards sit top-right and leave bottom-left clear for the end card.
- Chained flights span frames `36–64`, `96–128`, and `158–190` via asymmetric in-out `bezier(0.62,0,0.16,1)`.
  During flight, the camera widens `30%` (`hop` via `sin` envelope) to show nearby cards.
  Adaptive time-sampled blur (`0.5f` shutter, `1–8` subframes) scales with camera speed.
- Holds stay active: after landing, the camera creeps `1.5%` closer and resets along the next flight curve.
  A gold progress bar fills across the card bottom.
  The title rises word-by-word from below the bar `8f` before landing, revealing once per card.
- Seventy true 3D dust particles sit at varied `z` depths to create parallax.
  Distance `d = |af − i|` sets `opacity 0.22–1` and `blur 0–7px`.
  At `OVERVIEW`, all cards return to `0.85` opacity.
- The `OVERVIEW` end card scales `2.7×` so the `1/2.7` camera renders it `1:1`.
  The eyebrow shows the `video-shotcraft` logo and wordmark.
  `"Craft the shot."` rises word-by-word in `150px` serif, and the end hold creeps `1.5%` closer.

## Parameter Table
| Parameter | Typical Value | Tuning Notes |
|------|--------|----------|
| Stop pose | At least one new transform axis per stop | Moving only `x/y` looks like flat slides. Use one `rz` turn per video. |
| Flight time | `28–32f` | Keep rotated flights `>=28f` so viewers follow the turn. |
| Hold time | `>=30f` | Add hold time instead of cutting flight when copy grows long. |
| Hop widen | `30%` | Zero hop flattens travel. Over `50%` makes every move look wide. |
| OVERVIEW scale | `s=2.7` | Higher values raise camera altitude. Compose `OVERVIEW` first, then compute coordinates backward. |
| Focus falloff | `opacity 0.22` floor + `blur 7px` peak | Keep the floor above `0.2` so distant cards stay visible. |
| `perspective` | `2600px` | Keep a `3:1` ratio against max `|z|` (`850`). Raise `persp` when `z` deepens. |

## Known Pitfalls
- Keep exact inverse turn order (`Z→Y→X` reversing `X→Y→Z`). Wrong order breaks multi-axis stops.
- Edit only `POSES` to add or move stops. Leave both transform strings untouched.
- Sideways text on the `rz90°` card stays tilted until lock. Keep copy short on that card.
- The `OVERVIEW` end card tilts during the last flight. Delay its opacity past mid-flight and reveal words `6f` before landing.
- `OVERVIEW` ends the scene with no return trip. Add a final `fly back` lerp to `POSES[0]` for a loop.

## Reference Code
demos/camera/basic-3d-scene/
(Basic3DScene.tsx)
