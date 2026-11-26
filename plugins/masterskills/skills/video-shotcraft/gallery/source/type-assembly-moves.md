---
name: type-assembly-moves
summary: "Three title-assembly methods. split-text-stagger lifts glyphs from clips. letterform-drift-assembly merges scattered glyphs. text-on-path rides an arc."
use: Main title or tagline entries. Shares the title-entry group with `type-entrance-moves` and `document-typewriter-reveal`. Limit to ≤2 variants per video.
duration: 4–5.5s per variant (A ~56f / B ~104f / C ~110f, demo A 130f / B 150f / C 160f, `*_DURATION`)
energy: A Medium / B Medium-High / C Medium
---

## Intent
Existing in-place methods (`letter-drop-physics` and typewriter) transform glyphs at their final slots. This card covers **assembly moves**, where letterforms travel from elsewhere to form the title and the path itself carries meaning. Variant A slides glyphs up from invisible clip lines with controlled precision. Variant B drifts blurred scattered letters together and darkens on lock like a title sequence. Variant C rides a rising chart curve before leveling upright, linking typography directly to data.

## Three Variants
| Variant | Method | Use Case |
|---------|--------|----------|
| A `split-text-stagger` | Glyphs rise inside `overflow` masks (`translateY(115%→0)`) with `10%` overshoot and `i×2f` delay as baseline grows (demo: light `136px` `"FRAME MOTION."`). | General default, brief and controlled. |
| B `drift-assembly` | Seeded glyphs drift from `±260–360px` (`blur 8px`, `±24°` spin, `1.22` depth scale) into slots. Each darkens on lock, then all breathe `1.04` together (`"Shotcraft"` `148px`). | Brand reveals and opening title sequences. |
| C `text-on-path` | Full string advances rigidly along arc length by real glyph width (last char leads, rotates by tangent). Glyphs then lift sequentially onto a top-left line (`midnight` revenue curve). | Curves carrying semantic meaning such as growth or workflow paths. |

## Parameters
| Parameter | Typical Value | Behavior |
|-----------|---------------|----------|
| A overshoot | `10%` (`14f` `out-cubic` to `-10%`, `6f` settle, boosted from invisible `6%`) | Ensure settle drop stays visible at playback speed. Apply vertical velocity blur during ascent. |
| B lock pulse | Darken text to `#000` + stroke `0→3px→0` over `8f` | Use darkening plus stroke on white grounds. Avoid glow (prior verdict). |
| B drift binding | Offset `(1−p)`, angle, depth scale, `blur 8(1−p)`, opacity `0.35→1` share one `p` (`Easing.out(cubic)`, `45f`/char, `3f` stagger) | Splitting curves causes glyphs to stop moving while still blurred. |
| C upright lift | Pause `8f` at end, lift left to right at `1.1f` stagger over `18f`. Use `~4%` y overshoot, `in-out` x, and `2f` delayed angle settle. | Skipping lift leaves text stuck along the curve. Lift overshoot above `5%` collides with eyebrow text. |
| C curve growth | `evolve` (`dashoffset` by arc length) grows in sync with leading glyph. Demo draws a growth chart (`5px` electric blue, glow, gradient fill, cyan spark, arrival pulse, ticks, quarters) | Finishing the curve before text departs splits motion into two separate animations. |
| Closing hold | `≥30f` complete stillness after all elements settle | R1 |

## Known Pitfalls
- The demo uses grayscale and placeholder assets. These parameters are initial values, not final production settings. Verify them with real assets before first production use.
- Five title-entry methods exist across this card, `type-entrance-moves`, and `document-typewriter-reveal`. Enforce **≤2 methods per video** (P4).
- Variants B and C already command strong attention. Keep the camera steady while letters fly rather than adding camera moves.
- Never launch glyphs independently in Variant C. Otherwise trailing glyphs overtake leading glyphs and bunch on flat curve segments (caught in v1). Advance glyphs rigidly by arc length with true spacing. Soften bends or shorten copy above `80px` to prevent corner overlap.

## Reference Source
demos/typography/type-assembly-moves/
(LetterformDriftAssembly.tsx / SplitTextStagger.tsx / TextOnPath.tsx)
