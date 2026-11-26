---
name: before-after-slider-scrub
summary: Before-and-after divider scrub: a split handle whips fast from left to right with overshoot and sweeps slowly back to reveal the updated view
use: Clear single-shot comparisons for AI upgrades, code cleanup, or visual edits
duration: 4–5s
energy: Medium (fast whip provides impact, slow return provides reading time)
tags: interaction
---

## Intent
This shot defines the standard product compare pattern.
Two aligned views ("before" in muted contrast and "after" in sharp detail) occupy the exact same frame.
A vertical divider with a circular handle whips fast to `70%` with overshoot, pauses, and sweeps back slowly.
**Speed contrast tells the story**: the fast whip announces the change, and the slow return lets viewers inspect details.

## Motion Phases
| Phase | Frame Range | Content |
|------|------|------|
| 1 Rest | `f0–14` | Divider rests at `8%`. Over `f10–14`, it pulls left to `6.5%` in recoil. |
| 2 Fast whip | `12f` | Divider whips `8%→76%` (`out cubic`) past target. |
| 3 Rebound | `12f` | Divider settles `76%→70%`. |
| 4 Pause | `~18f` | Hold so viewers inspect the `after` view. |
| 5 Slow sweep | `~48f` | Divider sweeps slowly `70%→40%` for a second look. |
| 6 Freeze | Final `>=40f` | Complete stop on the split frame. |

## Parameter Table
| Parameter | Typical Value | Tuning Notes |
|------|--------|----------|
| Speed ratio | `12f` whip vs `48f` sweep (`~5:1`) | Ratios below `3:1` lose contrast between punch and review. |
| Reveal clip | Bind `after` layer `clip-path inset` right edge to handle `x` | Any lag between handle bar and clip breaks the effect. |
| Handle stretch | Circle grip + speed `scaleX` stretch (`1.18` peak), `1` at rest | Horizontal stretch gives the whipped handle physical weight. |
| Before grade | Low-contrast muted version | Keep `before` believable (real older state) instead of cartoonishly broken. |
| Corner tags | Place `BEFORE/AFTER` tags inside the main content zone | Earlier tests clipped tags over sidebars and avatars. |

## Known Pitfalls
- Parameters come from grayscale placeholder tuning and are not final. Verify them with real assets on first live use.
- Keep `before` and `after` layouts and camera angles identical (`theme-switch-moves` rule). Drift makes them look like two pages.
- Capture real screenshots for both states (Q1). Disable the feature or load old data instead of faking an ugly `before`.
- End the slow sweep at `40%` instead of `0%` so a clear slice of `after` stays visible at the end.
- Sound (S4): pair the fast whip with a whoosh and light tick. Keep the slow sweep silent or very quiet.

## Reference Code
demos/data/before-after-slider-scrub/
(BeforeAfterSliderScrub.tsx)
