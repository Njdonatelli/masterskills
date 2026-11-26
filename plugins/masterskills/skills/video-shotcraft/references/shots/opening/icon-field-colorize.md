---
name: icon-field-colorize
summary: Grayscale icons stagger across the screen and hold briefly. Then brand-color bands sweep downward to illuminate the whole field.
use: Opening sequence showing broad capability icons before brand colors ignite. Suits feature grids, ecosystem overviews, or pre-logo openers.
duration: Stagger ~45f + hold ~10f + colorize 12-45f + final hold (3-6s total, demo 170f)
energy: Medium (staggered entrance followed by one single color-wave burst)
tags: ui-entrance, outro
---

## Intent
Establish breadth first using grayscale. Over a hundred icons stagger onto screen so grayscale keeps them as subtle background texture. Pause briefly so viewers register the full grid. Then sweep brand-color bands downward to illuminate the entire field. Never recolor every icon on one frame. Reference inspection (`bear-app`, `25fps`) proved sequential downward waves finish inside `approx. 0.5s`, showing activation instead of an image swap.

## Motion Core
- Grid layout: `150-200` icons on half-offset rows across `3-4` grayscale shades. Use `mulberry32` for batch, shade, and glyph selection. Demo icons sit inside dark rounded keycaps (warm black, hairline border, top rim light, dark gray glyph). Energized tiles turn solid color.
- Order entry batches by radial distance from screen center (`75%`) plus deterministic noise so the grid radiates outward.
- Entry: `10` batches staggered every `4.4f` (`<=3f` per-icon jitter). Each icon enters with `0.6->1.06->1` overshoot scale and `10px` upward travel.
- Hold (`approx. 18f`) so the filled field reads clearly. Dim the field `12%` across the final `10f` for anticipation, restoring full brightness as wave 1 hits.
- Colorize: multiple waves march downward at `1.4f` per row, `0.25f` column tilt, and `<=1.5f` jitter to slant the wave front. Later waves recolor lower bands into horizontal tiers.
- Per-icon flip (`4f`): wipe new color downward (zero alpha blend) with a `1.22x` sine pop. Follow immediately with a `5f` `screen` white flash and bloom overshoot on the wave front.
- Light spill: energized rows tint the stage behind them with horizontal glow bands proportional to active icon count.
- Title lockup: once lit, overlay a central dark radial scrim while keeping perimeter tiles bright. Reveal the `video-shotcraft` kicker and two-line `132px` headline `"Every shot, / one place."` word by word. Keep line 2 inside the scrim width.

## Parameters
| Parameter | Typical Value | Tuning Notes |
|---|---|---|
| Icon count | `170` (`17x10` at 1080p, `108x106` pitch, `66px` keycap) | Below `100` loses dense field texture. Above `250` shrinks icons past readable pop size. |
| Entry length | `approx. 48f` (`10` batches x `4.4f` + `7f` final fade) | Faster reads as an instant flash. Over `60f` delays the payoff too long. |
| Wave duration | `approx. 12f` in reference clip, `approx. 30f` in demo | Faster adds energy. Stretch only for slow instructional pacing. |
| Wave bands | `4` waves across one warm ramp (gold, amber, orange, coral) | Single-color waves work well. Four unrelated hues look rainbow-like, whereas tonal steps match one brand. |
| Row delay | `1.4f/row` + `0.25f` column tilt | Above `3f/row` looks like a line scanner. `0f` looks like a static image swap. |
| Flip pop | `1.22x` sine over `4f` + downward clip wipe | Without pop, the wave front disappears. Above `1.4x`, adjacent keys collide. |

## Known Pitfalls
- Demo tuning used hand-drawn simple icons. Verify parameters on real assets before production.
- Never cross-fade icon colors with opacity. Warm colors blending over dark tiles turn muddy olive gray. Use a downward clip wipe and trigger white flashes only after full color coverage.
- Never flip all icons on one frame. Frame analysis of `bear-app` (`25fps`) verified sequential downward color waves inside `0.5s`.
- Choose recognizable solid shapes (heart, star, bolt, check). Abstract squares lose the capability-catalog meaning.
- Separate from `theme-switch-moves`: that card demonstrates UI light/dark switches, whereas this card illuminates a decorative icon field.

## Reference Implementation
`demos/opening/icon-field-colorize/IconFieldColorize.tsx`
Source reference: `bear-app.mp4` (`approx. 0.0-3.0s`)
