---
name: text-column-converge
summary: Two words hold equal margins ("NEW" left, cycling features right) with zero drift during swaps. After the last word settles, one ease-in-out slide centers both into one phrase before small italic copy appears.
use: Feature lists uniting onto a product name or slogan ("NEW × features → NEW <product>"), launch recaps, or version reveals.
duration: 7–16f/word × 8–9 words + ~36f converge + post-subtext hold, total ~5–6s
energy: Medium-Low (machine rhythm with technical spec-sheet poise rather than heavy hits)
tags: outro
---

## Intent
Two facing words resemble a catalog index, leading viewers to expect only cycling labels. When the last word stops, both halves converge once into one complete phrase, reframing the entire rotation as suspense buildup. Keep **margins strictly fixed** (reference measured `412` vs `413` at 1280px). Gradual inward creep spoils the reveal and turns it into a progress bar. Converge strictly once at the end because this is a closing reveal, not continuous motion.

## Motion Core
- Pin left edge of word 1 and right edge of word 2 to equal margins (`412/413px` at `1280`). At `1920`, use `618/1302`. Right-align every cycling right word regardless of length.
- Cut words instantaneously with uneven hold durations (`16/12/9/8/7/8/10/12f`) for human-paced machine rhythm. Keep separation fixed throughout cycling (reviews rejected progressive narrowing).
- **Single converge:** `10f` after the last word settles, slide both words continuously over ~`1.2s` (`36f`) with `ease-in-out` (`cubic`) until centered.
- Compute final offsets from monospace glyph advance (`0.6em + letterSpacing × charCount`). Both words meet across exactly one space with zero overlap, gap, stamp scale, or extra nudge. Demo cycles `8` features before `video-shotcraft` (`"NEW "` + wordmark width) with `"CRAFT THE SHOT."` below.
- `18f` after settling, show small italic copy rapidly (`4f` opacity rise, `0` offset). Align it left to the main edge at body size.
- Texture: cold dark ground, faint top light, vignette, and grain. Flash incoming words brighter for `1f` at swaps. Tint `"NEW"` gray during cycling and brighten to primary color during converge. Apply horizontal velocity blur during slide (`≤4px`, `0` at rest). Demo exports `TEXT_COLUMN_CONVERGE_DURATION = 180`.

## Parameters
| Parameter | Typical Value | Behavior |
|-----------|---------------|----------|
| Screen margin | `618px@1920` (measured `412/413@1280 × 1.5`) | Asymmetry above `2px` looks misaligned. Equal margins define this shot. Avoid golden-ratio offsets. |
| Word hold | Uneven `7–16f` | Uniform holds feel robotic. Below `7f` prevents reading. |
| Converge trigger | `+10f` after last word settles (measured `32.4→32.7s`) | Shorter pause starts sliding before viewers realize cycling stopped. |
| Converge span | `36f` `ease-in-out` cubic (measured ~`1.2s` slide) | Below `24f` snaps like a rebound. Above `50f` drags. |
| Join advance | `0.6em + letterSpacing` per char, monospace | Proportional fonts break exact offset math and leave gaps or overlaps. |
| Font size | `42@1080p` (measured height ~`20/720`) | Keeps compact spec-list poise. Enlarging to `60+` clashes with the quiet tone (use `outline-word-fill` for heavy hits). |
| Subline appear | `+18f` post-settle, `4f` fast opacity, `0` offset (`34.4→34.6s`) | Sliding or slow opacity steals focus from the converge. |

## Known Pitfalls
- The demo uses grayscale and placeholder assets. These parameters are initial values, not final production settings. Verify them with real assets before first production use.
- Separate role from `type-rhythm-sync` (attribute beat) and `beat-cut-moves` (hard-cut montage). Those cards make cycling the main event, whereas this card pairs **pinned cycling with one closing merge**. Never use without a converging reveal.
- Converge only once. Testing proved progressive per-step narrowing wrong and removed it.
- Require a monospace font (`SF Mono` in demo). Proportional fonts break end-position alignment math.
- Keep the `1f` flash on word swaps (like a typewriter carriage return) restored in demo. Flashes exceeding `1f` resemble glitches.

## Reference Source
demos/typography/text-column-converge/
(TextColumnConverge.tsx)
Source clip: raycast-teams.mp4 28–36s
