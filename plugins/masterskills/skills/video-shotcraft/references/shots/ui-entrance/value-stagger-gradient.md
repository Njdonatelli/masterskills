---
name: value-stagger-gradient
summary: Sixteen bars enter with staggered timing while height, hue, offset, and blur follow numeric gradients from first to last. Beat 2 moves stagger origin to center and scales pulse heights symmetrically outward.
use: Technique demos, parametric showcases, or direct UI entries for data, spectrum, and equalizer views.
duration: About 5.0s (150f@30fps)
energy: Medium-High (Beat 1 sweeps steadily, Beat 2 delivers one clear center pulse peak)
---

## Intent
Stagger usually offsets timing only. This card shows that stagger also distributes **values**. One index sets both *when* a bar moves and *how far* it moves. Two beats run an A/B test. Beat 1 starts at index `0` (monotonic ramp), then Beat 2 shifts origin to center (symmetric wave). Meanwhile, an on-screen code line swaps its `stagger` call to state the parameter change.

## Motion Core
- Helper `staggerVal(i, n, a, b, ease)` normalizes `k = i/(n-1)` and runs `lerp(k, a, b)` (matching anime.js `stagger([a, b])` value mode).
- Static setup gradients: hue `staggerVal(i,N,200,320)` and max height `staggerVal(i,N,92,32)` form an even blue-to-purple ramp across 16 bars.
- Per-frame gradients: offset `staggerVal(i,N,46,14)` and blur `staggerVal(i,N,8,2)`. Bar `1` travels `46px` from `8px` blur while bar `16` travels `14px` from `2px` blur. **Every bar covers a different distance in one entry.**
- Beat 1 timing stagger: `d = i*0.02` and `e = seg(t, 0.06+d, 0.28+d, E.outCubic)` span `16` bars over `0.3`. Drive `opacity = e`, `filter = blur((1-e)*b0)`, `translateY((1-e)*y0)`, and bottom-anchored `height = hMax*e` from one `e` without squashing corner radii.
- Beat 2 center origin: center distance `distC = |i - 7.5| / 7.5` drives `w = seg(t, 0.56 + distC*0.13, +0.18)`. Center bars trigger first and ripple outward (`from:'center'`).
- Beat 2 gradient amplitude: `amp = lerp(1-distC, 0.06, 0.42)` pulses center bars `+42%` and end bars `+6%`. Sine pulse `pulse = sin(w*π)` boosts height `hMax*e*(1+pulse*amp)` and `brightness(1+pulse*0.55)`.
- Syntax-colored code caption swaps over ~`5f` near `t≈0.52` (old line lifts and drops opacity while new line rises). `scale: stagger([1, 0.35])  hue: stagger([200, 320])` updates to `pulse: stagger([.06, .42], { from: 'center' })` right between both beats.

## Parameters
| Parameter | Typical Value | Behavior |
|-----------|---------------|----------|
| Bar count | `N=16` (`left: 8+i*5.4%`, width `3.4%`) | `16` bars show clear slope steps. Below `8` resembles isolated bars instead of a ramp. Above `24` needs spacing math updates. |
| Time stagger | `d = i*0.02` (≈`3f`/bar, `0.3` span) | `3f` forms one continuous sweep. Above `0.05` separates into individual roll calls and breaks unity. |
| Bar window | `0.22` (≈`33f`, `outCubic`) | `0.73x` total stagger so `~10+` bars move together. Shorter windows move one bar at a time. |
| Height ramp | `stagger([92, 32])`px | `2.9x` ratio reads clearly. Below `1.5x` hides slope. Above `4x` makes tail bars vanish. |
| Hue ramp | `stagger([200, 320])` | `120°` blue-to-purple span works well. Below `40°` wastes color range. Above `200°` wraps back toward red. |
| Offset / blur | `stagger([46,14])`px / `stagger([8,2])`px | Primary proof of value stagger. Making these constant reduces the shot to plain timing stagger. |
| Beat 2 origin | `from:'center'`, `distC*0.13` | `0.13` (~`4f`) creates outward travel. `0` pulses all bars together and invalidates `from`. |
| Pulse ramp | `lerp(1-distC, 0.06, 0.42)` | `7x` center-to-edge drop shapes a sharp wave. Large edge pulses hide the center origin. |
| Brighten pulse | `brightness(1 + pulse*0.55)` | `55%` lift shows clearly on dark grounds. Uniform brightness prevents overloading viewers with competing ramps. |

## Known Pitfalls
- Beat 1 ends on bar 16 at `0.28+15*0.02 = 0.58` while Beat 2 center starts at `0.56`. Adding bars or stagger collides entry into pulse. Delay `0.56` whenever adding bars.
- Outer bars finish Beat 2 across `0.69→0.87`, leaving ~`0.13` (`20f`) static hold before `t=1` so viewers see the final ramp.
- `distC` divides by `C=(N-1)/2`, causing `NaN` zero-division when `N=1` (`staggerVal` guards `n<=1 ? 0`, but `distC` omits that guard). Guard `distC` before setting `N=1`.
- Coordinates `left: 8+i*5.4%` and `3.4%` width tune specifically for `N=16` (`8+15*5.4+3.4 = 92.4%`). Recompute both percentages whenever changing bar count.
- The code caption prints anime.js API calls for **technique display**. Swap in meaningful copy or remove it in commercial product videos.
- Sixteen bottom dots (`bottom:17%`, opacity `.35`) remain static ornament. Their `+1.2%` offset centers under `3.4%` bars and must adjust with width changes.
- Dark ground (`#0a0b10`), high-saturation bars (`85%/66%`), and `12px` bloom work together. Light themes break bloom and `brightness` pulses. Use `saturate` or shadows instead.

## Reference Source
demos/ui-entrance/value-stagger-gradient/
(ValueStaggerGradient.tsx)
