---
name: riso-print-hits
summary: Single risograph plate-offset impact: a slammed title splits into two ink plates, oscillates, and snaps sharp into register with a stamp pulse
use: Print-aesthetic title or card impact accents (analog option replacing RGB glitch hits), 1–2 climax hits per film
duration: 4s (120f, single hit)
energy: High
tags: typography
---

## Intent
RGB chromatic glitch clashes with warm paper-and-ink designs.
This card replaces digital glitch with risograph print offset: a title slams, splits into two `multiply` ink plates, oscillates, and snaps sharp.
The demo builds a two-color `video-shotcraft` poster (`"CRAFT IT / LOUD."`, three columns, and an `ON REGISTER` seal around ShotcraftMark).

## Method
| Style | Method | Use |
|----|------|------|
| `misregistration-hit` single | Slam title in `8f`, split two ink plates (`~40px` apart), and decay `44f`. Snap zero with scale pulse and stamp `ON REGISTER`. | Peak title or headline impact (`1–2` times per film) |

## Parameter Table
| Parameter | Typical Value | Tuning Notes |
|------|--------|----------|
| Ink plates | Pink `#ff4fa3` + blue `#1f5fc4` (`multiply`) on `#f3eee2` paper + grain | `multiply` makes dark overlapping ink, while `screen` looks neon. Avoid pure gray, which reads as shadow. |
| Offset decay | `offset = A·cos(2πt/18)·exp(-t/60)`, `A=(20,8)px` opposite (`300px` title), snap zero `f72` | **Core rule**: snap directly from `~11px` to zero at `f72`. Smooth zeroing loses the register snap. |
| Entry slam | `8f Easing.in(cubic)` from off-screen, split on contact | Split plates on the exact stop frame so impact and offset read as one hit. |
| Register pulse | `4f scale 1.03→1` at `f72`, seal `1.5→1`, `1.2%` page dip (`10f`) | Adds physical stamp weight when ink plates lock. |
| Scope | Split only hero title while sun, colophon, and columns stay aligned | Splitting the whole screen looks like a display error instead of ink. |
| End hold | `>=40f` complete stop after register | Follow R1 hold length rules. |

## Known Pitfalls
- Parameters come from grayscale placeholder tuning and are not final. Verify them with real assets on first live use.
- Keep visible plate gaps (`>=16px` per plate, `32px` total, or `20px/40px` on `200–300px` titles). Tiny `±5px` splits vanish at normal speed.
- Pick either this card (paper-and-ink) or `impact-feedback` Style C (negative-frame anime) per film, never both (P4).
- Mix strong `x` and small `y` offsets for authentic misregistered print instead of pure horizontal shake.
- When `-0.045em` tracking touches strokes (such as `F→T` bars in `CRAFT`), tighten that pair `~0.01em` to prevent bright anti-aliasing seams.

## Reference Code
demos/effects/riso-print-hits/
(RisoMisregistrationHit.tsx)
