---
name: transition-hidden-cut
summary: Three hidden-cut styles hiding scene cuts inside 1-3 frames of foreground occlusion, opposing split impact, or peak amber light leak.
use: Unnoticed scene changes or high-contrast versus openings across cut seams (same selection tier as shot-transitions).
duration: n/a (technique card — allocate frame spans from adjacent shot budgets per table below)
energy: n/a (technique card without standalone energy slot)
---

## Intent
Like `flash-cut` in `shot-transitions`, these three styles misdirect attention across `1-3` frames so hard cuts happen invisibly. Choose `invisible-cut` (A) for directional wipe flow, `versus-slam` (B) for matchups, or `light-leak-burn` (C) for warm film glow.

## Three-Style Selection
| Style | Method | Cut Type |
|---|---|---|
| A. `invisible-cut` | An out-of-focus card (`2600px` core + blurred edges) crosses the lens, covering fullscreen `1-3f` while A hard-cuts to B. | Unbroken pseudo-single-take page transitions. |
| B. `versus-slam` | Two slanted split posters slam inward, uniting at the cut frame with white flash, screen shake, and `VS` badge stamp. | Competitive or before/after openers (old vs new, A vs B). |
| C. `light-leak-burn` | Three diagonal warm light blooms cross screen past `70%` coverage at peak to conceal the A->B cut while fading. | Warm film-toned chapter shifts softer and more directional than white flashes. |

## Parameters
| Parameter | Typical Value | Tuning Notes |
|---|---|---|
| A. Occluder | Gradient-drawn brown card (`2600px` core + `340px` soft edges = `3280px`) + terracotta rim crosses `14f` (`32-46f`, `bezier(0.3,0,0.7,1)`), cut at `f39` | Soft gradients fake blur without `12x` `CameraMotionBlur` cost. Mask surface shading strictly onto the solid core. |
| A. Cast shadow | `640px` soft leading shadow (`0->0.38->0.5`) sweeping UI ahead of the card | Sells close proximity between foreground occluder and camera lens. |
| A. One-take drift | Continuous horizontal drift `+40->-40px`, plus `28px` pre-cut pull (`ease-in`) and `14f` post-cut settle (`ease-out`) on offset Scene B | Lateral pull sells shared camera momentum across the invisible cut. Leave safe drift margins. |
| A. Causality | Click `Render` (`24f`, `0.96` press + `Rendering...`), pass occluder, reveal `"That's a wrap."` stamped ticket + check | Action before occlusion plus result after conveys instant processing. |
| B. Slanted seam | `clip-path` diagonal `approx. 78 deg` (`top x=1075 -> bottom x=845`), halves enter `+/-1240px` via `10f` `ease-in(cubic)` (`18-28f`) + `36px` smear | `ease-in` delivers collision force. Vertical splits look like static slides. |
| B. Impact trio | Launch at `f28`: `3f` `0.85->0` flash + `16px*e^(-t/1.7)` shake (`~5f`) + `VS` stamp (`12/260`, `1.9->1`) + `16f` ring + `7f` `12` lines | Start all impact cues on exact frame `f28` with shake strong enough to read visibly. |
| B. Layout | Ink `"The old way"` vs vermilion `"With video-shotcraft"`, `340px` numbers (`14 days / 1 prompt`), `44px` labels, `32px` lists, `f54+` footer | Let giant paired metrics carry the contrast. Break seam lines clear of central copy. |
| C. Light layers | `3` stretched (`1.35:1`, `-34 deg`) radial ellipses (`#c2311a`, `#ff5a1f`, `#ffb347`, `3000/2300/1700px`, `screen`) + gate spill top-right to bottom-left (`71f`) | Offset centers along the sweep trail to prevent concentric circles. Native gradients skip `90px` filter blurs. |
| C. Light envelope | `t^2` `ease-in` ramp `28f` (`24-52`), cut at peak, `43f` `ease-out` fade, `40%` warm veil + `intensity^3` hot core + `2f` cut lift | Fast ramps with slow fades look like strobe glitches. Restrict hot cores near peak. |
| C. Washout | At peak, boost page `brightness +85%`, drop `contrast -50%` and `saturate -25%`, dim outgoing title to `~25%` | Washout sells optical burn instead of a pasted orange overlay. |

## Known Pitfalls
- Demo tuned on custom visuals (A: warm sand render page, B: posters, C: night-to-dusk viewfinder splitting `"Frame motion. / Craft the shot."`). Verify on real assets before production.
- Style C is the first lighting pattern approved under updated Rule Q4. Limit to 1 per film, inspect at real speed, and serve cuts strictly without ornament. Never pair Style C with `flash-cut` in one film.
- Verify Style A full-screen cover frame by frame (`2600px` core gives only `approx. 1f` full cover at `530px/f`). Even `1px` gaps expose the cut.
- Reserve `VS` stamps in Style B strictly for real opposition content. Remove the `VS` badge to revert to a neutral diagonal wipe when no rivalry exists.
- Never stack multiple transition styles on one seam, and allocate hidden-cut frames inside storyboard budgets (Rule R3).

## Reference Implementation
`demos/transition/transition-hidden-cut/InvisibleCut.tsx` / `LightLeakBurn.tsx` / `VersusSlam.tsx`
