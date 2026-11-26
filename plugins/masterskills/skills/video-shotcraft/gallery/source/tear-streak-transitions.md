---
name: tear-streak-transitions
summary: High-energy glitch transition slicing the frame into 16 horizontal strips that jitter laterally with dual-color silhouettes to hide a cut.
use: High-energy page shifts expressing digital disruption, instant state flips, or intense pre-climax cuts while preserving strip readability.
duration: >=40f intro + 16-24f tear + >=40f settle (approx. 4.5s, 135f)
energy: High
tags: effects
---

## Intent
Three block-shatter transitions (`doom-melt`, `pixel-dissolve`, `facade-block`) failed taste reviews because chunks read as visual damage. Horizontal strip tearing passed review because intact strips move rapidly without destroying structure. Pair uneven strip jitter with restrained two-tone accent silhouettes (`+/-12px` offset) to swap scenes mid-tear (`Rolling out 99%` -> `is live`).

## Single-Style Selection
| Style | Method | Use |
|---|---|---|
| A. `glitch-displace` | `16` uneven horizontal strips offset laterally (`+/-70px`) via `h(i*31+f*7)` with dual-color silhouettes and scan lines, cutting A->B at `f54` before locking at `f60`. | System glitches, instant launch state switches, or intense chapter transitions. |

## Parameters
| Parameter | Typical Value | Tuning Notes |
|---|---|---|
| Jitter range | `+/-70px` biased via exponent `0.6` (`~20%` still, `~30%` max, rest light) over full backdrop | Keep peak strip offsets bold. `+/-12px` looks timid, and uniform jitter looks wavy. |
| Envelope | `44-47f` `out-cubic` attack -> hold -> `54-60f` linear decay | Follow impact pattern: `out-cubic` scatter, linear recovery. |
| Ghosting | `+/-12px` dual accent silhouettes (`screen` blend, heavy-offset strips only) | Omitting color ghosts looks like shake rather than glitch. Draw UI shapes without backdrops so dark stages hold contrast. |
| Borders & scans | `1.5px` bright top / `3px` dark bottom on strips shifted `>25px` + `2` random scan lines/frame | Outlining every strip looks like lined paper. Outline only deep tears. |
| Cut cover | `f54` exposure `1.28` / `f55` `1.12` + `1.6%` punch (`6f` settle) + `2` `+/-12px` ticks at `30-31f` | Precursor ticks alert viewers right before full displacement hits. |
| Mask removal | Unmount strips, ghosts, scan lines, and filters conditionally at `f60` to render bare Scene B | Never leave `opacity 0` wrappers or active filters, which degrade stillness. |
| Ending | `75f` total (`40f` local UI updates + `35f` static hold) | Follow Rule R1. Keep aftermath inside UI elements without glitch artifacts. |

## Known Pitfalls
- Demo tuning used procedural `midnight` dark console screens. Verify parameters with real captures in production, changing silhouette blend from `screen` to `multiply` on light UI.
- Always slice intact horizontal strips rather than falling columns, tiles, or exploding pixel blocks (three prior rejections).
- Budget high-energy seams carefully against `whip-pan` and `crash` transitions so intense cuts never crowd back-to-back.
- Execute the hard cut strictly inside peak displacement (`f54`, lock at `f60`). Exposing cuts on static frames ruins deception.
- Include solid opaque backdrops inside every strip. Render vignette and grain once on top to prevent strip shadows and shifting dark corners.

## Reference Implementation
`demos/transition/tear-streak-transitions/GlitchDisplace.tsx`
