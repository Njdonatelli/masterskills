---
name: icon-field-colorize
summary: A grid of grayscale icons staggers across the screen, holds briefly, then brand-color bands sweep downward to illuminate the entire field at once.
use: Opening sequence that lays out broad product capabilities before activating brand colors. Fits feature grids, ecosystem overviews, or pre-logo openers.
duration: Stagger ~45f + hold ~10f + colorize 12-45f + final hold; total 3-6s (demo 170f: 30f colorize + title lockup + 1s end hold)
energy: Medium (staggered buildup followed by one single color-wave burst)
tags: ui-entrance, outro
---

## Intent
Establish breadth first using grayscale. Over a hundred small icons stagger onto screen so grayscale keeps them as texture without stealing focus. Pause briefly so viewers register the full grid, then sweep brand-color bands downward to illuminate the scene. Never flip every icon on the exact same frame. Frame analysis of the reference clip shows color bands sweeping downward sequentially within `approx. 0.5s` (blue across the field, then orange, green, and red on lower rows). Directional waves convey activation, whereas a single-frame switch looks like swapping an image.

## Motion Core
- Grid layout: `150-200` small icons with half-step horizontal row offsets across `3-4` grayscale levels. Use `mulberry32` for group, shade, and glyph selection. The demo mounts icons inside dark rounded keycaps (warm black body, hairline border, top rim light, dark gray glyph) that become glowing solid color tiles with dark glyphs when energized.
- Group entrance order by radial distance from screen center (`75%`) plus deterministic noise so the grid spreads outward from center.
- Entrance: `10` staggered batches (`4.4f` batch interval, up to `3f` per-icon jitter). Each icon enters with `0.6->1.06->1` overshoot scale and `10px` upward travel.
- Pause (`approx. 18f`) so the filled field reads clearly. Dim the field by `12%` over the final `10f` for anticipation, then restore full brightness as the first wave hits.
- Colorize: multiple color waves travel downward at `approx. 1.4f` per row, `0.25f` column tilt, and `<= 1.5f` random jitter to slant the wave front. Later waves recolor lower row bands to form horizontal color tiers.
- Per-icon flip (`4f`): clip the new color downward from top to bottom matching wave direction (no alpha blend), paired with a `1.22x` sine pop. Follow immediately with a `5f` screen-blend white flash and bloom overshoot on the wave front.
- Light spill: each energized row tints the stage behind it with a matching horizontal glow band scaled to energized row ratio.
- Title lockup: after lights stabilize, add a central dark radial scrim (keeping perimeter lights bright). Reveal the `video-shotcraft` kicker and two-line `132px` headline `"Every shot, / one place."` word by word. Keep line 2 inside the dark scrim width so text never collides with bright keys.

## Parameters
| Parameter | Typical Value | Tuning Notes |
|---|---|---|
| Icon count | `170` (`17x10` at 1080p, `108x106` pitch, `66px` keycap) | Below `100` loses the dense field look. Above `250` makes pops too small to notice. |
| Entrance length | `approx. 48f` (`10` batches x `4.4f` + `7f` final fade) | Faster reads as an instant flash. Over `60f` delays the payoff too long. |
| Wave duration | `approx. 12f` in reference clip, `approx. 30f` in demo | Faster feels more energetic. Stretch only for slow instructional pacing. |
| Wave bands | `4` waves in one warm ramp (gold, amber, orange, coral) | A single-color wave works well. Four unrelated hues read like a rainbow; tonal steps read as one brand. |
| Row delay | `1.4f/row` + `0.25f` column tilt | Above `3f/row` looks like a line scanner. `0f` looks like an instant image swap. |
| Flip pop | `1.22x` sine over `4f` + downward clip fill | Without pop, the wave front disappears. Above `1.4x`, adjacent keys collide. |

## Known Pitfalls
- Demo tuning used hand-drawn simple icons. Verify parameters against real assets on first production use.
- Do not cross-fade icon colors using opacity. Semi-transparent warm hues over dark keycaps pass through muddy olive gray. Always use a downward clip wipe, and fire the white flash only after full color coverage.
- Never flip all icons simultaneously. Frame inspection of `bear-app` (`25fps`) confirmed sequential downward color waves completing inside `0.5s`.
- Use recognizable solid silhouettes (heart, star, bolt, check). Abstract colored squares lose the capability-catalog meaning.
- Separate from `theme-switch-moves`: that card demonstrates UI light/dark mode switches, whereas this card illuminates a decorative icon field without UI state logic.

## Reference Implementation
`demos/opening/icon-field-colorize/IconFieldColorize.tsx`
Source reference: `bear-app.mp4` (`approx. 0.0-3.0s`)
