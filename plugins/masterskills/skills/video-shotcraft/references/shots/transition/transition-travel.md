---
name: transition-travel
summary: Portal travel transition where giant chapter letters cut an open window and the camera plunges through one hole into the next scene.
use: Transitions between scenes linked spatially as container to interior world. Complements shot-transitions three-style handoffs.
duration: n/a (technique card — demo 150f including 52f primary plunge, allocated from adjacent shot budgets)
energy: n/a (technique card without standalone energy slot)
tags: camera
---

## Intent
Whereas `shot-transitions` masks cuts between sequential shots, this card skips cuts because Scene B exists inside Scene A. Giant chapter letters act as portals. The camera plunges through one stroke hole until Scene B fills the screen, uniting title and transition.

## Style Selection
| Style | Method | Cut Type |
|---|---|---|
| A. `letterform-zoom` | Giant SVG-masked title exposes Scene B inside. Camera plunges exponentially through one centered opening while residual edges exit frame. | Chapter title into body — high-energy alternative to static `paper-title-card`. |

## Parameters
| Parameter | Typical Value | Tuning Notes |
|---|---|---|
| A. Plunge drive | Black-on-white `900` SVG mask shield. Anchor `transform-origin` inside a centered hole (`"EDITS"` `560px` `I` at `973,515`), `scale=30^u` over `52f` (`bezier(0.6,0,0.85,0.5)`) after `2%` anticipation (`26-34f`). | Target an open stroke hole, never solid shield area. Set `ZOOM_MAX` to clear all frame edges. Slow start reveals depth inside. |
| A. Lit interior | Warm-black shield vs molten-gold `video-shotcraft` scene with cream cards, blurred orange mask spill, and `1.5px` warm-white rim | Dark interiors make letters look like flat painted glyphs instead of deep portals. |
| A. Light before text | Hide interior text during hold (showing warm glow shapes only), then bring sharp UI from `18px` blur across `64-90f` (`EASE.out`) | Readable inner text during title hold fights the foreground headline. |
| A. Exit & smear | Fade shield `1->0` across `scale [14,26]`. For `u>0.35`, apply `0->20px` blur divided by `scale`, `4` ghost shields (`0.8-3.2f` lag), and `+12%` flash. | Divide blur by `scale` or GPU scaling smears into mud. Four ghost layers blend radial trails evenly. |
| A. Interior parallax | Advance Scene B `1->1.08` (`0.7*u` during plunge, `quint-out` after) + `28px` drift (`0-100f`), then animate counts `0->12`, bars, and `DONE` | Static interiors look like flat walls. Fast interiors erase parallax depth against the shield. |

## Known Pitfalls
- Measure stroke opening coordinates from rendered test frames rather than font `em` guesses. Pick words placing target strokes near screen center. For example, `"FILM"` puts `I` at `x approx. 726`, leaving one side stuck on screen.
- Zooming Scene B to `1.08` crops `4%` off every side. Size layout margins after final zoom (`200/230px` sides, `122px` top in demo).
- Never stack `letterform-zoom` with `shot-transitions`, white flashes, or shakes on one seam. Use one transition per cut.

## Reference Implementation
`demos/transition/transition-travel/LetterformZoom.tsx`
