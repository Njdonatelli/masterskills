---
name: orbit-ring-title-open
summary: Eight 16:9 cards orbit an ellipse frozen on frame 0 while the ring expands. Then all eight play while centered type sharpens under a marker sweep.
use: Opening sequence proving a complete product suite. Suits asset libraries, template galleries, or feature sets behind one claim.
duration: 150f (5s at 30fps: marker locks at f64, followed by 2.9s steady orbit and subtle push, optional exit at f118)
energy: Medium (constant-rate orbit carries continuous motion with one marker sweep accent)
tags: ui-entrance
---

## Intent
Static grids show screenshots as dead images. Orbiting cards along an ellipse convey a live system because cards continuously enter and leave view while text stays centered. Run real motion inside every card so the ring demonstrates active software. Hold playback on frame 0 during expansion. Start all eight cards after text begins so viewers grasp the ring, title, and live UI motion.

## Motion Core
- Ring placement: `theta = -pi/2 + i*2*pi/8 + t*0.3`, `x = 960 + cos(theta)*RX*ringScale`, `y = 540 + sin(theta)*RY*ringScale`. Ratios near `RY/RX approx. 0.53` read as a tilted ring, whereas circles read as wheels. Trace the ellipse at `16%` accent opacity (`0-30f`) via `pathLength`.
- Keep cards upright with zero rotation. Drive depth from `depth = sin(theta)` (`+1` near, `-1` far). Compute `scale = 1 + 0.12*depth` and `zIndex = 10 + round(depth*5)`. Apply `blur(1.6*|depth|px)` plus dimming behind center, and add subtle top rim light near front. Compute scale, `zIndex`, and shade from one `depth` variable to prevent overlap bugs.
- Ring entrance: `f0-24` expands `ringScale` from `0.62` to `1` (`expo-out`). Card `i` shifts opacity `0->1` and scale `0.9->1` over `11f` starting at `2+1.5*i`. Combining fade and expansion reads as ring growth rather than pasted cards.
- Freeze then play: wrap inner content in `<Freeze frame={max(0, frame - 24)}>`. All eight cards hold frame 0 until `f24`, then advance together.
- Decoupled coordinates: author inner cards at `960x540` and scale outer wrappers by `(CW*s)/960` from `top left`. Any shot card or screenshot drops directly inside untouched. Use `pathLength={1}` on strokes so path length never alters frame 0.
- Two-tier `blur-slide` title: top line `64px` gray (`f10`, `1f` stagger, `27f`). Bottom line `156px` white (`f18`, `2f` stagger, `32f`). Both use `quint-out`. Blur (`(1-p)*fontSize/6`) runs full duration while vertical drop (`(1-p)*fontSize*0.22`) ends in the first third so letters sharpen after landing.
- Marker sweep and contrast flip: `spring(frame-50, damping 20, stiffness 190)` drives `scaleX` (max `1.03`) from `left center`. Pad `0.14em` beyond both word edges. Clip two text layers at `(m*(W+0.28em) - 0.14em)/W` so white text switches to ink.
- Title scrim: place one dark radial scrim between cards and headline to dim foreground cards crossing behind copy.
- Hold: `f40-150` advances canvas `2.5%` gently while the ring orbits steadily.
- Optional exit (`HANDOFF_EXIT`): at `f118`, fade entire headline block (`opacity 1->0`, `blur 0->6.5px`, `10f`). Only the rotating ring remains before a `crash-zoom` or bright cut. Disable for standalone demos.

## Parameters
| Parameter | Typical Value | Tuning Notes |
|---|---|---|
| Ellipse radii | `RX=720`, `RY=380` (`400x225` cards) | `RY/RX approx. 0.53` creates tilted depth. Near `1.0` looks like a wheel. Near `0.3` crowds edges. |
| Card count | `8` cards spaced `45 deg` apart | `8` cards clear each other at any angle. At `10+` cards, increase `RX` and `RY` to prevent collisions. |
| Orbit speed | `0.3 rad/s` (`approx. 86 deg` in `5s`) | Keep below `0.5 rad/s`. Higher speeds cause edge strobing and steal attention from text. |
| Ring expand | `f0-24`, `scale .62->1`, `expo-out` | Under `15f` looks like a popup. Over `30f` overlaps title entry. |
| Card fade stagger | Card `i` starts at `2+1.5*i` for `11f` | `1.5f` steps read as sequential. Above `3f`, late cards trail behind text. |
| Playback start | `PLAY_START=24f` | Start at or after ring expansion finishes so eight inner animations never compete during entry. |
| Depth range | Scale `+/-12%`, far blur `<=1.6px` + dim | Above `15%` shrinks top cards into icons. Blur above `3px` makes rear cards look muddy. |
| Headline sizes | Top `64px/500` gray, bottom `156px/600` white | Keep bottom copy oversized and bold to anchor over constant motion. Equal sizes lose hierarchy. |
| Char stagger | Top `1f` (`27f` dur), bottom `2f` (`32f` dur) | `1-2f` stagger reads as unified sharpening. `3f+` looks like a typewriter. |
| Marker block | `f50`, `spring` `damping 20`, lime `#c6f432` | `damping` below `14` bounces visibly. Keep this as the sole bright accent block on dark stages. |
| Subline | `video-shotcraft` mark + lowercase `30px` name + mono `26px` `"SHOT RECIPE CARDS"` (`0.2em` tracking), `f60` (`16f`) | Wide mono reads like a product badge. Omit volatile card counts from copy. |
| Optional exit | `f118-128`, `blur 0->6.5px` | Blur the entire headline together. Staggered exits look like a second entrance. |

## Known Pitfalls
- Never rotate cards along `theta`. Adding `rotate(theta)` turns an ordered showcase into a Ferris wheel with unreadable angled copy.
- Ensure every card renders static frame-0 geometry (backdrop, border, labels, dim tracks). Blank frame-0 cards leave empty boxes during the `24f` freeze.
- Always bind `zIndex` to `depth`. Without depth sorting, DOM order lets rear cards cover front cards.
- Keep `zIndex: 0` on the marker block and `position: relative; zIndex: 1` on text. Missing `relative` hides static text behind the positioned bar.
- Enforce `white-space: nowrap` on the highlighted phrase. Wrapping breaks the `0.14em` sweep clip math. Update `W` when changing highlighted words.
- Omit secondary continuous loops (particles, glints, pulsing gradients) on an orbiting ring so competing motion never confuses hierarchy.
- Separate from `carousel-3d`: `carousel-3d` uses true `3D` (`rotateY + translateZ`) where cards flip backward for endless loops. This card keeps every card facing front in `2D` pseudo-depth behind centered copy.
- Demo cards use generic dark DOM placeholders without screenshots. Swap in custom shot components or real captures directly without editing ring code.

## Reference Implementation
`demos/opening/orbit-ring-title-open/OrbitRingTitleOpen.tsx`
