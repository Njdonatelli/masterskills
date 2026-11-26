---
name: research-card-stack-scroll
summary: Dark research cards enter center stack every 12f with 1-frame squash. Only the top card stays sharp. Underlying cards step diagonally down-right, dim, and blur into a matched grid.
use: Proof of high document volume ("read massive sources / processed many files") for research, search, or batch tools.
duration: About 4.8s (144f@30fps)
energy: Medium-High (constant rapid beat with steady pressure and zero bursts)
---

## Intent
Showing 13 cards together resembles a static wall. Turning them into a stream conveys continuous throughput. One card enters, stays sharp as the active top card, then sinks into a blurring pile. A background grid scrolling at matching velocity provides a speed anchor. Otherwise sinking resembles shrinking in place.

## Motion Core
- Drive timing in raw frame numbers rather than normalized `t`. Set `F=144` and `e = t*144 - i*12`, locking entry, stack drift, and depth on `PER=12` frames per beat.
- Entry spans `6` short frames (`seg(clamp((e+6)/6), 0, 1, E.outCubic)`). Launch early at `e=-6` (`6f` before beat) with `translateY(-40→0)` and `scale(0.94→1)`.
- Landing squash: during `e ∈ [0, 1.6)`, multiply y scale by `0.97` for `1.6f`. Brief squash conveys physical impact without rubberiness.
- Stack drift: after landing, offset `drift = e/12*30` downward `30px` and right `XOFF=9px` per beat. Angling the 13-card stack diagonally shows layered physical thickness.
- Depth decay: `depth = min(1, drift/(30*3))` completes within 3 beats (`blur(depth*4)`, `brightness(1-depth*0.25)`). Then fade opacity to `0` across `(drift-30*3.2)/(30*1.6)` to recycle cards.
- Exclusive focus: `focus = floor(f/12)`. Only card `i === focus` shows body lines (`opacity:1` for author and 4 abstract bars). Other cards set body `opacity:0` and show titles only so one card stays legible.
- Background grid: `translateY((f/12*30*S) % 24)` uses `GAP=30` to lock grid speed to stack drift, wrapping smoothly at `24px`.

## Parameters
| Parameter | Typical Value | Behavior |
|-----------|---------------|----------|
| Beat period | `PER=12` frames/card, `13` cards | `12f` is the rapid-reading floor. Below `8f` hides titles. Above `20f` loses volume pressure. |
| Entry span | `6f` (`outCubic`), `-6f` lead-in | Half of beat period so each card lands before the next starts. `≥ PER` overlaps two flying cards. |
| Entry delta | `translateY(-40→0)`, `scale 0.94→1` | `40px` against `96px` card height feels like settling rather than distant travel. Wider scale resembles modal popups. |
| Landing squash | `1.6f`, y scale `×0.97` | `3%` gives subtle weight. Above `6%` or `3f` stretches like rubber. |
| Stack axis | `y+30px`, `x+9px` per beat | `9/30` ratio creates layered thickness. Zero `x` hides stack depth straight underneath. |
| Depth decay | `depth = drift/90`, blur `0→4px`, brightness `1→0.75` | Decays across `3` beats (`90px`) so ~`3` cards stay half-legible. Longer decay crowds the frame with blurry cards. |
| Recycle window | Opacity drops from `drift > 96px` over `48px` | Too early vanishes mid-screen. Too late leaves all `13` blurred nodes active. |
| Logical canvas | `420×250` scaled via `scale(min(W/420, H/250))` | Fixed logical units (`296×96` card, `9.5px` type) adapt across sizes without layout shifts. |

## Known Pitfalls
- Card count binds to beat period: `13 × 12 = 156f > F=144`. Thus the last two cards remain mid-entry at `t=1` without a static end frame. Cap cards at `F/PER - 1` (`≤11` at `12f` beat) if requiring a static end hold.
- `focus = floor(f/12)` hits `12` at `f=144` (the last card). Check `focus` bounds whenever changing card counts or beats so the stack never lacks a sharp top card.
- Time constants assume `F=144` (`fr=f/F`). Update `F` alongside total duration so beats never stretch past `12f`.
- Demo uses 13 paper titles with `preprint:24xx` IDs and deterministic `rand(i*5+k)` bar widths. Replace with real titles and avoid `Math.random`.
- Contrast relies on dark cards (`INK` fill, `#2A2A2A` stroke) over `#FAFAFA` paper. Light card fills hide `brightness(0.75)` depth stepping and need opacity or desaturation decay instead.

## Reference Source
demos/ui-entrance/research-card-stack-scroll/
(ResearchCardStackScroll.tsx)
