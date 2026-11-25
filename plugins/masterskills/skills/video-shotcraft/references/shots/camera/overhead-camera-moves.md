---
name: overhead-camera-moves
summary: Two overhead tilt shots: tilt-reveal raises a flat page upright, and overhead-tabletop-drop pans across lying cards before diving onto one target
use: Openings or cuts that tell a story with pitch angle. Use A to establish one page, and use B to scan pages and pick one.
duration: A 120f (4s) / B 140f (4.7s)
energy: A Medium / B Medium-high
tags: opening, transition
---

## Intent
Earlier camera moves lacked pitch rotation.
`crane-rise` lifts without changing pitch, and `drone-dive` plunges straight down in one continuous path.
These two styles use **pitch angle itself to tell the story**.
Style A tilts an entire flat page upright from a thin glowing top strip, like lifting a blueprint from a desk.
Style B pans across flat tabletop cards (Wes Anderson style), pauses on one card, and dives straight into full screen.
Use A for single-page openings, and use B for multi-page cuts or openings.

## Two-Style Guide
| Style | Method | Use |
|----|------|------|
| A `tilt-reveal` | Lay the page flat at `rotateX 86°` around its bottom hinge. Raise it upright over 40f (`-2.2°` overshoot, then settle) while coupling angle, scale, hinge, perspective, and viewpoint height to one curve. | Establishing opening for a single subject |
| B `overhead-tabletop-drop` | Lay cards flat at `rotateX 62°`. Pan only `translateX` across the array, then drive angle, scale, and offset together into the target frame. | Pick one page after scanning multiple pages (opening or cut) |

## Parameter Table
| Parameter | Typical Value | Tuning Notes |
|------|--------|----------|
| A Pitch angle | `rotateX 86°` (`f0–20` creep to `83°`) -> `-2.2°` (`f60`, zero speed) -> `0°` (`f70`). Use asymmetric `EASE.swift`, `smooth` settle, and `transformOrigin 50% 100%`. | Starting at `-55°` shows half the page too early. Keep the viewpoint above the page plane so top-edge text never flips upside down. Avoid splitting easing segments with `out-cubic`. |
| A Coupled rig | `perspective 700→1500`, viewpoint `y` from `300px` above hinge to frame center, `scale 2.5→0.84`, hinge `y 600→935`, plus `150px` reverse parallax on dust and light pools. | Uncoupled `perspective` hides the thin horizon slit. Static backdrops look like a spinning page instead of a tilting camera. |
| A End hold | Camera locks at `f70`. Area chart draws `38–82f` and lights its end dot at `80f`. Hold `70–120f` creeps `1→1.018`. | Keep overshoot at `<=3°` so it feels like a camera instead of a spring. Add a slow creep so holds past `1s` stay alive. |
| B Pan segment | `0–50f` drives only `translateX +760→-360` (`smooth`) with locked angle. `50–58f` pauses `8f` to select the target card (lifts `16px`, top lamp brightens, others dim to `35%`). | Changing pitch during the pan mixes two jobs. Skipping the selection pause makes the dive feel random. |
| B Drop segment | `58–86f` drives three channels together: `rotateX 62→-1.6→0.5→0` (zero-start curve + `smooth` settle), `scale 1→2.04→2.0` (`~5%` dip at start), and `translateX -360→0`. | Drive all three channels on one timeline. Staggering them splits one dive into separate moves, and raw `out-cubic` jumps from rest. |
| B Card array | Cards `996×560` (`16:9`) fill the frame cleanly at `scale 2.0`. Apply `translateX → rotateX → scale` in strict order. | Wrong transform order bends the horizontal pan into an arc. |
| B Tabletop stage | Dark graphite surface, hairline grid, overhead cone light per card, and printed deck labels (`01 SHOTS...`). | Without floor cues, the horizontal pan hides camera motion. High contrast between dark desk and bright cards builds depth. |
| B End hold | Camera lands at `f94`. A gold shot block slides into an empty storyboard slot (`98–118f`, one overshoot). Camera creeps `1→1.012` over `94–140f`. | Add one small inner action after landing so the final `47f` hold does not look frozen. |

## Known Pitfalls
- Parameters come from placeholder tuning and are not final. Verify them with real assets on first live use.
- Set `backfaceVisibility: 'hidden'` and `translateZ(4px)` on steep-angle cards to stop back-face flicker and depth glitches.
- Choose either Style A or `crane-rise-reveal` once per film. Two reveal openings cancel each other out.
- Lock pitch angle during Style B's pan segment. Mixing survey panning and target diving confuses the viewer.
- Do not mix these large camera moves with `space-camera` or `crane-rise` in the same segment. Keep one camera lead per segment.

## Reference Code
demos/camera/overhead-camera-moves/
(OverheadTabletopDrop.tsx / TiltReveal.tsx)
