---
name: radial-wave
summary: A 17×9 dot grid illuminates outward from center and overshoots to 1.5x before settling lit. A bright blue second pulse then sweeps inward from outer edges back to center.
use: System power-on opening beats, or establishing shots for data grids, node maps, and network coverage.
duration: About 3.8s (114f@30fps)
energy: Medium-High (opens with a burst, then holds as a steady low-energy lit base)
---

## Intent
Turn the static fact that many nodes exist into visible action: energy spreads from one source to all nodes. Viewers watch an activation wave ripple outward and leave the array lit for upcoming elements. A reverse pulse then returns to confirm system feedback.

## Motion Core
- Grid `17×9` (`153` dots) uses percentage positions (`left:(c+0.5)/COLS`) so changing counts needs no coordinate rework. Precompute normalized distance `dist = hypot(c-cx, r-cy) / maxD` (`maxD = hypot(8,4)`).
- Wave 1: `seg(t, dist*0.35, dist*0.35+0.18, E.outCubic)`. Stagger starts linearly by distance (`0.35` outer delay) with fixed `0.18` per-dot window so staggered starts drive the wavefront.
- Dot scale uses `w1*(1+0.5*sin(w1*π))`. Each dot swells to `1.5` mid-travel before settling at `1` so overshoot peaks mid-flight instead of at rest.
- Wave 2: reverse offset `seg(t, 0.62+(1-dist)*0.25, +0.15)` starting from outer edges. Pure sine pulse `sin(w2*π)` adds `+0.8` scale and `+0.25` opacity with zero leftover state.
- At pulse peak (`pulse2 > 0.3`), switch color hard to `#b9f2ff` with `0 0 12px #7fd8ff` glow. Keep glow strictly on Wave 2 and solid `#6c8cff` on Wave 1 so both waves stay distinct.

## Parameters
| Parameter | Typical Value | Behavior |
|-----------|---------------|----------|
| Grid size | `COLS=17 / ROWS=9` (`153` dots) | Sets wavefront sharpness. Below `8` columns reduces wave into coarse stepped rings. |
| Wave speed | `dist*0.35` | Inverse wave speed. Raising above `0.5` delays outer dots past shot midpoint. |
| Dot window | `0.18` (≈21f) | Controls wavefront thickness. Below `0.1` resembles a thin scanner line. Above `0.3` illuminates the whole grid together. |
| Overshoot peak | `1+0.5*sin(w1*π)` → peak `1.5` | `0.5` creates visible swell. Removing sine degrades to flat fade. Above `0.8` collides dots with neighbors. |
| Wave 2 timing | Start `0.62+(1-dist)*0.25`, window `0.15`, boost `0.8` | `0.62` adds pause after Wave 1. Below `0.5` tangles both waves into noisy flicker. |
| Lit baseline | `opacity = 0.25 + w1*0.5 + pulse2*0.25` | `0.25` keeps unlit dots visible to establish scale. `0` hides grid size outside the wavefront. |
| Glow threshold | `pulse2 > 0.3` switch color + glow | Hard switch rather than gradient. Lower values stretch bright frames. Values near `0` pop abruptly. |

## Known Pitfalls
- Wave origin sits fixed at geometric center (`cx=(COLS-1)/2, cy=(ROWS-1)/2`). Moving the origin to a corner or node requires updating `cx/cy` and `maxD` together. Otherwise normalized distance exceeds `1` and skips outer dots past `t=1`.
- Final frame does not stop still: center dot (`dist=0`) runs Wave 2 across `0.87→1.02` (`pulse2≈0.41` glowing at `t=1`). Pull Wave 2 start inside `0.85` for exact end holds or loops.
- Dot `width:10px` pairs strictly with `margin:-5px` for centering. Update negative margin whenever resizing dots, or the grid shifts down-right by half a dot.
- Color scheme relies on two blues (`#6c8cff` base / `#b9f2ff` peak) plus glow on `#0a0b10` dark ground. Brightness pulses disappear on white backgrounds.

## Reference Source
demos/ui-entrance/radial-wave/
(RadialWave.tsx)
