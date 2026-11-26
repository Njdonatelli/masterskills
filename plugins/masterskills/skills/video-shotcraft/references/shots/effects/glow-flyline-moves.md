---
name: glow-flyline-moves
summary: Three dark-scene lighting effects: drifting ambient orbs, glowing bezier flylines between cards, and synced orb-to-line relays
use: Ambient depth and data flow inside one dark section. Use A for glow backdrop, B for metric flow, and C for synced relays.
duration: A 170f (~5.7s) / B 140f (~4.7s) / C 165f (5.5s)
energy: A Low (ambient) / B Medium / C Medium-high
tags: data
---

## Intent
Light effects fail on bright white backgrounds, so this card lives strictly in dark scenes.
Style A (`glow-orb-ambient`) drifts three radial orbs behind a glass card, tinting glass and rim-lighting card edges by distance.
Style B (`flyline-arc`) sends glowing bezier arcs between cards with fading tails and arrival pulses to show metric flow.
Style C (`orb-flyline-relay`) links A and B: each orb surges on the exact frame its flyline lands so backdrop answers foreground.

## Three-Style Guide
| Style | Method | Use |
|----|------|------|
| A `glow-orb-ambient` | Drift three `760–1200px` orbs (`screen`) behind a `1100×600` glass card. Add distance-based (`[240,760]px→[1,0]`) rim light. | Dark-scene backdrop depth and soft card breathing |
| B `flyline-arc` | Dim dark backdrop and trace a `100`-step bezier (`22f out-cubic`) with mounted head/tail. Fire an arrival pulse and ring. | Data flow and metric links across dashboard modules |
| C `orb-flyline-relay` | Pair three nodes with orbs on `LIT_B / LIT_C` so orbs surge (`+12%`, `5f` rise, `15f` decay) as lines dot. | Dark highlight segments with a three-stop node relay |

## Parameter Table
| Parameter | Typical Value | Tuning Notes |
|------|--------|----------|
| A Glow orbs | Teal, deep blue, coral (`0.55/0.5/0.42`), `280–300px` paths across `96–150f` | Equal wave periods make the whole backdrop sway together mechanically. |
| A Glass card | `backdrop blur 44px + saturate 1.5`, zero `filter`/`opacity<1` on ancestors | Ancestor filters hide behind-card orbs. Put initial opacity fade directly on the glass layer. |
| A Rim glow | `box-shadow 0→90px` at `0.32` orb color + `1.5px` edge stroke | Without rim glow, orbs and glass cards look unrelated. |
| A Settle | `115–145f out-sine` drift settle (`60/π` amp, slope `1`) + `25f` stop | Clamping drift abruptly looks frozen. Smooth easing gives a natural stop. |
| B Arc stroke | Dark: `3.5px` white (`butt`) + `7px/18px` glow. Light: `4.5px` white + `9px` dark back | Pure white lines vanish on light backdrops. Round caps bead up fading tails. |
| B Line head | `r7` dot + `r40` halo + `9`-dot tail, mounted only while growing | Keeping `opacity: 0` layers mounted stops clean end states. |
| B Hit pulse | `6f out-cubic` grow, `12f` decay to `0.25`, `14f` ring, stop at `f86` | On light backgrounds, darken (`0.16`) on arrival instead of brightening. |
| C Relay sync | Trigger orb surge on exact `LIT_B / LIT_C` landing frame (`8f` light + `20f` ring) | A `2f` offset breaks the link between orb and line. |
| C Timeline | Finish moves by `f98`, settle orbs `110–140f`, hold `25f` full stop | Lock foreground events before freezing ambient orbs. |

## Known Pitfalls
- Parameters come from grayscale placeholder tuning and are not final. Verify them with real assets on first live use.
- Switching between light paper scenes and dark scenes adds heavy contrast. Limit dark sections to one per film and bridge with `shot-transitions`.
- Decelerate orb drift with `out-sine` before freezing. Hard-clamping constant velocity reads as a sudden stutter.
- Match orb colors to brand pairs (such as blue/purple) on live projects and re-tune contrast for hue shifts.
- Switch from Style B to Style C when chaining 3 or more relay lines so the screen avoids template clutter.
- Sound: pair each B or C arrival hit with a light tap, and keep Style A silent (`sound-design §4.5`).

## Reference Code
demos/effects/glow-flyline-moves/
(FlylineArc.tsx / GlowOrbAmbient.tsx / OrbFlylineRelay.tsx)
