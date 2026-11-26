---
name: icon-performance-moves
summary: Icon acting shot: `attention-bounce` leaps with rising height, squashes on each landing, and pulls camera focus before opening a panel
use: Half-screen icon close-ups and new-feature callout openings
duration: 156f (5.2s)
energy: Rising windup
tags: interaction
---

## Intent
This card turns a UI icon into a center-stage performer instead of a tiny corner button.
Using macOS Dock bounce physics, the `video-shotcraft` icon jumps four times (`0.35→1.2×` icon height) with `2f` squash (`1.2x` wide, `0.8x` tall) and dust ripples.
Neighbor icons blur out while the camera leans `8%` closer on jump four, then the icon opens `"New in Shotcraft"` on landing.

## Method
| Style | Method | Use |
|----|------|------|
| A `attention-bounce` | Drive four rising bounces (`duration ∝ √height`, `2f` squash, ripples). Blur neighbors, zoom `1.08` at peak, and open panel. | Feature callout: icon signals -> camera leans -> panel opens |

## Parameter Table
| Parameter | Typical Value | Tuning Notes |
|------|--------|----------|
| Icon size | `360–400px` tall (demo icon `360px`) | Keep the hero icon large at center stage. Corner icons lose acting presence. |
| Rising bounces | `4` jumps (`0.35→0.6→0.85→1.2×`), air `14/18/22/26f` (`∝ √height`) | Equal jumps look like a spinner. Scale air time with height so gravity stays real. |
| Landing squash | `2f` contact, squash `0.1→0.2` (`1.2x` wide, `0.8x` tall), damped settle | Skipping squash removes physical weight on impact. |
| Camera zoom | `smooth` `8%` zoom (`72–90f`), neighbors `blur 7px` and `30%` less color (`30–96f`) | Camera zoom and rack focus show the viewer leaning toward the icon. |

## Known Pitfalls
- Parameters come from grayscale placeholder tuning and are not final. Verify them with real assets on first live use.
- Do not replace bounce physics with pendulum `bell-swing-alert` motion, which failed review for weak acting.
- Check peak jump pixel bounds before render (`960` floor, `360` icon, `168px` apex, `119px` zoomed) so the icon stays framed.
- Sound: pitch each landing thud upward across all four jumps, then add a light chime when the panel opens.

## Reference Code
demos/effects/icon-performance-moves/
(AttentionBounce.tsx)
