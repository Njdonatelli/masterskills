---
name: depth-layer-moves
summary: Multiplane parallax dolly: three speed tiers slide sideways to build depth, and the hero card lifts when the rail settles
use: Horizontal tours across cards, lists, or full pages that need physical depth beyond flat screenshots
duration: 4–5.5s continuous (demo 165f)
energy: Medium (texture and depth focus)
---

## Intent
Panning a flat page feels like viewing a screenshot, whereas layered depth places the camera inside a physical space.
A multiplane parallax dolly adds real depth to horizontal moves, matching the Disney multiplane camera technique.

## Core Motion
- **Parallax rails (3 moving tiers + 0x text layer)** multiply one `drive` offset by per-tier speed factors.
  - Background full page (`0.35x`, scaled up, `blur 5px`, `saturate 0.7`, top-down tinted mist): recedes into ambient depth.
  - Midground real card deck (`0.7x`, sharp reading layer, zero blur, twin soft shadows on the surface): carries the main subject.
  - Foreground pills (`1.4x`, `blur 7px`, deep drop shadow, speed-linked horizontal blur): sweep past the lens.
- The demo (`MultiplaneReal`) uses a warm `sand` palette with five oversized terracotta and ink foreground pills taken from real card tags.
  A locked `0x` title overlay (video-shotcraft logo, wordmark eyebrow, and 120px `"Your page, in depth."`) stays static so the moving layers read clearly.
- The dolly targets a clear endpoint: calculate total `drive` backward so `card4` centers on screen along an asymmetric `bezier(0.45,0,0.18,1)` over 130f.
  After settling, the hero card lifts (`elevation 6→26`, `1.035x`, 8f after position lock) with a terracotta stroke and an `In focus` badge, while only two foreground pills remain along the bottom edge.
- Keep real page screenshots intact as one layer and place only cropped foreground badges on upper layers.
  Layers convey depth of field without tearing a page apart.

## Parameter Table
| Parameter | Typical Value | Tuning Notes |
|------|--------|----------|
| Layer speeds | `0.35 / 0.7 / 1.4` (plus `0x` text) | Keep at least 2× speed step between tiers and four tiers max to avoid clutter. |
| Depth cues | Foreground/background blur + color desaturation + air mist | Without blur and color falloff, layers read as floating stickers. |
| Stop target | Compute `drive` so hero centers at rest | Constant-speed panning without an endpoint looks like a screensaver. |

## Known Pitfalls
- Keep the midground reading layer sharp at high resolution with zero blur.
- Full-screen animated `filter: blur()` renders slowly (over 3× slower in tests). Apply blur only to small items inside a layer instead of full-screen wrappers.
- Combining 3D `PageCam` tilt with multiplane parallax remains untested. Render a still frame first before building a full tilted shot.
- Parameters come from placeholder tuning and are not final. Verify them with real assets on first live use.

## Reference Code
demos/camera/depth-layer-moves/
(MultiplaneReal.tsx)
