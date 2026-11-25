---
name: marker-underline-title
summary: After a large headline settles, a variable-width, rough-edged marker stroke draws quickly left to right beneath the keyword, tilted slightly upward along italic slant.
use: Highlighting one keyword in a title ("new", "free", "AI"), handwritten or human brand tone, or inline callout emphasis.
duration: Starts +4–8f after title settles, draws in 8–12f, total 1–1.5s
energy: Low (single accent stroke that supports the title without competing)
---

## Intent
A hand-drawn marker stroke inside printed typography lifts one word out of the layout via material contrast, like circling a key point on a poster. Three rules control this shot: **speed** (8–12f in one fluid stroke, or it looks like a progress bar), **proximity** (tight beneath the text baseline, or it looks like a divider rule), and **slant alignment** (underline beneath italic words must slope upward from left to right; reversing the slope looks instantly fake).

## Motion Core
- Draw an SVG path (`strokeDashoffset` or clip box) left to right in 8–12f with ease-out tapering (fast start, slightly softer finish like hand pressure).
- Brush shape: widen the middle of the stroke, keep rough edges via subtle noise displacement or rough brush texture, and taper both ends for pen landing and lift.
- Position: place tight under the baseline (`bottom` offset ≈ `-0.1em`), tilting the centerline gently upward to follow italic lean.
- Timing: start `+4~8f` after the headline finishes settling. The underline emphasizes an already-read title; drawing simultaneously steals focus.
- Demo texture: pass the stroke through a deterministic dry-brush filter using low-frequency `feTurbulence` displacement (`1.8px`) for rough edges plus elongated high-frequency noise thresholding for dry-brush skips. Blend near-black warm ink into paper using `multiply`.
- Demo exports `MARKER_UNDERLINE_TITLE_DURATION = 75`: two staggered title lines settle at 22f, stroke draws across f32–42, and scene holds static for 33f.

## Parameters
| Parameter | Typical Value | Behavior |
|-----------|---------------|----------|
| Stroke duration | 10f (measured from reference clip; 14f drew rejection as slow) | Above 14f resembles a loading bar. Below 6f hides stroke direction. |
| Baseline offset | ≈`-0.1em` (tightened from `-40` to `-20` at 1080p to hug glyphs) | Too low looks like a horizontal divider. Too high crosses descenders cleanly. |
| Slope | Slight upward rise from left to right (matches italics) | **Reversed slope (high left, low right) looks fake immediately** and caused rework. |
| Stroke width | ~`0.12em` at center, ~0.6x at ends | Uniform width looks machine-drawn. Over 2x variance reads as calligraphy. |
| Edge roughness | Light edge noise | Excessive roughness looks like a glitch. Zero roughness looks like a CSS border. |

## Known Pitfalls
- The demo uses grayscale and placeholder assets. These parameters are initial values, not final production settings. Verify them with real assets before first production use.
- Overlaps domain with `draw-svg-trace` (kept separate intentionally): use `draw-svg-trace` for general icon or diagram traces, and use this card strictly for **marker text emphasis** with variable width, dry texture, and italic alignment.
- Slope ruling: comparison review caught v1 sloping down from left to right. Always match stroke angle to italic slant, or keep horizontal with slight jitter on roman text.
- Known gap: the reference clip (`notion-ai`) shows finer dry-brush grain gaps. Add finer brush noise in production if needed.

## Reference Source
demos/typography/marker-underline-title/
(MarkerUnderlineTitle.tsx)
Source clip: notion-ai.mp4
