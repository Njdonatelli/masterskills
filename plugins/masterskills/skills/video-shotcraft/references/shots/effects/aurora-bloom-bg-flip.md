---
name: aurora-bloom-bg-flip
summary: Purple-orange blurred blobs rise on a light gray base, then the backdrop slams dark in 0.36s as copy blur-swaps with a silent gap
use: Story turning points ("for years -> everything changed"), build-to-accent brand beats, and light-to-dark section shifts
duration: ~5.2s (156f@30fps)
energy: Low rising to high (first two-thirds build tension, dark flip lands the accent)
---

## Intent
Use a backdrop flip as a strong visual accent.
Aurora glow rises gently over a light frame for `56%` of the clip, then the canvas turns dark under `0.4s` like turning a page.
Swap copy strictly after the dark flip with a blank gap between lines so viewers process the background shift first.

## Core Motion
- Three `blur(60px)` blobs rise from below: purple base `rgba(107,79,224,.85)` (`90%×85%`), orange core `rgba(217,122,74,.9)`, and white halo `rgba(255,255,255,.8)`.
- Rise phase `seg(0.04→0.56, outCubic)` drives `translateY 32%→-6%` and `scale 1→1.25`.
- Flip phase `flip = seg(0.57→0.64, inOutQuad)` (`~0.36s`) shifts background `mix([236,236,236] → [10,10,18])`.
  At the same time, blob opacity drops `1→0.4` and the white halo clears via `1−flip`.
- The orange core drifts horizontally (`translateX ±8%`, `2.2` cycles) to add gentle internal life.
- Line A exits word-by-word (`blur 0→8px`, fade to zero, `t 0.40`, `stagger 0.04`, `0.10` span, `inQuad`).
- Line B enters word-by-word (`outQuint` de-blur at `t 0.70`, `stagger 0.05`, `0.11` span), turns purple->white in `0.09`, and holds `~0.5s`.

## Parameter Table
| Parameter | Typical Value | Tuning Notes |
|------|--------|----------|
| Blob blur / size | `blur(60px)`, main layer `90%×85%`, container `inset -10%` | Blur below `40px` exposes round edges and looks like colored balls. |
| Rise timing | `translateY 32%→-6%`, `scale 1→1.25`, `t 0.04→0.56 outCubic` | Using over half the clip builds weight for the dark snap. |
| Flip speed | `t 0.57→0.64 inOutQuad` (`~0.36s`) | **Core rule**: stretching to `1s` weakens the snap into a slow fade. |
| Background colors | `#ececec → #0a0a12` (never `#000000`) | Pure black causes visible color banding along the dim glow edge. |
| Blob dim | `opacity 1→0.4`, white halo to `0` | Leaving blobs at full opacity over dark frames looks muddy. |
| Orange drift | `translateX ±8%`, `2.2` cycles | Travel past `15%` makes the orange layer look like a separate ball. |
| Line A exit | Word `stagger 0.04`, `0.10` span, `inQuad`, `blur→8px` | `inQuad` speeds the exit so light feels like it eats the text. |
| Line B entry | Word `stagger 0.05`, `0.11` `outQuint`, purple->white in `0.09` | Delaying white color signals that the new phrase settled. |
| Line gap | Line A ends `t≈0.58`, Line B starts `0.70` (`~0.6s` empty) | Cross-fading smears both phrases and hides the turn-the-page pause. |

## Known Pitfalls
- Clear the white blend layer (`blobC`) via `1−flip` during the flip so it leaves zero gray fog over dark frames.
- `DEEPP` and `PURPLE` belong to this light effect rather than brand slots. Update all three blobs and Line B color together.
- Demo copy (`"Promos took weeks"` / `"Meet video-shotcraft"`) matches source word counts. Re-tune `0.04/0.06` staggers if phrase length changes.
- Write solid interpolated `background` strings per frame in JS using `mix()`. Never use CSS `transition`, which breaks frame seeking.

## Reference Code
demos/effects/aurora-bloom-bg-flip/
(AuroraBloomBgFlip.tsx)
