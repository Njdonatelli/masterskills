---
name: trailer-grammar-moves
summary: Trailer cold-open bumper pairing three rapid 9-frame hard cuts with a brief blackout silence before raising the opening title card.
use: Cold-open trailer hook placing three high-interest shots and one silent beat before the official opening title.
duration: Style A ~4.7s (140f)
energy: Style A High
tags: opening, transition
---

## Intent
Other rhythm cards manage single-sequence pacing or jump cuts. This card governs structural trailer joints between shots. Style A (`trailer-bumper`) delivers a cold-open hook. Three rapid `9f` cuts within `0.9s` precede pure black silence before the opening title.

## Style Selection
| Style | Method | Use |
|---|---|---|
| A. `trailer-bumper` | Hard-cut three `9f` shots (`0/9/18`) advancing `1->1.04`. Hold black `27-33f`. Raise `video-shotcraft` title `44px` (`16f` `out-cubic` from `33f`). | Pre-title cold-open hook for product trailers. |

## Parameters
| Parameter | Typical Value | Tuning Notes |
|---|---|---|
| A. Rapid cuts | Three equal `9f` shots without transitions. Shot 3 frames center `"Top pages"` card at `2.2x` CSS `zoom` | Equal lengths build beat cadence. Ensure all three compositions differ sharply. |
| A. Micro-push | Linear `scale 1->1.04` inside each `9f` shot | Three static frames read like a slideshow. Internal motion is mandatory. |
| A. Blackout | `27-33f` (`6f`) pure `#000` empty `div` | Placing any graphic inside the blackout destroys silent tension. |
| Ending | `77f` (`>=40f`) full static hold once tracking locks (`63f`) | Freeze every transform after text settles. |

## Known Pitfalls
- Demo tuning used grayscale placeholder assets. Verify parameters with real assets on first production use.
- Keep the blackout completely empty `#000` (same rule as `drop-blackout`). It serves as silent contrast rather than another text card.
- Anchor one audio hit per rapid cut and mute all audio completely during the `6f` blackout (`sound-design.md` §4.5).

## Reference Implementation
`demos/rhythm/trailer-grammar-moves/TrailerBumper.tsx`
