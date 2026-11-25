---
name: crane-rise-reveal
summary: The shot opens tight on one data row, then the camera rises and pulls away along Y as rows enter until the full dashboard fills the screen.
use: Focus-to-overview opening shot. Acts as the exact inverse of drone-dive-landing (overview to single point).
duration: 5.5s (165f total: 24f close-up hold + 102f crane rise + 39f settle, aftermath, and hold)
energy: Medium-high (continuous single-direction motion with no impact beats)
tags: camera, data
---

## Intent
The library already includes `drone-dive-landing` for overview-to-focus dives. This card provides the mirror move from focus to overview. Start tight on one real data row so viewers understand what the product shows. Then lift the camera like a crane so rows enter until the full product fills the frame. Use this card when product scale or content density is the main selling point. Never use both opposite directions in the same film.

## Motion Core
- Keep `transform-origin` at top left and use `translate = screen_center - target_point * scale`. The target point moves from the tracked row's left segment to the page center, while `scale` drops from `3.0` to `1.0`. Both share one asymmetric `bezier(0.2,0,0.25,1)` progress curve `p` so one curve drives one camera maneuver.
- Deceleration (fast start, gentle stop) creates the crane motion. Speed starts at zero, peaks at `19%` (`approx. 2.3x` average speed), and does not jump straight from hold to top speed. During the hold, the camera moves forward by `1.5%` as anticipation.
- Focus control: during the close-up hold, only the tracked row stays sharp (cobalt tint plus a pulsing dot at row start). Other rows drop to `38%` opacity and return to `100%` over `approx. 26f` after lift. Viewers read the single shot first, then see the whole list.
- Per-row light sweep: when the visible top edge `visTop = fy - 540/s` crosses a row's top edge, an accent sweep passes left to right (`3f` attack, `18f` decay starting `6f` later, with a `1px` accent stroke). Compute trigger frames per frame so the sweep stays locked to camera motion.
- Scale cues: the header KPI (frames rendered today) counts from `0` to `48,210` with an `expo-out` curve synced to the crane move. Window shadows expand from flush to floating height. The stage dot grid drifts at `0.35` parallax so the window reads as a physical object.
- Aftermath: after landing, the tracked row's status pill flips from `Rendering` to `Rendered` (`spring` `damping 16`, checkmark trace, and full progress bar). This serves as the only motion during the final hold.
- Brightening on a white background is invisible. Darken or tint elements instead to make the highlight visible.

## Parameters
| Parameter | Typical Value | Tuning Notes |
|---|---|---|
| Initial close-up | `scale 3.0`, centered on left segment of tracked row (`63px` shot/transition title, bottom frame above window edge) | Hold for at least `20f` so viewers read the data row before camera lift begins. |
| Crane rise | `102f`, `bezier(0.2,0,0.25,1)`, `scale 3.0->1.0` | Faster than `80f` leaves row sweeps behind. Slower than `130f` makes the middle feel sluggish. |
| Focus shift | Non-tracked rows `38%->100%`, `26f` after lift | Without dimming, every row competes equally during the initial close-up. |
| Row sweep | Edge-triggered accent sweep + thin border, `approx. 24f` | Fixed-interval sweeps drift out of sync with the camera and expose fake timing. |
| Ending | Stop camera movement once full frame settles, hold static for at least `30f` | Follow Rule R1. Keep the full-frame composition clean at landing. |

## Known Pitfalls
- Demo tuning used a custom-built window with mock data (`video-shotcraft` render queue). Treat parameters as a tuning baseline and verify on real assets on first production use.
- The opening close-up magnifies one row to `3.2x`. Run real UI screenshots through high-resolution rasterization per Aesthetic Rule Q2, or low-resolution captures look blurry at frame 0.
- You may wrap the fast initial lift inside `CameraMotionBlur` (see `deck-deal-flyin` for parameters), but never wrap the slow final approach where blur softens text. Keep semi-transparent sweep overlays outside `CameraMotionBlur` in a separate camera-synced layer to prevent vertical striping artifacts.
- Do not pair this shot with `drone-dive-landing` in one film because viewers see two inverse versions of the same trick. Do not confuse this card with `tilt-reveal`, which is absent from this folder.

## Reference Implementation
`demos/opening/crane-rise-reveal/CraneRiseReveal.tsx`
