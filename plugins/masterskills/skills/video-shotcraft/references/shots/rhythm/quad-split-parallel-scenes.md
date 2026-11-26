---
name: quad-split-parallel-scenes
summary: The frame cuts straight into a 2x2 grid running four micro-scenes concurrently with events staggered 3-6 frames apart.
use: High-density rhythm montage conveying parallel capabilities, suited for a trailer chorus peak.
duration: 90f (3s at 30fps: 0-62f parallel activity + 28f static poster hold, zero transitions)
energy: High (four parallel tracks with staggered accents for a BGM chorus peak)
---

## Intent
Replace sequential demonstration with concurrent density. Four micro-scenes run simultaneously so viewers cannot inspect every detail at once. Yet one major motion lands every `3-6` frames to drive rapid scanning. Replace any quadrant's content freely while preserving the staggered timing schedule.

## Motion Core
- Four independent quadrants (demo shows four `video-shotcraft` stages). TL opens browser tabs with `overshoot`, types a URL, raises a page title (`44f`), and pushes `1->1.1` (`inQuad`). TR types a CLI command, prints two output lines, and triggers a whip push (`1->1.85`, `5px` sine blur, old lines `8%`). BL drops three `132px` words sequentially with `overshoot`. BR shows an approval card and clicks `Approve` via Bezier cursor (flipping to `Approved`). It then clicks `Publish` and raises a live toast.
- Stagger schedule defines rhythm: TL tabs `6/11/16/21`, page `44`. TR lines `27/33`, push `37`. BL words `14/30/49`. BR click `25`, flip `27`, click `52`, toast `56`. Keep `>=3` frames between major events across quadrants.
- Offset cursor blink periods (`16f` vs `14f` with `+5f` phase) so cursors never flash in lockstep.
- Style quadrant backdrops in a light/dark checkerboard (`ember`: `#f7eee4`, `#160d09`, solid orange, `#e9d7c4`) with `8px` gutters and `20px` corners. Size quadrant type for 1080p legibility (secondary `>=32px`, hero words `132px`).
- At `62f`, all four quadrants rest in finished poster states for a `28f` hold (`Launch film.`, `promo.mp4 ready`, `Prompt. Render. Ship.`, `Live · 3,214 views`).

## Parameters
| Parameter | Typical Value | Tuning Notes |
|---|---|---|
| Event stagger | `3-6f` between major quadrant events | Under `2f` looks simultaneous and stiff. Over `8f` breaks density momentum. |
| TL gentle push | `inQuad 1->1.1`, origin `50% 90%` | Keeps TL alive between events. Larger scales crowd corner labels. |
| TR whip push | `37-47f`, `scale 1.85`, peak `5px` blur, old lines `8%` | Acts as the heaviest beat in the shot. Align to a major BGM accent with sine blur. |
| Typing pace | TL `20` chars (`0-40f`), TR `19` chars (`0-24f`) | Keep character counts near original when editing copy so typing alignment holds. |
| BR chain | Enter `4` -> aim `14` -> click `25` -> flip `27` -> aim `38` -> click `52` -> toast `56` | Shift downstream timestamps together when adjusting early cues. Toast overshoot ends the chain. |
| Palette check | Light / dark / accent / light checkerboard | Keep at least `15%` luminance contrast across adjacent quadrants so grid separation holds. |
| Closing hold | `28f` settled hold after `62f` | Give viewers one beat to scan all four completed panels together. |

## Known Pitfalls
- When substituting captures or other cards, map key events onto the original stagger schedule. Keep all four quadrants acting as one rhythmic unit.
- Density peaks around `2.1s`. Extending runtime requires adding a second round of events per quadrant before the final hold.
- Compute cursor blinks from frame index (`16f` and `14f+5` cycles) and verify phase offsets whenever changing timestamps.
- Simultaneous typing or simultaneous pops ruin the pattern. Check every frame so two quadrants never fire major events together.

## Reference Implementation
`demos/rhythm/quad-split-parallel-scenes/QuadSplitParallelScenes.tsx`
