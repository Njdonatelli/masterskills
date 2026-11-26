---
name: graze-face-tour
summary: Low-altitude flyover across UI terrain: floating text casts soft shadows and accelerates downward to land in sequence as the camera passes
use: Feature zone tours treating UI as landscape, dark neon internal-world segments, and sequential UI reveals
duration: 4–5s per segment, extendable by chaining multiple segments
energy: Medium-high (steady camera push + staggered landings + high item count)
tags: ui-entrance
---

## Intent
Film the UI as terrain: a steep grazing angle turns sidebars, nav bars, and list rows into passing landforms.
Shallow depth of field strengthens the low-altitude feel.
The key trick is **aerial text landing**: items start raised along Z, cast soft shadows below, and fall onto the page as the camera passes.
Without the shadow, raised text looks like a plain slide.
With a shrinking shadow, 3D space reads instantly.

## Core Motion
- Camera: steep `CSS perspective` plus `rotateX/rotateY` glides along one UI path with rising distance blur.
- Floating items: start at height `H≈120–180px` along the surface normal and drop via `easeFall` into a soft landing.
- Matching shadows: render blurred dark copies at the resting spot, shrinking blur, offset, and opacity smoothly to zero at contact.
- Staggered landings: order landing frames along the travel path so upstream items settle first as the camera passes.
- Multi-segment relays: overlap adjacent segments with a cross-fade window because zero overlap causes a black flash frame.

## Parameter Table
| Parameter | Typical Value | Tuning Notes |
|------|--------|----------|
| Hover height | `120–180px` | Heights below `80px` hide shadow travel. Heights above `250px` hit too hard. |
| Shadow sync | Lower blur, offset, and opacity linearly with height | Fixed shadows look like flat decals. Zero out the shadow at contact. |
| Stagger pattern | `0.2→0.85` normalized along travel path | Simultaneous drops look like a switch. **Overlap active falls** instead of waiting serially. |
| Fall curve | Accelerating `easeFall` + soft landing | `ease-out` drops float like balloons. Real gravity speeds the fall downward. |
| Segment relay | Cross-fade `>=8f` between segments | Non-overlapping windows caused a black frame at `f100` in tests. |
| Depth of field | Increasing distance blur | Full focus looks flat. Distance blur creates the low grazing feel. |

## Known Pitfalls
- Parameters come from placeholder tuning and are not final. Verify them with real assets on first live use.
- Keep elevated items out of dark ambient bands. Boost mid-air light around `~1.3x` so lifted text stays visible.
- Distinguish from `space-camera-moves` and `tension-camera-moves`: this card pairs a grazing camera with aerial landings.
- **Timing contrast** against `neon-frame-orbit-drop`: tour shots stagger wave landings, while entrance shots land all items on one frame.
- The source clip (`clickup-30`) used one continuous upward path. Replicating with three cross-faded segments avoids complex path planning.

## Reference Code
demos/camera/graze-face-tour/
(GrazeFaceTour.tsx)
Source clip: clickup-30.mp4
