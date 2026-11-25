---
name: crash-zoom-punch
summary: Six-frame rapid zoom from wide view to target close-up, ending in either elastic overshoot rebound or heavy shake impact
use: Feature callout shot that locks viewer eyes onto one target card or module. Use impact shake for peak highlights.
duration: ~0.5s move + holds (6–11f move, >=30f wide hold before, >=45f close-up hold after)
energy: High (brief shock impulse, not sustained high energy)
tags: effects
---

## Intent
A slow push (`spotlight-hero-card`) invites the viewer, whereas a crash zoom commands attention on a single beat.
It slams from a wide view into a close-up in one move, leaving zero doubt about the target.
Two finishes fit two tones: rebound adds spring bounce, and impact shake adds heavy weight.

## Core Motion
- Scale `zoom` fast with 6f ease-in (such as `1→2.6`) while `cx/cy` converge on the target center with the same curve.
- Rebound variant: overshoot the target `zoom`, then recover 3–6% (`2.6→2.45`) over 5f.
- Impact variant: start high-frequency camera shake on the landing frame with exponential decay (`amp 14px`, `τ≈1.8f`, settle in 6f) and zero rebound.
- Apply motion blur **only during the fast zoom** so the impact shake stays sharp.
  The demo uses custom time sampling (~200° shutter, equal `1/(i+1)` opacity layers, adaptive subframes capped at 40) with echo spacing <= text height.
  `<CameraMotionBlur>` also works, though its translucent layers tint near-static frames gray-yellow.
  Because `CrashZoomReal` uses ~14px small UI text, keep echo spacing `<=6px` (cap 44 layers) and add `<=4px` per-layer micro-blur on fast frames.
- Run a 6–8f anticipation recede of ~3–4% before the slam, and add a ~2–3% slow creep during the wide hold.
- Rebound demo (`CrashZoomReal`): a browser window sits tilted 11° backward on a warm black `ember` stage with orange backlight and floor reflection.
  Four orange corner brackets converge from 150px outward to mark the target card, the zoom levels the 11° tilt, an exponential 8f warm flash fires at landing with 86% surround dim and card rim light, and the camera slides 320px left after rebound so 232px metrics and notes fill the right column.
- Impact demo (`CrashImpactReal`): a tactical HUD on a dark `lime` grid frames a straight-on monitor screen.
  A neon reticle scans `card1 → card5 → card4` (8f `snappy` each), tightens for 28f with a `LOCK` badge, and triggers the crash zoom (`0.76→2.35`, echo spacing `<=8px`, cap 36).
  The landing frame triggers the only full-screen shock in the film: 1f neon surround, 1f afterglow, near-black surround, and two expanding shock rings, while the card stays flat without glow.
  A scanline passes the card once after shake settles, then `TARGET / OWNER / STATE` and a 250px mono `P0` readout appear in two columns before a 42f final hold at 126f.

## Parameter Table
| Parameter | Typical Value | Tuning Notes |
|------|--------|----------|
| Zoom time | 6f (4–8f) | Times over 10f read as a normal camera push and lose impact. |
| Target zoom | 2.4–2.8 | Size the final frame so the target card fills 60–75% of the viewport. |
| Rebound scale | 3–6% of zoom | Larger rebound makes the shot feel like a soft toy spring. |
| Shake decay | `14px·e^(−t/1.8)` | Cross the visible threshold without exceeding 20px, which reads as a broken frame. |

## Known Pitfalls
- Supply a high-resolution asset (`card4-hires`) for the final close-up. Low-resolution screenshots blur text under close-up (Q2).
- Never combine rebound and impact shake on one landing. Limit crash zooms to two or fewer per film (P4 rule).
- Parameters come from placeholder tuning and are not final. Verify them with real assets on first live use.

## Reference Code
demos/camera/crash-zoom-punch/
(CrashImpactReal.tsx / CrashZoomReal.tsx)
