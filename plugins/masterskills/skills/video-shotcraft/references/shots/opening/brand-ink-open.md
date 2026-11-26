---
name: brand-ink-open
summary: Ink crosshairs trace first. The wordmark stamps letter by letter, a kicker types on, and the lockup holds 1s before exiting.
use: Brand opening sequence. Use for any title sequence that shows the brand name before product visuals appear.
duration: Approx. 2.8s (83f)
energy: Low (entry level that reserves headroom for later shots)
tags: typography
---

## Intent
Establish brand identity on the first beat. Viewers read and remember the name before product UI appears. Maintain a quiet ink-on-paper tone with one full static hold.

## Motion Core
- SVG crosshairs trace via `pathLength` `dashoffset`. The vertical stroke draws first, followed by the horizontal stroke. Both strokes drop to zero opacity when complete.
- Wordmark letters stamp via letterpress motion. Scale drops from large to `1` while `blur` drops to `0`. An accent glint streak (amber in the template film) crosses beneath the letters.
- The `kicker` subtitle types character by character. An accent block cursor blinks periodically.
- The lockup holds completely static for 1 full second. Then the entire group rises, shrinks, and fades to zero opacity to hand off to the dashboard.

## Parameters
| Parameter | Typical Value | Tuning Notes |
|---|---|---|
| Crosshair draw | Vertical `0->9f`, horizontal `8->18f`, opacity `1->0` across `24->34f` | Hide crosshairs after drawing. Residual lines compete with the wordmark for focus. |
| Wordmark stagger | Char `i`: `delay=10+i*3`, `12f`, `scale` `1.6->1` (`origin center bottom`), `blur` `6px->0` | Use opacity, displacement or scale, and `blur->0` together. Omitting `blur` makes entry look harsh. |
| Kicker typewriter | `0.7f/char` (`28f` to `approx. 43.4f`), cursor blinks on a `2f` cycle, stops at `74f` | Use `0.7f/char` only on small decorative labels. Use `3f/char` for interactive typing (see `type-and-filter`). |
| Brand hold | Frames `46->76` (`1` full second) | Enforce Aesthetic Rule R1. Two reviews demanded a `1s` post-entry hold. Under `1s` triggers rework. |
| Exit | `7f` upward shift `40px` + `12%` shrink + opacity `1->0` | Make the exit faster than the entrance. Slow exits lose energy after reading finishes. |

## Sound
Pin `transition-soft` to the brand settle frame (`f12` in template). Pin `whoosh-fast` to the `brand->dashboard` camera move (`f78`). Track SFX frame locks in a declarative table per Rule S2. Use film-grade SFX terms instead of game UI taps per Rule S1.

## Known Pitfalls
- Apply the hold to the wordmark settle beat, never to ordinary content cards (Rule R1). A past mistake held a content card and required rollback. Confirm ambiguous hold targets before editing (Rule P3).
- Start the opening at low energy. Build the energy arc from low opening to mid-film ramp to outro peak. Flashy openings leave zero room to escalate later (matches Rule Q8).

## Reference Implementation
`demos/typography/brand-ink-open/BrandInkOpen.tsx` (formerly frames `0-83` of `template/src/aifl/live/SceneOpen.tsx`)
