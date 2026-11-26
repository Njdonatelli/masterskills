---
name: type-entrance-moves
summary: "One title-entry method: letter-drop-physics drops glyphs under gravity, bounces twice, and lands tilted. All glyphs snap upright together on the final beat."
use: Main title or chapter-card entries. Mutually exclusive within the title group alongside `type-assembly-moves` (assembly) and `document-typewriter-reveal` (typewriter).
duration: 5s per variant (includes hold and static ending, ~116f action, 150f demo)
energy: Medium-High (physical playfulness)
---

## Intent
The library already covers document typewriters and path assembly. This card adds **physical comedy**. Glyphs fall from above, bounce off the floor, land tilted, and snap upright together on the final beat. Use this for upbeat openers. In the demo, `"Shotcraft"` drops and tilts before `"Every shot lands on the beat."` appears as glyphs align. Limit title entry methods to `≤2` per video (P4).

## Approach
| Variant | Method | Use Case |
|---------|--------|----------|
| A `letter-drop-physics` | Glyphs drop staggered from above under gravity and bounce twice with decay. After resting tilted, all snap upright together on the final beat. | Lighthearted openers and playful title icebreakers. |

## Parameters
| Parameter | Typical Value | Behavior |
|-----------|---------------|----------|
| Drop curve | Glyph `i` starts `4 + 36·(1−(1−i/(n−1))^1.5)` (ends `4f`/`40f`, demo `6.5→1.6f`). Gravity `y = −DROP + DROP·(t/24)²`, bounces `30%` and `9%` (`4u(1−u)`). | `30%/9%` decay feels bouncy without silliness. Three or more bounces resemble jelly. |
| Landing tilt | Rotate to seeded hash `±6°` on floor impact and hold | Tilt delivers half the physical feel. Upright landing resembles an ordinary slide. |
| Snap-upright beat | After all land (such as frame `110`), snap all together over `6f` `ease-out` (`rotate→0`, `scale 1.06→1`) | Collective snap closes the joke. Staggering alignment breaks the synchronized drill beat. |
| Closing hold | `≥20f` static after motion ends | R1: lock every property during static hold, including zeroed tilt. |

## Known Pitfalls
- The demo uses grayscale and placeholder assets. These parameters are initial values, not final production settings. Verify them with real assets before first production use.
- Impact thuds rely heavily on sound (`sound-design.md §4.5`). Frame-locked hits double perceived weight. Silent renders work but lose half their punch.
- Glyphs do not collide physically because each follows an independent path. Keep normal letter spacing. Mutual collision math costs too much for minimal visual gain.
- Avoid words with descenders (`g`, `j`, `p`, `q`, `y`), or adjust floor height per glyph. The demo aligns to baseline, so descenders sink into the floor.
- Title entries demand high attention. Never launch another high-energy element on the same frame.

## Reference Source
demos/typography/type-entrance-moves/
(LetterDropPhysics.tsx)
