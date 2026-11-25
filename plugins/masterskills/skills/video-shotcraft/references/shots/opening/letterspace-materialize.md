---
name: letterspace-materialize
summary: Every character of a wide-tracked wordmark traces in parallel like simultaneous handwriting and finishes on the exact same frame over an atmospheric backdrop.
use: Opening or closing wordmark reveal for wide-tracked monoline logos, chapter titles, or calm brand sign-offs.
duration: Hold ~15f + draw ~50f + end hold >= 30f; total 3-4s
energy: Low (calm, ceremonial reveal in one breath)
tags: typography, outro
---

## Intent
Do not fade or type the wordmark. Make the whole word crystallize at once as every stroke grows simultaneously and finishes on one exact frame. Enforce two hard rules. First, maintain continuous stroke growth via `pathLength` rather than segmented masks so every mid-frame looks like unfinished handwriting. Second, maintain exact synchronization across all characters because staggered delays turn this ritual into a typewriter.

## Motion Core
- Build each glyph from single-line skeleton SVG paths. Normalize `pathLength` and animate `strokeDashoffset` from `1` to `0`.
- Drive every character with one shared progress `p`. Because `pathLength` normalizes stroke lengths, shorter and longer letters begin and finish on the exact same frames with zero per-character stagger or jitter.
- Glyph proportions: use slightly wide square forms (`aspect ratio approx. 1.07`; prior review rejected tall narrow glyphs), thin strokes, and wide tracking (`letterSpacing approx. 0.6em`). The demo renders `video-shotcraft` (strictly lowercase per brand rules) in geometric monoline bowls inside a `64`-unit box (baseline `59`, x-height `22`, ascender `5`), scaled `1.3x` with inverse stroke scaling keeping `5.5px` lines.
- Draw curve: `ease-in-out` so strokes accelerate smoothly out of rest and decelerate neatly at completion.
- Backdrop: place the wordmark as the sole moving element over an atmospheric gradient or empty dusk landscape shot.

## Parameters
| Parameter | Typical Value | Tuning Notes |
|---|---|---|
| Draw duration | `approx. 50f` (`f16` start to `f68` finish at 30fps) | Under `30f` hides the drawing motion. Over `80f` loses momentum. |
| Synchronization | Zero stagger; every glyph starts and stops together | Prior review rejected staggered chars and required all letters to finish writing simultaneously. |
| Continuity | Continuous `pathLength` trace with no mask jumps | Prior review rejected segmented masks and required continuous single strokes. |
| Glyph shape | Monoline skeleton, `approx. 1.07` width/height ratio, thin stroke | Narrow proportions (`<0.8`) and thick strokes destroy the crystallized look. |
| Tracking | `approx. 0.6em` | Wide letter-spacing defines this card. Below `0.3em`, choose a standard stroke-trace card. |
| End hold | At least `30f` | Keep the finished wordmark readable for a full hold after completion. |

## Known Pitfalls
- Demo tuning used grayscale placeholder assets. Verify parameters with real backdrops on first production use.
- Separate from `draw-svg-trace`: that card handles general single-element or illustration tracing, while this card handles synchronized multi-glyph brand wordmarks.
- Separate from `type-assembly-moves`: that card shifts whole letter blocks into alignment, while characters here never translate and grow purely from zero length.
- Skeleton paths must be hand-drawn single lines because standard font outlines render double-edge borders. Reuse the 13 lowercase glyphs (`v i d e o - s h t c r a f`) and per-glyph widths from the demo library where possible. Place secondary marks (dot on `i`, crossbars on `t`/`f`) at the end of each path so normalized `pathLength` finishes cleanly.
- The reference clip (`superhuman-promo`) uses live-action twilight mountains with water reflections. Replace the demo gradient with live-action or generated atmospheric footage in production.

## Reference Implementation
`demos/opening/letterspace-materialize/LetterspaceMaterialize.tsx`
Source reference: `superhuman-promo.mp4` (`approx. 4.5-6.5s`)
