---
name: assemble-then-type-flyin
summary: Textless component shells enter an empty dark grid from all sides and meet, then letters rotate from 3D space from titles down to labels
use: Self-building page or poster openings, layout demos, and two-stage shell-to-copy sequences
duration: ~5.6s (168f@30fps)
energy: Medium-high (sparse shell entry, dense text wave rising to finish)
---

## Intent
Split page assembly into two acts: build wordless shells (cards, lines, swatches, frames) first, then move typography into place.
Letters rotate through 3D space because shells move only in 2D.
Switching motion axes in act two tells viewers clearly that stage two started.

## Core Motion
- Output matches the dark `graphite` `video-shotcraft` launch page (`1920×1080` native pixels) with film-gold `accent2`.
  The nav holds ShotcraftMark and wordmark, and the headline reads `"Frame motion. / Craft the shot."`
  A 12-column grid starts visible at frame 1 and fades to zero once shells settle.
- Ten wordless shells (nav bar, grading card, ShotcraftMark, three color wheels, divider, CTA, secondary button, three metric blocks) launch at `6/10/15/19/23/27/31/35/39/44`.
  Each enters over `16f` (`EASE.overshoot`) from `120–420px` away with `±7°` tilt that levels `4f` late.
- Shells apply directional `SpeedBlur` (`×0.32` px/frame speed, cap `18px`) only while moving, dropping to zero at rest.
- Nineteen text blocks launch across frames `58–114`: `112px` serif headline (`58/66`), nav/eyebrow/body/buttons (`76–95`), metrics (`96–102`), and mono notes (`104–114`).
- Each character runs seeded 3D offsets (`dx ±260px`, `dy ±200px`, `dz -200→-760`, `rotateX ±170°`, `rotateY ±190°`, `rotateZ ±120°`) via `perspective(900px) translate3d + rotateX/Y/Z`.
  Each glyph settles in `16f` (`EASE.snappy`) with depth blur and clears `transform: 'none'` at `a>=1`.
- Glyph step `clamp((128 − start − 16)/charCount, 0.35, 1.6)` finishes every block before `f128`, leaving a `40f` `1.5%` slow-creep hold.
- Finishing touches polish settled UI: CTA turns solid gold (`118–132`), a gold line grades the film swatch (`124–146`), and wheel dots shift.
- All random seeds use `rand(i) = frac(sin(i*127.1 + 311.7) * 43758.5453)` for exact frame seeking.

## Parameter Table
| Parameter | Typical Value | Tuning Notes |
|------|--------|----------|
| Shell timing | `10` parts, starts `6→44f` (`4–5f` apart) | Shells fill the first `30%`. Packing them under `20f` blurs act one into act two. |
| Shell entry | `overshoot`, `16f`, `120–420px` + `±7°` | Shares flight physics with `scanline-assemble-flyin`, trading the scanline for staggered order. |
| Shell blur | Directional blur `×0.32` speed, cap `18px` | Apply only on fast frames so settled shapes stay sharp. |
| Act gap | Shells done (`f50`) -> text starts (`f58`), `8f` gap | Without this `8f` pause and grid fade, viewers miss act two starting. |
| Text order | Headline `58/66`, micro-labels `104→114` | Land large titles before small notes so eyes follow hierarchy. |
| Glyph travel | `dx ±260 / dy ±200 / dz -200→-760` | `dz` creates incoming depth. Using only `dx/dy` looks flat. |
| Glyph spin | `rotateX/Y/Z ±120°–190°` | Large angles create tumbling flight. `±30°` reads as jitter. |
| `perspective` | `900px` inside each character's `transform` | `600px` warps `112px` letters heavily, while `1400px+` flattens 3D spin. |
| Glyph spacing | `clamp((128−start−16)/n, 0.35, 1.6)` frames | Keep `1.6f` ceiling as the minimum speed where letters stay readable. |
| Transform clear | `a>=1` -> `transform: 'none'` | Leaving `19` active composite layers drops frame rate in longer clips. |

## Known Pitfalls
- Keep character `span` tags in `display:inline-block` flow and animate only `transform`. Absolute letter coordinates break when copy changes.
- Render spaces as non-breaking spaces (`ch === ' ' ? '\u00a0' : ch`) so `inline-block` spans keep word gaps.
- Check all `19` hand-tuned `start` frames after copy edits so every block still finishes before `f128`.
- Replace demo `video-shotcraft` copy and update CTA text color alongside `GOLD` (`#e4c58a`) when recoloring for a brand.
- Never mix this shot with `scanline-assemble-flyin`. That shot explains order with a scanline, whereas this shot splits shells from text.

## Reference Code
demos/effects/assemble-then-type-flyin/
(AssembleThenTypeFlyin.tsx)
