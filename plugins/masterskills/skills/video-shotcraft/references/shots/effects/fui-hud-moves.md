---
name: fui-hud-moves
summary: FUI/HUD targeting reticle: four L corner brackets enter from off-screen, overshoot, and clamp onto a live target with a popping label
use: Callout any moving or active UI element without freezing the frame (replaces hand-drawn arrows and red circles)
duration: 2–3s (demo 90f)
energy: Medium-high (clamp frame acts as the impact beat)
tags: ui-entrance
---

## Intent
This card adapts sci-fi UI (`Jarvis/Territory`) target tracking into a clean neutral motion motif.
Four L-shaped corner brackets rush from off-screen, overshoot slightly, clamp onto the target corners, and pop a text badge.
Use `freeze-annotate` when the video must pause for notes, and use this card to mark items during live motion.

## Style
| Style | Method | Use |
|----|------|------|
| A `reticle-lock-on` | Mirror one pair into four L brackets (`10f out cubic` entry, `2.2×→0.94×→1` clamp). Flash target and pop label (`back`). | Live target callouts synced to heavy audio beats |

## Parameter Table
| Parameter | Typical Value | Tuning Notes |
|------|--------|----------|
| Flight travel | Start `>=1000px` off-screen | Short travel makes brackets appear in place instead of snapping onto target. |
| Clamp overshoot | Shrink to `0.94×`, then rebound to `1` | Without overshoot, brackets lack mechanical bite. |
| Lock flash | White overlay flash `0.55→0.28` + same-frame label pop | Offsetting target highlight and label pop weakens the lock beat. |

## Known Pitfalls
- Parameters come from grayscale placeholder tuning and are not final. Verify them with real assets on first live use.
- Limit this shot to twice per film on two distinct targets. Repeating it looks like a stock military template.
- Sound: place a dry mechanical click (not a game laser or beep, within S1) on the exact clamp frame.

## Reference Code
demos/effects/fui-hud-moves/
(ReticleLockOn.tsx)
