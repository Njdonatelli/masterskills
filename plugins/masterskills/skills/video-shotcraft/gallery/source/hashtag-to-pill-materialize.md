---
name: hashtag-to-pill-materialize
summary: Typed "#word" with a solid red cursor switches on 1 frame to a wide gray pill, slides to its slot, and cuts to final page
use: Tagging, category, or keyword demos ("type -> swap into UI element -> settle into finished page")
duration: 120f (4s: ~40f typing + ~18f hold + ~14f shrink slide + ~1.2s finished hold, source 18–21.5s)
energy: Medium (sharp pace driven by hard cuts rather than bounce)
tags: typography
---

## Intent
Most text-to-UI shots morph or fade, whereas Bear proves the opposite works better: **turning into a pill is a 1-frame hard cut**.
One frame shows `#word` plus cursor, and the next swaps instantly into a full gray pill with zero cross-fade.
Framing **one smooth slide between two 1-frame hard cuts** makes the sequence feel sharp and decisive.

## Core Motion
- Typing phase: geometric sans-serif (`Futura` style) centered `#word`, **solid non-blinking red cursor** (verified in reference clip), and seeded jitter (`4–6f/char`).
- **1-frame hard cut to pill**: swap text and cursor for a borderless gray pill (`icon + word`) with a `3f 1.03→1` settle.
  Replace `#` with an icon at the exact same font size and spot.
- Hold pill `~0.6s`, then run one `bezier easeInOut` slide-shrink (`~0.55x`, `~14f`) into the page tag slot on one shared curve.
- **Second 1-frame hard cut**: swap background, title, body, and pill style on one frame into the finished page, then hold complete stop.
- Draw the pill at full starting size, shrink via `transformOrigin: 0 0`, and translate before scaling so its anchor stays exact.

## Parameter Table
| Parameter | Typical Value | Tuning Notes |
|------|--------|----------|
| Typing pace | `4–6f/char` (`~6 chars/s`), `mulberry32` jitter | Even steps feel robotic. Keep the red cursor strictly solid without blinking. |
| Materialize | **1-frame hard cut** + `3f 1.03→1` settle | Adding fade drops the decisive snap. Settle `>4f` reads as bounce. |
| Pill size | `740×236@1920` (`493×157@720p × 1.5`), no border | Make the pill generously oversized so it feels physical. Borders look like buttons. |
| Pill hold | `~18f` (`0.6s`) | Holds under `12f` launch the slide before viewers recognize the pill. |
| Shrink slide | `~0.55x` (`273/493`), `14f`, `bezier(0.5,0,0.25,1)` | Drive scale and offset on one curve so both arrive together. |
| Page reveal | `1`-frame full-page cut `3f` after landing | Replacing the second cut with a fade breaks the two-cut skeleton. |

## Known Pitfalls
- Parameters come from grayscale placeholder tuning and are not final. Verify them with real assets on first live use.
- Keep the **hard-cut pill** rule strict instead of fading. Switch to `typewriter-moves` or `ui-to-brand-morph` for smooth morphs.
- Never revive older drafts where pills drop into sliding note cards. Source checks proved that segment fake.
- Keep `transformOrigin: 0 0` plus translate-before-scale so scaling never shifts the center by `(1−s) × halfWidth`.
- Demo adapts copy to `video-shotcraft` (`"#shots"` + clapperboard -> `"My favorite shots"`), matching source lengths so pill bounds stay unchanged.

## Reference Code
demos/interaction/hashtag-to-pill-materialize/
(HashtagToPillMaterialize.tsx)
Source clip: bear-app.mp4 18–21.5s
