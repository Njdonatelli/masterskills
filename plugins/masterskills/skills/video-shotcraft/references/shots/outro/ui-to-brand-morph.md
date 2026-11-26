---
name: ui-to-brand-morph
summary: Two UI-to-brand morph styles: icon-flip-bloom flattens an icon into the mark, and input-morph-assemble collapses an input bar into the stem.
use: Brand sign-off or pre-outro beat proving visually that the product UI itself becomes the brand mark.
duration: Style A ~4.3s (130f) / Style B ~5.6s (168f)
energy: Medium-high (climactic closing beat delivering one complete physical transformation)
---

## Intent
Extend closing signatures beyond opening traces (`brand-ink-open`) and static assembly (`outro-group-photo-launch`). Here, UI widgets morph directly into the brand mark. Style A swaps identities mid-spin on one icon (`icon-flip-bloom`). Style B collapses a recurring input box into the logo's core bar and drops remaining primitives into construction slots (`input-morph-assemble`).

## Two-Style Selection
| Style | Method | Use |
|---|---|---|
| A. `icon-flip-bloom` | Icon rocks, flattens on Y (`scaleX`), swaps at thin edge, blooms with overshoot, adds amber cut, shifts left, reveals wordmark. | Single-icon products whose app icon differs visually from the logo mark and suits a flip swap. |
| B. `input-morph-assemble` | Cursor clicks Send, text ejects, ink floods input, 5-value `spring` morphs bar into stem, bars drop into slots, wordmark rises. | Products starring rectangular inputs or cards whose logo splits into `3-4` geometric parts. |

## Parameters
| Parameter | Typical Value | Tuning Notes |
|---|---|---|
| A. Anticipation | `12-34f` tilt `-12/+14/-18->0 deg` (`inOut(sin)`), `78%` bottom origin, sliding shadow | Growing angles build momentum. One single tilt fails to show wind-up. |
| A. Flatten | `34-46f` `Easing.in(cubic)`, `scaleX 1->0.04`, `2` blur ghosts (`0.22/0.14`, `6px`, `0.12/0.24` lag) | `ease-in` delivers whip speed. Constant speed looks like a card flip. Swap at `0.04`. |
| A. Bloom | At `46f`, `spring(damping 11, stiffness 130)` opens `scaleX 0.04->1`. At `53f`, `45 deg` chisel enters (`spring 16/170`) | Expanding from the vertical seam keeps flip continuity. `7f` delay reads as a distinct cut beat. |
| A. Wordmark | Mark shifts `-471px` (`64-82f`). Chars stagger `2.6f` (`12f`: `scale 1.9->1`, `blur 14->0`, `EASE.snappy`), `112px` font `700` | Letters shrink and sharpen into focus instead of wiping sideways. Under `2.4f` blurs arrival. |
| B. Send trigger | Cursor aims `20f`, clicks (`scale 0.84` + `6f` flash). Text ejects upper-right (`+760,-420`, `11f` `ease-in`, `-9 deg` + smear) | Accelerate text departure so it feels sent rather than translated steadily. |
| B. Ink flood | `28-40f` solid circular `clip-path` floods input from Send button with brand ink | Avoid alpha blends that cross gray tones. Eject text before flooding dark ink. |
| B. Morph | At `30f`, `spring(damping 15, stiffness 95)` morphs `1040x132 r34 -> 89x330 r0` with `<=3px` smear as shadow fades | Drive all five values (`x, y, w, h, r`) from one `spring` so shapes stay unified. |
| B. Piece drop | Top, bottom, and chisel drop at `58/72/86f` (`14f` stagger, `spring 13`) from `-760px` into dashed slots with stretch/squash | Staggers convey deliberate assembly. Simultaneous drops look like rain. Dashed slots anchor targets. |
| B. Settle | At `108f`, mark shifts left `20f` and scales `0.7`, grid exits, `110px` wordmark rises (`1.5f` stagger) + motto. At `124f`, `2%` push begins | Keep `2%` subtle motion after settle, avoiding per-beat scale jitter. |

## Known Pitfalls
- Demo endpoints show the `video-shotcraft` Frame Chisel mark. Style A uses a warm light backdrop with amber cut, while Style B uses a Swiss grid. Verify with real brand geometry before production.
- In Style A, swap entities strictly when `scaleX <= 0.05`. Early swaps expose overlapping silhouettes.
- Style A wordmark stagger moved from `2.2f` to `2.6f` for legibility. Inspect longer names at real speed before locking intervals.
- Style B splits the logo into stem (former input), top bar, bottom bar, and chisel. Limit custom decompositions to `3-4` parts so assembly never looks like loose confetti.
- Antialiased seams appear along touching primitives of matching color (`1px` line). Once assembled (`108f`), swap the three bars for one unified frame path.
- Never stack secondary animations during the morph itself. Keep full focus on the geometry change.
- Separate from `outro-group-photo-launch`: that card gathers pieces unchanged, while this card turns UI directly into the brand mark. Pick one per film.
- Sound: Style A pairs a quick whoosh with flatten and soft impact on bloom. Style B uses one send cue, piece landing pops, and silence on wordmark.

## Reference Implementation
`demos/outro/ui-to-brand-morph/IconFlipBloomLogo.tsx` / `InputMorphsIntoLogo.tsx`
Source reference: Style A `perplexity-promo` (`88-91.5s`) / Style B `slack-promo` (`40-41s`)
Implementation status: Both styles have reference implementations and Gallery motion samples.
