---
name: space-camera-moves
summary: Two 3D spatial camera moves: exploded-view separates page parts along Z before closing, and drone-dive-landing plunges from overhead onto a hero card
use: Highlight segments treating a flat UI page as a physical 3D object. Keep large camera moves to two or fewer per film.
duration: A 170f (5.7s burst, hover, close, and title) / C 105f (3.5s dive: 69f plunge + 36f hold)
energy: High
---

## Intent
While `depth-layer-moves` adds parallax depth to pans, these two moves treat the whole page as a 3D object.
Style A (`exploded-view`) parts layers along Z to show product structure, matching launch-video hardware teardowns.
Style C (`drone-dive-landing`) plunges from high overhead straight onto a hero card close-up.

## Two-Style Guide

| Style | Method | Target Segment |
|----|------|------|
| A `exploded-view` | Tilt the page in 3/4 isometric view. Burst parts with springs and numbered callouts, hover, then close in reverse. | Architecture or feature breakdown showing module layers |
| C `drone-dive-landing` | Hover near-vertical overhead, plunge fast toward the screen, and air-brake onto a hero card close-up. | Opening establish-to-focus shot or overview-to-detail chapter start |

## Parameter Table
| Parameter | Typical Value | Tuning Notes |
|------|--------|----------|
| A Spatial rig | `perspective 2400`, `translate·scale·rotateX(54°)·rotateZ(−34°)` (`preserve-3d`), widen `0.56→0.47` on burst, orbit `+10° Z` and `+4°` pitch on hover | Shallow tilts (`18°/-12°`) look flat. Isometric angle reads as exploded view, and hover orbit exposes Z gaps. |
| A Burst layers | `5` layers at `translateZ 150/270/400/520/640`, `spring(damping 15, stiffness 120)`, `5f` stagger | Raise upper-page layers higher than lower-page layers so rising parts never hide layers behind them. |
| A Close sequence | Retract callouts (`8f ease-in`), return layers (`14f ease-in`, `3f` stagger), dip `8px` with damped rebound, tighten shadow, sweep sheen | The final dip and shadow tighten add physical snap without camera shake (Q3). |
| A Depth cues | Height-scaled shadows, side depth edges per layer, and dashed baseplate outlines | Missing any of these three cues hides layer order. |
| A Callouts | Project outer edge anchors via CSS 3D matrix into two columns (`44px` titles, `30px` notes). Draw `8f`, rise `12f`, stagger `6f`. | Drawing leader lines from layer centers crosses other layers. Keep callout text `>=32px`. |
| C Dive curve | Drive `rotateX 72°→0`, `scale 0.42→1.35`, and `translate` on one `p` around hero center (`518,335`) at `1.35×` CSS zoom | One `p` builds one unified move. Separate curves fight each other. |
| C Speed curve | `0–24f` hover + `2.5%` upward recoil -> `25f` plunge `Easing.in(cubic)` (`82%`) -> `20f` brake `Easing.out(poly(5))` (`18%`) -> `36f` hold | The shift from `82%` plunge to `18%` brake sells the air-brake feel. Keep the `82/18` split. |
| C Atmosphere | Wrap stage in `CameraMotionBlur(shutterAngle 220, samples 12)` without backdrop gradients/grain, float over `lift 150` dot grid, dim surround on land | Blur sells speed, and contact shadows sell altitude. Keep wide gradients outside multi-sampling to stop color banding. |

## Known Pitfalls
- Parameters come from placeholder tuning and are not final. Verify them with real assets on first live use.
- Style A requires separate screenshots per component, and Style C requires high-DPI capture for close-up text (Q2).
- Remotion has no `Easing.quint`. Write `Easing.poly(5)` for the Style C brake curve.
- Build Style A layers with absolute positioning matching the source grid (sidebar, chart, assistant, metrics, command bar). Flow layouts break per-part `translateZ`.

## Reference Code
demos/camera/space-camera-moves/
(DroneDiveLanding.tsx / ExplodedView.tsx)
