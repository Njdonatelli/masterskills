---
name: card-flock-tumble
summary: Three UI cards tumble in 3D along a spline, spin slowly, collapse inward into one smoke ring, and launch a giant headline.
use: High-energy climax merging multi-page product features into one bold brand statement on dark neon or aurora stages.
duration: ~1.5s tumble + ~0.3s slow spin + 0.3s collapse + ~2s smoke ring and headline (4.5s total)
energy: Very high (reserved for film climax)
---

## Intent
Three UI cards tumble like tossed playing cards, pose in formation without stopping, collapse inward into one smoke ring, and launch the brand headline. Enforce three review rules. Keep motion continuous on one Catmull-Rom spline. Keep cards spinning slowly instead of freezing, and omit all blur.

## Motion Core
- Tumble (`approx. 44f`, `Easing.out(cubic)`): each card follows one `k0` (near-`90 deg` edge-on) -> `k1` (mid-flight) -> `k2` (stepped formation) Catmull-Rom spline keeping continuous derivatives.
- Continuous slow spin: blend evenly over `14f` (quadratic ramp) into idle spin (`ry +0.34 deg/f`, `rx -0.1 deg/f`, `rz +0.05 deg/f`) until collapse starts.
- Collapse (`10f`, `Easing.in(quad)`): accelerate all three cards inward while shrinking, keeping full opacity across the first `60%` so inward pull stays visible.
- Flash core (`70f`): at collapse peak, flash a central white radial flare with `12%` fullscreen exposure decaying exponentially over `6f`. Render radial light only. Omit geometric rings and particles rejected in prior reviews.
- Single smoke ring: render one turbulent ring (multi-ring failed review) via three `feTurbulence` offsets and an `aurora` peach-pink-violet `screen` gradient. Expand slowly with long decay, zero leftover particles, and zero center glow.
- Hero wordmark (`74f`, `4f` post-collapse): hit `scale 1.22->1` (`14f` `EASE.snappy`) while tracking tightens `+0.06em -> -0.025em`, then expand gently without stopping. Fill `282px` italic type (`80%` width) with white-to-lavender gradient and dual pink-violet bloom. Raise centered `video-shotcraft` kicker above and `44px` tagline below to close on a launch poster.
- Backdrop: counter-scroll two `300px` rows of faint violet outline text behind an `aurora` glow that pulls inward with the cards. Share one center point (`30px` below screen center) across cards, ring, and headline.

## Parameters
| Parameter | Typical Value | Tuning Notes |
|---|---|---|
| Card scale & overlap | Deeply overlapping stepped stack, `scale 1.6-1.74` | Prior reviews demanded tighter overlap and larger scale so three cards read as one cohesive group. |
| Idle spin | Continuous `ry approx. 0.34 deg/f` | Never freeze rotation during presentation (explicit review rule). Above `1 deg/f` looks unsettled. |
| Collapse window | `10f` `ease-in` | `22f` failed review as too slow. Early opacity drops hide inward suction. |
| Smoke ring | Single ring, turbulent wisps, slow decay | Multiple rings, uniform neon rings, and particle bursts all failed comparison against dense reference frames. |
| Blur | Zero blur everywhere | Prior review rejected motion blur on both tumble and collapse phases. |
| Spline curve | Single Catmull-Rom curve across keyframes | Piecewise `lerp` creates visible velocity steps breaking continuous motion. |
| Headline entry | `4f` post-collapse, `14f` `EASE.snappy` `1.22->1` + tracking tighten | `14f` delay left an empty gap around a small ring. `0.7->1` over `34f` feels like a soft fade. |
| Flash core | Radial white core + `12%` fullscreen flash, `6f` decay | Removing flash makes the ring look unmotivated. Stroke rings look cheap. |

## Known Pitfalls
- Demo tuning used grayscale placeholder assets. Verify parameters with real assets on first production use.
- Three earlier graphic rings failed review before matching `feTurbulence` wisps frame by frame against reference footage. Note that the noise field rotates and scales as one unit instead of boiling internally.
- Keep the smoke ring purely as collapse aftermath rather than a celebratory burst. Never add confetti or sparkle particles.

## Reference Implementation
`demos/transition/card-flock-tumble/CardFlockTumble.tsx`
Source reference: `clickup-30.mp4`
