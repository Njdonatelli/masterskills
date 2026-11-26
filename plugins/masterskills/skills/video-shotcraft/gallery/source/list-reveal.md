---
name: list-reveal
summary: Six vertical menu rows stagger every 10f via scale-led landing with gentle overshoot. Meanwhile, the parent list container drifts upward continuously at constant speed on an independent layer.
use: Navigation, sidebar, or settings panel entries, UI self-build beats, or low-energy beds under voiceover.
duration: About 4s (120f@30fps)
energy: Low (steady beat without peaks, constant drift avoids static freeze)
---

## Intent
Staggered list entries turn rigid when rows freeze right after landing, leaving dead pauses between steps. This card adds slow continuous drift on the parent container decoupled from item entries. Rows lock into slots locally while the panel breathes continuously, keeping text legible and every frame alive.

## Motion Core
- Decouple both layers: drive container `translateY(DRIFT/2 − DRIFT·f/(N−1))` from global frame time (`96px` at 1920 native, `+48 → −48`, ≈`0.8px/f`). Each item reads its own local window with zero cross-coupling.
- Stagger rows at `2 + i·10f` across `24f` windows. `10f` runs slower than standard cascades so viewers read each label. `24f = 2.4 × stagger` keeps `2–3` rows overlapping in flight.
- Scale leads landing: combine `scale(0.82 → 1)`, `translateY(44 → 0)`, and `8px → 0` focus blur. Rows sharpen and expand into place instead of flying from far below.
- Subtle overshoot `bezier(0.3, 1.18, 0.5, 1)` (~`1.5%`) turns stiff stops into soft locks.
- Follow-through: icons settle `2f` later, right shortcuts and badges settle `4f` later. Opacity hits `1` at `45%` travel (`min(1, lin·2.2)`).
- Highlight only the active row (`Home`): solid porcelain fill plus one light sweep after landing (Q4). Keep inactive rows on dark graphite with hairlines.

## Parameters (Demo Uses 1920×1080 Native Coordinates)
| Parameter | Typical Value | Behavior |
|-----------|---------------|----------|
| Item count | `6` (`Home`…`Sign out`) | Item 6 starts `52f` and lands `76f`, leaving ~`44f` closing read hold. Past `8` items, tighten stagger. |
| Stagger | `10f` per row | `10f` supports per-row reading. `4f` groups into one burst. `16f+` breaks rhythm. |
| Row window | `24f` | `2.4x` stagger overlaps neighbors continuously. Equal lengths split into isolated one-by-one beats. |
| Start scale | `0.82` | Large enough to resemble a menu row immediately. Below `0.5` resembles an abrupt zero pop. |
| Start offset / blur | `44px` / `8px` | Keep offset under row pitch (`92px` height + `14px` gap) so entering rows never cross neighbors. |
| Overshoot | Soft `back` ~`1.5%` | Keep barely visible. Heavy springs across `6` rows shake cheaply. |
| Container drift | Full-clip constant `96px` (≈`0.8px/f`) | Doubles row travel at 1/10th speed so canvas breathes. Matching row speed merges both layers into one jump. |
| Opacity slope | `min(1, lin·2.2)` | Lowering slope to `1` creates muddy overlaps on dark grounds. |

## Known Pitfalls
- Continuous drift finishes at `−48px` instead of `0`, so **start and end frames do not loop**. Replace constant drift with a return curve when looping or matching positions into the next shot.
- Recompute stagger whenever item count changes: last item starts `2 + (n−1)·10f` plus `24f` window. Keep `≥30f` closing margin.
- `700px` rows use `nowrap` labels. Longer English or Chinese labels hit right shortcuts unless widened. Total height (~`644px`) drifts across `y 188–928`. Check safe zones before adding rows.
- Upward drift matches upward item direction (`44px→0`) intentionally for flow, provided an order-of-magnitude speed gap separates both layers.
- Delay the right headline until half the list arrives (`46f`) so opening frames hold one focus (Q5).
- Monochrome line icons keep only the active row solid and badge accented. Light themes require re-tuning stroke contrast and shadows.

## Reference Source
demos/ui-entrance/list-reveal/
(ListReveal.tsx: `graphite` dark background, left sidebar list beside `120px` right headline)
