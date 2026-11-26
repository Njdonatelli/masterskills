---
name: product-card-progressive-assemble
summary: A detail card builds field by field behind a jumping autofill box. Photo, title, pills, price strike with springing discount, body highlights, swatches, and button fill sequentially under slow card advance.
use: Product or item detail showcases, structured capture demos, or autofill narratives.
duration: About 5.7s (172f@30fps)
energy: Medium (dense micro-events unified by slow forward advance)
---

## Intent
Showing an entire product card at once proves only that a card exists. Assembling it field by field turns the card into an **active form**. Viewers follow visual structure across photo, title, price, and highlighted key phrase. Striking the old price and springing the new price supplies the sole state-change event mid-timeline.

## Motion Core
- (Demo uses porcelain look at 1920 native coordinates. A `1520×840` detail card spans 79% width showing `video-shotcraft` studio art, title `Shotcraft`, feature pills, and brand swatches.)
- Schedule fields directly in 30fps frames. Cursor hits Photo `8`, Title `20`, Pills `30`, Price `42`, Body `76`, Swatches `96`, Button `114`. Trigger each field `+2f` after cursor arrival. Stagger `3f` within groups and `10–20f` between groups so clusters define hierarchy.
- Autofill box: draw `2.5px` cobalt stroke, `6px` soft outer halo, and `AUTOFILL` badge. Interpolate position and size between fields over `6f` (`cubic-bezier(.4,0,.2,1)`). Tuck into the button (`ease-in` `8f` fade to `0`) as the sole light effect.
- Skeleton slots: show light gray placeholder bars before arrival. Dim them to `0` during entry so fields fill real form slots.
- Dual entry styles: use `rise` (`10–26px` up + `6px→0` defocus + opacity, `14f` `expo-out`) for photo, title, price, and body. Use `pop` (spring `damping 13`, `scale 0.4→1` with 1 overshoot) for pills and swatches. Reserve `pop` for small parts and `rise` for large parts.
- Price strike at `f62` (after `18f` hold on `$449`): shrink `scale 1→0.46` and turn gray. Draw a `9px` strike line left to right over `6f`. At `f63`, spring cobalt `"Free"` (`Apache-2.0` open source, `damping 14`, `1.18→1`), followed by `"OPEN SOURCE"` chip at `f69`.
- Marker highlights: `16%` cobalt blocks expand `scaleX 0→1` (left origin) across `6f` from `f86` and `f90`. They move faster than text entry like marker strokes.
- Button: ink-black fill sweeps left to right over `12f` from `f116` as label opacity rises at `f122`.
- Card breathing: advance `scale 1→1.035` (`in-out`) across `0–132f` after `0–14f` entry (`scale .96→1`, `+30px` rise). End with `40f` complete stillness.

## Parameters
| Parameter | Typical Value | Behavior |
|-----------|---------------|----------|
| Field cues | Cursor `8/20/30/42/76/96/114`, field `+2f` | Use `3f` intra-group and `10–20f` inter-group gaps. Uniform gaps turn groups into flat roll call. |
| Cursor jump | `6f`, `swift` in-out, morphing size | Below `4f` flashes invisibly. Above `10f` drags behind fields instead of leading capture. |
| Field window | `14f` `expo-out` | Longer than `3f` intra-group gaps so group items overlap continuously into steady flow. |
| `rise` offset | `10–26px` by font size | Scale offset with type size. Above `40px` clashes with slow forward card scale. |
| `pop` spring | `damping 13`, `0.4→1` | Safe on small pills and swatches without touching neighbors. Large blocks look cheap when popped. |
| Strike trigger | `f62` (`18f` hold after price lands) | Lets viewers read original price first. Immediate strike makes it look originally discounted. |
| New price spring | `damping 14`, `1.18→1` | Sole rebound bounce in shot. Lower damping bounces twice and competes with the strike line. |
| Highlight sweep | `6f`, `scaleX` from left | `5–6f` feels like a fast marker stroke. Above `12f` resembles a slow background fill. |
| Card advance | `scale 1→1.035`, `0–132f` | Stretched over `4.4s`, feels like gentle breathing. Above `8%` hits frame borders. |

## Known Pitfalls
- Cursor target boxes use fixed coordinates. Update box tables in `F` whenever changing font sizes or copy so the box wraps fields accurately.
- Last field finishes around `f128`, leaving ~`1.3s` of gentle zoom so viewers read the card. Keep this hold intact.
- Three body lines force `white-space: nowrap` (`34px`, width `≤ 700px`). Re-tune font sizes and line breaks for longer English or Chinese copy so text stays inside card margins.
- New price and discount chip use fixed x coordinates sized for `112px` bold digits. Re-align positions when changing digit counts so the chip never overlaps digits.
- Demo copy (`$449` struck to `Free`, claims, brand swatches) serves as an example, and `$449` is mock pricing. Re-group cue intervals whenever changing field count in production.
- Highlights (`f86/90`) trail line entries (`f78/81`) by `8–9f`. Shift highlight cues together with line timings so highlights never precede text.
- `BLUE` (cobalt) acts as sole accent across cursor, new price, chip, and highlights. Swap look accent color directly for new brands while keeping everything else neutral.

## Reference Source
demos/ui-entrance/product-card-progressive-assemble/
(ProductCardProgressiveAssemble.tsx)
