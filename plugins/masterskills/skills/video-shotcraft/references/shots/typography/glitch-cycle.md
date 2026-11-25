---
name: glitch-cycle
summary: Four status phrases rotate in one fixed-width slot. Probability keyframes [1,0,0,0.1,0,0,1] scramble start and end frames, add mid-phrase single-character jitters, and trigger RGB split plus line offset at cuts. The final phrase drops probability to 0 for a clean stop.
use: Status updates during load, build, or deploy steps; technical intro narration; machine-paced time progression beds.
duration: About 5.6s (168f@30fps; demo runs 38f per phrase and holds the last phrase to the end)
energy: Medium-High (continuous high-frequency noise pulses with peaks at switches)
---

## Intent
Four lines that appear sequentially make a dull status display. Cycling compresses all four into **one slot**. Glitch noise breaks and reforms each phrase at its start and end, while the middle stays clear except for rare single-character ticks. Viewers perceive one system advancing through stages instead of four isolated captions. Noise density sets the grammar: heavy noise means switching, and low noise means holding state. A bottom progress bar links all four beats into one timeline, and the final phrase drives probability to 0 so the shot ends clear.

## Motion Core
- Pre-build `MAXCH` spans (`min-width:0.66em` fixed slot width) sized to the longest phrase. Pad shorter phrases symmetrically with spaces to center the line. **Keep the character count fixed and swap text content only**, so the line never reflows.
- Divide time evenly: `slot = floor(frame / SLOT)` and local progress `p = (frame - slot·SLOT)/SLOT`. The demo uses `SLOT=38f` and holds the final phrase clear for ~28f to the end.
- Linearly interpolate glitch probability keyframes `KF=[1,0,0,0.1,0,0,1]` by `p`: **1.0 at start (full scramble), 0 in mid-span, a 0.1 tick near `p=0.5`, and 1.0 at end to dissolve into the next phrase.**
- The final phrase uses `KF_LAST=[1,0,0,0.1,0,0,0]` so probability reaches 0 at `t=1` and leaves the frame clear.
- Test each character: when `rand(i·31 + bucket·17 + slot·97) < g`, replace it from the symbol pool and tint it with an accent or dark color (demo aurora: pink or dark violet). Set `bucket = floor(frame/2)` to re-roll every 2 frames.
- Multiply whole-line jitter and RGB split by `g` (480 design coordinates; demo uses 1920 native with 104px phrases): `jx = ±g·10`px (demo `±g·36`), `jy = ±g·4`px (demo `±g·10`), and left/right `text-shadow` offset `g·3`px (demo pink and ice-blue at `g·10` when `g>0.04`). **One noise variable drives glyph swaps, jitter, and color split together**, so channels never clash. At `g>0.25`, `g` also drives a horizontal tear band (splitting the line into three strips with a middle offset re-rolled every 2f). At `g>0.45`, add 3 pixel-block ghosts.
- Demo layout: Top status row (pulsing dot, `RENDERING`, project name, render number), four corner brackets around the slot, and a linear 1100px progress track below with three beat ticks and a glowing head plus `STEP n/4` and percentage (`tabular-nums`). When the final phrase clears, emit one soft glow once, switch status to `RENDERED`, solidify the dot, and raise an accent credit line (`video-shotcraft` logo and wordmark).

## Parameters
| Parameter | Typical Value | Behavior |
|-----------|---------------|----------|
| Phrase list | 4 phrases, max 17 chars (demo `LOCKING BEAT GRID`) | 42f per phrase is the lower limit for reading a state. With 5+ phrases, each drops below 34f and looks like flashing noise. |
| Keyframes | `[1,0,0,0.1,0,0,1]` (6 segments) | The mid `0.1` tick proves the system stays live. Removing it makes the middle rigid. Raising `0` segments above `0.3` blurs the whole shot into noise. |
| Re-roll rate | Every 2 frames (`floor(frame/2)`) | Changing every 1f blurs into gray smear. Holding 4f+ lets viewers read the random characters as real words instead of noise. |
| Jitter range | `x ±g·10` / `y ±g·4`px (480 space; ~×3.6 at 1920) | Horizontal jitter larger than vertical creates horizontal tear. Equal x/y jitter looks like an earthquake. Exceeding ~2 glyph widths knocks the line out of its slot. |
| RGB split | Left red / right cyan at `g·3`px, threshold `g>0.04` | Defines the electronic glitch style. Without the threshold, the mid `0.1` tick adds constant color fringe. |
| Slot font | SF Mono 26px (480 space; 104px native), `0.64–0.66em` slots | Monospace font and fixed slot width are mandatory. Add 3px letter spacing so scrambled glyphs breathe instead of forming solid blocks. |
| Progress bar | 150×2px (1100×4px native), accent gradient fill, linear + 4 beat ticks | Serves as the only linear reference that anchors the four noise beats. Removing it hides forward progress. |

## Known Pitfalls
- The demo uses grayscale and placeholder assets. These parameters are initial values, not final production settings. Verify them with real assets before first production use.
- **Match character counts across all four phrases (demo uses 12–17 chars).** Slot count locks to the longest phrase, and short phrases pad spaces on the right. A 4-char phrase paired with a 30-char phrase leaves the short text isolated on the left and breaks rhythm.
- Keyframes map across 6 equal segments of each phrase window. Adding phrases shrinks each phrase duration while keyframe ratios stay fixed, weakening full-scramble cuts. Above 5 phrases, widen the leading and trailing `1.0` segments.
- The last phrase must use `KF_LAST` ending at `0`. Using standard `KF` leaves `t=1` in full scramble, making the cut to the next shot look unfinished.
- Dark backgrounds only: dark ground plus cold/vivid noise forms the base look (demo uses aurora dark violet-black with pink/ice-blue split). RGB split vanishes on light backgrounds. Sync electronic glitch or switch sounds to the four cut points. Follow `sound-design.md` rules (consistent sound per element class, alternating dual samples for repeats).

## Reference Source
demos/typography/glitch-cycle/
(GlitchCycle.tsx)
