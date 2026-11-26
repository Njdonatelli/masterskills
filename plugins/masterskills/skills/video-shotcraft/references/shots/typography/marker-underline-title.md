---
name: marker-underline-title
summary: After a large headline settles, a marker stroke draws quickly left to right beneath the keyword. It features rough edges, varied width, and an italic-matched slant.
use: Highlighting one keyword in a title ("new", "free", "AI"), handwritten brand tone, or inline callout emphasis.
duration: Starts +4–8f after title settles, draws in 8–12f, total 1–1.5s
energy: Low (single accent stroke supporting the title without competing)
---

## Intent
A hand-drawn marker stroke lifts one word out of printed text via material contrast. It resembles circling a point on a poster. Three rules control this shot. First, **keep speed fast** (`8–12f` in one sweep, or it resembles a loading bar). Second, **hug the baseline** (too low resembles a divider line). Third, **match glyph slope** (underline under italic text must tilt up left to right, because reverse slope looks fake immediately).

## Motion Core
- Draw an SVG path (`strokeDashoffset` or clip box) left to right in `8–12f`. Add an ease-out taper for a hand-pressure stop.
- Brush shape: widen middle width, roughen edges via noise or brush texture, and taper both ends.
- Position: hug beneath baseline (`bottom` offset ≈ `-0.1em`), tilting centerline gently upward along italic slant.
- Timing: start `+4~8f` after the headline finishes settling. The underline highlights an already-read word. Simultaneous drawing steals focus.
- Demo texture: apply a deterministic dry-brush filter (`feTurbulence` displacement `1.8px` plus elongated high-frequency gaps). Blend warm near-black ink into paper via `multiply`.
- Demo exports `MARKER_UNDERLINE_TITLE_DURATION = 75`. Two staggered title lines settle at `22f`, stroke draws `f32–42`, and scene holds `33f`.

## Parameters
| Parameter | Typical Value | Behavior |
|-----------|---------------|----------|
| Stroke span | `10f` (from reference clip, `14f` failed as slow) | Above `14f` resembles a progress bar. Below `6f` hides stroke direction. |
| Baseline offset | ≈`-0.1em` (tightened from `-40` to `-20` at 1080p to hug letters) | Too low resembles a horizontal divider. Too high crosses descenders. |
| Slope | Slight upward slope left to right (matches italics) | **Reversed slope (high left, low right) looks fake immediately** and forced rework. |
| Stroke width | ~`0.12em` center, ~`0.6x` ends | Even width resembles a machine line. Over `2x` variance resembles calligraphy. |
| Edge roughness | Light edge noise | Heavy noise resembles a glitch. Zero roughness resembles a CSS border. |

## Known Pitfalls
- The demo uses grayscale and placeholder assets. These parameters are initial values, not final production settings. Verify them with real assets before first production use.
- Overlaps domain with `draw-svg-trace` (kept separate intentionally). Use `draw-svg-trace` for icons or diagrams. Reserve this card for **marker text emphasis** with varied width, dry texture, and italic tilt.
- Slope ruling: comparison review caught v1 sloping down left to right. Match stroke tilt to italic slant, or keep horizontal with subtle jitter on roman text.
- Known gap: reference clip (`notion-ai`) shows finer dry-brush gaps. Add finer brush noise in production if needed.

## Reference Source
demos/typography/marker-underline-title/
(MarkerUnderlineTitle.tsx)
Source clip: notion-ai.mp4
