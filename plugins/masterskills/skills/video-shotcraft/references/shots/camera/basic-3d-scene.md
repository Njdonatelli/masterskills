---
name: basic-3d-scene
summary: impress.js spatial slides: cards sit at varied 3D positions, angles, and scales, and the camera flies to each inverse pose before widening to OVERVIEW
use: Spatial storytelling for concepts, roadmaps, or three-step methods. Replaces flat slides when each step needs a new camera angle.
duration: ~7.5s (225f@30fps, four stops, three flights of 28/32/32f, hold >=30f per stop)
energy: Medium (spatial surprise on each move, calm reading hold at each stop)
---

## Intent
Turn page flips into a journey through 3D idea space.
Each card holds both position and angle (step 2 rotates 38° left, and step 3 lies sideways at 90°).
When the camera aligns with a card, the viewer's world turns with it.
The spatial shift marks each new chapter.

## Core Motion
- Core rule: **camera = stepTransform.inverse()**.
  Each stop defines only its own card pose (`x/y/z/rx/ry/rz/s`).
  The camera applies `scale(1/s) rotateZ(-rz) rotateY(-ry) rotateX(-rx) translate3d(-x,-y,-z)` in reverse order.
- The demo uses a dark graphite stage (near-monochrome with champagne gold accents) and three video-shotcraft chapter cards (`Frame`, `Craft`, `Ship`) with a logo and wordmark on the top right.
  Cards use **native 1:1 layout** at 1240×700 so aligned text stays sharp at screen pixels: 156px title, 44px body, and a cropped 560px thin chapter digit.
- Four stops create distinct angles: STEP01 front-on at origin -> STEP02 `(1690,−260,−650)` with `ry−38°` -> STEP03 `(2590,830,−850)` with `rz90°` (sideways frame leveled by the camera) -> OVERVIEW `s=2.7` (camera at `1/2.7`).
  Compute OVERVIEW coordinates backward so the three cards sit top-right and leave the bottom-left clear for the end card.
- Chained flight curves run on frames 36–64, 96–128, and 158–190 with asymmetric in-out `bezier(0.62,0,0.16,1)`.
  During flight, the camera widens by 30% (`hop` via a `sin` envelope) to reveal nearby cards, with adaptive time-sampled motion blur (0.5f shutter, 1–8 subframes by camera speed).
- Hold stops stay alive: after landing, the camera creeps 1.5% closer and resets on the next departure curve.
  A gold progress line fills across the card bottom, and the title rises word-by-word from below the line 8f before landing, revealing once per card.
- Spatial depth cues use 70 true 3D dust particles at varied `z` depths for parallax.
  Distance from the active stop `d = |af − i|` sets `opacity 0.22–1` and `blur 0–7px`, then returns all cards to `0.85` at OVERVIEW.
- The OVERVIEW end card attaches to the overview pose at 2.7× layout scale so the `1/2.7` camera renders it 1:1.
  The eyebrow shows the video-shotcraft logo and wordmark, `"Craft the shot."` rises word-by-word in 150px serif, and the final hold creeps 1.5% closer.

## Parameter Table
| Parameter | Typical Value | Tuning Notes |
|------|--------|----------|
| Stop pose | At least one new transform axis per stop | Moving only `x/y` looks like flat slides. Use an `rz` rotated stop once per video as a landmark. |
| Flight time | 28–32f | Keep rotated flights at 28f or longer so viewers follow the world turn. |
| Hold time | >=30f | Increase hold time instead of cutting flight time when card copy grows long. |
| Hop widen | 30% | Zero hop flattens the move along the card face. Values above 50% make every move look like an overview. |
| OVERVIEW scale | s=2.7 | Higher values push the camera higher. Compose the overview poster first, then compute card world coordinates backward. |
| Focus falloff | opacity 0.22 floor + blur 7px peak | Keep the floor above 0.2 so out-of-focus cards stay visible and preserve spatial depth. |
| perspective | 2600px | Keep roughly a 3:1 ratio against max `|z|` (850). Increase `persp` when `z` grows deeper to prevent warp. |

## Known Pitfalls
- Keep the exact inverse rotation order (`Z→Y→X` reversing forward `X→Y→Z`). Wrong order hides on single-axis moves and breaks multi-axis stops.
- Edit only the `POSES` table to add or move stops. Both the card transform and camera formula consume `POSES`, so leave both transform strings unchanged.
- Text on the `rz90°` card lies sideways until the camera rotates upright. Keep copy short on that card so viewers read it fast after lock.
- The OVERVIEW end card enters tilted during the final flight. Delay its opacity until mid-flight and start word reveals 6f before landing.
- OVERVIEW ends the sequence with no return trip. Add a final `fly back` segment (lerp `cam` back to `POSES[0]`) if you need a loop.

## Reference Code
demos/camera/basic-3d-scene/
(Basic3DScene.tsx)
