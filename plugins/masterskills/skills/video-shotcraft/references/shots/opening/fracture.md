---
name: fracture
summary: Twenty-five 3D tiles fly from scattered space into a poster on a center-out ripple, hold for copy, then spin off-screen.
use: Opening brand or poster reveal moving from chaos to order. Use reversed or exit segments as a hard transition.
duration: Approx. 5.2s (156f at 30fps: assemble 0-2.6s, hold 1s, scatter 1.5s)
energy: High (high energy at both ends with a static center hold matching BGM accents)
---

## Intent
Turn product formation into a physical event. Twenty-five `3D` fragments spin from scattered space into exact alignment to build one complete poster. Hold briefly so viewers read the headline. Then eject all fragments outward off-screen to clear the stage for the next shot. Symmetric entry and exit support both forward and reverse playback.

## Motion Core
- All `25` tiles start with deterministic offsets from `rand(seed)`: `+/-450px` X, `+/-300px` Y, `-210` to `+490px` Z, and `+/-180 deg` rotation.
- Entry uses a Manhattan-distance ripple: `delay = (|r-2| + |c-2|) * 0.045`. Center tiles land first and corners last. Each moves over `0.34` normalized time via `bezier(0.42,0,0.3,1)`, then oscillates under `2.5 deg` on `rotateX` over `~10f` to simulate seating.
- All `25` tiles slice one shared poster using local cell offsets. Surface shading darkens tiles as they turn away from the camera.
- Opacity rises via `tin * 2.5` to `1` early so distant pieces look solid instead of ghosting in.
- The poster prints `INTRODUCING` kicker and `video-shotcraft` wordmark (`mark` + lowercase name) across tile slices. Copy lights across `t=0.42-0.52` for the hold and tears apart with tiles on exit. During hold, the poster moves forward `3%`.
- Exit uses physical ejection rather than opacity drops. Each tile accelerates off-screen via `inCubic` along `atan2` radial angle (`+/-0.8` jitter) for `620-880px` while spinning `+/-150 deg`.

## Parameters
| Parameter | Typical Value | Tuning Notes |
|---|---|---|
| Grid | `5x5` tiles, `380x230px` each, `perspective 900px` | More tiles create finer ripples with smaller individual pieces. Perspective below `700` distorts sharply. |
| Initial scatter | `dx +/-450`, `dy +/-300`, `dz -210~+490` | Wider scatter feels more chaotic at start, requiring a longer delay window. |
| Ripple step | `0.045` per ring (Manhattan distance) | Above `0.07` reads like roll call. Below `0.03` loses the ripple wave. |
| Entry duration | `0.34` per tile (`inOutCubic`) | Shorter durations lock sharper. Pair with ripple step so the last tile lands by `t <= 0.6`. |
| Exit window | Launch at `0.70 + delay*0.5`, duration `0.18` (`inCubic`) | All tiles must clear frame before `t approx. 0.97`. Prior `0.72+delay*0.7` / `0.26` trapped corner tiles on edge (review 2026-08-05). |
| Exit distance | `620-880px` radial outward + random jitter | Insufficient travel leaves fragments visible along edges. Assign a random direction to the center tile. |
| Poster palette | `ACCENT_HUE=218` derives dark stage, top-left soft light, and glowing horizon arc | Change one hue constant to re-theme. Keep seam width at `0.5` design px so strokes never split. |

## Known Pitfalls
- Always eject tiles off-screen instead of reducing opacity to zero. Fading opacity destroys physical weight. Keep `opacity = min(1, tin*2.5)` uncoupled from exit timing.
- Compute every random offset with deterministic `rand(seed)` (or Remotion `random()`). True randomness flickers across renders.
- The hold (`t approx. 0.6-0.7`) is the sole window for reading copy. When lengthening copy, widen the gap between text reveal and tile launch.
- Never place the logo mark across a tile seam, or a crack cuts through the mark. The demo centers the wordmark on row `3` at size `22` inside column `2`. It flies intact on one tile. Re-check coordinates when resizing logo or grid.
- To build a transition, combine reverse and forward `t=0.7-1` scatter segments with distinct A/B textures mapped per tile.

## Reference Implementation
`demos/opening/fracture/Fracture.tsx`
