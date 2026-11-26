---
name: typewriter-moves
summary: "Typewriter `error-retype` plays three acts. It types a generic phrase, pauses, backspaces it away, and types the value phrase faster."
use: Slogan or value-card corrections, contrast copy, or time-driven text entries.
duration: ~5.3s (160f)
energy: Medium-Low
tags: opening
---

## Intent
Typing is the only text entry with built-in pacing because glyphs arrive one by one without extra motion. Variant A treats typing as a **monologue**. Type a weak phrase (`"just a slideshow"` under `"Introducing video-shotcraft"`), pause in doubt, backspace it out, and retype the promise (`"your cinematic crew"`) faster. All tension comes from speed contrast across those three acts.

## Variant
| Variant | Method | Use Case |
|---------|--------|----------|
| A `error-retype` | Type `2f/char`, pause `16f` while caret blinks twice, delete `1.5f/char`, and retype `1.5f/char` with zero pause. Caret stays solid while active and blinks only during doubt. | Self-correcting slogans and contrast statements. |

## Parameters
| Parameter | Typical Value | Behavior |
|-----------|---------------|----------|
| Character step | `substring(0, floor((f-start)/step))`, frame-locked without easing | Any easing on typing speed resembles a progress loader. |
| Three speeds | Type `2f/char`, delete `1.5f`, retype `1.5f` with zero pause | Speed differences must stay obvious. Equal speeds resemble a bug instead of a choice. |
| Three caret states | Solid during type/delete (decisive), blinks twice at `4f` half-period during pause (doubt), blinks twice on finish then unmounts | Caret conveys intent. Constant blinking erases hesitation contrast. |
| Layout | Fixed-width per-glyph spans (`60px` monospace slots), left-anchored | Proportional fonts or whole-string width checks cause line reflow jitter on every frame. |
| Closing hold | `≥50f` static | Even `0.05` leftover caret opacity ruins full stillness. |

## Known Pitfalls
- The demo uses grayscale and placeholder assets. These parameters are initial values, not final production settings. Verify them with real assets before first production use.
- Strictly audio-dependent: sync keystrokes per glyph with lower-pitched delete clicks (`sound-design.md §4.5`). Silent typing loses pacing.
- Use at most once per video. One correction feels deliberate. Two corrections feel indecisive.
- Use either a monospace font or fixed per-glyph spans. Otherwise incoming glyphs shift the line sideways and jitter.

## Reference Source
demos/typography/typewriter-moves/
(TypewriterErrorRetype.tsx)
