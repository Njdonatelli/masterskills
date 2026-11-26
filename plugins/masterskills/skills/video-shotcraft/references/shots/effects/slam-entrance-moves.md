---
name: slam-entrance-moves
summary: Three high-energy slam entries: kanada-perspective-snap whips a skewed card flat, score-slam drops heavy KPI numbers, and impact-burst-kit shoves neighbor cards
use: Peak hero card or KPI entries where impact itself leads the beat (use impact-feedback for post-landing hit effects)
energy: High
duration: 6–22f move + ~16f settle + >=45f hold per style (demo: A 120f / B 135f / C 140f)
tags: ui-entrance
---

## Intent
This card adds heavy impact beyond `deck-deal-flyin` speed across three styles.
Style A (`kanada-perspective-snap`) whips a card in with steep anime perspective and snaps it flat on landing.
Style B (`score-slam`) drops an oversized `2.6×` KPI card straight down with a synced ring, sparks, flash, and shake.
Style C (`impact-burst-kit`) adds a radius-timed shockwave that shoves settled neighbor cards `34px` outward with damped rebound.

## Three-Style Guide
| Style | Method | Use |
|----|------|------|
| A `kanada-perspective-snap` | Whip `perspective 260→1800px`, `rotate3d 62°→0`, `scale 1.8→1` over `18f` (flattening late), overshoot `+6°`, and fire speed lines. | Agile anime-style hero card reveal |
| B `score-slam` | Drop a `scale 2.6 / rotate 5°` card (`6f ease-in(quad)`). Fire shock ring, sparks, shake, and flash, then drop digits `3/6f` late. | Heavy KPI or scoreboard number reveals |
| C `impact-burst-kit` | Drop hero into an empty slot with Style B's kit. Shove neighbor cards `34px` outward (`±3.5°` tilt) as the ring passes. | Full-page shake showing impact across existing layout |

## Parameter Table
| Parameter | Typical Value | Tuning Notes |
|------|--------|----------|
| A Whip curve | `18f`: `translateX -1350→0` (`EASE.snappy`), `perspective/tilt/scale` on late `bezier(.62,0,.3,1)` (`16f`), `SpeedBlur` (`0.2×`, `<=26px`) + `7` speed lines | Faster than `12f` hides fisheye warp, and slower than `24f` loses punch. Delay tilt settle behind X travel. |
| A Snap settle | `rotateY +6°` (`15–20f`) -> `spring(damping 16)` -> `0` + `2f 8px` shake + `48` lines (`9f`) + text `3f` late | The snap lives in the overshoot rebound. Remove focus lines by `10f` so they never look like stickers. |
| B Hover & drop | `0–9f` float (`2.75→2.6`, `10px` blur, translucent) -> `9–15f ease-in(quad)` to `0.965` -> `spring(damping 14)` to `1` | `ease-out` feels like placing a card, whereas `ease-in` feels like dropping weight. |
| B Shock kit | Ring `120→1500px/16f` (`9→1.5px` white + gold glow), `14` foil shards (`280–580px`), `16` sparks, `18px` `5f` shake, `2f` flash | Smaller `720px/8px` values failed render tests. Avoid solid black rings or square chips. |
| B Curve split | Expand ring/debris via `out-cubic` and fade via linear frame time | Using `out-cubic` for fade erases particles before they cross frame. |
| C Neighbor hit | Wave hit frame by distance (`100→1100px/16f`, `514px ≈ +3f`), `cos(t/2)·e^(-t/8)` clamped `40f`, with speed blur | Delaying neighbor shoves `~3f` proves wave travel instead of whole-page jitter. |
| C Slot hover | `0–16f` lift `20px` (`scale 1.55→1.6 smooth`) + slot shadow -> `16–22f ease-in(cubic)` slam into slot | Keep pre-drop motion within `30px` lift so the card never looks stuck. |
| Depth blur | Near-lens blur (`B <=10px`, `C <=7px`), sharp at landing | Sharp near-camera cards lose depth distance. |
| End hold | `>=45f` complete stop after all waves settle | Double normal holds after heavy slams (match `beat-cut` A). |

## Known Pitfalls
- Demo uses `video-shotcraft` sample cards (`Premiere`, `"Shotcraft vs Keyframes"` score, `Launch film` spec). Verify parameters with real assets.
- Place a white pressure disk plus colored ring on light scenes (`C`). Use a white core plus glow on dark scenes (`A/B`).
- Keep one shake source per shot across `slam-entrance-moves` and `impact-feedback`, and pick one style per shot.
- Sync sharp sound impacts to `A` snap and `B/C` slam frames (`sound-design §4.5`). Silent bursts look broken.
- Let Style C neighbor cards settle `>=15f` before the hero slams so shoves read clearly.
- Limit slams to `<=2` per film so the effect keeps impact (P4).

## Reference Code
demos/effects/slam-entrance-moves/
(ImpactBurstKit.tsx / KanadaPerspectiveSnap.tsx / ScoreSlam.tsx)
