---
name: element-body-moves
summary: "Physical body feel via contact-shadow-lift. As a card rises, its floor shadow grows softer and wider to prove height."
use: Adding physical mass alongside positional moves, highlighting individual cards by lift, or pairing with 2.5D camera angles.
duration: A 150f (5s)
energy: A Low-Medium
---

## Intent
Most motion cards change positions only (sliding, flying, bouncing) while keeping elements flat rigid stickers. This variant animates **body physics**. As a card lifts, its cast shadow grows wider, softer, and dimmer beneath. This proves paper leaves the desk in 2.5D shots. Unlike `<CameraMotionBlur>` (camera shutter blur), contact-shadow lift expresses physical object mass.

## Variant Options
| Variant | Method | Use Case |
|---------|--------|----------|
| A `contact-shadow-lift` | On an oblique desk (`rotateX 24°→20°`), card lifts `translateZ 96px` and `scale 1.05`. Two ground shadows at `z=0` (contact core and ambient shadow) grow, blur, dim, and shift down-right. Rejected cards fall over `8f` `in-cubic` with `2f` press rebound. Selected last card springs upward and stays aloft. | Sequential card highlights and 2.5D height beats. |

## Parameters
| Parameter | Typical Value | Behavior |
|-----------|---------------|----------|
| A lift height | 2D: `−28px` + `scale 1.08`. 2.5D oblique: `translateZ 96px` + `scale 1.05` (`40–50px` screen shift) | Locked ruling: never allow visible screen shift below `12px` (see Known Pitfalls). |
| A shadow | Separate `div` at `z=0` (radial oval in 2D, blurred rounded box in 2.5D). Contact `α 0.32→0.14`, `blur 3→25px`, ambient `α 0.09→0.22`, `blur 14→54px` down-right. Zero `box-shadow` on card itself. | CSS `box-shadow` moves with the card instead of staying on the table surface. |
| A landing | `scale 0.99` pause `2f`, then rebound `5f` to `1` | Landing without micro-press feels weightless. |
| Closing hold | Final selected card hovers ~`50f` | Lower the last card back down like the others if looping. |

## Known Pitfalls
- The demo uses grayscale and placeholder assets. These parameters are initial values, not final production settings. Verify them with real assets before first production use.
- Lift magnitude verdict: original `8px` lift proved invisible in tests and required boost to `28px`. Never reduce screen lift below `12px`—either show visible lift or skip the effect.
- Lift strictly one card at a time. Lifting two cards together splits viewer attention (P4).
- Sound: pair lift with subtle intake suction and landing with light paper thud (`sound-design.md §4.5`).

## Reference Source
demos/ui-entrance/element-body-moves/
(ContactShadowLift.tsx: three `video-shotcraft` recipe cards on a porcelain desk under `"Pick your shot."`. Tests two cards before locking `Logo sting` hero card.)
