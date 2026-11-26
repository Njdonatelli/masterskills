---
name: scroll-brake-moves
summary: Two fast-scroll brake shots: changelog-scroll-brake stops exponentially on a raised row, and brake-reticle-lock clamps brackets on the stop frame
use: Changelog, release history, or list segments highlighting the latest entry. Use B for stronger stop impact.
duration: A 4–5s / B 5s
energy: High open, medium settle (speed contrast)
tags: rhythm
---

## Intent
Linear-style changelog grammar scrolls a year of entries fast into color bands, then brakes onto today's row and dims siblings.
Speed shows constant shipping, while the sudden stop isolates today's release.
Style B adds four off-screen L brackets that clamp onto the row on the **exact stop frame** so brake and click merge.

## Two-Style Guide
| Style | Method | Use |
|----|------|------|
| A `changelog-scroll-brake` | Scroll `translateY ~2400px` (`bezier(.45,0,.06,1)`, `50f`) with `×0.32` blur (cap `30px`). Lift target (`scale 1.03`, `2px` border) and dim others (`0.38`). | Standard changelog or release list shot |
| B `brake-reticle-lock` | Scroll `sin-in` -> `cubic-out` `+30px` overshoot -> settle with `v×0.15` blur (`<=32px`). Clamp `back(2.4)` brackets, highlight `6f`, and pop tag `back(2.6)`. | Peak release moments needing strong stop impact |

## Parameter Table
| Parameter | Typical Value | Tuning Notes |
|------|--------|----------|
| Brake curve | A: `bezier .45,0,.06,1`. B: `+30px` overshoot + rebound | Linear scroll looks like a ticker. `+30px` overshoot sells momentum. |
| Blur driver | Frame delta `\|p(f)-p(f-1)\| × factor` | Hand-keyed blur drifts off speed. Use `velocityAt` in `assets/lib/helpers/motion.ts`. |
| Row heights | Varied `72 / 94 / 116` tiers | Uniform rows look flat while blurring past. |
| Stop target | Center target row vertically in frame | Off-center stops look like framing errors. |
| B Sync frame | Launch brackets on the exact first stop frame | **Core rule**: missing by `2f` or more splits one beat into two moves. |

## Known Pitfalls
- Parameters come from grayscale placeholder tuning and are not final. Verify them with real assets on first live use.
- Use this card for vertical lists showing the latest item, and use `timeline-travel` for horizontal history. Space them apart (`<=1` each).
- Use gray blocks for blurred fast-scroll rows, and put sharp real copy only on the stop row (Q10).
- Dim other rows to `0.38` instead of `0` so page context stays visible.
- Sound: put a low riser under fast scroll and an impact on stop. Layer a lock click on the exact same frame in Style B.

## Reference Code
demos/data/scroll-brake-moves/
(BrakeReticleLock.tsx / ChangelogScrollBrake.tsx)
