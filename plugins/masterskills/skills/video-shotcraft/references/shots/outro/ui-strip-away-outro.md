---
name: ui-strip-away-outro
summary: Clicking Publish evaporates editor UI outward tier by tier. The clicked button glides center, enlarges on black, and exits to wordmark.
use: Outro conveying "publish" or "complete" semantics, showing all interface complexity vanish after one click.
duration: Approx. 4.8s (144f: 34f cursor aim + ~40f strip-away + solo button + wordmark handoff + >=1s hold)
energy: Medium (quiet interaction followed by continuous outward clearing with zero harsh impacts)
---

## Intent
Most outros add elements onto the screen. This card removes everything instead. One click clears every UI tier toward screen edges until only the action button sits on black. The button glides center, enlarges, and exits to reveal the brand wordmark. Enforce two hard rules. Evaporate strictly outside-in along explicit edge vectors, and move the surviving button center before exiting.

## Motion Core
- Six evaporation tiers: sidebar, inspector panel, canvas cards, toolbar ends, canvas base, and toolbar middle. Start `+4f` after click with `4f` tier staggers (`STRIP_DUR 14f`, `Easing.in(quad)` outward acceleration, fade + `0->7px` blur). Offsets: sidebar `(-140,0)`, inspector `(-90,20)`, toolbar ends `(-/+80,-60)`, canvas base `(0,40)`, toolbar middle `(0,-50)`.
- Four inner canvas cards add `3f` staggers and alternating drift (`+/-70px`). Pieces disperse instead of vanishing as one slab.
- Background blackout: canvas backdrop shifts from gray to `#111110` over `20f` starting `+20f` after click.
- Surviving button: click compresses via `spring(damping 12, stiffness 220)`. It glides center over `18f` (`inOut cubic`) scaling `1.5x` as white halo grows `30->70px`. It fades to zero opacity over `12f` at `+52f`.
- Wordmark handoff: enters at `+62f` via `spring(damping 14, stiffness 90)` scaling `86%->100%` onto the black stage.
- Cursor fades to zero opacity within `10f` after clicking so the button holds solo focus.

## Parameters
| Parameter | Typical Value | Tuning Notes |
|---|---|---|
| Tier stagger | `4f` x `6` tiers | Simultaneous clearing looks like a power failure. Over `8f` drags out UI teardown. |
| Tier duration | `14f`, `ease-in` acceleration | `ease-out` feels like drifting rather than evaporating. Over `20f` feels sticky. |
| Strip order | Perimeter inward, button layer last | Clearing center first looks broken. Moving button tier early collapses layout context. |
| Travel offset | `50-140px`, directed outward per edge | Zero offset looks like opacity fade. Shared direction looks like screen pan. |
| Button move | `18f` glide center + `1.5x` scale + growing halo | Leaving the button in a corner looks like a forgotten item. Always center before fading. |
| Wordmark entry | Enter `~10f` after button exit via `spring` | Overlapping button and wordmark causes competition. Black gaps over `20f` feel finished early. |

## Known Pitfalls
- Demo tuning used grayscale placeholder assets. Verify parameters with real assets on first production use.
- Separate from `outro-group-photo-launch`: use group photo for multi-feature finales, and use this card for single-action simplicity. Pick one per film.
- Group tiers by complete semantic UI regions (sidebar, panel, toolbar). Splitting across arbitrary pixel slices exposes broken half-cut boxes mid-stagger.
- Keep the button at top `zIndex` during migration so no evaporating tier passes across its face.
- Trigger only on terminal verbs (`Publish`, `Ship`, `Done`). Triggering full UI removal on `Save` exaggerates routine actions.
- Style the production button in high-contrast brand accent (Framer blue in reference, indigo accent in demo). Low contrast ruins its solo transformation on black.

## Reference Implementation
`demos/outro/ui-strip-away-outro/UiStripAwayOutro.tsx`
Source reference: `framer-ai` (`33-36.5s`)
