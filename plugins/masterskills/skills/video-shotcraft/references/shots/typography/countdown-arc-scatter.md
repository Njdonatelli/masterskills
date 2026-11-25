---
name: countdown-arc-scatter
summary: Nine uniform digits align tangentially along a paper dial arc. The dial sweeps 96° and stops abruptly. Digit "5" lands at the apex, translates into the title start slot, and other digits scatter with blur as title words emerge and the final word shifts to accent color.
use: Countdown or time-promise copy ("5 min to install"), data reveals, or light-background shots using a gauge motif.
duration: About 3.3s (100f@30fps, sweep ~30f, settle 20f, title reveal, hold 22f; minimum 33f single beat)
energy: High (wide 96° sweep compressed into ~20 frames for strong impact)
---

## Intent
Static text claiming "installs in 5 minutes" lacks credibility. Sweeping a dial places that number on a **scale**: 45, 35, 28, 22, 17, and 10 sweep past and stop at 5. Viewers watch a large number drop to a small one, so the number proves itself. After stopping, `"5"` does not vanish. It **translates into the first slot of the title**, switching identity from gauge digit to headline character in one move.

## Motion Core
- Arc layout: Nine digits share one circle center (demo in 1920×1080 native coordinates: center `(960,1150)`, `R=700`, apex `y=450`). Set `ang = (i-6)·24`°, `x = cx + sin·R`, `y = cy - cos·R`, and self-`rotate(positionAngle)`. This **tangential layout** tilts digits along the arc like dial markings. Use 112px Helvetica bold tabular figures with uniform size and weight.
- Dial sweep: First apply 5f reverse anticipation (`+3°`), then drive a spring from `99°` to `0°` (`damping 12 / stiffness 60`, overshooting `0°` by ~2° around 24f and settling near 34f). Abrupt deceleration plus one needle rebound delivers the full stopping impact.
- Arc edge fades: Compute `op = clamp((70 - |pa|)/22)`. Opacity drops to 0 past `±70°` and rises from `±48°`. **Compute opacity from angle instead of masks**, so digits rotate smoothly into view.
- Digit `"5"` at `i=6` has target angle `0` so it stops at the apex. Two frames before rebound settles, it launches on a 20f asymmetric in-out curve (`EASE.swift`) to the title start slot while scaling 112→150px and rotating upright. The title reserves a fixed `0.6em` start slot, and `"5"` uses a matching centered box so the landing point aligns exactly without swapping elements.
- The other 8 digits defocus in place across 28→44f (`blur(out·6)`, **no offset**, because movement competes with `"5"`). They start clearing 4f before `"5"` launches. During rapid sweep frames, apply directional motion blur per digit by tangential velocity (0 at rest).
- Dial layers: Inner fine ticks rotate with the dial (every 4°, longer at digits). An accent pointer follows at `rot·0.35`. This **0.35x speed differential** separates dial face and needle. An outer static hairline arc and top accent index stay at 35% opacity on the poster after the dial clears, linking the title to the gauge.
- Three title words emerge word by word with `blur((1-p)·10)`, opacity, and 0.12em rise across windows 42–56f, 46–60f, and 50–66f (overlap unifies the phrase). The final word interpolates from ink to accent color (vermilion in demo) across 64–76f as the only color event. Below it, 34px monospace text states a product fact (demo uses `npx skills add Vincentwei1021/video-shotcraft`, with the `video-shotcraft` wordmark at top right).

## Parameters
| Parameter | Typical Value | Behavior |
|-----------|---------------|----------|
| Sequence | `[45,35,28,22,17,10,5,4,3]`, 24° step | Nonlinear decrements look like a real range, whereas arithmetic steps look like a ruler. Place `"5"` at `i=6` (6 past, 2 spare). |
| Arc radius | `R=700px`, center below frame (apex `y≈450`) | Controls arc curvature. Below `R/3` frame width, digits crowd into a tight ring. Near-straight arcs lose dial identity. Span 60–70% of frame width. |
| Sweep curve | +3° anticipation 5f, then spring 99°→0° (damping 12 / stiffness 60, ~2° overshoot) | Overshoot above 4° looks like a loose toy spring. Damped `inOut` curves lack mechanical crispness. |
| Visible arc | `(70-|pa|)/22` (transparent past ±70°) | 22 sets fade width (~1 step). Raising to 40 leaves semi-transparent ghosts. Setting 0 causes hard pops at edges. |
| `"5"` landing | 32→52f (20f, `EASE.swift`), 112→150px, rotate upright | Launch right as sweep stops with zero idle gap, or motion splits into two separate actions. Match target slot width exactly. |
| Other digits exit | 28→44f + `blur(out·6)` | Start before `"5"` leaves to clear space. Blur makes them defocus rather than vanish abruptly. |
| Speed differential | Pointer `rot·0.35`; title windows overlap ~10f with `blur (1-p)·10`px | Speed differential separates dial from pointer, whereas 1.0 looks like a flat sticker. Word overlap reads as one sentence instead of three separate entries. |
| Final word tint | 64→76f to accent color | Keep this as the shot's only color event so the last word anchors the sentence. |

## Known Pitfalls
- The demo uses grayscale and placeholder assets. These parameters are initial values, not final production settings. Verify them with real assets before first production use.
- **33f is the extreme minimum** (original motion-lab draft: 17f sweep, 6f `"5"` move, ~5f per word fade), which exceeds readable density. The demo stretches this to 100f. Scale all timing windows proportionally when changing duration instead of extending only the sweep.
- **Re-estimate title width when changing copy.** The demo centers the title via `TITLE_EM` (estimated total em width) and derives `"5"` target x from the fixed 0.6em slot. Update both `WORDS` and `TITLE_EM` together.
- Dial digits must use **identical font size and weight** (112px/700 in demo). Mixed weights suggest a data chart instead of a gauge sweep.
- Designing `"5"` at `i=6 → ang=0` is mandatory. Whenever you change sequence length or the hero number, ensure the hero index computes to `ang = 0` at sweep end.
- Prefer light backgrounds: warm white paper, ink digits, and one accent color give this shot its clarity. Dark themes require full color re-balancing because exit blur turns muddy gray on dark backgrounds.
- Sound: Dial stop and `"5"` landing are two adjacent beat points only frames apart. Pair them with distinct short sounds (mechanical stop, then light settle). Identical sounds merge into a muddled double hit. Follow `sound-design.md` rules.

## Reference Source
demos/typography/countdown-arc-scatter/
(CountdownArcScatter.tsx)
