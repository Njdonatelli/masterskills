---
name: word-relay-filmstrip
summary: Left alternating black-and-white cards step once per beat (sharp active card, dim blurred neighbors). Large serif verbs swap beside a fixed noun centered on the active card.
use: "\"One subject × multiple abilities\" lines (`Shotcraft frames/builds/ships`), portfolio reels, or multi-scene tours."
duration: ~1.5–2s per word × 3–4 words, demo 180f (6s)
energy: Medium-Low (editorial restraint driven by sharp stepped clicks)
tags: ui-entrance
---

## Intent
The left column presents visual proof (page filmstrip), and the right column states the claim (large typography). Each verb swap steps the filmstrip one card to show matching proof. Two strict rules govern this shot. First, use **stepped motion** (hold still between swaps and step one card height per swap). Continuous scroll hides click rhythm. Second, keep **pixel-exact vertical alignment** between typography center and active card center.

## Motion Core
- Stage: near-monochrome `graphite` dark background with gold accents. Left column stacks equal-height page cards (`940×530`, `105` gap) alternating light and dark frames to stress stepped moves. Within each swap window, scroll one card height in `18f` (`EASE.swift`) with vertical motion blur (`0` at rest).
- Depth of field: compute `dist = |cardTop - 275| / 635`. Dim neighbors by `0.68·dist`, shrink to `0.94`, and blur up to `3px` so incoming cards snap sharp.
- Right side: two-line `140px` Didot-class serif—constant roman secondary-ink subject (`"Shotcraft"`) above rotating italic white verbs. Exit old verb first (`10f` graying, `8f` `ease-in` upward out of mask at cut). Enter new verb next (`cut + 7f` staggered letters rising from bottom mask at `1.2f` stagger, gold period last). Never overlap old and new verbs (v2 review caught `"resebuilds"` ghosting).
- Gold connector line: points from active card right edge to text center `y=540`. Retracts over `6f` at cut and redraws over `16f` from `cut + 10f`. Monospace `01/03` counter above and `32px` proof footnote below swap in sync.
- Align blocks: wrap each text line in a `154px` box with `top = 540 - 154`. Vertical text center equals active card center (`y=540` at 1080p) within one pixel.
- Sync filmstrip scroll start with old verb graying and scroll end with new verb settling.

## Parameters
| Parameter | Typical Value | Behavior |
|-----------|---------------|----------|
| Page cards | Equal height (`530px@1080p`), alternating dark/light, ~half width | Unequal heights or matching tones hide steps. Narrow cards weaken proof weight. |
| Word hold | ~`45–60f` per word | Below `40f` prevents reading both word and screen. Durations may vary per word. |
| Scroll window | ~`16–18f` asymmetric in-out, exact `1`-card height | Continuous scroll breaks the rule. Under- or over-scroll looks broken. |
| Verb relay | Old verb dims and exits up `8f`, `cut+7f` new verb rises (`16f`/glyph, `1.2f` stagger) | Overlapping frames ghost letters. Gaps over `10f` feel disconnected. |
| Vertical center | Text block center = active card center (pixel exact) | Prior feedback required exact vertical centering against the middle card. Offsets over `8px` look broken. |
| Typeface | Didot-class serif, italic white verb / roman dim noun | Sans-serif loses editorial contrast. Keep verbs brighter than the constant noun because verbs change. |
| Neighbor defocus | Dim `0.68·dist`, shrink `6%`, blur `≤3px` | Full-bright neighbors compete with focus. Blur above `5px` hides page structure. |

## Known Pitfalls
- The demo uses grayscale and placeholder assets. These parameters are initial values, not final production settings. Verify them with real assets before first production use.
- Separate role from `text-column-converge`. That card closes with horizontal columns merging into one phrase. This card pairs vertical scrolling with in-place verb swaps.
- Separate role from `pill-slot-cycle`: that card cycles inline UI badge pills, whereas this card builds an editorial split layout.
- Production assets: swap hand-built demo screens (storyboard, pipeline, PR review matching each verb) for real captures. Balance screen brightness manually so light-dark alternation holds.

## Reference Source
demos/typography/word-relay-filmstrip/
(WordRelayFilmstrip.tsx)
Source clip: perplexity-promo.mp4 ≈76–90s
