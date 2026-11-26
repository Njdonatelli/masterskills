---
name: line-carry-transition
summary: A progress line extends off scene A, guides a 1920px horizontal camera pan, and turns corners to frame scene B without cutting.
use: Signature uncut transition linking two scenes with graphic kinship (progress bar to card frame, underline to axis), inspired by Catch Me If You Can.
duration: ~6.3s / 190f (36f bar fill + 10f launch + 56f pan + 24f frame close + 30f poster + 24f hold)
energy: Medium
tags: camera
---

## Intent
Whereas `transition-travel` dives through holes and `shot-transitions` masks cuts, this card refuses to cut at all. Scene A's progress bar completes, extends past the border, guides a `1920px` horizontal pan, and folds into right angles enclosing Scene B's hero card. Motivate the line inside Scene A so path continuity feels earned rather than decorative.

## Motion Core
- Pan a `3840px`-wide world container via `translateX` (`1920px` across `56-112f`) using `EASE.smooth` `in-out` (`bezier(.65,0,.35,1)`).
- Animate one continuous SVG polyline (`4944` total: `648` bar + exit lead + turns + `720x480` box). Drive `stroke-dasharray` sequentially.
- Lock pan growth with `drawn = 1144 + cam` across `56-112f`. Keep the drawing tip anchored near `x approx. 1480` on screen. Losing sync sends the line off-screen or leaves it behind.
- Maintain `C1` velocity continuity at handoffs: bar stops (`ease-out`), holds `6f`, exit launches zero-to-zero (`EASE.swift`). Camera pan and frame closure move `in-out`.
- Highlight the pen tip as the sole accent dot (terracotta `r=14` + halo), dissolving and unmounting conditionally over `136-142f` once the frame closes.
- Apply horizontal blur (`SpeedBlur`, max `16px`) to world items during pan. Keep active line and tip sharp outside blur. Draw drafting ticks below the mid-pan path to convey speed over empty paper.
- Reveal Scene B's exterior title near camera arrival, revealing inner poster content only after the frame closes (`136f+`).

## Parameters
| Parameter | Typical Value | Tuning Notes |
|---|---|---|
| Stroke style | `8px` solid ink, square caps, miter corners | Thinner lines disappear under pan blur. Dashed strokes look unfinished. |
| Pan speed ratio | `1920px / 56f` (`34px/f` avg) | Stretch duration linearly for wider pans. Peak speeds over `80px/f` lose pen-tip legibility. |
| Tip screen X | `approx. 1480` (`77%` across screen) | Centering makes the line chase camera lazily. Hugging the right edge risks clipping off-screen. |
| Corners | Sharp `90 deg` miter joints | Rounded corners soften drafting-line discipline. |
| Box closure | Reveal inner poster starting on closure frame | Revealing content before closure ruins graphic payoff. |
| Ending | Hold static at least `24f` after poster completes | Unmount the accent dot conditionally so zero glow lingers in hold. |

## Known Pitfalls
- Demo uses custom `video-shotcraft` render scenes (warm cream paper, ink, terracotta: progress card -> launch poster). Verify parameters with real assets before production.
- Separate from `draw-svg-trace`: that card traces individual elements, while this card carries the camera across scenes. Match stroke weight and drafting tone if using both in one film.
- Limit to max 1 per film as a signature centerpiece transition. Repeating it diminishes impact.
- Start strictly from an existing UI line element (completed bar or underline) so extension feels motivated.
- Sound: underscore line extension with a sustained pen-brush cue and anchor frame closure with one subtle snap (`sound-design.md` §4.5).

## Reference Implementation
`demos/transition/line-carry-transition/LineCarryTransition.tsx`
