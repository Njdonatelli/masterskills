---
name: countdown-arc-scatter
summary: Nine uniform digits align tangentially along a dial arc. The dial sweeps 96° and stops abruptly. Digit "5" lands at apex and slides into the title slot while other digits blur out and title words emerge.
use: Countdown or time-promise copy ("5 min to install"), data reveals, or light-background shots using a gauge motif.
duration: About 3.3s (100f@30fps, sweep ~30f, settle 20f, title reveal, 22f hold, minimum 33f beat)
energy: High (wide 96° sweep compressed into ~20 frames for strong impact)
---

## Intent
Static text claiming "installs in 5 minutes" lacks credibility. Sweeping a dial places that number on a **scale**. Values `45, 35, 28, 22, 17, 10` sweep past and stop at `5`. Viewers watch a large number drop to a small one, so the number proves itself. After stopping, `"5"` does not vanish. It **translates into the first slot of the title**, switching roles from gauge digit to headline character in one move.

## Motion Core
- Arc layout: Nine digits share one center (demo at 1920×1080 native: center `(960,1150)`, `R=700`, apex `y=450`). Set `ang = (i-6)·24`°, `x = cx + sin·R`, `y = cy - cos·R`, and `rotate(positionAngle)`. **Tangential layout** tilts digits like dial markings. Use 112px Helvetica bold tabular figures with equal size and weight.
- Dial sweep: First apply 5f reverse anticipation (`+3°`). Next drive a spring from `99°` to `0°` (`damping 12 / stiffness 60`, overshooting ~2° near 24f and settling near 34f). Abrupt braking plus one needle rebound delivers full stopping impact.
- Arc edge fades: Compute `op = clamp((70 - |pa|)/22)`. Opacity drops to `0` past `±70°` and rises from `±48°`. **Compute opacity from angle instead of masks**, so digits rotate smoothly into view.
- Digit `"5"` at `i=6` targets `0°` at the apex. Two frames before rebound ends, it launches on a `20f` curve (`EASE.swift`) to the title slot. Simultaneously it scales `112→150px` and rotates upright. The title reserves a fixed `0.6em` slot. Digit `"5"` uses a matching box for exact alignment.
- Other 8 digits defocus in place across 28→44f (`blur(out·6)`, **zero offset**, so motion never competes with `"5"`). They start clearing 4f before `"5"` launches. Apply tangential velocity motion blur during rapid sweep frames (0 at rest).
- Dial layers: Inner fine ticks spin with the dial (every 4°, longer at digits). An accent pointer follows at `rot·0.35`. This **0.35x speed differential** separates dial face and needle. A static outer hairline arc and top index stay at 35% opacity on the poster.
- Three title words emerge with `blur((1-p)·10)`, opacity, and `0.12em` rise. Windows span `42–56f`, `46–60f`, and `50–66f` so overlap unifies the phrase. The final word shifts from ink to accent color across `64–76f` as the sole color event. Below it, `34px` monospace text states a product fact (`npx skills add Vincentwei1021/video-shotcraft`, with `video-shotcraft` wordmark at top right).

## Parameters
| Parameter | Typical Value | Behavior |
|-----------|---------------|----------|
| Sequence | `[45,35,28,22,17,10,5,4,3]`, 24° step | Uneven steps resemble a real range, whereas even steps resemble a ruler. Place `"5"` at `i=6` (6 past, 2 spare). |
| Arc radius | `R=700px`, center below frame (apex `y≈450`) | Controls curvature. Below `R/3` frame width crowds digits into a ring. Flat arcs lose dial feel. Span 60–70% of frame width. |
| Sweep curve | +3° anticipation 5f, then spring 99°→0° (damping 12 / stiffness 60, ~2° overshoot) | Overshoot above 4° resembles a loose toy spring. Damped `inOut` curves lack mechanical snap. |
| Visible arc | `(70-|pa|)/22` (transparent past ±70°) | `22` sets fade width (~1 step). Raising to `40` leaves pale ghosts. Setting `0` causes abrupt edge pops. |
| `"5"` landing | 32→52f (20f, `EASE.swift`), 112→150px, rotate upright | Launch right as sweep stops with zero idle gap, or motion splits into two separate acts. Match target slot width exactly. |
| Other digits exit | 28→44f + `blur(out·6)` | Start before `"5"` leaves to clear space. Blur makes them defocus rather than vanish abruptly. |
| Speed differential | Pointer `rot·0.35`, title windows overlap ~10f with `blur (1-p)·10`px | Speed differential separates dial from pointer, whereas `1.0` resembles a flat sticker. Overlap unifies words into one sentence. |
| Final word tint | 64→76f to accent color | Keep this as the shot's sole color event so the last word anchors the sentence. |

## Known Pitfalls
- The demo uses grayscale and placeholder assets. These parameters are initial values, not final production settings. Verify them with real assets before first production use.
- **33f is the hard lower limit** (original draft: `17f` sweep, `6f` `"5"` move, ~`5f`/word). That pace exceeds comfortable reading. Demo stretches to `100f`. Scale all timing windows proportionally when changing duration instead of stretching only the sweep.
- **Recompute title width when changing copy.** Demo centers title via `TITLE_EM` (estimated total em width). It derives `"5"` target x from the `0.6em` slot. Update `WORDS` and `TITLE_EM` together.
- Dial digits must use **identical font size and weight** (112px/700 in demo). Mixed weights suggest a data chart instead of a gauge sweep.
- Designing `"5"` at `i=6 → ang=0` is mandatory. Whenever changing sequence length or hero number, ensure the hero index computes to `ang = 0` at sweep end.
- Prefer light backgrounds: warm white paper, ink digits, and one accent color give clarity. Dark themes require full color re-balancing because exit blur turns muddy gray on dark grounds.
- Sound: Dial stop and `"5"` landing are two adjacent beats only frames apart. Pair them with distinct short hits (mechanical stop, then light settle). Identical sounds merge into a muddled double hit (`sound-design.md`).

## Reference Source
demos/typography/countdown-arc-scatter/
(CountdownArcScatter.tsx)
