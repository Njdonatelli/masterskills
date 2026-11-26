---
name: vertical-word-roll-blur-cycle
summary: A vertical wheel replaces the trailing word across 3 rolls of 0.55s (`0.7·outQuint + 0.3·outBack`). Neighbor rows receive vertical blur and gray dim by distance while the center word shifts to accent color upon landing.
use: "Single-line \"Crafted for ___\" or \"Built for ___\" audience lists on light backgrounds."
duration: About 5.0s (150f@30fps, static hold, 3 rolls, full group opacity fade at end)
energy: Medium (three steady beats without spikes)
---

## Intent
A vertical wheel beats plain opacity swaps for trailing words because it conveys **direction** and signals more choices follow. Two cues define this shot. First, **vertical blur** dims adjacent rows for drum depth of field. Second, **accent tinting** marks landing as gray turns to accent color. Keep the stem (`"Crafted for"` in demo) completely still so eyes stay locked on the wheel.

## Motion Core
- Accumulate position `p` across `3` windows: `STEPS = [0.16, 0.36, 0.56]`. Each window spans `0.11` (≈`16f`, ~`0.55s`) with `0.09` static pause between steps.
- Blend two curves per step: `0.7·E.outQuint(u) + 0.3·E.outBack(u)`. `outQuint` gives mechanical fast-start braking, while `outBack` adds a subtle rebound click at landing.
- Position the reel via `translateY(ROW - p·ROW)` with `ROW=44px` and mask height `ROW·3 = 132px`. Showing `3` rows ensures the active word always lands in row `2`.
- Drive three channels from distance `d = |i - p|`:
  - Blur: `3d` for `d<1`, `3 + 2·min(d-1,1)` for `d≥1` (max `5px`). Demo applies vertical-only SVG `feGaussianBlur stdDeviation="0 b"`, plus up to `4px` velocity blur (`0` at rest).
  - Opacity: `1 - 0.65d` for `d<1`, else `max(0.1, 0.35 - 0.23(d-1))`.
  - Color: `mixHex(ACCENT_DIM, ACCENT, clamp01(1 - 2.4d))`. Values above `d>0.42` stay dim, so words shift to accent color only at landing.
- Drop opacity of the entire group (stem and wheel) across `seg(t, 0.9, 0.985)` so no residue carries into the next shot.

## Parameters
| Parameter | Typical Value | Behavior |
|-----------|---------------|----------|
| Word list | `4` words (`Launches`→`Demos`→`Promos`→`Every Shot`), `3` rolls | End on the widest concluding word after `3` examples. Above `5` feels repetitive. Below `3` hides list rhythm. |
| Timing beats | `[0.16, 0.36, 0.56]`, window `0.11` (≈`16f`) | Leaves `0.09` (≈`13f`) read holds between steps. Tighter pacing prevents reading. Above `0.18` overlaps two words too long. |
| Curve blend | `0.7·outQuint + 0.3·outBack` | `outQuint` drives mechanical braking while `outBack` adds tactile snap. Pure `outQuint` resembles flat digital scroll. |
| Row / mask | `ROW 44px`, mask `44×3`px, width `190px` | Showing `3` rows creates drum depth. `1` row resembles a plain fade. Widen `190px` mask if words grow longer. |
| Neighbor blur | `3px` adjacent, `5px` max, vertical axis only | Signals drum depth. Without blur it resembles flat text translation. Above `8px` turns neighbors into gray smudges. |
| Landing tint | `1 - 2.4d` mapping `ACCENT_DIM→ACCENT` | Factor `2.4` holds gray until arrival. Below `1.5` tints words too early mid-scroll. |
| Font specs | Stem and wheel both `30px/800`, `letter-spacing:-.5px` | Match exactly. Larger wheel text breaks sentence unity into two separate graphics. |
| Exit fade | `seg(t, 0.9, 0.985)` whole group | Holds ~`40f` static on final word before clearing. Skipping hold wastes the list. |

## Known Pitfalls
- The demo uses grayscale and placeholder assets. These parameters are initial values, not final production settings. Verify them with real assets before first production use.
- **Mask width fixes at `190px`.** Ensure the longest phrase (demo `"Every Shot"` with `white-space: nowrap`) fits without clipping. If all words are short, blank right space pushes visual balance left. Re-measure whenever copy changes.
- Keep word lengths uniform. Unlike `pill-chip-slot-cycle-handled`, this card keeps mask width fixed, so length jumps over `2x` isolate short words awkwardly.
- Keep the stem stationary. Demo uses `flex + gap:14px` safely only because mask width stays constant. If adapting to variable width, pin the stem left with absolute positioning so the stem never jumps sideways.
- Because `p` sums three windows, windows must never overlap. Overlapping windows jump two rows in one frame.
- Separate role from `pill-chip-slot-cycle-handled`. That card uses a dark adaptive pill and ghosts (badges), while this card uses a fixed bare wheel (sentence words). Keep at most one per video. Sync each landing to a light click alternating dual samples (`sound-design.md`).

## Reference Source
demos/typography/vertical-word-roll-blur-cycle/
(VerticalWordRollBlurCycle.tsx)
