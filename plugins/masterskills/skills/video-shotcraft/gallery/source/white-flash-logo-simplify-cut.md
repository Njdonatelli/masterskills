---
name: white-flash-logo-simplify-cut
summary: A multi-color liquid-metal wordmark shimmers, blasts into a white flash, and reveals a flat wordmark at the exact same spot as exposure fades.
use: Brand section lockup shifting from flashy visual performance into formal identity announcement.
duration: Approx. 4s (120f at 30fps: shimmer 0-34f, buildup 34-46f, flash 44-54f, recovery 54-76f, lock 72-96f, hold to 120f)
energy: Medium-high (single flash accent framed between calm opening and closing states)
---

## Intent
Display visual spectacle first—iridescent liquid metal flowing across letters under one diagonal highlight—then simplify the exact wordmark via white flash into flat branding. Matching font size and position makes the flash read as distilling one identity rather than swapping slides.

## Motion Core
- Liquid layer (`video-shotcraft`, `190px`, `700`, lowercase, `y=500`): stack four `background-clip: text` fills on one `span`. Render rainbow flow (`300%`, `1.1%/f`), vertical shading, chrome band, and one `6-34f` diagonal pass (Rule Q4). Add `38px` bloom and `0.22` floor reflection while advancing `1->1.035` (`0-44f`).
- Buildup (`34-46f`, `EASE.exit` acceleration): raise brightness `1->1.7`, strengthen bloom, and stretch an anamorphic horizontal flare (`soft glow + 4px core`) from center.
- White flash (`44-50f`): expand a radial white burst from wordmark center (`80->1580px`, `t^2` `ease-in`, swallowing text over last `3f`). Hold solid white `50-54f` and switch scenes at `f50`.
- Exposure recovery (`54-76f`): fade white veil `1->0` (`quint-out`, fast initial drop) revealing the flat wordmark settling `1.03->1`.
- Brand lock: draw `96px` amber rule from center (`72-86f`) and trace Frame Chisel mark above (`74-96f`). Raise `"Frame motion. Craft the shot."` (`78f+`) and advance `1->1.01` across `96-120f`.

## Parameters
| Parameter | Typical Value | Tuning Notes |
|---|---|---|
| Flash window | `44-50f` radial expansion (`t^2` `ease-in`) + `50-54f` pure white | Accelerate flash expansion from center. Flat fades look like soft dissolves rather than light overload. |
| Buildup | `34-46f`, `brightness x1.7` + horizontal flare | Omitting buildup turns flashes into dropped frames. Avoid `box-shadow` on flare cores, which leaves dark fringes. |
| Recovery | `54-76f`, `quint-out` white veil fade | Fading the flat logo upward looks like two separate appearances instead of unveiling one stationary mark. |
| Flat settle | `1.03->1` (`EASE.snappy`, `52-78f`) | Above `1.06` looks like a new pop entrance rather than optical focus settling. |
| Wordmark match | Exact `190px` size and center across both states (`300px` for `4`-letter names) | Any shift in size or baseline breaks single-entity continuity. |
| Brand constants | `PAPER` / `FLAT_INK` / `FLAT_ACCENT` (`video-shotcraft` paper, ink, amber) | Swap brand colors in production while keeping rainbow performance hues. Keep final mark flat without gradients or glow. |

## Known Pitfalls
- Swap dark liquid for bright paper strictly on pure white frame `50f`. Keep white opacity at `1.0` until `50f` so neither scene leaks.
- `WORD` maps to `BRAND.name` (`15` chars). Resize `FS` for other lengths and share `wordStyle` and `wordText` across all four layers.
- At `+0.03em` tracking, crossbars on `f` and `t` touch at `190px` and expose an antialiased seam. Zero tracking after `f` so crossbars overlap properly.
- Pair flash peak with solid `impact` or `whoosh-bright` SFX. Silent white flashes look like corrupt video frames.
- Keep highlights strictly inside `background-clip: text`. Overlay radial blobs spill white fog onto dark stages (Rule Q4).
- Closing bright paper stages require an explicit transition (or matching direct cut) if followed by a dark-stage shot.

## Reference Implementation
`demos/transition/white-flash-logo-simplify-cut/WhiteFlashLogoSimplifyCut.tsx`
