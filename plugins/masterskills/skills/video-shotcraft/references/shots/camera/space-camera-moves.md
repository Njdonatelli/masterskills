---
name: space-camera-moves
summary: Two 3D spatial camera moves: exploded-view bursts page parts along Z before reassembling them, and drone-dive-landing plunges from overhead to a hero close-up
use: Highlight segments that treat a flat UI page as a physical 3D object. Keep large camera moves to two or fewer per film.
duration: A 170f (5.7s full burst, hover, reassemble, and title) / C 105f (3.5s single dive: 69f dive + 36f hold)
energy: High
---

## Intent
While `depth-layer-moves` adds parallax depth to horizontal pans, these two moves treat the entire page as a solid 3D object.
Style A ("exploded-view") separates parts along Z to show what builds the product, matching launch-video hardware teardowns.
Style C ("drone-dive-landing") plunges from a wide overhead view straight into a hero card close-up.

## Two-Style Guide

| Style | Method | Target Segment |
|----|------|----------|
| A `exploded-view` | Lay the page in 3/4 isometric tilt. Burst parts along the page normal with staggered springs and numbered callouts, hover, then reassemble in reverse with a landing settle. | Architecture or feature breakdown showing module layers |
| C `drone-dive-landing` | Hover near-vertical overhead, plunge fast toward the screen, and cushion-brake onto a hero card close-up. | Opening establish-to-focus shot or chapter entry from an overview map |

## Parameter Table
| Parameter | Typical Value | Tuning Notes |
|------|--------|----------|
| A Spatial rig | `perspective 2400` + `translate·scale·rotateX(54°)·rotateZ(−34°)` with `preserve-3d`. Widen camera `0.56→0.47` and shift down during burst, then orbit `rotateZ +10°` and raise pitch `4°` while hovering. | Small front tilts (`18°/-12°`) look like floating cards. Isometric flat tilt reads as an exploded diagram, and hover orbit exposes Z spacing. |
| A Burst layers | 5 layers at `translateZ 150/270/400/520/640`, `spring(damping 15, stiffness 120)`, `5f` stagger. | Raise upper-page layers higher than lower-page layers so rising parts do not block layers behind them. Equal Z looks like one floating slab. |
| A Reassemble | Retract callouts (`ease-in 8f`), return layers in reverse (`ease-in 14f`, `3f` stagger), dip `8px` with damped rebound, tighten contact shadow, then sweep one light pass. | The final dip and shadow tighten give tactile click weight without adding camera shake (Q3). |
| A Depth cues | Height-scaled base shadows, thickness extrusion edges per layer, and dashed slot outlines on the baseplate. | Missing any of these three cues blurs layer order. |
| A Callouts | Anchor labels via the exact CSS 3D matrix at outer edge midpoints into left/right columns. Use 44px titles, 30px notes, `8f` draw, `12f` rise, `6f` stagger. | Drawing leader lines from layer centers crosses other layers. Keep callout text at `32px` or larger. |
| C Dive curve | Drive `rotateX 72°→0`, `scale 0.42→1.35`, and `translate` on one progress `p`, anchored at the hero center (`518,335`). Layout at `1.35×` CSS zoom so close-up text stays sharp. | One `p` equals one camera move. Separate curves fight each other. |
| C Speed curve | `0–24f` overhead hold + `2.5%` upward anticipation -> `25f` plunge with `Easing.in(cubic)` (`82%` travel) -> `20f` cushion with `Easing.out(poly(5))` (`18%` travel) -> `36f` hold. | The sharp brake from `82%` plunge to `18%` cushion creates the air-brake feel. Keep the `82/18` ratio even if frame counts change. |
| C Atmosphere | Wrap the stage in `CameraMotionBlur(shutterAngle 220, samples 12)` while keeping background gradients and grain outside. Hover over a 3D dot grid (`lift 150`) with matching contact shadow and post-land surround dim. | Motion blur sells speed, and contact shadows sell altitude. Exclude large gradients from multi-sampling to avoid color banding. |

## Known Pitfalls
- Parameters come from placeholder tuning and are not final. Verify them with real assets on first live use.
- Both styles require layered or high-res captures. Style A needs separate screenshots per component, and Style C needs high-DPI capture for close-up text (Q2).
- Remotion has no `Easing.quint`. Write `Easing.poly(5)` for the Style C cushion curve.
- Build Style A layers with absolute positioning matching the source grid (demo uses sidebar, chart, assistant, metrics, command bar). Flow layouts break per-part `translateZ`.

## Reference Code
demos/camera/space-camera-moves/
(DroneDiveLanding.tsx / ExplodedView.tsx)
