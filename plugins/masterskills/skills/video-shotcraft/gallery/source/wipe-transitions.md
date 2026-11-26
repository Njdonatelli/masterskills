---
name: wipe-transitions
summary: Geometric wipe transition flipping 12 vertical 3D blinds sequentially in an accelerating wave to swap Scene A for Scene B.
use: Universal transition between two stationary pages when no shared focal element exists for a match cut or portal zoom.
duration: >=20f intro + ~56f wipe + >=40f end hold (approx. 4.4s, 132f)
energy: Medium
---

## Intent
Whereas `transition-travel` dives inward, `transition-hidden-cut` misdirects, and `page-turn-transitions` splits pages apart, this card keeps both pages still behind a geometric boundary. Twelve `3D` vertical slats flip sequentially like Venetian blinds across the frame, giving neutral horizontal pacing adaptable to any layout.

## Method
| Style | Method | Use |
|---|---|---|
| A. `blinds-slice` | `12` vertical `160px` `preserve-3d` blinds (`backface-visibility: hidden`, A front, `180 deg` B back) flip `rotateY(0->180 deg)` under `1900px` perspective, exposing dark troughs. | Horizontal reading progression or neutral chapter page turns. |

## Parameters
| Parameter | Typical Value | Tuning Notes |
|---|---|---|
| Wave curve | Start `24f`, slat `i` starts at `24 + 28*(i/11)^0.78` (`3.4f->2.1f` gaps), `spring(damping 13, stiffness 75)` (`~13f`, `~5 deg` overshoot) | Keep `4-5` slats turning together to read as one wave. `EASE.out` staggers start `9f` apart and leave dead gaps. |
| Slat shading | Away faces darken via `0.5*sin(theta)` gradient, entering faces catch `~35 deg` `screen` sheen + `2px` edge rim, exposing `#1d1712->#120d0a` dark troughs | Physical dark troughs plus lit bevel edges eliminate added SVG seam lines. |
| Mask removal | After last slat settles (`|theta-180 deg| < 0.3 deg` for `4` frames, `~80f`), unmount `3D` slats and render raw Scene B | Hiding with `opacity 0` preserves `3D` layers that soften text sharpness and break stillness. |
| Ending | Hold `~50f` post-unmount (`>=40f`, redrawing masthead line while settling `1.02->1` camera) | Follow Rule R1. |

## Known Pitfalls
- Demo tuning used grayscale placeholder assets. Verify parameters with real assets on first production use.
- Ensure every geometric wipe shows a lit bevel or edge highlight so it avoids looking like a default slide wipe. Dark troughs and lit edges handle that here.
- Limit geometric wipes to max 2 per film and never place two back-to-back, which feels templated.
- Wait until the final slat spring stabilizes (`approx. 80f`) before unmounting `3D` slats. Unmounting early causes visible angle snaps.
- Pair high-contrast pages aligned to the `12 x 160px` column grid (`"Frame."` white vs `"Craft."` vermilion in demo). Matching colors hide rotation behind dark gaps.
- Render grain and vignette once on the topmost layer instead of inside each page. This prevents repeating seams across `160px` slices.

## Reference Implementation
`demos/transition/wipe-transitions/BlindsSlice.tsx`
