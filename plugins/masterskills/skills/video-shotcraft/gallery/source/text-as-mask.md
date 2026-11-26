---
name: text-as-mask
summary: Bold letters cut as a mask over a porcelain stage show drifting dark UI inside, then expand 46x to fill the screen.
use: Opening or chapter card combining brand copy and product footage. The word acts as a portal into the interface.
duration: 165f (18f entry + 78f inner drift + 8f anticipation + 24f plunge + 37f settle and hold)
energy: Medium-high (calm drift followed by one rapid expansion burst)
tags: typography
---

## Intent
Unite competing title cards and product views into one frame. Bold letter strokes act as windows onto live product UI so viewers read copy and inspect visuals simultaneously. At the end, the letter mask expands off-screen until UI fills the frame. This matches `transition-travel` A (`letterform-zoom`), except here the mask expands instead of the camera diving inward.

## Motion Core
- Bright `porcelain` stage (cool white, key light, vignette) with white-on-black SVG data-URI `mask-image` framing dark UI. Place a tinted blurred shadow data-URI behind so letters look recessed into the stage.
- Fill strokes with dark UI containing bright lines and saturated regions. Demo shows a dark `video-shotcraft` dashboard (cobalt-cyan area chart, counters, queue bars). Include the `video-shotcraft` kicker and `"From one prompt to a finished launch film."` subtitle. Shift panel upward `110px` during drift so bright curves cross letter waists. Light UI reads like flat type instead of a portal.
- Entry: mask reveals upward from baseline (`16f` bottom `clip-path` wipe) with `1.04->1` settle, as kicker tightens tracking and subtitle rises.
- Inner drift (`f18-96`): product holds `scale 1.32` and drifts `translateX +150->-150` (`bezier(0.3,0,0.7,1)`). Static mask borders over moving UI create the window illusion.
- Anticipation (`f96-104`): letters compress `1->0.965` (`EASE.swift`) while kicker and subtitle exit (`ease-in`).
- Plunge (`24f`, `f104-128`): interpolate wrapper `scale(0.965->46)` in log space via `t^1.8` (`S = s0*(46/s0)^(t^1.8)`). Anchor `transform-origin` inside a solid vertical stroke (`L` stem at `1236,546` in demo), never an empty hole. Translate wrapper `(960-Ox, 540-Oy)*t` so the solid stem centers symmetrically instead of arriving late at `30x`.
- Content counter-compensation: wrap footage in `scale(1/S) translate(-d)` around the same origin to prevent mask distortion. Settle panel `scale 1.32->1` and drift to `0` (`expo-out`, `f104-132`, finishing `4f` late).
- Handoff safety layer: share exact translate and scale transforms on an unmasked copy. Raise opacity `0->1` after the stem fills screen (`t^1.8` in `[0.86, 0.95]`, `S approx. 24x`). Early opacity creates a gray veil.
- Ending (`f132-165`): fullscreen dashboard holds while streaming lines keep moving so the UI stays active.

## Parameters
| Parameter | Typical Value | Tuning Notes |
|---|---|---|
| Font size & weight | `470px` / `900` (`system-ui` Black, `-22` tracking) | Strokes act as viewports. Thin weights starve footage. Target `approx. 72%` frame width. |
| Drift speed | `approx. 3.8px/f` (`300px / 78f`) | Faster blurs inner UI details. Drift along the axis holding densest UI shapes. |
| Anticipation | `8f`, `1->0.965` | Without anticipation, expansion looks sudden. Below `0.94` looks like the title is exiting. |
| Max scale | `46x` (match stem width vs frame, `88px` stem needs `>=24x`) | Insufficient scale leaves mask edge artifacts on handoff. |
| Zoom curve | Log-space `t^1.8`, `24f` | Linear log scale feels flat. Exponents above `2.5` stall early and spike wildly over final `3f`. |
| Ending | Hold at least `30f` after full handoff | Follow Rule R1. Keep final UI framed in standard layout. |

## Known Pitfalls
- Demo uses a custom dark `Render throughput` dashboard with the brand sidebar. When swapping real captures, keep bright curves or dark UI inside strokes so light backgrounds never flatten the portal.
- Never stroke outline highlights onto variable fonts like `system-ui`, because overlapping glyph paths expose internal seams.
- Footage inside strokes stays under intense inspection. Rasterize real captures at high resolution per Rule Q2.
- Changing words or fonts breaks manual `transform-origin` coordinates. Inspect test frames and tune origin until the stroke opens symmetrically (same pitfall as `transition-travel` A).
- Never pair with `transition-travel` A (`letterform-zoom`) in one film, because viewers read both as repeating one portal trick (Rule P4).
- Separate mask wrapper transforms from inverse content transforms. Driving one shared node stretches footage into unusable `26x` pixels.

## Reference Implementation
`demos/opening/text-as-mask/TextAsMask.tsx`
