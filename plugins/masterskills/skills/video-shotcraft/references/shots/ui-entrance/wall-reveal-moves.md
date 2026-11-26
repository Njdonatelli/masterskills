---
name: wall-reveal-moves
summary: "Two stationary wall reveals: bento-light-up traces and lights dark tiles sequentially. wireframe-draw-on sketches SVG blueprints before a vertical glow line reveals real UI."
use: Feature walls, card grids, or full-page showcases where layout starts in place and reveals without flying.
duration: About 5s per variant (A 150f / B 150f @30fps, including hold and static ending)
energy: Medium
---

## Intent
Previously, full-wall entries offered only `deck-deal-flyin` (high energy, flying tiles). However, brand scenes and build stories often require stillness. **Stationary batch reveals** keep layout fixed from frame 1. Viewers watch a state wave cross the wall instead of moving objects. Choose `deck-deal-flyin` when items surge into frame, and choose this card when layout illuminates in place.

## Two Variants
| Variant | Method | Use Case |
|---------|--------|----------|
| A `bento-light-up` | On a dark stage, a `3×2` bento wall (`600/420/420`, `420/420/600` rows) waits dim. A comet stroke traces each tile before content brightens and rises slightly. Ends with slow advance under `video-shotcraft` wordmark and `"Every shot, tuned in one place."`. | Dignified dark-theme brand sections and measured feature overviews. |
| B `wireframe-draw-on` | UI draws first as grouped SVG blueprints. A glowing vertical line then sweeps left to right to materialize real UI. (Demo shows `video-shotcraft` workspace with sidebar logo mark.) | "From blueprint to product" stories and flagship product debuts. |

## Parameters
| Parameter | Typical Value | Behavior |
|-----------|---------------|----------|
| A cadence | `20f` hold → `12f` step across 6 tiles (lit ~`96f`) → `25f` `scale 1→1.04` advance (`bezier 0.33,0,0.2,1`) → static hold | `12f` balances reading against pacing. Compress to `8–10f` for more tiles, keeping spacing even for poise instead of accelerating deals. |
| A tile cycle | Dim `opacity 0.18 + translateY 20px`. `pathLength=100` border draws in `8f` (`22%` `#e8b45e`/`#ffe3ae` comet) leaving `1.5px` rim. `+6f` content springs (`back-out 0.3,1.4,0.5,1`) in `8f`, glow dims to `0.4` `+12f` post-end. | **Offset border trace and content pop** so tiles never flash together. Shape mid-trace bloom via `lit·(1−lit)·4` with seeded sine variance (never unseeded random). |
| B blueprint trace | `20f` hold → `30f` staggered groups (`20f` sidebar, `30f` top, `40+i*3f` cards, `52f` chart). SVG `pathLength=1` (`dashoffset 1→0`) in `#6c7894` (`1.6px`/`1.25px` `round`) over `24px` dot grid and crop marks. | Group stagger mimics hand drafting instead of simultaneous printing. Stagger internal lines `+3f` with seeded length variance. |
| B materialize | `88–118f` UI opens via `clip-path inset(0 right% 0 0)` (`30f`, `bezier(0.55,0,0.25,1)`) behind `4px` scan line (`#ffc46b` glow, `86–92f`, `112–120f` exit) with `260px` glow. | Bind vertical line and clip edge to one `scan` value so they never desync. Keep ~`6f` pause (`82→88f`) between trace finish and sweep start. |
| Static closing | `≥15f` complete stillness after final motion ends (after advance in A, after scan exit in B) | R1 breathing rule: lock every property during hold, including glow, shadow, and specular leftovers. |

## Known Pitfalls
- **The demo uses grayscale and placeholder assets. These parameters are initial values, not final production settings. Verify them with real assets before first production use.**
- Single accent borders and scan lines pass focused glow limits (Q4). Yet allow **at most one full-wall light shot per video (P4)**. Running A and B together counts as duplicate wall effects.
- Variant B wireframes must match real UI elements pixel for pixel (demo matches `FakeDashboard` A). Re-align wireframes whenever changing copy, names, or logos because width shifts move breadcrumbs and break scan handoffs.
- Keep both variants stationary without horizontal entries (`translateX`). Move flying entries to `deck-deal-flyin` instead of mixing modes.
- Variant A's `0.18` dimmed state requires dark grounds (`#2a2a28`). Dimmed tiles on light grounds appear pale like broken contrast.

## Reference Source
demos/ui-entrance/wall-reveal-moves/
(BentoLightUp.tsx / WireframeDrawOn.tsx)
Status: Both variants include reference code and Gallery motion samples.
