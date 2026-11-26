---
name: mosaic-reframe
summary: Twelve tiles morph across a regular grid, a featured mosaic, and a tilted cascade by interpolating center, size, and rotation individually.
use: Multi-layout showcase proving flexible content views for portfolios, template galleries, or photo managers.
duration: Approx. 7.1s (214f at 30fps: enter 0-22f, hold A, A->B 56-92f, hold B, B->C 132-176f, hold C to 214f)
energy: Medium (continuous composed layout transitions with zero harsh impacts)
---

## Intent
Show intelligent layout adaptation instead of static grids. Twelve tiles move continuously from an orderly archive (`4x3` grid), into a curated editorial layout (featured `mosaic`), and finally into an angled diagonal `cascade`.

## Motion Core
- Define all three layouts in `1920x1080` coordinates inside bounds `x: 96-1824, y: 212-984`. A uses a `4x3` grid (`24px` gap). B uses a `6x4` mosaic (hero `3x2`, `16px` gap). C fans `300x372` photo prints from `(850,214)` to `(1724,930)` rotating `rot = -15 deg + i*3 deg`.
- Interpolate each tile's center `(x, y)`, size `(w, h)`, and `rot` separately rather than using `transform: scale`, keeping rounded corners and shadows exact. Position arrives first, `w/h` follow `2f` later, and rotation ends `4f` later (adding slight `B->C` overshoot `bezier(0.45,0,0.3,1.22)`).
- Drive transitions via `bezier(0.75,0,0.15,1)` (`26f` `A->B`, `30f` `B->C`), lifting tiles `+3.5%` in scale with deeper soft shadows mid-flight before settling flat.
- Causal trigger: top-right segmented pill (`Grid / Mosaic / Cascade`) slides first (`12f` `EASE.snappy` with stretch), and tiles start rearranging `4f` later.
- Staggering: `A->B` runs fast-to-slow across `10f`. `B->C` deals out evenly across `14f` while flipping stacking order so later tiles overlap earlier ones (invisible because `B` tiles never overlap).
- Distinct tonal layers: State B adds serif captions (`"Featured shot"`, `"Golden Hour"`, `"Shot 01 · Crash zoom · 4.5 s"`). State C adds `14px` white photo borders beneath `"Every shot, in sequence."` + tagline (bottom-left) in the `video-shotcraft` `12`-shot storyboard demo.
- Open with `12` tiles rising diagonally (`16f` `EASE.snappy`) as camera advances `1->1.025` gently overall.

## Parameters
| Parameter | Typical Value | Tuning Notes |
|---|---|---|
| Phase / hold length | `A->B` `26f`, `B->C` `30f`, holds `A 30f`, `B 36f`, `C 34f` | Holds below `20f` merge three layouts into an unreadable blur. |
| Control lag | `4f` delay from pill slide to tiles | `0f` hides causality. Over `8f` makes controls feel sluggish. |
| Stagger span | `A->B` `10f`, `B->C` `14f` | `0f` looks mechanical. Over `24f` turns layout morphs into an endless wave. |
| Cascade layout | `300x372` prints, step `approx. (79,65)px`, `rot -15 deg + 3 deg/tile` | Progressive rotation builds the arc. Equal angles flatten into a slanted grid. |
| Mosaic hero slot | Top-left `3x2` cells | Reassign `slots` freely while keeping at least one `2x2+` hero anchor. |
| Flight lift | `+3.5%` scale, shadow `elevation 6->40` | Excessive lift looks erratic. Zero lift feels flat and weightless. |
| Tile imagery | Procedural SVG film stills (`viewBox` + `slice`) | When using real photos, keep `overflow: hidden` rounded boxes with `object-fit: cover`. |

## Known Pitfalls
- Never replace independent `w/h` animation with `transform: scale`. Use `object-fit: cover` inside animated boxes so photos crop without distortion.
- State C intentionally crops the bottom-right tile against the edge. Route the diagonal clear of the top-left header and top-right toggle while keeping bottom-left open for text.
- Portrait prints crop landscape photos to center vertical strips. Center subjects horizontally (shift hero sun slightly right away from lower-left captions).
- Switch `zIndex` strictly on non-overlapping frames (`B->C` start). Mid-flight `zIndex` changes cause sudden tile pops.
- Accumulated windows and lags push `B->C` landing to `f176`. To add more states, compress earlier phases instead of pushing past `t=1` so all tiles settle in time.

## Reference Implementation
`demos/transition/mosaic-reframe/MosaicReframe.tsx`
