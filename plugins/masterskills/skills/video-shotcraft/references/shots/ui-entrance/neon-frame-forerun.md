---
name: neon-frame-forerun
summary: A steep-perspective neon frame traces from left midpoint around both edges first. It lights the inner page from black as components drop with shadows, then background echoes extinguish.
use: Dark-theme UI reveal rituals where frame leads content, feature debuts, or neon section openers.
duration: ~0.7s frame trace + ~2.7s page light & drop + ~1s background exit, total 4–4.7s (demo 140f)
energy: Medium-High (three layered actions serving one unified reveal)
tags: effects
---

## Intent
Establish the container before filling content. Twin neon beams race around the frame like runway lights to declare space first. Components then drop onto the brightening page with cast shadows so viewers watch the interface settle inside its frame. Lock all three layers (**frame trace, page light, and component drop**) tightly in time. Finish landings slightly after page lighting so frame glow merges into panel rim light while background tubes switch off.

## Motion Core
- Neon frame: trace a steep-perspective frame from left midpoint using two hot-white heads (`20f`, `swift`). Flash briefly on collision at right midpoint. Stack 4 strokes (wide halo, medium halo, color core, white core) without blur filters for speed and sharpness. Thin the core into a hairline rim after closure.
- Page lighting: reveal page from black (`16–30f`) after closure and brighten (`24–84f` `smooth`). Retract a cold-violet veil left to right as if neon lights the panel.
- Component landing: **true 3D height** inside `preserve-3d`. Suspend components at `translateZ 120–170px` with matching silhouette soft shadows below (higher equals larger, softer, dimmer, and down-right). Apply `brightness` on leaf nodes only, never `filter` or `opacity` on 3D wrappers (which flattens 3D). Drop items over `24f` accelerating descent, staggered `54→104f` top to bottom across sidebar then main region, finishing ~`20f` after lighting.
- Background: 5 depth-echo frames (`translateZ` stepping back and growing) form a neon tunnel. Ignite front to back after closure with deterministic starter flicker. Next, extinguish middle first and ends last (`94–118f`).
- Camera: decelerate `rotateY −30° → −12°` (`0–96f`, `EASE.out`), then drift `1.5°` slowly during hold.

## Parameters
| Parameter | Typical Value | Behavior |
|-----------|---------------|----------|
| Frame trace | `20f` opposing dual heads (`swift`) | Single-head trace resembles manual drawing. Above `30f` delays content too long. |
| Drop height | `translateZ 120–170px`, converging shadows | Ruling: low height and early drops hid shadows completely (v3 round 1 boosted height `1.7x` and delayed start). |
| Drop window | `24f`/item, lands `54→104f`, ~`20f` after lighting | Finishing drops before lighting places UI in darkness. Lagging too far splits into two scenes. |
| Stagger order | Overlapping staggered starts (`EASE.out`, tight then loose) | One-by-one waits failed review (universal drop-timing ruling). |
| Background exit | Middle clears first, `6f` flicker per layer, `7f` gap | Leaving background bright steals hero focus. Turning off together resembles power failure. |
| Drop granularity | Card and row level (brand, 4 nav rows, greeting, 3 cards, 4 tasks) | Finer pieces cost more. Larger chunks read faster. |

## Known Pitfalls
- The demo uses grayscale and placeholder assets. These parameters are initial values, not final production settings. Verify them with real assets before first production use.
- Height-mapped shadow drops define the `clickup` style alongside `graze-face-tour` via shared `FloatWrap` pattern. Invisible shadows ruin the effect.
- Separate role from `brand-frame-snap`. That card snaps a brand frame rhythmically on beat cuts, while this card builds a frame-first lighting ritual.
- An early orbit variant (left-to-right arc camera with simultaneous drop) moved into its own card, `neon-frame-orbit-drop`.

## Reference Source
demos/ui-entrance/neon-frame-forerun/
(NeonFrameForerun.tsx)
Source clip: clickup-30.mp4
