---
name: bezier-source-converge-merge
summary: Four source nodes follow Bezier curves to one hub. Curves draw left to right, and nodes shrink to 0 along the path. Accent packets glide continuously, and curves retract to leave one logo disc.
use: Multi-source integration, unified ingest, or single-entry product mechanism shots.
duration: About 5.6s (168f@30fps)
energy: Medium (slow progression carried by gliding packets with one merge pulse)
---

## Intent
Claiming "we unify four sources" stays abstract in prose. This card makes it physical. Four paths draw left to right to connect. Four sources travel along those paths into one hub and shrink to `0` to merge. Paths then retract to leave only the brand mark. Clear starts and stops across three acts explain cause and effect without narration.

## Motion Core
- Path geometry: `d = "M -22,y L 74,y C 186,y 214,120 332,120"`. Paths enter from `-22`, pass node rest at `74`, and curve to `(332,120)`. Four start `y` values (`36/92/148/204`) create distinct curves and entry angles.
- Draw paths with `stroke-dasharray = len`, `dashoffset = len*(1-draw)`, and `seg(t, 0.04+i*0.045, +0.17, E.outQuad)`. The `0.045` stagger connects lines one by one.
- Place nodes along curves using `getPointAtLength`. Because `x=74` ends the straight lead line, compute rest ratio directly as `f0 = 96/len`. (A prior 40-step scan misaligned the column.) At runtime, compute `frac = f0 + (1-f0)*conv` with `conv = seg(t, 0.34, 0.74, E.inOutCubic)`.
- Three-stage shrink: shrink `44→15px` while `conv < 0.75`, then shrink `15→0px` across `conv ≥ 0.75`. Over 4x faster shrink in the final quarter simulates suction. Scale font size via `size*0.26` so labels stay attached.
- Data packets: drive `pkCycle = (seg(t, 0.1, 0.74, E.linear)*2) % 1` for two integer cycles, offset by `i*0.13`. Shape opacity via `1 - |cycle-0.5|*0.6` so packets brighten mid-path instead of popping at edges.
- Retract paths: `erase = seg(t, 0.78, 0.9, E.outQuad)` sets `dashoffset` negative (`-erase*len`). Lines wipe from start to hub to clear the stage.
- Hub logo: appear across `seg(t, 0.16, 0.26)` while scaling `0.7→1`. Pulse `+12%` at merge (`0.7→0.78 outBack`, `0.78→0.86 outQuad`). Show `endCap` caption after `0.84`.

## Parameters
| Parameter | Typical Value | Behavior |
|-----------|---------------|----------|
| Source count | 4 lanes (`y=36/92/148/204`, `56` gap) | 4 lanes show distinct curves without crowding. Above 6 merges middle curves and blurs entry angles. |
| Path draw | Start `0.04+i*0.045`, window `0.17`, `outQuad` | `0.045` yields ~7f stagger. Zero stagger draws all four together and loses sequential link feel. |
| Merge window | `0.34→0.74` (`inOutCubic`) | Main beat spans 40% of shot. `inOut` adds launch and arrival weight. `linear` resembles a conveyor belt. |
| Three-stage shrink | `44→15px` (first 75%) → `0` (last 25%) | Later `0.75` threshold sharpens suction. Moving to `0.5` loses the final merge snap. |
| Packet cycles | 2 integer cycles (`0.1→0.74 linear`) | Integer count keeps packets from stopping mid-path. Raising to 4 crowds packets onto nodes. |
| Packet offset | `i*0.13` | Staggers four lanes so packets never march in a vertical wall. |
| Path retract | `0.78→0.9`, negative `dashoffset` | Finishes in 12f. Start after nodes vanish (`conv=0.74` finish before `0.92`), or nodes float in air. |
| Logo pulse | `outBack +12%` (`0.7→0.78`) → return (`0.78→0.86`) | `12%` confirms intake clearly. Above `25%` steals focus from the merge. |

## Known Pitfalls
- `getTotalLength` and `getPointAtLength` require laid-out SVG nodes. Demo initializes lengths via `ready` flag on frame 1 `prime()` (fallback `|| 380`). Compute after `useEffect` or store constant lengths to prevent a frame-1 jump in Remotion.
- `f0` calibrates from straight segment length `96` (`96/len`). Re-calibrate `f0` when editing paths so nodes align at `x=74`.
- Node opacity stays full until `conv > 0.92`, so nodes vanish by shrinking to `0px` at `t=0.74`. Ensure shrink hits `0` before opacity cuts, or large discs vanish abruptly.
- Demo nodes use monochrome line icons (capture, shot card, code, audio) on white discs. Reserve accent color strictly for packets and ripples. Mount the hub logo on an opaque disc so converging line ends never show through open strokes.
- Hub `(332,120)`, `440×240` viewBox, and `overflow:visible` lock together (`x=-22` needs `overflow:visible` to start off-frame). Scale all coordinates together when resizing the canvas.
- Caption `"From screenshot to showreel"` enters after `0.84`. Align its cue to narration landing frames when using voiceover.

## Reference Source
demos/ui-entrance/bezier-source-converge-merge/
(BezierSourceConvergeMerge.tsx)
