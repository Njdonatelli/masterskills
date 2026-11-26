---
name: rhythm-interrupt-moves
summary: Three instant zero-tween scale jumps punch inward on a fixed center point onto a target metric.
use: Disrupting expected motion continuity for authoritative metric focus. Complements beat-cut-moves (cut spacing).
duration: Style A 135f (approx. 4.5s)
energy: Style A Medium
---

## Intent
Other rhythm cards manage cut density (`beat-cut-moves`) or speed curves. This card disrupts expectations directly by breaking even continuity. Style A (`jump-cut-punch-in`) locks three uninterpolated scale steps (`1x -> 1.6x -> 2.6x`) onto one center point. Godard-style jump cuts command focus onto metrics.

## Style Selection
| Style | Method | Use |
|---|---|---|
| A. `jump-cut-punch-in` | Lock `transform-origin` on target center. Jump three zero-tween scale tiers and flash a `2f` dark tick pulse per jump. | Progressive lock onto core KPIs with documentary authority. |

## Parameters
| Parameter | Typical Value | Tuning Notes |
|---|---|---|
| A. Scale steps | `1.0 -> 1.6 -> 2.6`, hold each at least `35f` | Scale multipliers below `1.5x` look like accidental framing jitter. |
| A. Tick pulse | Full-frame `brightness 0.92` for `2f` at each jump | Jump cuts without tick pulses look like dropped video frames. |
| Ending | Hold final tier completely static for at least `45f` | Abrupt cuts demand extra closing hold time. |

## Known Pitfalls
- Demo tuning used grayscale placeholder assets. Verify parameters with real assets on first production use.
- Never combine with `speed-ramp-freeze` inside the same shot because only one mechanism may alter timeline continuity per shot.
- Pin all three steps to the exact same `transform-origin` on target center. Reframing between steps splits one jump-cut move into three unrelated shots.
- Audio alignment is essential: place one sharp `tick` SFX on every jump frame (`sound-design.md` §4.5).

## Reference Implementation
`demos/rhythm/rhythm-interrupt-moves/JumpCutPunchIn.tsx`
