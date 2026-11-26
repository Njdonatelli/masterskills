---
name: canvas-materialize-moves
summary: Two canvas-build shots: panel-to-canvas arcs selected table rows into canvas cards, and diagram-cascade grows a tree from a typed prompt
use: AI or team demos showing outputs landing on an open canvas. Use A to turn rows into cards, and use B to grow a tree from text.
duration: A ~5s (150f) / B ~6s (180f)
energy: Medium
tags: ui-entrance
---

## Intent
Earlier cards generate text inside boxes (`document-typewriter-reveal`) or drive charts (`chart-live-moves`).
This card lets **items leave containers and form new shapes on an open canvas**.
Style A (`panel-to-canvas`) turns one table row into a card on one spring curve so viewers track the same item moving.
Style B (`diagram-cascade`) leads every node entry with connector lines so tree structure grows in strict order.

## Two-Style Guide
| Style | Method | Use |
|----|------|------|
| A `panel-to-canvas` | Cursor ticks checkboxes and clicks button. Rows lift, arc staggered, and cross-fade into tilted cards as panel slots collapse dashed. | Bulk import or send-to-board flows moving list rows onto a canvas |
| B `diagram-cascade` | Type prompt (purple confirm, shimmer), drop root line, and widen camera. Sprout `2` children and `4` grandchildren led by comet elbow lines. | AI diagram, mind map, or ER tree builders growing from text |

## Parameter Table
| Parameter | Typical Value | Tuning Notes |
|------|--------|----------|
| A Checkboxes | `14/24/34f` (`swift` arcs), `spring(damping 11, stiffness 300)` + `7f` check draw | Checking items previews which rows move. Checking all together reads as pre-selected UI. |
| A Launch stagger | Button `52f`, rows lift `56/62/68f` (`4f`: `+2%` scale, deeper shadow), `6f` gap | Synced launches look cloned, while gaps past `12f` leave trailing items behind. |
| A Arc spring | `spring(damping 17, stiffness 95, mass 0.9)`, bezier (`+220px` peak), size `3f` late | Straight paths look like transfers instead of arcs. Peaks under `100px` flatten out. |
| A Morph cross | Row `626×104` -> card `486×300`, radius `18→24`, `rowOp` off `u 0.08→0.4`, `cardOp` on `0.5→0.8` | Separate both opacity windows cleanly so row and card copy never overlap mid-flight. |
| A Card rest | Tilts `-2.5 / 1.8 / -1.2°`, `6f` landing `scaleY 0.97` squash rebound | Zero tilt looks like a stiff grid, while angles past `4°` look messy. |
| A Speed blur | `SpeedBlur amount 0.32`, `max 14` along arc tangent | Apply blur only in flight and zero it on landing. |
| B Prompt typing | `0.95–1.2f/char` jitter, `1.7f` space pause, purple confirm, `+4f` submit click | Keep confirm styling clear so typing finish connects visibly to tree build. |
| B Camera widen | Start `1.3×` on centered prompt, widen `72f smooth` to `1.0` on submit | Starting wide leaves half the frame blank for 2s. Widen alongside growing nodes. |
| B Tree timing | Root `submit+14f`, `22f` between tiers, `5f` between siblings, `spring(damping 14, stiffness 190)` | Tier gaps under `12f` look simultaneous. Anchor scale at top edge to pull from ports. |
| B Comet paths | SVG arc elbows (bottom port -> top port), `16f ease-out` draw `10f` before child, comet tip | Lines must lead nodes by `10f`. Drawing lines late breaks parent-to-child cause. |
| B Final breath | `lastNode+22f`, scale `1→1.03→1` (`28f smooth`) around tree center as glow rises | Scales above `1.06` look like a global zoom glitch. |

## Known Pitfalls
- Parameters come from grayscale placeholder tuning and are not final. Verify them with real assets on first live use.
- Use `chart-live-moves` for animating live charts, and reserve Style B for growing a fresh tree from text.
- Collapse empty panel slots into dashed blanks in Style A. Leaving intact rows turns a move into plain copying.
- Clamp content `opacity` cleanly during Style A's cross-fade because spring overshoot briefly pushes `u` above `1`.
- Anchor Style B's breathing scale around the tree's visual center (`960,620` in demo) rather than screen center.
- Build rounded elbows in Style B with SVG `A` arc commands instead of quadratic beziers. This keeps comet tips locked to line ends.

## Reference Code
demos/interaction/canvas-materialize-moves/
(DiagramCascadeBuild.tsx / PanelToCanvasMaterialize.tsx)
Source clip: miro-promo 84–92s (Style A) / 104–116s (Style B)
