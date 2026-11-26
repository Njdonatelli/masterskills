---
name: brace-expand
summary: Two small curly braces appear touching at center, then expand outward with overshoot to title scale. Text clip width locks to inner brace edges like curtains, and tracking relaxes after landing.
use: Title cards for developer or technical products, section openings, or minimal single-symbol reveals.
duration: About 4s (120f@30fps, cursor 0–6f, 6f brace hard cut, 14f expand, 40–64f tracking relax, subtitle, hold)
energy: Medium (single overshoot is the only peak, rest stays still)
---

## Intent
Among title reveal methods, this card is the most minimal. It avoids mask bars, per-character timing, and positional slides. Only two braces move outward and reveal the text between them. Curly braces (`{}`) carry native code syntax. In technical products, viewers treat them as the content container itself. The critical rule is to **lock clip width strictly to brace positions**. If text fades or wipes independently, braces become decoration and lose the curtain effect.

## Motion Core
- Frame 0 opens with a blinking input cursor at center for an editor feel, not an empty frame. At 6f, two touching `"{}"` braces at 0.4x scale **replace the cursor with a hard cut** (no fade). Hold still for 8f so viewers identify the braces first.
- Expand with `ex = springAt(f, 14, { damping: 14, stiffness: 130 })`. It hits target around +8f, peaks at ~9% overshoot near +11f, and settles around +24f with one visible rebound.
- Scale both braces simultaneously via `sc = mix(0.4, 1, ex)`. Set curtain half-width `x = (HALF − INNER)·ex·sc` and brace centers to `±(x + INNER·sc)` (`HALF=676`, `INNER=64`). **Multiply offset by scale** so growth also pushes braces outward. At `ex=0`, inner edges touch.
- Set text reveal width `clip.width = 2x` (strictly locked to inner brace edges). Add 14px feathering on both sides, narrowing the feather when the clip is narrow.
- Apply `scale(sc)` to text so it shares `sc` with the braces. After landing, relax letter spacing from −0.05em to −0.03em (40–64f `smooth`) like a breath.
- Texture (`midnight` look): Use monospace 300px electric-blue braces with bloom peaking at overshoot and decaying across 34–64f. Add horizontal velocity motion blur during fast expansion (`amount` 0.22, cap 16, 0 at rest). Set title (`video-shotcraft` in lowercase) to 164px weight 800 with white-to-cool-blue gradient. Add a 32px radial dot grid, top light, horizon glow, and a widening cold reflection below.
- Follow-up: Eyebrow `// shot recipes for your agent` (32px cyan monospace) tightens tracking from 44f. Subtitle (`Frame motion. Craft the shot.`) emerges word by word with defocus from 54f. Zoom the full scene slowly from 1 to 1.012 across 70–120f.
- Position braces, clip box, and text absolutely relative to center x=960. **Do not use flex** because changing widths cause reflow.

## Parameters
| Parameter | Typical Value | Behavior |
|-----------|---------------|----------|
| Brace entry | 6f hard cut replaces cursor | Hard cut establishes the symbol instantly. Fading skips the hold where viewers identify braces, making expansion feel sudden. |
| Expand spring | 14f start, damping 14 / stiffness 130 (≈9% overshoot) | Sole peak in the shot. Damping ≥18 glides without tension. Below 12 rebounds twice like jelly. |
| Half-span | `HALF = 676px` (brace center), `INNER = 64px` (center to inner edge) | Sets maximum title capacity: inner cavity equals `2·(HALF−INNER) = 1224px`. |
| Scale | `mix(0.4, 1, ex)`, braces 300px / text 164px | `0.4` resembles small code text. Above `0.8` hides growth. Below `0.3` resembles tiny punctuation. |
| Copy width | `"video-shotcraft"` at 164px measures ≈1130px (1224px cavity minus feather) | Much narrower copy reveals completely before braces arrive. Wider copy clips at both ends. |
| Tracking relax | −0.05 to −0.03em, 40–64f `smooth` | Creates a settling breath after arrival. Keep expanded text inside the cavity. |
| Motion blur | SpeedBlur amount 0.22 / max 16 | At `0.35`, peak frames smear braces into three horizontal lines and hide their shape. |

## Known Pitfalls
- **Copy length must match `HALF`.** The clip cuts edges without shrinking text. Longer titles clip at both ends unless you increase `HALF` or reduce font size. Chinese glyphs are roughly twice as wide as Latin letters, so 6 characters approach the limit.
- Clip width grows from 0, so text **always reveals from center outward**. Center visual weight with single-line short phrases. Asymmetric phrasing reveals awkwardly.
- Braces and text must share one `sc` variable. Two separate scale curves, even with equal values, desync during overshoot frames so braces finish before text stops growing.
- Allow only one overshoot. Keep all other moves free of overshoot so attention stays on the opening move. Extra overshoots dilute that peak.
- The clip box height stays fixed at 220px for a 164px title with margin. Update clip height if changing font size substantially, or ascenders clip.
- Sound: Pair opening motion with one short mechanical or wooden click, then silence after landing. Follow `sound-design.md` rules.

## Reference Source
demos/typography/brace-expand/
(BraceExpand.tsx)
