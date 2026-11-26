---
name: light-play-moves
summary: Two controlled lighting shots: spotlight-sweep swings a cone light across a hidden title, and sheen-sweep passes one angled gleam over a dark hero card
use: Dark-scene title reveal openings (A) and quiet hero card accents (B) using light as a brush stroke
duration: A 170f (~5.7s) / B 150f (~5s)
energy: A Medium / B Low
tags: typography
---

## Intent
This card defines two distinct light roles built strictly for dark surfaces, because highlight passes vanish on white pages.
Style A (`spotlight-sweep`) swings a warm spotlight across near-invisible title text until an iris opens to lock it bright.
Style B (`sheen-sweep`) tilts a dark titanium card slightly toward light while one `45°` gleam band sweeps across its corners.

## Two-Style Guide
| Style | Method | Use |
|----|------|------|
| A `spotlight-sweep` | Layer two copies of `"Craft the shot."` (`0.07` dim base + bright layer). Sweep a damped beam before opening full. | Dark-stage opening title reveal ending on `video-shotcraft` wordmark |
| B `sheen-sweep` | Tilt a dark titanium card (etched `video-shotcraft` mark) toward light while one `115°` band sweeps inside `overflow: hidden` corners. | Single quiet highlight pass during a hero card hold |

## Parameter Table
| Parameter | Typical Value | Tuning Notes |
|------|--------|----------|
| A Contrast | `0.07` dim vs `1.0` lit `#f8efe2` serif on `#1a0a0d→#070203` velvet | Dim opacity above `0.15` ruins the dark-to-lit contrast. |
| A Beam motion | `360px` ellipse (`x = 960+600·sin θ·env`, `2.25` cycles to `f121`, `44px` dip, `4–10f` flicker), `f121–141` iris `360→1080px` | Ease `env` to zero at `f121` so speed stops smoothly at center instead of snapping out of peak velocity. |
| B Sheen band | Width `2×` card, `115°` gradient (`0.14` soft + `0.5` `screen` core) `58–90f swift`, `rotateY 21°→14°` | Clamp both ends and unmount after `f90` so the sheen passes strictly once. |
| Unmount rule | Unmount Style B sheen after pass, settle Style A cone into top lamp | `opacity: 0` layers still consume render time. Unmount finished light layers. |
| End hold | `~30f` (A) / `~55f` (B) with subtle dust/lamp breath or `1.5°` slow `rotateY` | Never add synthetic camera jitter during holds (Q3). |

## Known Pitfalls
- Parameters come from grayscale placeholder tuning and are not final. Verify them with real assets on first live use.
- **Cap total light sweeps at 2 or fewer per film.** Flashing every card turns the edit into a generic template.
- Keep all four Style B rules active: single spot, hero subject only, rounded corner clip, and single pass. Breaking any rule fails review.
- Skip this card completely on white or bright backgrounds, which erase light sweeps.
- Pick either Style A or `spotlight-hero-card` per film instead of repeating spotlight motifs.

## Reference Code
demos/effects/light-play-moves/
(SheenSweepRetry.tsx / SpotlightSweepReveal.tsx)
