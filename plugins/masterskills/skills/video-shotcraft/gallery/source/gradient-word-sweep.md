---
name: gradient-word-sweep
summary: A gradient light band sweeps left to right across one keyword in a black-background tagline to charge it. Wavefront glyphs glow brightest and decay backward before thin magenta bolts flicker between letters.
use: Charging one action verb or value word ("Supercharged", "faster", "AI"), peak-energy text beats, or dark brand slogans.
duration: ~15–20f sweep (must stay fast) + 1–2s steady bolt hold, total 2.5–3.5s
energy: High (single-word peak, adjacent frames must yield space)
tags: effects
---

## Intent
Only one keyword in a white sentence receives electric charge. A colored gradient sweeps rapidly left to right across its glyphs like injected energy. The wavefront glows brightest and tapers behind it. Once full, thin bolts flicker between letters while glow holds steady. Three rules govern this shot. **Fast sweep** runs `15–20f`, or it resembles a progress bar. **Brightest wavefront** supplies trailing falloff instead of a flat wipe. **Restrained glow** layers soft bloom without blobs alongside thin sparse bolts.

## Motion Core
- Gradient fill: build the keyword with two stacked text layers (white base and colored gradient). Reveal the colored layer left to right with an angled mask feathered ~8% of word width.
- Wavefront trail boost: track a `~34%` word-width boost band behind the mask edge. Glow peaks at the wavefront and tapers backward. Fade boost to steady glow over ~`10f` after fill ends.
- Glow: stack 4 glow layers (wide ambient, medium halo, near core, bright core) at steady opacity `0.55–0.72`. Reviews rejected `0.75–0.95` because glow looked excessive.
- Lightning bolts: once filled, draw thin magenta bolts between glyphs using 3 strokes (`outer 6 / mid 2.4 / core 1.4`). Jump positions sparsely via a `mulberry32` seed rather than continuous arcs.
- Prohibited effect: never attach moving spark dots or flares to the fill edge. Reviews rejected moving white sparks as cheap ornament.
- Never mask or clip blurred glow layers to the tight text box, or blur clips into a rectangular edge. Demo places glow layers inside a box padded 90px on all sides. Convert mask stops back to text coordinates via `calc(PAD + (100% − 2·PAD)·x)`.
- Demo duration `GRADIENT_WORD_SWEEP_DURATION = 105` (`3.5s`). Two lines enter with staggered `blur-slide`, and the sweep runs `12→30f`. Seven bolts fire from `33f` (last clears ~`92f`) while the frame zooms slowly `1→1.025`.

## Parameters
| Parameter | Typical Value | Behavior |
|-----------|---------------|----------|
| Sweep duration | `15–20f` | Matches fast pacing in reference clip. Above `28f` resembles a progress bar. |
| Wavefront boost | ~`34%` of word width, brightest at leading edge | Without gradient falloff, sweep looks static. If too wide, the whole word lights together without directional charge. |
| Steady glow | `4` layers at opacity `0.55/0.55/0.62/0.72` | Reviews rejected `0.75+` for excess bloom. Fewer than 3 layers look flat. |
| Bolt stroke width | Outer `6` / mid `2.4` / core `1.4` at 1080p | Doubling width looks clunky. Keep color in magenta (`216,60,190` range). |
| Bolt frequency | Sparse (≤2 visible, gaps `>8f`, demo runs 7 events, 1 visible, `≥4–11f` gap) | High frequency resembles an electrical fault. |

## Known Pitfalls
- The demo uses grayscale and placeholder assets. These parameters are initial values, not final production settings. Verify them with real assets before first production use.
- Three review verdicts govern this card. Forbid trailing spark dots during fill. Keep bolts thin and magenta. Rely on wavefront contrast instead of excessive glow.
- Separate from `type-rhythm-sync`. That card locks attributes to music beats, while this card charges one value keyword.
- Keep non-keyword text pure white and static. Animating other words destroys the contrast of charging one word.

## Reference Source
demos/typography/gradient-word-sweep/
(GradientWordSweep.tsx)
Source clip: clickup-30.mp4
