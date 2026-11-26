---
name: spotlight-sweep-moves
summary: Three dark linear spotlights: glow-wake-sleep-panel reveals and dims UI, slide-spotlight-pan hugs panel edges, and corner-spotlight-reveal wipes from a corner
use: Sequential dark UI panel tours, dark openings, and lighting-driven section cuts
duration: 3.5–4.5s per style, and A and B can chain into a guided dark tour
energy: Medium-low (restrained dark mood peaking at each lit moment)
tags: ui-entrance, transition
---

## Intent
In a dark room, viewers see only what light hits, turning the spotlight into light, camera, and cut at once.
All three styles share one signature element: a bright, soft purple edge-hugging beam tracing UI borders like hardware grazing light.
Keep all spotlight travel and growth **strictly linear**, because easing gives the beam human intent instead of searchlight sweeps.

## Core Motion
- **A `glow-wake-sleep-panel`**: A radial reveal mask follows the beam left to right across pure black.
  A four-layer purple beam (`blur26` + `blur9` + core + pink shift) rides the top edge and lights the logo.
  At the right edge, it dims back to black.
- **B `slide-spotlight-pan`**: The beam locks onto panel edges (vertical edge -> corner -> top edge with violet inner bleed).
  Meanwhile the mask sweeps right and the panel slides left like a camera pan.
- **C `corner-spotlight-reveal`**: A radial spotlight widens strictly linearly from top-left (`lit` inside, `black` outside) until the full UI shines.

## Parameter Table
| Parameter | Typical Value | Tuning Notes |
|------|--------|----------|
| Spotlight speed | Strict `linear`, zero easing | **Core rule**: easing turns a mechanical searchlight into a hand-guided mask. |
| C End radius | Match full screen right at final frame (`1300@1080p/100f`) | Oversized radii finish early and fake easing. Check even light climb (`8/46/101/.../238`). |
| Edge beam glow | `3–4` layers (`blur26` + `blur9` + core + pink shift) | Fewer layers look like thin strokes instead of wide glowing light. |
| Edge lock | Anchor strictly along UI borders, top edge, and logo | Floating beams break surface grazing (v1 failed when purple light dropped to bottom). |
| Reveal feather | Radial mask with `~15%` soft edge | Hard edges look like flat circles, while wide blurs lose the lit/dark edge. |

## Known Pitfalls
- Parameters come from grayscale placeholder tuning and are not final. Verify them with real assets on first live use.
- Use `light-play-moves` for surface highlights on settled items, and use this card when light drives camera, reveal, and cuts.
- Never drop the edge-hugging purple beam (`v1` bare-mask tests failed review for lacking identity).
- Optional polish: `clickup-30` flashed brief rainbow color split (`1–2f`) when beams turned corners. Add that in live builds if desired.

## Reference Code
demos/effects/spotlight-sweep-moves/
(CornerSpotlightReveal.tsx / GlowWakeSleepPanel.tsx / SlideSpotlightPan.tsx)
Source clip: clickup-30.mp4
