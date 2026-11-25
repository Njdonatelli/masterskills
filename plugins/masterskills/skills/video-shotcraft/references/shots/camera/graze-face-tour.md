---
name: graze-face-tour
summary: Steep low-altitude flyover across UI terrain: floating text casts soft matching shadows above the surface and accelerates downward to land in sequence as the camera passes
use: Feature zone tours treating UI as landscape, dark neon internal-world segments, and sequential UI reveals
duration: 4–5s per segment; extendable by chaining multiple segments
energy: Medium-high (steady camera push + staggered landings + high information density)
tags: ui-entrance
---

## Intent
Film the UI as terrain: a steep grazing angle turns sidebars, nav bars, and list rows into passing landforms, while shallow depth of field strengthens the low-altitude feel.
The core trick is **aerial text landing**: labels and widgets start elevated along the Z axis, cast matching soft shadows onto the surface below, and accelerate downward to meet the page as the camera passes.
Without the shadow, elevated text reads as a plain slide; with a shrinking shadow, 3D space clicks at once.

## Core Motion
- Camera: steep `CSS perspective` plus `rotateX/rotateY` glides along one UI path with increasing background blur for shallow depth of field.
- Floating items: start at height `H≈120–180px` along the surface normal and drop with accelerating `easeFall` into a soft landing with zero or tiny rebound.
- Matching shadows: render blurred dark copies at the resting spot, scaling blur, offset, and opacity smoothly with height until the shadow vanishes at contact.
- Staggered landings: order landing frames along the camera travel path so upstream items settle first and the UI completes itself in front of the lens.
- Multi-segment relays: overlap adjacent segments with a cross-fade window because zero overlap causes a black flash frame.

## Parameter Table
| Parameter | Typical Value | Tuning Notes |
|------|--------|----------|
| Hover height | `120–180px` | Heights below 80px hide shadow travel. Heights above 250px feel overly heavy on impact. |
| Shadow sync | Linear drop in blur, offset, and opacity with height | Fixed shadows look like flat decals. Zero out the shadow completely at contact. |
| Stagger pattern | `0.2→0.85` normalized along travel direction | Simultaneous drops look like a switch. **Stagger means overlapped drops**, never waiting for one item to finish before starting the next. |
| Fall curve | Accelerating `easeFall` + soft landing | `ease-out` drops float like balloons. Real gravity requires downward acceleration. |
| Segment relay | Cross-fade `>=8f` between segments | Non-overlapping opacity windows caused a solid black frame at `f100` in prior tests. |
| Depth of field | Increasing distance blur | Full sharpness looks like a flat scroll. Distance blur creates the grazing surface feel. |

## Known Pitfalls
- Parameters come from placeholder tuning and are not final. Verify them with real assets on first live use.
- Keep elevated items out of dark ambient bands. Boost brightness around `~1.3x` in mid-air so floating state stays visible.
- Distinguish from `space-camera-moves` and `tension-camera-moves`: those focus on camera motion alone, whereas this card pairs a grazing camera with aerial landings.
- **Timing rule contrast** against `neon-frame-orbit-drop`: tour shots stagger drops in overlapping waves, while unified entrance shots land all items on the exact same frame.
- The source clip (`clickup-30`) used one long upward camera path. Replicating with three cross-faded segments avoids complex single-shot path planning.

## Reference Code
demos/camera/graze-face-tour/
(GrazeFaceTour.tsx)
Source clip: clickup-30.mp4
