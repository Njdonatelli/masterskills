---
name: cloner-depth-echo
summary: A hero card stamps out 7 semi-transparent clones staggered diagonally into Z-depth. After a brief hold, all clones accelerate back into the hero card and trigger a 1.06x bounce.
use: Multi-copy, multi-tenant, scale, or batch-processing claims ("one equals many" in one shot).
duration: 138f (about 4.6s)
energy: Medium (showcase and collapse pattern)
---

## Intent
This card converts Spline and C4D Cloner effects into UI motion. One hero card stamps 7 trailing clones evenly along Z (`250px` pitch, opacity `100%→28%`, receding into outlines). After ~32f so viewers count the queue, all clones accelerate (`ease-in`) into the main card with a `1.06x` rebound. The demo grounds "one equals many" in a `video-shotcraft` render card (`launch-film`). Eight shots brighten at merge under `"One prompt. / Eight shots."`. Unlike `depth-layer-moves` parallax, this replicates **one object** to express scale rather than space.

## Parameters
| Parameter | Typical Value | Behavior |
|-----------|---------------|----------|
| Depth array | True 3D `perspective 1500`, top-left vanishing point `(360,120)`, clones at `translateZ = −250·idx`, `dx=−58·idx`, `dy=−6·idx` | **Critical rule:** pure `translateZ` centered hides clones behind the hero card. Offset the vanishing point toward a corner to expose the diagonal queue. |
| Clone count / step | `7` clones / `250px` pitch | Below 5 hides depth volume. Above 9 blurs the tail into clutter. |
| Depth decay | Linear opacity `100%→28%`, accent outlines only on rear cards, `0→1.6px` depth blur | Fading fill into outlines proves depth. Keep top bar, sparkline, and shot number only on clones. Drop large digits that blur into overlapping noise. |
| Fan / collapse | Spring outward staggered `2.2f`/clone (`damping 15`, 1 soft overshoot), collapse together in `10f` `ease-in` with velocity blur | Asymmetric timing is deliberate. Staggered fanning feels like copying. Simultaneous collapse feels like merging. |
| Hold | `32f`, 2% slow camera advance + subtle parallax drift | Too short prevents counting clones. Zero drift freezes the frame flat. |
| Merge impact | Hero `sin` pulse `1.06x` + accent stroke glow (`14f` decay), shot pips brighten, counter springs | Collapse without bounce resembles a plain opacity drop. Bounce supplies physical mass. |
| Counter | Bottom-left `260px` `"×N"`, ticks per clone (`5f`, outgoing digit lifts and vanishes with vertical blur) | Quantifies scale with a live number. Never apply `overflow` clipping on rolling digits, or bloom clips into rectangular boxes. |

## Known Pitfalls
- The demo uses a custom `video-shotcraft` render card (`lime` dark theme). These parameters are initial values, not final production settings. Verify them with real assets before first production use.
- Render clones back to front for accurate depth sorting, and unmount nodes when opacity `≤ 0.005`.
- Two sibling 3D concepts failed review (thick slab turntable rejected, corridor needed rework). Pure display 3D cameras struggle here. This card passes only because fan-and-collapse tells a clear story. Never turn it into a static 3D display.
- Sound: sync faint staggered clicks during fan emission, and play an upward `whoosh` on collapse. End with one solid low thud on merge impact.

## Reference Source
demos/ui-entrance/cloner-depth-echo/
(ClonerDepthEcho.tsx)
