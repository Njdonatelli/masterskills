---
name: logo-shrink-wordmark-lockup
summary: A neon ring shrinks into a white O with overshoot, swaps to the logo mark, reveals the wordmark, and adds a motto.
use: Brand sign-off outro collapsing fullscreen graphic energy into a standard icon, wordmark, and tagline lockup.
duration: Approx. 4.4s (132f at 30fps: shrink 0.1-1.2s, shift 1.5-2.1s, letters 2-2.7s, motto 3.2-3.7s)
energy: Medium (energetic contraction followed by measured lockup settling)
---

## Intent
Deliver a closing stamp. A fullscreen neon ring collapses into one compact icon and heals its slit into solid white to exit performance mode. The mark then shifts left so wordmark and motto settle into exact brand alignment.

## Motion Core
- Contraction curve: `scale` drops `5.4->1` (`t=0.02-0.28`, `inOutCubic`). Add a `sin(pi)*0.06` overshoot brake across `t=0.26-0.37` (`+6%` expansion then settle) for inertial stopping weight.
- Gap healing (`t=0.10-0.28`): neon glow drops to zero opacity as stroke shifts `#dfe9ff->#fff` and solid white `O` enters. All three layers cross-fade mid-flight to land as solid white.
- Entity swap (`t=0.24-0.32`): swap white `O` to the reversed `video-shotcraft` Frame Chisel mark on the brake beat at final size. Rotate the neon ring only, keeping the mark layer unrotated so chisel angles stay constant.
- Shift left (`t=0.34-0.47`): shift mark `-90.5px` (`inOutCubic`). Compute offset as half lockup width minus half icon width to fit the wordmark.
- Wordmark (`video-shotcraft`, `15` chars, `22px / 700`, lowercase) staggers at `0.46 + i*(0.24/15)`. Each letter shifts `translateX 8px->0` and rises `0->1` opacity over `0.10` (`outCubic`).
- Motto (`FRAME MOTION. CRAFT THE SHOT.` in `ACCENT`, `12.5px` tracking) enters as one line (`t=0.72-0.84`) without stagger.

## Parameters
| Parameter | Typical Value | Tuning Notes |
|---|---|---|
| Shrink range | `scale 5.4->1` | Below `3` weakens impact. Above `7` blurs edges at start. |
| Brake overshoot | `+6%`, sine envelope `0.26-0.37` | Zero overshoot looks rigid. Above `10%` looks rubbery. |
| Heal window | `0.10-0.28` (synced to shrink) | Finish healing before landing. Post-landing color shifts look unfinished. |
| Left shift | `-90.5px` (derived from `WORD_W`, `GAP`, `ICON`), `0.34-0.47` | Match end time near letter start (`0.46`) to avoid dead wait time. |
| Letter stagger | `(0.7-0.46)/n` (`0.016` for `15` chars), `0.10` dur each | Widen to `0.035` for `5`-letter names. Keep formula scaled to `n` so all start by `0.7`. |
| Motto entry | `0.72-0.84` whole-line fade | Keep the motto as one quiet line below wordmark. Swap `ACCENT` for project color. |

## Known Pitfalls
- `WORDMARK` maps to `BRAND.name` and motto maps to `PITCH.en.motto`. Stagger adapts to `n`, while motto tracking needs manual checks when text length changes.
- Separate performance state from brand state. The double-arc ring heals into a white `O`, then swaps into the unlit `video-shotcraft` mark at brake time. Never rotate the final mark.
- Left shift depends on measured `WORD_W`. Re-measure `WORD_W` whenever changing font or size so `SHIFT` and `ROW_LEFT` center the finished lockup.
- Append a `1s` static hold after `t=1` when looping, because this shot has no loop-return animation.

## Reference Implementation
`demos/outro/logo-shrink-wordmark-lockup/LogoShrinkWordmarkLockup.tsx`
