---
name: crane-rise-reveal
summary: The shot opens tight on one data row. Then the camera rises and recedes along Y until the dashboard fills the screen.
use: Focus-to-overview opening shot. Acts as the exact inverse of drone-dive-landing (overview to single point).
duration: 5.5s (165f total: 24f close-up hold, 102f crane rise, and 39f settle, aftermath, and hold)
energy: Medium-high (continuous single-direction motion with zero impact beats)
tags: camera, data
---

## Intent
The library includes `drone-dive-landing` for overview-to-focus dives. This card delivers the mirror move from focus to overview. Start tight on one real data row so viewers know what the product shows. Then lift the camera like a crane so rows enter until the full product fills the frame. Use this card when product scale sells the story, and never pair both directions in one film.

## Motion Core
- Pin `transform-origin` at top left and compute `translate = screen_center - target_point * scale`. The target point moves from the tracked row left edge to page center. Meanwhile, `scale` drops from `3.0` to `1.0`. Both share one `bezier(0.2,0,0.25,1)` curve `p` so one curve drives one camera move.
- Deceleration (fast start, gentle stop) defines crane feel. Velocity starts at zero and peaks at `19%` (`approx. 2.3x` average speed). Never jump directly from hold to peak speed. During hold, advance the camera `1.5%` as anticipation.
- Focus control: during hold, keep only the tracked row sharp (cobalt tint plus pulsing start dot). Dim other rows to `38%` opacity and restore them over `approx. 26f` after lift. Viewers read one row first, then see all rows.
- Row sweep: when visible top edge `visTop = fy - 540/s` crosses a row top, trigger an accent sweep. Run `3f` attack, then `18f` decay starting `6f` later with a `1px` accent border. Compute trigger frames per frame so sweeps lock to camera speed.
- Scale cues: header KPI (frames rendered today) counts `0` to `48,210` on an `expo-out` curve synced to the crane move. Window shadows expand from flush to floating height. Stage dots drift at `0.35` parallax so the window reads as a physical object.
- Aftermath: after landing, the tracked row status pill flips from `Rendering` to `Rendered`. Use `spring` `damping 16`, a checkmark trace, and a full progress bar. Keep this as the only motion during hold.
- Brightening elements on white backgrounds looks invisible. Darken or tint elements instead so highlights read clearly.

## Parameters
| Parameter | Typical Value | Tuning Notes |
|---|---|---|
| Initial close-up | `scale 3.0`, aimed at left segment of tracked row (`63px` title, bottom edge above window bottom) | Hold at least `20f` so viewers read the single row before camera lift begins. |
| Crane rise | `102f`, `bezier(0.2,0,0.25,1)`, `scale 3.0->1.0` | Faster than `80f` outruns row sweeps. Slower than `130f` drags pacing. |
| Focus shift | Non-tracked rows `38%->100%`, `26f` after lift | Without dimming, every row competes equally during the close-up. |
| Row sweep | Edge-triggered accent sweep + thin border, `approx. 24f` | Fixed-interval sweeps drift out of sync with the camera and expose fake timing. |
| Ending | Stop camera movement on full frame, hold static for at least `30f` | Follow Rule R1. Keep full-frame framing exact at landing. |

## Known Pitfalls
- Demo tuning used a custom window with mock data (`video-shotcraft` render queue). Treat values as a tuning baseline and verify on real assets before production.
- The opening close-up magnifies one row `3.2x`. Run real screenshots through high-resolution rasterization per Aesthetic Rule Q2 so text stays sharp.
- Wrap only the fast initial lift inside `CameraMotionBlur` (see `deck-deal-flyin` for settings). Never wrap the slow final approach where blur softens text. Keep semi-transparent sweeps outside `CameraMotionBlur` in a separate camera-synced layer to prevent vertical stripes.
- Never pair this shot with `drone-dive-landing` in one film because viewers read both as repeating one trick. Do not confuse this card with `tilt-reveal`.

## Reference Implementation
`demos/opening/crane-rise-reveal/CraneRiseReveal.tsx`
