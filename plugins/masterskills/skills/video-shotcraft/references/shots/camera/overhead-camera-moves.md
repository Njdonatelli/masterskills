---
name: overhead-camera-moves
summary: Two overhead tilt shots: tilt-reveal raises a flat page upright, and overhead-tabletop-drop pans across lying cards before diving onto one target
use: Openings or cuts using pitch angle to tell the story. Use A for one page, and use B to scan pages and pick one.
duration: A 120f (4s) / B 140f (4.7s)
energy: A Medium / B Medium-high
tags: opening, transition
---

## Intent
Earlier camera moves lacked pitch angle changes.
`crane-rise` lifts without changing pitch, and `drone-dive` plunges straight down in one path.
These two styles use **pitch angle itself to drive the shot**.
Style A tilts a flat page upright from a glowing top strip, like lifting a blueprint from a desk.
Style B pans across flat tabletop cards (Wes Anderson style), pauses on one card, and dives straight into full screen.
Use A for single-page openings, and use B to survey multiple pages before diving into one.

## Two-Style Guide
| Style | Method | Use |
|----|------|------|
| A `tilt-reveal` | Lay the page flat at `rotateX 86°` around its bottom hinge. Raise it upright over `40f` (`-2.2°` overshoot, then settle) on one shared curve. | Establishing opening for a single subject |
| B `overhead-tabletop-drop` | Lay cards flat at `rotateX 62°`. Pan only `translateX` across the cards, then drive angle, scale, and offset together into the target frame. | Survey multiple pages and pick one (opening or cut) |

## Parameter Table
| Parameter | Typical Value | Tuning Notes |
|------|--------|----------|
| A Pitch angle | `rotateX 86°` (`f0–20` to `83°`) -> `-2.2°` (`f60`) -> `0°` (`f70`), `EASE.swift`, `smooth` settle, `transformOrigin 50% 100%` | Starting at `-55°` shows too much early. Keep viewpoint above the page plane so top text stays right-side up. Avoid piecewise `out-cubic`. |
| A Coupled rig | `perspective 700→1500`, `y` `300px` above hinge to center, `scale 2.5→0.84`, hinge `y 600→935`, `150px` backdrop parallax | Uncoupled `perspective` hides the horizon slit. Static backdrops look like a spinning page instead of a tilting camera. |
| A End hold | Lock camera at `f70`, draw area chart `38–82f`, light end dot `80f`, creep `1→1.018` (`70–120f`) | Keep overshoot `<=3°` so it feels like a camera. Add slow creep so holds past `1s` stay active. |
| B Pan segment | `0–50f` drives only `translateX +760→-360` (`smooth`), `50–58f` holds `8f` (target lifts `16px`, lamp brightens, others dim `35%`) | Changing pitch during pan mixes two beats. Skipping the choice pause makes the dive feel random. |
| B Drop segment | `58–86f` runs `rotateX 62→-1.6→0.5→0`, `scale 1→2.04→2.0` (`~5%` dip), and `translateX -360→0` together | Drive all three axes together. Staggering splits the dive, and raw `out-cubic` jumps from rest. |
| B Card array | `996×560` (`16:9`) cards fill frame at `scale 2.0`. Apply `translateX → rotateX → scale` in order. | Wrong transform order bends the horizontal pan into an arc. |
| B Tabletop stage | Dark graphite table, hairline grid, overhead cone light per card, and deck labels (`01 SHOTS...`) | Without floor cues, horizontal panning hides camera motion. High desk-to-card contrast builds depth. |
| B End hold | Land at `f94`, slide gold block into storyboard slot (`98–118f`, one overshoot), creep `1→1.012` (`94–140f`) | Add one small inner action so the `47f` hold stays active. |

## Known Pitfalls
- Parameters come from placeholder tuning and are not final. Verify them with real assets on first live use.
- Set `backfaceVisibility: 'hidden'` and `translateZ(4px)` on steep cards to prevent back-face flicker.
- Pick either Style A or `crane-rise-reveal` once per film. Two reveal openings weaken each other.
- Lock pitch angle during Style B's pan segment. Mixing survey pans and dives confuses viewers.
- Keep one major camera move per segment across this card, `space-camera`, and `crane-rise`.

## Reference Code
demos/camera/overhead-camera-moves/
(OverheadTabletopDrop.tsx / TiltReveal.tsx)
