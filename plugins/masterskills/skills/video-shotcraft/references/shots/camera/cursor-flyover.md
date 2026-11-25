---
name: cursor-flyover
summary: After a wide overview, the camera visits four UI zones in sequence while an SVG cursor arrives ahead to point, click with a ripple, and trigger UI changes before returning to the overview
use: Guided tour of four features on a single-page product, using the cursor as a tour guide
duration: ~8.0s (240f@30fps: 22f overview, four 44f stops with 20f flight + 24f hold, 24f return, 18f final hold)
energy: Medium (even cruising pace punctuated by click ripples)
---

## Intent
Replace four separate feature cuts with one continuous camera path across four corners.
The cursor acts as the viewer's eyes: wherever it moves and clicks, the viewer follows.
Continuous camera travel also teaches how the four modules relate spatially on the page.

## Core Motion
- The demo uses a light `porcelain` look (cool white and cobalt blue) with the video-shotcraft workbench overview (top-bar logo and wordmark) laid out 1:1 on a 2400×1500 world canvas.
  Overview zoom `s=0.66` shows the full page, and close-up `s=1.3` renders 32px world text at a readable 42px on screen.
- Camera stops follow a lookup table: `CAMS[0]` overview -> four module centers (top-left `Frames rendered` -> top-right `Shot previews` -> bottom-right `Release flags` -> bottom-left `Top shots`).
  Channels `x/y/s` interpolate via asymmetric in-out `bezier(0.55,0,0.18,1)` (fast start, soft settle), with ~8% `hop` widen between stops and directional blur (`SpeedBlur amount 0.09`, max 8px).
- Camera formula: `translate(960 − x·s, 540 − y·s) scale(s)`.
  Here `x/y` mark the world pixel focus point, so editing the table changes the tour route.
- **The cursor leads, and the camera follows.**
  The cursor travels first (`swift` 16f along a slight perpendicular arc with zero end tangents), while the camera starts 2f later and lands at 20f.
  The cursor pauses briefly, clicks (`clickAt = start + 22f`) by scaling to 0.84 for 3f with overshoot rebound, and stays at a fixed 40px screen size.
- Each stop hits a live UI control: a segmented control switches `30D→90D` (sliding thumb, vertical digit swap, 12 staggered spring bars), a chart point triggers an overshoot tooltip and drop guide, a toggle slides with a 0→25% progress bar, and a table row highlights with an accent bar and drawn check mark.
- Every click fires an 80px circular ripple (18f, `scale 0.3→1.5` to zero opacity).
- After stop 4, the camera returns smoothly over 24f to the overview showing all four updated states together, ending with a 1% slow push.

## Parameter Table
| Parameter | Typical Value | Tuning Notes |
|------|--------|----------|
| Close-up scale | `s=1.3` (overview 0.66) | Compute scale so readable body text reaches at least 40px on screen. Values above 1.6 clip modules off-screen. |
| Stop cadence | 20f flight / 24f hold | Holds shorter than 15f feel like a drive-by instead of a guided stop. |
| Cursor lead | Starts 2f early, lands 6f early | Zero lead makes the cursor look dragged by the camera. Leads over 10f split eye focus. |
| Click ripple | 18f, `scale 0.3→1.5` | Four clicks spaced every 44f act as a visual beat. Sync four click SFX here. |
| Route order | Top-left -> top-right -> bottom-right -> bottom-left | Edit `CAMS` and `TARGETS` to change order. Visit adjacent modules to avoid disorienting diagonal jumps. |
| Final return | `smooth` 24f to overview | Skipping the return leaves the frame on stop 4 instead of a full summary view. |

## Known Pitfalls
- Re-measure `TARGETS` to exact control centers when swapping in real product screenshots. Capture source screenshots at `>=1.3×` close-up resolution (Q2).
- Camera `x/y` coordinates depend on world canvas dimensions. Update the full table if you change canvas aspect ratio (such as vertical video).
- Cursor and camera use separate tables, so change start and land frames in pairs. Otherwise the click fires while the camera still blurs the UI response.
- Keep light-scene motion blur low. Values above `amount 0.12` look out of focus during fast hop segments.

## Reference Code
demos/camera/cursor-flyover/
(CursorFlyover.tsx)
