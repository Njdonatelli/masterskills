---
name: scanline-assemble-flyin
summary: An empty blueprint grid displays dashed slots while a scanline sweeps down, snapping off-screen parts into place with blur until the page finishes
use: Self-building page openings, AI website builder demos, and blank-to-finished product reveals
duration: ~5.2s (156f@30fps)
energy: Medium-high (steady scanline drive punctuated by dense component snaps)
---

## Intent
Give self-building page reveals a clear build sequence: the scanline leads as build head while parts enter behind it.
Align timing so **the final part locks right as the scanline finishes**.
If the scanline stops early or parts lag behind, the cause-and-effect link breaks.

## Core Motion
- Frame 1 shows the full blueprint: `24px/120px` grid (`α.045/α.085`), `1640×860` dashed artboard, and labeled slots (`H1 820×250`).
- Across `8→92f`, an electric-blue scanline sweeps `y -20→880` at **strict constant speed**, lighting `180px` of trailing grid and revealing the page fill.
- Compute landings from slot bottoms (`land = frameAtY(y + h)`, `>=4f` gap) and launch `14f` early.
  Demo parts land at `NAV 19f`, `BADGE 29f`, `H1 55f`, `BODY 66f`, `MEDIA 75f`, `CTA 79f`, and `STATS 88f`.
- Seven parts launch from directional off-screen edges (`14f EASE.overshoot` `~8%`, leveling `±2–7°` tilt):
  - Nav from top (`0,-260`), badge/H1/body from left (`-620…-980`), media card from right (`+900,+80, 6°`), and CTA/stats from bottom (`+420…+460`).
- Apply directional `SpeedBlur` (`0.32×` center-delta speed, cap `18px`) during flight and zero blur `4f` post-land.
- On landing, dashes clear over `4f` and `22px` blue L brackets clamp (`20→10px`, `land+1→+14`), except on the full-width nav.
- Status bar tracks `BLOCKS 0n / 07`, switches to `✓ BUILT`, dims grid to `30%`, brightens the galaxy sample card, and holds `~50f`.

## Parameter Table
| Parameter | Typical Value | Tuning Notes |
|------|--------|----------|
| Scanline sweep | `84f` constant speed, `y -20→880` | End the sweep slightly past the final landing so build finish matches sweep finish. |
| Trigger formula | `land = SCAN0 + (y+h−Y0)/(Y1−Y0)·(SCAN1−SCAN0)` | Edit four constants to shift timing. Keep `FLIGHT` lead-in so parts land on the beam. |
| Minimum gap | `prev + 4f` | Clamping separates close bottom edges (`MEDIA` and `CTA`) into clear beats. |
| Flight offset | `260–980px` off-screen by element edge | Offsets under `200px` look like local bumps instead of off-screen entries. |
| Entry tilt | `±2–7°` | Angles past `12°` tumble wildly and snap stiffly on landing. |
| Flight curve | `EASE.overshoot`, `14f` | Overshoot builds magnetic lock feel, whereas `ease-out` feels like sliding. |
| Flight blur | Directional `SpeedBlur` `0.32×` speed, cap `18px`, zero at rest | Isotropic blur looks unfocused, and un-cleared blur smears the static hold. |
| Snap brackets | `20→10px` inset, `22px` arms, `3f` bright / `9f` clear | Replaces noisy border flashes that break rule Q4 across seven elements. |

## Known Pitfalls
- Re-measure every slot box in `PLAN` whenever editing templates so parts never enter ahead of the scanline.
- Keep `Fly` wrappers free of `overflow:hidden` (clip media inside an inner wrapper) so outer SVG brackets stay visible.
- Mask only the solid page fill behind the scanline while leaving the grid visible below. Otherwise the bottom half turns black.
- Reverse scan direction or insert a pause when chaining `scanline-assemble-flyin` into `scanline-annotate-focus`.
- Replace demo copy (`"Shoot the / launch film."`, ShotcraftMark, galaxy card) and swap `LOOKS.midnight` accent token `L` for custom brands.

## Reference Code
demos/effects/scanline-assemble-flyin/
(ScanlineAssembleFlyin.tsx)
