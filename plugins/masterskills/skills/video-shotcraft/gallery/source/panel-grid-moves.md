---
name: panel-grid-moves
summary: Three 12-degree comic cuts split one subject across progressive framings on the beat before the last panel fills the screen.
use: Rhythmic comic-style showcase cutting one hero object into multiple simultaneous angles on musical beats.
duration: 156f (approx. 5.2s: 20f full 3/4 view + three split cuts + poster wipe + hold)
energy: Medium-high
tags: ui-entrance
---

## Intent
Unlike `wall-reveal-moves` (revealing one full grid), this card uses panel splits as rhythmic beats. Three diagonal seams slice the frame into three simultaneous camera angles of one subject. Then the final panel widens to fill the screen in *Scott Pilgrim* style. Demo splits one `video-shotcraft` prime lens into `"Shot 01 / 02 / 03"` comic callouts before landing on `"Craft the shot."`.

## Style Selection
| Style | Method | Use |
|---|---|---|
| A. `comic-panel-split` | Hold 3/4 view `20f`. Cut three `12 deg` seams every `4f` (`5f` `1.07->1` + flash). Keep subjects active `29f`, retract `2f`, wipe fullscreen (`14f`). | Multi-angle showcase of one physical or UI hero product. |

## Parameters
| Parameter | Typical Value | Tuning Notes |
|---|---|---|
| A. Diagonal seams | Double SVG lines: ink border + cream core (`18px` total), `12 deg` tilt, drawn `3f` top-to-bottom | Cream core lines create the comic style. Vertical seams look like plain split screens. |
| A. Internal life | Rotate focus ring `26 deg`, close aperture blades, push wide panel gently during `29f` hold | Static panels look like pasted screenshots. Subject motion shows active capability. |
| A. Callout boxes | Cream fill, `4px` ink border, `7px` hard shadow, `-2 deg` stamp inside each clipped panel | Keep callouts clipped inside their own panel so they exit naturally on final wipe. |
| Ending | Hold final poster `approx. 50f` after last copy (`1.5%` subtle push only) | Follow Rule R1. Match pixels exactly when unmounting the wipe mask. |

## Known Pitfalls
- Demo tuning used custom vector lens assets. Verify parameters with real assets on first production use.
- All three panels must frame the same subject from distinct angles. Showing unrelated features turns comic pacing into a generic bento layout.
- Audio alignment is required: trigger three distinct percussive hits on the seam cuts (`sound-design.md` §4.5).
- Build hero subjects from SVG vectors or ultra-high-resolution captures because the macro panel enlarges to `2.45x` (Rule Q2).
- Limit comic panel splits to max 1 sequence per film because the visual style is highly recognizable.

## Reference Implementation
`demos/rhythm/panel-grid-moves/ComicPanelSplit.tsx`
