---
name: cursor-flyover
summary: After a wide overview, the camera visits four UI zones while an SVG cursor points, clicks with a ripple, and updates controls before returning wide
use: Guided tour of four features on a single-page product, using the cursor as a tour guide
duration: ~8.0s (240f@30fps: 22f overview, four 44f stops with 20f flight + 24f hold, 24f return, 18f final hold)
energy: Medium (even cruising pace punctuated by click ripples)
---

## Intent
Replace four separate feature cuts with one continuous camera path across four corners.
The cursor guides viewer focus: wherever it moves and clicks, viewers watch.
Continuous camera travel also teaches how the four modules relate spatially on the page.

## Core Motion
- The demo uses light `porcelain` styling (cool white and cobalt blue) on a `2400×1500` canvas.
  It draws the `video-shotcraft` workbench overview `1:1` (`s=0.66` wide, `s=1.3` close-up rendering `32px` world text at `42px`).
- Camera stops follow `CAMS[0]` overview, then four centers: `Frames rendered`, `Shot previews`, `Release flags`, and `Top shots`.
  Channels `x/y/s` use asymmetric `bezier(0.55,0,0.18,1)` with `~8%` `hop` widen and `SpeedBlur amount 0.09` (`max 8px`).
- Camera formula: `translate(960 − x·s, 540 − y·s) scale(s)`.
  Variables `x/y` point to the world target center, so editing the table changes the tour path.
- **The cursor leads, and the camera follows.**
  The cursor travels first (`16f swift` along a shallow arc), while the camera starts `2f` later and lands at `20f`.
  The `40px` screen-locked cursor clicks at `start + 22f` (`scale 0.84` for `3f`, then overshoot rebound).
- Stop 1 switches `30D→90D` (sliding thumb, vertical digit swap, 12 spring bars).
  Stop 2 opens a chart tooltip and drop guide, Stop 3 toggles a `0→25%` bar, and Stop 4 highlights a table row.
- Each click fires an `80px` circular ripple (`18f`, `scale 0.3→1.5` to zero opacity).
- After stop 4, the camera eases smoothly (`24f`) back to overview showing all four states, then creeps `1%` closer.

## Parameter Table
| Parameter | Typical Value | Tuning Notes |
|------|--------|----------|
| Close-up scale | `s=1.3` (overview `0.66`) | Compute scale so body text reaches `>=40px` on screen. Scales over `1.6` clip modules. |
| Stop cadence | `20f` flight / `24f` hold | Holds under `15f` feel like a fast skim instead of a guided tour. |
| Cursor lead | Starts `2f` early, lands `6f` early | Zero lead looks dragged by the camera. Leads past `10f` split eye focus. |
| Click ripple | `18f`, `scale 0.3→1.5` | Four clicks every `44f` build rhythm. Sync four click SFX here. |
| Route order | Top-left -> top-right -> bottom-right -> bottom-left | Edit `CAMS` and `TARGETS` to reorder. Visit adjacent corners to avoid jarring leaps. |
| Final return | `smooth 24f` back to overview | Skipping the return leaves the shot stuck on stop 4 instead of a summary frame. |

## Known Pitfalls
- Re-measure `TARGETS` to exact control centers on real screenshots. Capture screenshots at `>=1.3×` close-up scale (Q2).
- Camera `x/y` coordinates depend on world canvas size. Update the full table if changing aspect ratio.
- Edit cursor and camera frames in pairs. Otherwise clicks fire while the camera still blurs the UI response.
- Keep light-scene blur low. Values past `amount 0.12` look blurry during fast hops.

## Reference Code
demos/camera/cursor-flyover/
(CursorFlyover.tsx)
