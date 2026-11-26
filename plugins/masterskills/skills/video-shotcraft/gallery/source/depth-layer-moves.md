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
  - Background full page (`0.35x`, scaled higher, `blur 5px`, `saturate 0.7`, top mist): recedes into ambient depth.
  - Midground card deck (`0.7x`, sharp reading layer, zero blur, twin soft shadows): carries the main subject.
  - Foreground pills (`1.4x`, `blur 7px`, deep drop shadow, speed-linked horizontal blur): sweep past the lens.
- The demo (`MultiplaneReal`) uses warm `sand` tones with five oversized terracotta and ink foreground pills from real card tags.
  A static `0x` title overlay (logo, wordmark eyebrow, and `120px` `"Your page, in depth."`) anchors the moving world.
- Compute total `drive` backward so `card4` centers on screen along asymmetric `bezier(0.45,0,0.18,1)` over `130f`.
  After lock, the hero lifts (`elevation 6→26`, `1.035x`, `8f` late) with a terracotta stroke and `In focus` badge.
  Only two foreground pills stay visible along the bottom edge at rest.
- Keep real page screenshots intact as one layer and place only cropped foreground badges on upper layers.
  Layers convey depth of field without tearing a page apart.

## Parameter Table
| Parameter | Typical Value | Tuning Notes |
|------|--------|----------|
| Layer speeds | `0.35 / 0.7 / 1.4` (plus `0x` text) | Keep at least `2×` speed step between tiers and four tiers max to avoid clutter. |
| Depth cues | Foreground/background blur + muted color + mist | Without blur and color falloff, layers read as floating stickers. |
| Stop target | Compute `drive` so hero centers at rest | Constant-speed panning without an endpoint looks like a screensaver. |

## Known Pitfalls
- Keep the midground reading layer sharp at high DPI with zero blur.
- Full-screen animated `filter: blur()` renders over `3×` slower in tests. Apply blur only to small inner items instead of full-screen wrappers.
- Combining 3D `PageCam` tilt with multiplane parallax remains untested. Render a still frame first before building a full tilted shot.
- Parameters come from placeholder tuning and are not final. Verify them with real assets on first live use.

## Reference Code
demos/camera/depth-layer-moves/
(MultiplaneReal.tsx)
