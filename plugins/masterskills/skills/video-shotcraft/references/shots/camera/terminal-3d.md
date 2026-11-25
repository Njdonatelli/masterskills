---
name: terminal-3d
summary: Three terminal windows float in 3D space while the camera flies between them with a sine pull-back, typing commands and printing lines at each stop
use: CLI and developer workflow demos that turn a three-step command flow into a three-stop spatial journey
duration: ~8.2s (246f@30fps: three stops of ~2–3s hold + two 30f flights)
energy: Medium (flight adds motion and typing sets pace, finishing on a single lit ● READY cue)
---

## Intent
Terminal output normally looks like flat vertical scrolling, which fights visual pacing.
This card turns each command into a physical window in 3D space so the camera visits each stop like walking through a machine room.
Widening the camera mid-flight reveals all three windows at once and shows the whole workflow at a glance.

## Core Motion
- Three windows store world poses (`x/y/z/ry`), and the camera uses the **inverse chain** `translateZ(-pull) rotateX(tilt) rotateY(view−ry) translate3d(-x,-y,-z)`.
  Each stop holds an `8–10°` side angle (`VIEW` table) so landed windows keep 3D volume while staying crisp.
- Lay out windows at true screen pixels (`1180×620`, 52px commands, 38px monospace output) for 1:1 native sharpness at every stop without transform upscaling (Q2).
- Two `30f` flights (`swift` asymmetric curve) add a `sin(π·u^0.85)×1250px` widen arc peaking near `0.6x` scale so all three windows enter frame, with horizontal directional blur active only during flight.
- Depth of field maps distance from the active stop to `blur 0–3px`, `brightness 0.62–1`, and `opacity 0.72–1`, narrowing blur by `45%` during widen arcs so all three terminals stay recognizable.
- Spatial anchors: an SVG perspective grid renders line-by-line from the exact world `project()` formula without stroke shimmer, paired with a window backlight, floor accent glow, and a 560px outlined step number floating behind each window.
- Typing mechanics: commands type at `0.75–1.65f` per character with deterministic jitter (`+0.6f` after spaces) and a solid block cursor (`8f` half-period blink only when idle).
  After a `2f` enter pause, output lines print fast (`6f snappy` opacity plus `10px` left shift, `4f` stagger), spinning a `6f` braille spinner before settling on `✓`.
- `TYPE_AT [8, 94, 184]` starts typing only after arrival so flight never splits viewer focus, and only the third window's `● READY` line receives glow bloom (Q4).

## Parameter Table
| Parameter | Typical Value | Tuning Notes |
|------|--------|----------|
| Widen arc | `sin(π·u^0.85)×1250px` | Removing the arc flattens flight into a slide. Values under `800` hide the third window mid-flight. |
| Flight / Hold | `30f` flight, `~60–90f` hold per stop | Allow enough hold time for `~20f` typing, `~20f` output printing, and `>=14f` reading. |
| Side angle | `8–10°` (`VIEW` table) | `0°` looks like flat screenshots. Angles over `18°` squash monospace text (Q6). |
| Depth blur | `blur <=3px`, `×(1−0.45)` during widen | Heavy blur turns wide mid-flight views into mud and hides spatial layout. |
| Typing rhythm | `0.75–1.65f/char` + `0.6f` space pause | Uniform speed feels robotic, while over `2.5f/char` drags the pace. |
| Output print | `6f snappy`, `4f` line stagger | Terminal output prints fast. Slow slides (`>12f`) feel like slideshows. |
| Window layout | `~1500px` X spacing, `z -220..+260`, `ry ±14–28°` | Varied depth and yaw create 3D scatter. Aligning all windows straight ahead mimics a flat carousel. |

## Known Pitfalls
- Keep **window transform, world transform, and `project()`** mathematically identical. Edit only `POSES` or `VIEW` for layout tweaks, or update all three together so floor lines stay locked.
- The demo uses sample `video-shotcraft` commands (`shotcraft init / render / export`). Keep real project commands short with `3–5` output lines.
- Modulo cursor blinking (`8f` half-period) survives duration edits. Keep the contrast between solid cursor while typing and blinking cursor while idle.
- Window 3 prints `READY` near `220f`, so leave `>=24f` hold afterward for a clean final stop.
- Never reserve untyped characters with `opacity: 0` placeholders because they push the block cursor away from typed text.
- Apply the full-screen `SpeedBlur` SVG filter only when flight speed is above zero so static frames pay zero filter cost.

## Reference Code
demos/camera/terminal-3d/
(Terminal3D.tsx)
