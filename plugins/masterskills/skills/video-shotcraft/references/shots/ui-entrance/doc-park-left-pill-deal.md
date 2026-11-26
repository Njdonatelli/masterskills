---
name: doc-park-left-pill-deal
summary: The source document slides left to show ~35% width at 0.92 scale while scrolling slowly. Three white outlined pills deal onto the right side (`outBack`). Each reveals word-by-word captions beneath before clearing for the next pill.
use: Voiceover-driven sequential takeaways, document analysis, recommendations, or review explanations.
duration: About 5.8s (174f@30fps)
energy: Low (slow dealing beat with zero peaks, kept alive by slow scroll)
---

## Intent
Deliver conclusions one by one so viewers remember each point. However, hiding the source document severs proof and leaves claims floating without origin. This card **keeps the source visible**. The document parks on the left edge and scrolls slowly to show active reading. Every right-hand pill grows directly from that document. Slow pill timing leaves time for full spoken sentences.

## Motion Core
- Park instead of hiding: `seg(t, 0.06, 0.24, E.inOutCubic)` drives `translateX(0→-55%) scale(1→0.92)`. Anchor `transform-origin: 0% 50%` on the left edge so ~35% width stays visible.
- Continuous auto-scroll: drive `translateY(-t * 120)` linearly (~`0.7px/f`) over content taller than its box by `140px+`. Never use modulo `-(t*3 % 1) * 40`, which jumps `40px` every third on non-periodic text.
- Slow pill deal: set three pill cues at `T0 = [0.26, 0.48, 0.70]`, spaced `0.22` apart (~`38f` / `1.27s`). This matches spoken sentence pacing rather than standard UI stagger.
- Pair two curves per pill: `o = seg(t, f, f+0.035, E.outQuad)` sets opacity in ~`6f`. `b = seg(t, f, f+0.062, E.outBack)` drives `translateY(14→0) scale(0.94→1)` with slight overshoot (~`11f`). Early solid opacity softens landing.
- Four-phase captions: start `cs = f+0.05` (~`3f` after landing), appear over `0.02` (`show`), and darken words over `(ce-cs)*0.7` (`inn`). End at `ce = nextStart - 0.03` (last pill `ce=0.98`) and clear over `ce-0.05→ce` (`out`) so one caption shows at once.
- Final pills stay stacked statically (`top = 54 + k*48`) to form a complete summary list.
- Source highlight link: after each pill lands, highlight the matching source sentence left to right (`f+0.06→0.13`). Draw a thin accent line from sentence end to pill left edge (`f+0.04→0.11`). Clear both with the caption.

## Parameters
| Parameter | Typical Value | Behavior |
|-----------|---------------|----------|
| Deal cues | `T0 = [0.26, 0.48, 0.70]`, gap `0.22` (≈38f) | Matches spoken sentence length. Below `0.12` prevents reading word-by-word captions. |
| Park window | `0.06→0.24` (`inOutCubic`) | Finish before pill 1 (`0.26`). Overlapping shows pills arriving over moving paper. |
| Park offset | `translateX -55%` + `scale 0.92`, ~35% visible | Below 25% turns the document into vague trim. Exposing too much crowds `172px` right pills. |
| Pill opacity | `0.035` (≈6f, `outQuad`) | Finishes faster than motion so pills turn solid before landing. Equal windows look flat. |
| Pill motion | `0.062` (≈11f, `outBack`), `y 14→0`, `scale 0.94→1` | `outBack` gives card-table snap. `outCubic` floats passively. |
| Caption delay | `cs = f + 0.05` (≈9f) | Waits until pill lands (`0.062`). Earlier triggers make captions precede their pill. |
| Darken span | `(ce-cs)*0.7` | Uses 70% of visible time for reveal and leaves 30% static reading hold. `1.0` clears text immediately after finish. |
| Auto-scroll | `-t × 120px` constant linear | ~`0.7px/f` hints active reading over `5.8s`. Above `3px/f` steals focus from pills. |

## Known Pitfalls
- Continuous scroll needs content taller than its container by the full travel distance, or blank space shows at the bottom. (Modulo loops work only on strictly periodic tiles.)
- Caption 3 uses `ce = 0.98`, clearing across `0.93→0.98` and leaving only pills at end. Set `ce > 1` and remove `out` to keep caption 3 visible until end.
- Pill coordinates (`left:214px`, `top:54+k*48`, `172px` wide) fit a `480px` canvas beside an ~`87px` parked document. Adjust `PX` when changing park offset so elements never collide.
- Demo pills (`Crash Zoom`, `Deck Deal`, `Logo Sting`) and captions serve as examples. Re-tune `inn` span after inserting real copy because sentence length alters reading speed.
- Pill count stays locked at `3` (`T0.length`). Adding a fourth pill pushes cue 4 past `0.9` without caption time. Shorten sentences instead of forcing 4 pills.
- Caption end `ce` depends on `T0[k+1]`. Moving any cue changes the previous caption duration so captions fill the gap until the next pill.

## Reference Source
demos/ui-entrance/doc-park-left-pill-deal/
(DocParkLeftPillDeal.tsx)
