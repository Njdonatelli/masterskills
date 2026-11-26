---
name: impact-feedback
summary: Two hit-feedback shots: hit-counter freezes 2 frames per slam with floating numbers and combo ticks, and anime-impact flashes 3 negative frames with speed lines
use: Landing hit effects layered onto heavy element slams or crash-zoom stops, picked by desired strength
duration: n/a (modifier layered onto landing moves, exact frame counts sit in the Parameter Table)
energy: High (instant shock)
---

## Intent
Elements that slam into place without a hit response feel like flat slides.
Following Vlambeer game-juice timing and anime impact frames, pausing time on contact transfers physical weight to viewers.
Style B stacks `2f` hit-stops, floating saved-time digits, and rising combo text across a card sequence.
Style C hits hardest at a climax: `3f` of inverted negative contrast, radial speed lines, and red-cyan shift.

## Two-Style Table
| Style | Method | Use |
|----|------|------|
| B `hit-counter` | Slam three cards with a `2f` global freeze, floating value digits moving to card footers, and escalating `×N` combo jumps. | Game-style multi-feature chains highlighting rapid value |
| C `anime-impact` | Flash `3f` full-screen negative invert, radial speed lines, and red-cyan shift at a `crash-zoom` stop, clearing all on `f4`. | Single peak climax punch for top strength |

## Parameter Table
| Parameter | Typical Value | Tuning Notes |
|------|--------|----------|
| B Timing | Cards spaced `28f` apart (`30/58/86` anim), `10f ease-in(quad)` drop, `2f` global freeze | Even spacing builds clear combo rhythm. Freeze background motion too. |
| B Float numbers | Spawn mid-lower card (`scale 1.45→1`), float `150px` past top, fade `12f` after `4f`, `88/104/124px` | Fades past `16f` overlap the next hit. Starting above top edge hits the corner counter. |
| B Combo text | Scale `1.3/1.45/1.6`, `rotate -2/-4/-6°`, `140/166/196px`, `exp(-t/2.4)` settle, three heat bars | Rising scale and font size sell each stronger hit. |
| C Crash zoom | `6f` dip to `0.985`, `6f ease-in(cubic)` to `2.25x`, centered with sampled blur + sharp core | Follow `crash-zoom-punch` tuning rules. |
| C Impact frames | `3f` `invert(1) grayscale(1) contrast(1.45)`, `34` wedges + `22` needles, `±8px` red/cyan `screen`, clear `f4` | Three frames hit the sweet spot. By `f4` viewers examine the negative art and break the effect. |
| C Shake decay | Start `6px` shake at `f4` (`τ≈2.2f`), settle by `~12f` | Keep initial shake past the visible threshold. |

## Known Pitfalls
- Parameters come from grayscale placeholder tuning and are not final. Verify them with real assets on first live use.
- Freeze the **entire world** during Style B hit-stops (via shared remapped frame `df`) including background scroll. Drive flash overlays from real frame `f`.
- Never pair Style B or Style C frame remapping with `speed-ramp-freeze` in one shot because competing remaps collide.
- Limit Style C negative frames to one climax on light paper themes. Sync an impact sound to the exact first negative frame (`sound-design`).
- Avoid Style B game-combo framing (damage numbers, `×N` counters) on strictly formal enterprise products.
- Add accumulated freeze frames to Style B schedules (`realHit = animHit + priorFreezeFrames`, `HITS_REAL` in demo).

## Reference Code
demos/effects/impact-feedback/
(AnimeImpact.tsx / HitCounter.tsx)
