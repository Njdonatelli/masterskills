---
name: brand-ink-open
summary: Ink crosshairs trace in, the wordmark stamps letter by letter, a kicker types on, and the lockup holds for one full second before exiting.
use: Brand opening sequence. Use for any title sequence that establishes the brand name before product visuals appear.
duration: Approx. 2.8s (83f)
energy: Low (entry position that leaves headroom for later shots)
tags: typography
---

## Intent
Establish the brand identity on the first beat. Viewers read and remember the name before any product UI appears. Keep the tone quiet with ink-on-paper texture and one full static hold.

## Motion Core
- SVG crosshairs trace via `pathLength` `dashoffset`. The vertical stroke draws first, then the horizontal stroke. Both strokes decrease to zero opacity after completion.
- Wordmark letters stamp via letterpress motion. Scale shrinks from large to `1` while `blur` goes to `0`. An accent glint streak (amber in the template film) passes under the letters.
- The `kicker` subtitle types character by character. An accent cursor block blinks periodically.
- The lockup holds completely static for 1 full second. Then the entire group rises, shrinks, and fades to zero opacity to hand off to the dashboard.

## Parameters
| Parameter | Typical Value | Tuning Notes |
|---|---|---|
| Crosshair draw | Vertical `0->9f`, horizontal `8->18f`, opacity to `0` across `24->34f` | Fade crosshairs to zero opacity after drawing. Residual lines compete with the wordmark for focus. |
| Wordmark stagger | Letter `i`: `delay=10+i*3`, `12f`, `scale` `1.6->1` (`origin center bottom`), `blur` `6px->0` | Opacity plus displacement or scale plus `blur->0` is the standard entrance trio. Omitting `blur` makes the entrance look harsh. |
| Kicker typewriter | `0.7f/char` (starts at `28f`, finishes approx. `43.4f`), cursor blinks on a `2f` cycle, stops at `74f` | Use `0.7f/char` only for small decorative labels. Use `3f/char` for interactive body typing (compare `type-and-filter`, where fast typing caused rework). |
| Brand hold | Frames `46->76` (1 full second) | Hard floor from Aesthetic Rule R1. Two user reviews requested a 1s post-appearance hold. Anything under 1s causes rework. |
| Exit | `7f` upward move `40px` + `12%` shrink + opacity to `0` | Make the exit faster than the entrance. Viewers have finished reading, so a slow exit loses tension. |

## Sound
Pin `transition-soft` to the brand settle frame (`f12` in the template film). Pin `whoosh-fast` to the `brand->dashboard` camera move (`f78`). Manage SFX frame locks in a declarative table per Rule S2. Use film-grade SFX terms instead of game UI taps per Rule S1.

## Known Pitfalls
- Apply the hold to the wordmark settle beat, not to ordinary title or content cards (Rule R1). A prior mistake held a content card and required rollback. Confirm ambiguous hold feedback targets before editing (Rule P3).
- Start the opening at low energy. Follow the full-film energy arc from low opening to mid-film build to outro peak. Flashy opening effects leave no room for later escalation (matches Rule Q8).

## Reference Implementation
`demos/typography/brand-ink-open/BrandInkOpen.tsx` (formerly frames `0-83` of `template/src/aifl/live/SceneOpen.tsx`)
