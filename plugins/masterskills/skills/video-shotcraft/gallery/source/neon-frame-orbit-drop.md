---
name: neon-frame-orbit-drop
summary: After a neon frame draws around the canvas, the camera orbits left to right. Every UI component and text block drops onto the page together on one frame with converging shadows.
use: Unified full-page UI debut (contrasting with staggered section tours), dark neon hero reveals, or sister shot to `neon-frame-forerun`.
duration: About 0.5s trace + 2.5s orbit & drop + 1s hold, total ~4.7s (140f, orbit stops at 128f)
energy: Medium-High (single bold unified move ending in stillness)
tags: effects, camera
---

## Intent
Twin variant of `neon-frame-forerun`: the frame leads content again. However, the camera orbits from left view to right view while all components land from mid-air **together**. Simultaneous landing is the strict rule. Every component and label launches, drops, and seals shadows on one shared frame. This expresses unified page arrival. (Reviews rejected staggered drops as belonging to tour shots.) Never mix staggered tour pacing into a unified page reveal.

## Motion Core
- Neon trace: dual-head gradient neon frame traces in ~`14f` (same method as `neon-frame-forerun`).
- Orbit arc: rotate continuously across `rotateY +38° → -26°` while shifting `perspective-origin` `30%→64%` across the shot to simulate camera orbit.
- Simultaneous drop: lock all components to one shared `LAND` cue (~`0.52` normalized time). Elements hover together, drop together, and shrink `FloatWrap` silhouette shadows (blur, offset, opacity by height) to zero together.
- Background neon frames anchor depth and yield once the main panel lands.

## Parameters
| Parameter | Typical Value | Behavior |
|-----------|---------------|----------|
| Simultaneous drop | Zero stagger across all elements | **Mandatory rule:** any stagger turns unified arrival into tour rhythm (explicit review verdict). |
| Orbit arc | `rotateY +38°→-26°`, tracking perspective origin | Shallow angles resemble camera wobble. Orbiting without dropping looks empty. |
| Orbit-drop lock | Center drop window inside orbit span | Dropping after orbit ends splits into two acts. Still spinning after landing breaks closure. |
| Height & shadow | Same as `graze-face-tour` (`100–180px`, height-mapped shadow) | Invisible shadows negate the 3D effect (cumulative review rule). |
| Frame trace | ~`14f` beam trace | Same as `neon-frame-forerun`. |

## Known Pitfalls
- Parameters passed two placeholder review rounds. Verify them with real assets before first production use.
- **Drop-rhythm rule** (inverse of `graze-face-tour`): tour shots stagger starts with overlapping drops. Unified debut shots drop all elements on one frame. Mixing patterns fails review on both sides.
- Separate role from `neon-frame-forerun`. That card locks camera, staggers drops, and syncs page lighting. This card orbits camera with simultaneous drops. Choose one per section to avoid repeating glowing frame motifs.
- `perspective-origin` orbit estimates true 3D camera orbit, causing slight glow flatness at extreme angles. Build a true 3D camera scene in production if you need wide orbit angles.

## Reference Source
demos/ui-entrance/neon-frame-orbit-drop/
(NeonFrameForerunOrbit.tsx)
Source clip: None
