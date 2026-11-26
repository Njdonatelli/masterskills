---
name: beat-step-list-theme-cycle
summary: An adjective list steps upward one row per beat into a center pill. Both pill and stage recolor on each beat.
use: Multi-tone or multi-theme showcase cycling descriptors (such as modern, playful, expressive) at peak beat density.
duration: 30f intro hold + 18f per beat x beat count + closing hold (4 beats take approx. 4.7s, demo 140f)
energy: High (0.6s three-channel steps producing dense rhythmic energy)
tags: typography
---

## Intent
Changing theme color once shows a UI feature. Stepping row, pill color, and stage backdrop on one exact frame every `0.6s` turns UI into a metronome. Enforce two rules. First, lock all three channels to one clock so nothing lags. Second, finish each step inside the opening `6f` and hold the remaining `12f` completely static.

## Motion Core
- Keep the center pill fixed vertically and step the list via `translateY`. Viewers perceive the pill jumping onto the next word while the world shifts behind it.
- Beat length `18f` (`0.6s` at 30fps, approx. `100 BPM`) with a `6f` step window: `snap(t) = 1-(1-x)^3.2`, holding static afterward.
- Drive list offset, pill and stage RGB mixes, and pill squash from one shared `tInBeat` clock so channels stay synced.
- Paired themes (`"Make it modern -> playful -> expressive -> BOLD -> yours."`): bone/espresso, orange/plum, iris/indigo, mint/teal, sunflower/navy. Pair each row with contrasting font styles (sans, rounded, italic serif, uppercase Futura) so beats read as distinct tones.
- Lens pill technique: place dim white copy outside and a clipped themed copy inside the pill. Words recolor and swap fonts strictly at the pill edge. Interpolate pill width from measured text width plus padding via `tInBeat`.
- Landing squash: pill stretches `1.14->0.96->1` vertically and `0.97->1.01->1` horizontally over `6f`, adding a `~3f` glow pulse on catch.
- Dim inactive words by distance (`42%` adjacent, `-15%` per row, smaller scale, far blur). Sync top/bottom fade masks to live `bgColor`.
- Optional element echo: sync a corner counter (`03/05`) and swatch strip to integer beat index without adding fullscreen punches.
- Hold motionless for `30f` before beat 1 so viewers register the list layout first.

## Parameters
| Parameter | Typical Value | Tuning Notes |
|---|---|---|
| Beat length | `18f` (`BEAT_LEN`, adjust to match music BPM) | Under `12f` blocks word reading. Over `26f` weakens metronome momentum. |
| Step window | First `6f` of beat, `ease-out` power `3.2` | Windows over `10f` or gentle curves turn discrete beats into a plain scroll list. |
| Beat count | `3-4` beats | `5+` beats feel repetitive. `1-2` beats fail to establish a rhythmic pattern. |
| Squash | Vertical `1.14->0.96->1`, horizontal `0.97->1.01->1` | Omitting squash looks like static color swapping. Above `1.2` overpowers theme swaps. |
| Backdrop pair | Keep adjacent backdrops at similar dark luminance across distinct hues | Jumping luminance looks like screen flashing instead of theme switching. |
| Intro / end hold | `30f` intro hold, at least `30f` end hold after last beat | Skipping intro feels abrupt. Exiting on the final beat leaves zero confirmation pause. |

## Known Pitfalls
- Demo tuning used grayscale placeholder assets. Verify parameters with real assets on first production use.
- Separate from `theme-switch-moves`: use that card for a single light/dark toggle. Use this card for rapid rhythmic theme variety.
- Audio alignment is essential. Lock `BEAT_LEN` to music percussion, or synchronized jumps look erratic in silence.
- Populate at least `beats + 2` words so trailing rows fill the bottom viewport on the final beat.
- Never swap text color from integer beat counts, which flips colors below the pill mid-step. Always clip a second styled list inside the pill box.
- Measure exact pill widths per font and size whenever copy changes so text fits properly inside edges.
- Specify explicit system rounded fonts (`Arial Rounded MT Bold`) rather than `ui-rounded`, which Chrome ignores.

## Reference Implementation
`demos/rhythm/beat-step-list-theme-cycle/BeatStepListThemeCycle.tsx`
Source reference: `bear-app` (`22.3-24.6s`)
