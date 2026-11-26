---
name: terminal-3d
summary: Three terminal windows float in 3D space while the camera flies between them with a sine pull-back, typing commands and printing lines at each stop
use: CLI and developer workflow demos turning a three-step command sequence into a three-stop spatial journey
duration: ~8.2s (246f@30fps: three ~2–3s stops + two 30f flights)
energy: Medium (flight adds motion and typing sets pace, finishing on one lit ● READY cue)
---

## Intent
Terminal output normally looks like flat vertical scrolling, which slows visual pacing.
This card turns each command into a physical window in 3D space so the camera visits each stop like touring a server room.
Widening the camera mid-flight shows all three windows together and reveals the entire workflow.

## Core Motion
- Three windows store world poses (`x/y/z/ry`), while the camera runs the **inverse chain** `translateZ(-pull) rotateX(tilt) rotateY(view−ry) translate3d(-x,-y,-z)`.
  Each stop keeps an `8–10°` side angle (`VIEW` table) so landed windows show 3D volume and stay sharp.
- Lay out windows at true screen pixels (`1180×620`, `52px` commands, `38px` mono output) for `1:1` detail without transform upscaling (Q2).
- Two `30f` flights (`swift` curve) add a `sin(π·u^0.85)×1250px` widen arc peaking near `0.6x` so all three windows appear together.
  Apply horizontal directional blur only during flight.
- Depth of field maps stop distance to `blur 0–3px`, `brightness 0.62–1`, and `opacity 0.72–1`, cutting blur `45%` during widen arcs.
- An SVG floor grid renders line-by-line from `project()` without stroke shimmer, paired with backlight, floor glow, and a `560px` step number.
- Commands type at `0.75–1.65f` per char with seeded jitter (`+0.6f` after spaces) and a solid block cursor (`8f` blink only when idle).
- After a `2f` pause, output lines print fast (`6f snappy`, `10px` left shift, `4f` stagger), spinning a `6f` braille spinner into `✓`.
- `TYPE_AT [8, 94, 184]` types only after arrival so flight never splits focus, and only Window 3's `● READY` glows (Q4).

## Parameter Table
| Parameter | Typical Value | Tuning Notes |
|------|--------|----------|
| Widen arc | `sin(π·u^0.85)×1250px` | Removing the arc flattens flight into a slide. Values under `800` hide Window 3 mid-flight. |
| Flight / Hold | `30f` flight, `~60–90f` hold per stop | Reserve enough hold time for `~20f` typing, `~20f` printing, and `>=14f` reading. |
| Side angle | `8–10°` (`VIEW` table) | `0°` looks like flat screenshots. Angles over `18°` squash mono text (Q6). |
| Depth blur | `blur <=3px`, `×(1−0.45)` during widen | Heavy blur turns wide mid-flight frames muddy and hides spatial layout. |
| Typing rhythm | `0.75–1.65f/char` + `0.6f` space pause | Even speed looks robotic, while past `2.5f/char` drags pacing. |
| Output print | `6f snappy`, `4f` line stagger | Terminal text prints fast. Slow slides (`>12f`) feel like slide decks. |
| Window layout | `~1500px` X spacing, `z -220..+260`, `ry ±14–28°` | Varied depth and yaw build 3D scatter. Straight rows mimic flat carousels. |

## Known Pitfalls
- Keep **window transform, world transform, and `project()`** identical. Edit only `POSES` or `VIEW` for tweaks, or update all three together.
- The demo uses sample `video-shotcraft` commands (`shotcraft init / render / export`). Keep real project commands short with `3–5` output lines.
- Modulo cursor blinking (`8f` half-period) survives duration edits. Keep solid cursor while typing and blinking cursor while idle.
- Window 3 prints `READY` near `220f`, so leave `>=24f` hold afterward for a clean stop.
- Never reserve untyped characters with `opacity: 0` spans because they push the block cursor away from typed text.
- Enable the full-screen `SpeedBlur` SVG filter only when flight speed is positive so static holds pay zero filter cost.

## Reference Code
demos/camera/terminal-3d/
(Terminal3D.tsx)
