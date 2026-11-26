---
name: brand-frame-snap
summary: A thick solid brand border grows around the screen before the UI window lands, then hard-flips color on the layout-switch frame
use: Full-film brand wrapper for two-mode or two-chapter product demos using color coding over real screen recordings
duration: ~4.7s per flip (140f), and the frame itself can stay on screen all film
energy: Medium (high spike on the color-flip frame, calm wrapper elsewhere)
tags: transition
---

## Intent
Raw full-screen recordings lack brand identity, while floating watermarks look cheap.
This card frames recordings inside a thick border that **grows before UI arrives** (`cobalt = Design`, `tangerine = Dev Mode`).
When modes switch, the entire border flips color in one frame as the inner layout and tags update.
Unlike `theme-switch-moves` (which recolors the UI itself), this shot flips only the outer wrapper to mark a chapter shift.

## Core Motion
- Build the frame from `4` solid bands (not CSS `border`) growing `0→60px` over `19f snappy`, visible from frame 2 with `22px` corners.
  Switch `background` on one frame for exact deterministic cuts.
- Product window (`1560×864`) enters at frame `10` via `spring(damping 15, stiffness 115)` from `660px` below, `18°→0`, and `scale 0.88→1`.
  Apply speed-linked vertical blur while shadows tighten (`70→22`).
- Cursor arcs into `Design | Dev` over `56–80f`, presses at `80f`, and releases on flip frame `84f`.
- Frame `84` flips border color, cuts light layers to dark CSS tokens, updates `DESIGN → DEV MODE`, and flips the toggle.
  A white `video-shotcraft` mark and wordmark stay locked at top right.
- Layer a `3f` radial white flash (`0.6` decay), damped border bounce (`exp(-0.24t)·cos(0.95t)·12px`), and `~1%` dip with `3f`-staggered callouts.

## Parameter Table
| Parameter | Typical Value | Tuning Notes |
|------|--------|----------|
| Frame width | `60px` (`1080p`), bold uppercase `30px` tag | Thinner bands read as thin strokes and shrink tags. Over `64px` crowds UI. |
| Frame growth | `19f snappy`, starts `10f` before window | Build the frame first so the wrapper looks planned instead of added late. |
| Window landing | `spring(damping 15, stiffness 115)`, `y 660→0`, `rotateX 18°→0`, `scale 0.88→1` | Land fully inside the inner opening so the framing metaphor holds. |
| Flip timing | Demo `84f` (cursor release), wait `>=30f` after land | Flipping early breaks the viewer's link between the first color and mode A. |
| Flash pulse | `3f`, `0.6→0.2` stepped radial (brightest at border) | Signals the single-frame cut. `>4f` feels like background flicker. |
| Border bounce | `exp` damped `cos`, `12px` initial punch | Adds mechanical gear-shift feel that pure hard cuts lack. |

## Known Pitfalls
- Demo uses custom tool UI (`video-shotcraft` border mark and canvas card). Verify parameters with real assets on first live use.
- Sync frame color, inner layout swap, and tag text on one frame. Even a `2f` gap breaks the snap.
- Keep mode color coding strict: never put mode B's main accent color inside mode A UI parts.
- Limit full-border flips to twice per film to avoid neon-sign clutter (P4 restraint rule).
- Pair opposite high-contrast hues (`#2F55FF` cobalt and `#FF5B1F` tangerine) so single-frame flips read clearly.
- Keep inner UI neutral ink so active highlights adopt mode color cleanly.
- Sound: land a sharp mechanical click on the flip frame synced with the white flash, and keep growth silent.

## Reference Code
demos/effects/brand-frame-snap/
(BrandFrameSnap.tsx)
Source clip: figma-devmode 0:28–0:32 + 0:43–0:47
