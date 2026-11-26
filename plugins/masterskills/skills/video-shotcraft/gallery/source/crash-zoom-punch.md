---
name: crash-zoom-punch
summary: Six-frame rapid zoom from wide view to target close-up, ending in either elastic overshoot rebound or heavy shake impact
use: Feature callout shot locking eyes onto one target card. Use impact shake for peak beats.
duration: ~0.5s move + holds (6–11f move, >=30f wide hold before, >=45f close-up hold after)
energy: High (brief shock impulse, not sustained high energy)
tags: effects
---

## Intent
A slow push (`spotlight-hero-card`) invites the viewer, whereas a crash zoom commands focus on one beat.
It slams from wide view to close-up in one move, leaving zero doubt about the target.
Two finishes fit two tones: rebound adds spring bounce, and impact shake adds heavy weight.

## Core Motion
- Scale `zoom` fast with `6f ease-in` (`1→2.6`) while `cx/cy` converge on the target center along the same curve.
- Rebound style: overshoot target `zoom`, then recover `3–6%` (`2.6→2.45`) over `5f`.
- Impact style: trigger high-frequency camera shake on landing (`amp 14px`, `τ≈1.8f`, settle in `6f`) with zero rebound.
- Apply motion blur **only during fast zoom** so impact shake stays sharp.
  The demo uses custom time sampling (`~200°` shutter, `1/(i+1)` weights, `<=40` subframes) with echo spacing `<=` text height.
  `<CameraMotionBlur>` works too, though its translucent layers tint near-static frames gray-yellow.
  For `14px` small text in `CrashZoomReal`, cap echo spacing at `<=6px` (`<=44` layers) and add `<=4px` micro-blur on fast frames.
- Add a `6–8f` `3–4%` recede before the slam, plus a `2–3%` slow creep during the wide hold.
- Rebound demo (`CrashZoomReal`): a browser window tilts `11°` backward on a warm black `ember` stage with orange backlight.
  Four orange brackets converge from `150px` out to mark the card while the zoom levels the `11°` tilt.
  At landing, an `8f` warm flash fires, the surround dims `86%`, and the camera slides `320px` left to reveal `232px` metrics.
- Impact demo (`CrashImpactReal`): a tactical HUD on dark `lime` grid frames a straight monitor screen.
  A neon reticle scans `card1 → card5 → card4` (`8f snappy` each), holds `28f` with `LOCK`, then triggers the `0.76→2.35` crash zoom.
  Landing fires one full-frame shock: `1f` neon surround, `1f` afterglow, near-black surround, and two rings around the flat card.
  After shake settles, one scanline sweeps the card and two HUD columns (`TARGET / OWNER / STATE` and `250px P0`) appear before a `42f` hold.

## Parameter Table
| Parameter | Typical Value | Tuning Notes |
|------|--------|----------|
| Zoom time | `6f` (`4–8f`) | Times past `10f` look like normal camera pushes and lose shock. |
| Target zoom | `2.4–2.8` | Size final framing so the target card fills `60–75%` of the frame. |
| Rebound scale | `3–6%` of zoom | Larger rebound makes the shot feel like a soft toy spring. |
| Shake decay | `14px·e^(−t/1.8)` | Cross the visible threshold without exceeding `20px`, which looks broken. |

## Known Pitfalls
- Supply a high-res asset (`card4-hires`) for the final close-up. Low-res captures blur text under zoom (Q2).
- Never mix rebound and impact shake on one landing. Limit crash zooms to two per film (P4 rule).
- Parameters come from placeholder tuning and are not final. Verify them with real assets on first live use.

## Reference Code
demos/camera/crash-zoom-punch/
(CrashImpactReal.tsx / CrashZoomReal.tsx)
