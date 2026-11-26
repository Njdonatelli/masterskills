---
name: page-waterfall-wall
summary: Sliced real page captures form 3–4 columns on a tilted 3D wall. Columns loop in opposite directions at distinct speeds under slow camera advance.
use: Volume shots for multiple pages, features, or templates, mid-montage builds, or post-intro product breadth beats.
duration: 4–6s (infinite loop body, trim duration to fit section need)
energy: Medium (flowing gallery showcase)
---

## Intent
Flowing breadth view: expose viewers to many passing pages within seconds to show scale rather than detail. Separate from `outro-group-photo-launch`, which gathers elements around a static logo to show product unity. This card flows without stopping to signal endless depth ("much more exists"). Also separate from `wall-reveal-moves`, which animates **wall entry** and can hand motion into this steady state.

## Motion Core
- Library component `assets/lib/VerticalTicker.tsx`: tilt parent via `perspective(1000px) rotateX(20°) scale(1.2)`. Double each column (`[...items, ...items]`) and wrap `translateY 0→-50%` by modulo. Top and bottom fade masks frame the loop.
- Opposite speeds create real parallax. Stagger loop spans across 3 columns (such as `12/9/14s`) and reverse the middle column. Equal speeds and directions resemble one flat scrolling image instead of independent columns.
- Apply slow camera advance (`scale 1→1.06` linear across the shot) on the outer wrapper. Steady one-way advance never fights infinite wall loops.
- Source assets: slice real sanitized page captures (Q1). Discrete card tiles outperform tall full-page screenshots because viewers identify card silhouettes faster during motion.

## Parameters
| Parameter | Typical Value | Behavior |
|-----------|---------------|----------|
| Column count | `3` (1080p) / `4` (ultrawide) | `2` columns fail to form a wall. `5` narrow columns blur small textures. |
| Loop durations | `≥25%` difference across columns (`12/9/14s`) | Close durations lose parallax depth. Columns faster than `7s` blur like frantic feeds. |
| Direction | Reverse middle column (`-1,1,-1` or alternating) | Same direction resembles one static image. Opposing motion proves separate columns. |
| Tilt / perspective | `rotateX 20°` / `perspective 1000px` | Above `25°` crushes top-row perspective (Q2). Below `12°` loses wall tilt depth. |
| Scale | `1.2` base + slow advance to ~`1.26` | `1.2` covers corner shrink from tilt without blank edges. Put zoom on an outer CSS `zoom` wrapper so text stays sharp (Q2). |
| Edge mask height | `200px` | Too short causes abrupt edge pops. Too tall leaves under `2` visible rows. |
| Loop period | `-50%` shift must match exact single-copy height (`items + n·gap`) | Library uses `marginBottom` to match exactly. Custom flex `gap` skips `gap/2` at the seam. |

## Known Pitfalls
- **Parameters derive from an external `remotion-3d-ticker` pattern, not final production runs. Verify them with real assets before first production use.**
- Keep total column height `≥` effective viewport height so the same slice never appears twice in one column. Never place identical slices in adjacent columns together.
- Use as an atmospheric breadth shot rather than a detail shot. Text only proves real UI authenticity. Use `spotlight-hero-card` whenever viewers must read one card.
- P4 avoid repeats: pair at most one waterfall wall with one converging outro photo (different patterns). Never use two waterfall walls.

## Reference Source
assets/lib/VerticalTicker.tsx (core component),
demo at demos/ui-entrance/page-waterfall-wall/ (PageWaterfallWall.tsx / VerticalTicker.tsx).
