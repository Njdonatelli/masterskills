---
name: print-texture-transitions
summary: Print-texture transition where ink bleeds unevenly across paper fibers to stain and consume the outgoing scene into the incoming view.
use: Paper-and-ink scene transitions using physical media bleed alongside light-leak-burn as a material-based cut alternative.
duration: 4-4.5s (55-80f ink bleed + >=30f static end hold)
energy: Medium (gradual uneven spread with zero abrupt impacts)
---

## Intent
Whereas `shot-transitions` uses spatial motion and `transition-travel` dives through geometry, this card introduces material immersion. The incoming page spreads like an ink drop soaking unevenly across paper fibers, complementing `light-leak-burn` as a tactile editorial transition.

## Single-Style Selection
| Style | Method | Use |
|---|---|---|
| A. `ink-bleed-reveal` | Incoming scene spreads inside an irregular fibrous SVG circle mask from an ink drop until consuming the outgoing scene. | Editorial or narrative transitions suited to paper-and-ink tones. |

## Parameters
| Parameter | Typical Value | Tuning Notes |
|---|---|---|
| Fibrous mask | SVG white circle filtered via fixed-seed `feTurbulence` (`fractalNoise`, `baseFrequency 0.02`, `octaves 3`) + `feDisplacementMap` (`scale 60->160`) | Deform only the mask shape so UI stays sharp. Lock the seed deterministically. |
| Bleed growth | Radius `[20,98f]->[0,1450px]` `Easing.out(quad)` x `(1+0.08*sin(0.32f)*env)` (`env->0` over last `20f`) | Constant growth looks like an ordinary iris wipe. Oscillation creates uneven ink spread. |
| Ink border | Leading mask rings `20-42px` ahead (`0.42/3.2px`, `0.86/1px` feather) + `+110px` halo (`0.12`) after `14-22f` drop | Omitting borders leaves a plain wipe. Wide dark rims look like scorched holes. |
| Inner settle | `scale 1.035->1` (`20-100f` `ease-out`) arriving precisely at `1.0` before mask removal | Residual scale offsets pop visibly when removing the mask. |
| Mask removal | Unmount the SVG mask once coverage finishes (`~f100`) and render bare Scene B | `feTurbulence` creates subpixel shimmer if left active during closing holds. |
| Ending | Hold static at least `30f` once landed | Follow Rule R1. |

## Known Pitfalls
- Demo tuning used grayscale placeholder assets. Verify parameters with real assets on first production use.
- Follow the one-effect-per-seam rule from `shot-transitions` without adding flashes or shakes. Limit material transitions (`ink-bleed-reveal` + `light-leak-burn`) to max 2 per film.
- Turbulence speckles reveal brief old-scene holes mid-bleed. Avoid placing faces or brand marks beneath turbulent rings where holes look broken.
- Slow `55-80f` spreads clash with fast sequences. Use `shot-transitions` Style B whip pans for high-speed sections.

## Reference Implementation
`demos/transition/print-texture-transitions/InkBleedReveal.tsx`
