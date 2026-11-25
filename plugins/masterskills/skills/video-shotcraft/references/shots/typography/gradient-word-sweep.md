---
name: gradient-word-sweep
summary: A gradient light band sweeps left to right across one keyword in a black-background tagline to charge it. Wavefront glyphs glow brightest and decay backward, then thin magenta bolts jump between letters while the word holds steady glow.
use: Charging one action verb or value word in a tagline ("Supercharged", "faster", "AI"), peak-energy text beats, or dark-background brand slogans.
duration: ~15–20f sweep (must stay fast) + 1–2s steady bolt hold; total 2.5–3.5s
energy: High (single-word peak; surrounding frames must yield space)
tags: effects
---

## Intent
Only one keyword in a white sentence receives electric charge. A colored gradient sweeps rapidly left to right across its glyphs like injected energy. The wavefront glows brightest and decays behind it. Once full, thin bolts flicker between letters while glow breathes steadily. Three rules govern this shot: **fast sweep** (15–20f, or it resembles a progress bar), **brightest wavefront** (without a trailing falloff, it looks like a flat gradient wipe), and **restrained glow** (multi-layer AE-style bloom without blobs, plus thin sparse bolts).

## Motion Core
- Gradient fill: Build the keyword with two stacked text layers (white base and colored gradient). Reveal the colored layer from left to right using an angled mask with ~8% word-width soft feathering.
- Wavefront trail boost: Track a ~34% word-width boost band behind the mask edge so glow peaks at the wavefront and tapers backward. Fade the boost to steady glow over ~10f after fill ends.
- Glow: Stack 4 glow layers (wide ambient, medium halo, near core, bright core) at steady opacity `0.55–0.72`. Tests rejected `0.75–0.95` because glow looked excessive.
- Lightning bolts: Once filled, draw thin magenta bolts between glyphs using 3 strokes (`outer 6 / mid 2.4 / core 1.4`). Jump positions sparsely via a `mulberry32` seed rather than continuous arcs.
- Prohibited effect: Do not attach moving spark dots or flares to the fill edge. Reviews rejected moving white sparks as cheap decoration.
- Never mask or clip a blurred glow layer directly to the tight text box, or blur clips into a rectangular box edge. The demo places glow layers inside a box padded 90px on all sides and converts mask stops via `calc(PAD + (100% − 2·PAD)·x)` back to text coordinates.
- Demo duration `GRADIENT_WORD_SWEEP_DURATION = 105` (3.5s): two lines enter with staggered `blur-slide`, sweep runs 12→30f, 7 scheduled bolts fire from 33f (last extinguishes ~92f), and the frame zooms slowly from 1 to 1.025.

## Parameters
| Parameter | Typical Value | Behavior |
|-----------|---------------|----------|
| Sweep duration | 15–20f | Matches fast pacing in the reference clip. Above 28f resembles a progress bar. |
| Wavefront boost band | ~34% of word width, brightest at leading edge | Without gradient falloff, the sweep looks static. If too wide, the whole word lights at once without directional charge. |
| Steady glow | 4 layers at opacity `0.55/0.55/0.62/0.72` | `0.75+` drew rejection for excess bloom. Fewer than 3 layers look flat. |
| Bolt stroke width | Outer `6` / mid `2.4` / core `1.4` at 1080p | Doubling width looks clunky. Keep color in magenta (`216,60,190` range). |
| Bolt frequency | Sparse (≤2 bolts on screen, gaps >8f; demo runs 7 events, 1 visible, ≥4–11f gap) | High frequency looks like an electrical fault. |

## Known Pitfalls
- The demo uses grayscale and placeholder assets. These parameters are initial values, not final production settings. Verify them with real assets before first production use.
- Three review verdicts govern this card: forbid trailing spark dots during fill, keep bolts thin and magenta, and prefer subtle glow powered by wavefront contrast.
- Separate from `type-rhythm-sync`: that card locks attributes to music beats, while this card charges a single value keyword with energy semantics.
- Keep all non-keyword words pure white and static. Animating the rest of the sentence destroys the contrast of charging one word.

## Reference Source
demos/typography/gradient-word-sweep/
(GradientWordSweep.tsx)
Source clip: clickup-30.mp4
