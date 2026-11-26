---
name: card-flip-reveal
summary: Feature cards rotate 180 degrees on Y, catch an angle-driven highlight on the side edge, and reveal bold back metrics.
use: Paired "feature to outcome" narrative across a row of cards revealing individual KPI results.
duration: 150f total (approx. 5s including hold: 4f anticipation + 16f flip + ~10f spring settle per card, staggered 12f)
energy: Medium-high
tags: data
---

## Intent
Unlike `wipe-transitions` (`blinds-slice` page transitions), this card flips individual semantic pairs. Each card binds one feature UI on its dark front to the corresponding outcome metric on its bright back. Rotating becomes a visual answer to "so what?", and staggering three cards builds a sequence of results.

## Motion Core
- Set `perspective 1600px` with `transformStyle preserve-3d` and `backfaceVisibility hidden` on both faces, pre-rotating the back face `rotateY(180 deg)`.
- Three-stage flip: `4f` anticipation (`-10 deg` backward rock, `ease-out`), then `16f` rotation (`bezier(0.55,0,0.3,1)`) to `194 deg` (`14 deg` overshoot). Physical `spring` (`damping 15`) settles to `180 deg`. Lift `translateZ` up to `60px` on a sine curve mid-turn.
- Angle-driven lighting: darken faces away from front via `(1 - |cos(theta)|)` (`0.55` dark front, `0.4` bright back). Sweep a narrow highlight across `56 deg -> 124 deg` peaking at `90 deg` (edge-on) as physical reflection rather than a decorative glint.
- Polarity shift: dark `graphite` front UI cards flip into bright porcelain result posters. At landing, `158px` metrics contract `1.08->1`, labels rise `4f` later, and `"Before / With ..."` comparison bars shorten.
- Floor reflection: stand cards on a dark specular floor with synced `scaleY(-1)` vertical reflections (`26%` mask fade, `0.22` opacity) and contact shadows scaled by `|cos(theta)|`.
- Stagger `12f` per card, hold static `>=40f` after the final card lands (`78f` after `72f` in demo), and advance `1->1.03` gently overall.

## Parameters
| Parameter | Typical Value | Tuning Notes |
|---|---|---|
| Flip duration | `4f` anticipation + `16f` flip + `~10f` spring | Under `14f` hides edge reflection. Over `28f` feels sluggish. Removing anticipation feels snapped instead of flipped. |
| Overshoot | `194 deg -> 180 deg` (`14 deg`), `spring` `damping 15` | Zero overshoot feels rigid. `damping` below `12` bounces visibly twice and looks rubbery. |
| Lighting | Face shade `<=0.55` + edge highlight peaking at `90 deg` | Misaligned peaks look like texture glitches. Omitting face shading makes highlights look pasted on. |
| Stagger | `12f` per card, max `4` cards | Simultaneous flips flatten multi-card cadence into one single wall turn. |
| Back layout | Large number (`150-170px`) + 1-line label + max 1 bar pair | Avoid dense UI on backs because focus lasts one beat. Strings like `"-41%"` clip past edges over `160px`. |
| Ending | Static hold at least `40f` after last card lands | Follow Rule R1. |

## Known Pitfalls
- Demo tuning used grayscale placeholder assets. Verify parameters with real assets on first production use.
- Pair fronts and backs causally (interface -> metric outcome). Unrelated backs turn flipping into empty decoration.
- Rendering live captures on both faces adds render weight. Split into separate `Sequence` blocks when flipping four or more screenshot cards.
- Sound cue candidate: place one sharp physical snap (`sound-design.md` §4.5) on each card settle beat.

## Reference Implementation
`demos/transition/card-flip-reveal/CardFlipReveal.tsx`
