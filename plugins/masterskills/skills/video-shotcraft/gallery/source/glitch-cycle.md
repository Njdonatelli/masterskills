---
name: glitch-cycle
summary: Four status phrases rotate in one fixed-width slot. Keyframes [1,0,0,0.1,0,0,1] scramble edges and add mid-phrase glyph ticks. Noise drives RGB split and line jitter before dropping to 0 on phrase 4.
use: Status updates during load, build, or deploy steps, technical intro narration, or machine-paced time beds.
duration: About 5.6s (168f@30fps, demo runs 38f per phrase and holds the last phrase to the end)
energy: Medium-High (continuous high-frequency noise pulses with peaks at switches)
---

## Intent
Four lines appearing sequentially make a dull status display. Cycling compresses all four into **one slot**. Glitch noise scrambles each phrase at its start and end. The middle stays clear except for rare single-character ticks. Viewers perceive one system advancing through stages instead of four isolated captions. Noise density sets the grammar: heavy noise means switching, and low noise means holding state. A bottom progress bar links all four beats into one timeline. The final phrase drives probability to 0 so the shot finishes legible.

## Motion Core
- Pre-build `MAXCH` spans (`min-width:0.66em` fixed slot width) sized to the longest phrase. Pad shorter phrases symmetrically with spaces to center the line. **Keep character count fixed and swap text only** so the line never reflows.
- Divide time evenly: `slot = floor(frame / SLOT)` and local progress `p = (frame - slot·SLOT)/SLOT`. Demo uses `SLOT=38f` and holds the final phrase clear for ~28f to end.
- Interpolate glitch probability keyframes `KF=[1,0,0,0.1,0,0,1]` linearly by `p`. Set `1.0` at start (full scramble), `0` mid-span, `0.1` near `p=0.5`, and `1.0` at end.
- Final phrase uses `KF_LAST=[1,0,0,0.1,0,0,0]` so probability hits `0` at `t=1` and leaves the frame legible.
- Test each character: when `rand(i·31 + bucket·17 + slot·97) < g`, swap it from the symbol pool. Tint replaced glyphs with an accent or dark color (demo aurora: pink or dark violet). Set `bucket = floor(frame/2)` to re-roll every `2f`.
- Multiply line jitter and RGB split by `g` (480 design coords, demo uses 1920 native with 104px phrases). Set `jx = ±g·10`px (demo `±g·36`), `jy = ±g·4`px (demo `±g·10`), and `text-shadow` split `g·3`px (demo pink/ice-blue at `g·10` for `g>0.04`). **One noise value drives glyph swaps, jitter, and color split together**, preventing channel conflicts. At `g>0.25`, split the line into three strips with a re-rolled middle tear every `2f`. At `g>0.45`, add 3 pixel-block ghosts.
- Demo layout: show a top status row (pulsing dot, `RENDERING`, project name, render ID) and four corner brackets. Add an `1100px` progress track with three beat ticks and `STEP n/4` (`tabular-nums`). When phrase 4 clears, flash one soft glow and switch status to `RENDERED`. Solidify the dot and raise an accent credit (`video-shotcraft` logo and wordmark).

## Parameters
| Parameter | Typical Value | Behavior |
|-----------|---------------|----------|
| Phrase list | 4 phrases, max 17 chars (demo `LOCKING BEAT GRID`) | `42f` per phrase is the lower limit for reading state. With 5+ phrases, each drops below `34f` and resembles flashing noise. |
| Keyframes | `[1,0,0,0.1,0,0,1]` (6 segments) | Mid `0.1` tick proves live signal. Removing it makes the middle rigid. Raising `0` segments above `0.3` blurs the shot into noise. |
| Re-roll rate | Every `2` frames (`floor(frame/2)`) | Changing every `1f` blurs into gray smear. Holding `4f+` lets viewers read random glyphs as real words instead of noise. |
| Jitter range | `x ±g·10` / `y ±g·4`px (480 space, ~`×3.6` at 1920) | Wider `x` jitter creates horizontal tear, while equal `x/y` jitter resembles an earthquake. Past ~`2` glyph widths knocks text outside its slot. |
| RGB split | Left red / right cyan at `g·3`px, threshold `g>0.04` | Defines the electronic glitch look. Without threshold, the mid `0.1` tick adds constant color fringe. |
| Slot font | SF Mono `26px` (480 space, `104px` native), `0.64–0.66em` slots | Monospace font and fixed slot width are mandatory. Add `3px` letter spacing so scrambled glyphs avoid forming solid blocks. |
| Progress bar | `150×2px` (`1100×4px` native), accent gradient, linear + 4 beat ticks | Sole linear anchor for the four noise beats. Removing it hides forward progress. |

## Known Pitfalls
- The demo uses grayscale and placeholder assets. These parameters are initial values, not final production settings. Verify them with real assets before first production use.
- **Match character counts across all four phrases.** Demo uses `12–17` chars. Slot count locks to the longest phrase, padding spaces right on shorter lines. A 4-char line beside a 30-char line isolates the short line left and breaks balance.
- Keyframes map across 6 equal segments per phrase window. Adding phrases shrinks phrase durations while ratios stay fixed, weakening scramble cuts. Above 5 phrases, widen leading and trailing `1.0` segments.
- Final phrase must use `KF_LAST` ending at `0`. Standard `KF` leaves `t=1` scrambled, making the cut to the next shot look unfinished.
- Dark grounds only. Cold or bright noise on dark ground defines the base look (aurora violet-black with pink/ice-blue split). RGB split disappears on light backgrounds. Sync electronic glitch or switch sounds to all four cuts (`sound-design.md` dual-sample rules).

## Reference Source
demos/typography/glitch-cycle/
(GlitchCycle.tsx)
