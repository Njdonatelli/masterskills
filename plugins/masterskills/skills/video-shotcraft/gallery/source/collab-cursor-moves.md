---
name: collab-cursor-moves
summary: Five named team cursors enter staggered, drift on dual-sine waves across a shared board, type a cameo title, and gather around the card
use: Team or multi-user canvas scenes adding live presence without cluttering main UI
duration: A ~5.2s (156f)
energy: A Low-medium (ambient layer adaptable to any runtime)
---

## Intent
Whereas `cursor-flyover` uses one cursor as a click tool, this card turns team cursors into **cast members**.
Five colored cursors drift as living presence while one types a brief cameo title before everyone gathers around the card.
SVG cursors plus name tags render fast and prove multi-user presence visually without extra text.

## Style
| Style | Method | Use |
|----|------|------|
| A `cast-ensemble` | Five named cursors spring onto a `video-shotcraft` board (`avatars` top right). They drift, type a title, and gather. | Canvas or whiteboard ambient layer showing active teammates alongside main content |

## Parameter Table
| Parameter | Typical Value | Tuning Notes |
|------|--------|----------|
| A Entry | Delays `2/7/11/16/22f`, `spring(damping 15, stiffness 80)`. Badge rises `12px` `10f` late as avatars join. | Delaying name badges `10f` makes teammates introduce themselves on landing instead of looking glued on. |
| A Drift | Dual sine sum (`0.055/0.021 rad/f`, unique phase), `±40/26px` travel | Single sine waves look like pendulums. Dual mismatched waves mimic real mouse motion. |
| A Typing cameo | `48–104f` types `29` chars (`1.6–2.4f/char` jitter + `0.9f` space pause), arrow locked to caret with `0` drift | Attach the arrow to an inline zero-width anchor so line wraps never split cursor from caret. |
| A Gather | Start `98f`, move `28f smooth` around card edges (clear of title and eyebrow), damp drift `25%` | Never drop drift to zero after gathering. Frozen cursors look stuck. |

## Known Pitfalls
- Demo uses a custom porcelain whiteboard (`video-shotcraft` mark, sticky notes, `"Ship a launch film by Friday."`). Verify parameters with real assets.
- Keep badge colors locked to fixed roles across the whole film (blue = Designer) so viewers never confuse teammates.
- Match character and space counts closely when editing the cameo title so typing rhythm and end frames stay intact.
- Keep drift paths outside active reading zones so name tags never cover key copy.
- Choose between `cursor-flyover` (clicking controls) and this card (ambient presence and cameo typing). Never reuse one click across both.
- Sound: add one soft pop per entering cursor, leave drift silent, and add soft key clicks during typing.

## Reference Code
demos/interaction/collab-cursor-moves/
(CursorCastEnsemble.tsx)
Source clip: figma-devmode 0:05 + miro-promo full + pitch-app 82–90s typing cameo
