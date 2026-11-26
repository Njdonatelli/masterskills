---
name: page-turn-transitions
summary: Solid-object page transition splitting the outgoing page down center like double barn doors while the incoming page pushes forward.
use: Chapter transitions separating major sections or before/after comparisons, treating pages as solid slabs rather than camera spaces.
duration: 150f (30-40f setup + 24-40f split + >=70f follow-through and hold, approx. 5.0s)
energy: Medium-high
---

## Intent
Whereas `shot-transitions`, `transition-travel`, and `transition-hidden-cut` treat pages as spaces explored by a camera, this card treats pages as physical slabs. Splitting down the center like double doors conveys clear replacement between old and new states, suiting major version launches or feature upgrades.

## Single-Style Selection
| Style | Method | Use |
|---|---|---|
| A. `barn-door-split` | Flush `960px` `overflow` halves accelerate outward with motion blur and glowing `10px` bevels. Incoming page settles `1.08->1` (`Shotcraft 3` -> `Shotcraft 4`). | Major before/after shifts, redesign reveals, or version launches. |

## Parameters
| Parameter | Typical Value | Tuning Notes |
|---|---|---|
| Seam preview | Glowing hairline traces outward (`20-30f`), then splits `0->16px` (`30-40f` `ease-in`) | Unannounced splits hide the cut axis. Instant flashes look like glitches. |
| Door exit | `translateX -/+1000px` over `24f`, `bezier(0.42,0,0.8,0.25)` | `ease-out` feels pushed off-screen. `ease-in` feels like stepping aside. Avoid `quart-in` hesitation. |
| Incoming page | `scale 1.08->1` (`36f` `EASE.snappy`, `2f` after doors start) + `30f` decaying bloom, matching layout | Aligning UI slots between old and new pages strengthens replacement meaning. |
| Lit bevels | `10px` inner edge bevel (`bright->accent->dark`) + `620px` `screen` spill on door faces, zero cast shadows | Omitting edge bevels reduces the effect to a flat wipe. Cast shadows muddy seam light. |
| Ending | Finish post-landing counter and checklist updates + hold static `>=30f` with `1.5-2%` gentle push | Follow Rule R1. |

## Known Pitfalls
- Demo tuning used custom-built pages for this transition. Verify parameters with real captures on first production use.
- Follow the one-transition-per-seam rule from `shot-transitions`. Limit heavy solid-page turns to max 2 per film to avoid slideshow fatigue.
- Align both `960px` halves pixel-accurately (`translateX(-960px)` inside right half) so zero center seam shows before split. Round odd pixel widths carefully.
- Hold outgoing and incoming pages static at least `30f` before and after splitting so physical slab mass stays readable.

## Reference Implementation
`demos/transition/page-turn-transitions/BarnDoorSplit.tsx`
