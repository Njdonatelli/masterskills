---
name: draw-svg-trace
summary: An ink stroke with a visible pen tip traces around an element outline. It flashes black at closure to reveal content, and repeats briefly to underline a keyword.
use: Calling attention to one card, chart, or title, element-level trace (use `wall-reveal-moves` Variant B for full-page blueprints).
duration: 132f (10f cue + 40f trace + 16f flash handoff + 18f underline + 40f hold, about 4.4s)
energy: Medium
tags: typography
---

## Intent
Drawing elements live gives the clearest entry metaphor inside an ink-and-paper look. An invisible pen draws the object on screen instead of flying or fading it. `wall-reveal-moves` Variant B handles full-screen blueprints. This card focuses on **element-level close-ups**: one line, one subject, one closure, and a visible pen tip. An optional `18f` variant draws an underline beneath a keyword to share the same marker family.

## Motion Core
- **Skip perimeter measuring:** set `pathLength={1}` and `strokeDasharray="1"` on SVG `rect`/`path` nodes. Animate `dashoffset` `1→0` (`40f`, `Easing.inOut(cubic)`) without `getTotalLength`.
- **Pen tip:** stack three tapering dashes on the path (`0.04/6.4px`, `0.024/8px`, `0.011/9.6px`) with `dashoffset = tipLen − p` to lead the stroke. Add a solid nib with drop shadow along rounded-rect arc length. This makes motion look hand-drawn instead of a growing border.
- Lead-in cue: across `0–12f`, grow print crop marks at all four corners (`2f` stagger) over a faint dot grid. Frame 1 establishes the drawing surface immediately. Bounce crop marks outward `22px` and clear them upon closure.
- Closure flash: across `50–52f`, turn stroke pure black and thicken `6→11px`, then ease back across `52–58f`. Darken and thicken instead of adding glow on white grounds (prior verdict).
- Content reveal: across `56–66f`, vanish the trace layer while the element hairline appears. From `50f`, fill card ink, raise the card with shadow, and reveal rows top to bottom (`3f` stagger, unblur + rise). Grow bars from baseline (`1.5f` stagger).
- Second use: across `74–92f`, draw a permanent vermilion marker underline under `"100%"`. Follow a curved path with a trailing nib.

## Parameters
| Parameter | Typical Value | Behavior |
|-----------|---------------|----------|
| Trace speed | Full loop `40f` (`10→50f`, `inOut cubic` start/end) | Below `28f` feels rushed instead of drawn. Above `60f` resembles a slow progress spinner. |
| Line / nib | Main stroke `6px`, 3-step tip up to `9.6px`, nib `r 7.5` | Nib widths equal to or thinner than the main stroke disappear into the line. |
| Closure flash | `2f` black flash + thicken to `11px`, `6f` return | Without closure impact, finished drawing lacks punctuation. |
| Element size | `1120×660`, corner radius `28` (`rx` must match trace) | Occupying ~58% frame width gives scale weight. Match trace `rx` strictly to card radius. |
| Underline use | `18f` `out cubic` one-way draw, `12px` vermilion, `±5px` arc | Restrict to one keyword. Two or more lines resemble decorative dividers. |
| Closing hold | `40f` hold (`92→132f`) with `0.9%` slow zoom only | R1 |

## Known Pitfalls
- Demo uses a custom `video-shotcraft` render report card (`paper` ink look, `"Cuts on the beat / 100%"`, per-shot energy bars, wordmark). These parameters are initial values, not final production settings. Verify them with real assets before first production use.
- Mutually exclusive with `wall-reveal-moves` Variant B (full-page blueprint trace). Pick one per video to avoid repeating trace effects.
- Match trace geometry exactly to element outlines (such as `rx`). Tracing `14px` corners onto an `8px` card causes an obvious shape jump during handoff.
- Delay real content opacity until outline closure finishes, or coloring precedes drawing and breaks cause-and-effect order.
- Trace one element per callout. Queuing multiple traced boxes on one screen resembles a loading animation.

## Reference Source
demos/ui-entrance/draw-svg-trace/
(DrawSvgTrace.tsx)
