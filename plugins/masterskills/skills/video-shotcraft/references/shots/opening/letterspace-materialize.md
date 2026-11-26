---
name: letterspace-materialize
summary: Every glyph of a wide-tracked wordmark traces in parallel like simultaneous handwriting. All strokes end on the exact same frame.
use: Opening or closing wordmark reveal for wide-tracked monoline logos, chapter titles, or calm brand sign-offs.
duration: Hold ~15f + draw ~50f + end hold >= 30f (3-4s total)
energy: Low (calm ceremonial reveal completed in one breath)
tags: typography, outro
---

## Intent
Do not fade or type the wordmark. Crystallize every glyph at once so all strokes grow together and finish on one exact frame. Enforce two hard rules. First, trace strokes continuously via `pathLength` instead of segmented masks so mid-frames look like unfinished handwriting. Second, keep exact frame synchronization across every letter because staggers turn this ritual into a typewriter.

## Motion Core
- Build each glyph from single-line skeleton SVG paths. Normalize `pathLength` and animate `strokeDashoffset` from `1` to `0`.
- Drive every letter from one shared progress `p`. Normalized `pathLength` makes short and long letters start and finish on the exact same frames with zero stagger or jitter.
- Glyph shape: use slightly wide square forms (`aspect ratio approx. 1.07`), thin lines, and wide tracking (`approx. 0.6em`). Prior review rejected narrow glyphs. Demo renders lowercase `video-shotcraft` in geometric bowls inside a `64`-unit box (`baseline 59`, `x-height 22`, `ascender 5`). Scale `1.3x` with inverse `5.5px` stroke width.
- Draw curve: apply `ease-in-out` so strokes accelerate gradually out of rest and decelerate neatly at completion.
- Backdrop: place the wordmark as the sole moving element over an atmospheric gradient or empty dusk landscape shot.

## Parameters
| Parameter | Typical Value | Tuning Notes |
|---|---|---|
| Draw duration | `approx. 50f` (`f16` start to `f68` finish at 30fps) | Under `30f` hides drawing progression. Over `80f` drags momentum. |
| Synchronization | Zero stagger so all glyphs start and finish together | Prior review rejected staggered characters and required simultaneous writing across every letter. |
| Continuity | Continuous `pathLength` trace with zero mask jumps | Prior review rejected segmented masks and required unbroken continuous strokes. |
| Glyph shape | Monoline skeleton, `approx. 1.07` aspect ratio, thin stroke | Narrow ratios (`<0.8`) failed review. Thick strokes lose crystallization texture. |
| Tracking | `approx. 0.6em` | Wide tracking defines this card. Below `0.3em`, choose a standard trace card. |
| End hold | At least `30f` | Keep the completed wordmark static long enough for one full reading. |

## Known Pitfalls
- Demo tuning used grayscale placeholder assets. Verify parameters with real backdrops on first production use.
- Separate from `draw-svg-trace`: that card traces individual objects, whereas this card handles synchronized wordmark crystallization.
- Separate from `type-assembly-moves`: that card translates whole letter blocks, whereas letters here never move and grow from zero stroke length.
- Hand-draw single-line skeleton paths because standard font outlines trace double edges. Reuse the `13` lowercase glyphs (`v,i,d,e,o,-,s,h,t,c,r,a,f`) from the demo library. Place secondary marks (`i` dot, `t`/`f` crossbars) last in paths so `pathLength` aligns finishes.
- The reference clip (`superhuman-promo`) uses live-action twilight mountains with water reflections. Replace the demo gradient with live-action or generated sky footage in production.

## Reference Implementation
`demos/opening/letterspace-materialize/LetterspaceMaterialize.tsx`
Source reference: `superhuman-promo.mp4` (`approx. 4.5-6.5s`)
