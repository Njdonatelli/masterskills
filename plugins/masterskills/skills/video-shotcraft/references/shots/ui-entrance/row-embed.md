---
name: row-embed
summary: Content rows drop from above like cards and flatten `rotateX`. Each flashes a bottom accent seam upon locking into its slot.
use: Detail pages or structured list shots ("data builds into the page"), or batch row-level entries.
duration: About 2s (12–68f)
energy: Medium
---

## Intent
Detail rows do not merely appear. They **lock into** the page layout from above. A brief accent bottom seam acts as a visual click on landing.

## Motion Core
- Drop rows from above at accelerating beats (high landing speed with vertical blur). Flatten `rotateX` tilt with slight overshoot and press rebound.
- Cover empty target slots beforehand with sampled background patches and faint dashed outlines. Hide the patch upon landing as contact shadows tighten beneath.
- Expand a `2px` accent seam outward along the bottom edge from center on landing, then vanish quickly.
- Pan the camera slowly down and advance slightly while rows drop, keeping the page filling the frame throughout.

## Parameters
| Parameter | Typical Value | Behavior |
|-----------|---------------|----------|
| Beat cues | `cue = 12/22/31/39/46` (`10→7` shrinking gap), `12f` flight, row 5 lands `58f`, seam clears `66f` inside `68f` budget | Compute last landing time against budget before spacing cues (`rowCount × beat` rule shared with `document-typewriter-reveal`). |
| Flight curve | `perspective(900px) translateY(−120·air) rotateX(16°·air)`, `bezier(.5,0,.8,.75)` (keeps landing speed), `scale 1.06→0.995`, `4f` press to `1` | Flattening `rotateX` conveys slot locking. Pure vertical drops resemble flat stickers. |
| Row slice | Full screenshot `backgroundImage` cropped via negative `backgroundPosition` | Slice real textures without re-rendering text (Q1) so fonts match the surrounding page. |
| Slot patch | Sample exact background hex (`#f9f6f1` pixel sample, bright white leaves visible boxes) + `20%` dashed border, clear `2f` post-land | Without patches, baked rows show underneath early and ghost against flying cards. |
| Seam flash | Bottom `2px` feathered accent seam expands from center in `5f` (`Easing.out cubic`) and clears in `8f` with `7px` glow | Flash strictly once on the bottom edge only. Four-sided flashes resemble selection boxes. |
| Camera | `cy 500→740`, `zoom 1.12→1.25` continuous pan and advance across `68f` | Concurrent motion builds live assembly feel. Waiting for rows stalls pacing. Keep page edges outside frame bounds at both ends so empty margins never show. |

## Sound
Pair shot entry with `transition-soft` (`f475` in template). Omit per-row audio clicks on dense or even rows to avoid machine-gun audio. Rely on the visual bottom seam instead (S2).

## Known Pitfalls
- Rows must land inside real layout slots and lock flush (Q9). Floating above the surface breaks realism.
- Clip accent seams and light effects inside parent rounded corners (Q4 ruling). Light spilling outside rounded corners looks cheap.

## Reference Source
demos/ui-entrance/row-embed/RowEmbed.tsx (originally `template/src/aifl/live/SceneDetail.tsx`)
