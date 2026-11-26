---
name: bottom-push-stack-wipe
summary: Each chapter enters upward from the bottom edge with a saturated backdrop color, pushing the previous chapter off-screen rigidly.
use: Structural chapter transitions across multi-feature product films, assigning one distinct backdrop color per chapter for rhythmic pacing.
duration: Demo executes 3 pushes across 170f (approx. 5.7s: 26f push + ~1.2s hold)
energy: Medium
---

## Intent
In `wipe-transitions`, a boundary crosses static pages. In `page-turn-transitions`, the old page splits open. Here, the incoming chapter pushes the outgoing chapter upward like stacked cards. Bond backdrop color, UI window, and accent stripes into one rigid unit so each push replaces the entire world. A heavy `ease-out` curve and top seam shadow create physical contact weight like the `slack` promo.

## Motion Core
- Place each chapter on a fullscreen layer moving `translateY` from `+1080` to `0` while pushing the old layer to `-1080`. Drive both layers from one shared displacement so edges never separate or overlap.
- Use heavy `ease-out` `cubic-bezier(0.12, 0.9, 0.2, 1)` over `26f` (reaching `95%` near `12f`). Compute chapter `i` offset as `y = (1 - inProgress)*H - nextProgress*H` and add vertical velocity blur across moving layers.
- Add a `56px` gradient seam shadow along the incoming top edge (`0.42` dark chapter hue fading over outgoing UI). Add a `2px` lit rim that clears at landing.
- Demo uses Swiss-poster layout for `video-shotcraft` (`1` feature per chapter). Chapter `0` starts near-black. Cobalt `#2d4cff`, vermilion `#ff4d1f`, and lime `#cdf23a` follow (`120 deg` hue steps). Left columns hold a kicker, `116px` two-line title, and `40px` copy. Right columns show large UI cards (`agent chat`, `beat-synced timeline`, `delivery pipeline`).
- Delay inner animations until `12f` after push start (`95%` settled). Raise titles from a baseline clip and play UI actions during the hold.
- Space pushes every `approx. 44f` (`22/66/110f` in demo), unmount exited layers promptly, and close with `28f` gentle `1.5%` advance.

## Parameters
| Parameter | Typical Value | Tuning Notes |
|---|---|---|
| Push duration | `26f`, heavy `ease-out` | Under `20f` looks like a jump cut. Linear curves look like blinds without landing weight. |
| Chapter hold | `approx. 18f` static + push tail (`approx. 44f` total) | Holds under `25f` push chapters off-screen before viewers read inner UI motion. |
| Seam shadow | `56px` top edge (`0.42` dark tint) + `2px` top rim | Removing shadow flattens contact. Over `80px` looks like an accidental black border. |
| Backdrops | One saturated hue per chapter spaced wide across color wheel | Similar hues read as slight color shifts instead of new chapters. Keep grayscale for chapter `0`. |
| Anchored UI | Place cards and stripes strictly in chapter coordinates | Viewport-relative elements drift independently and break rigid stack motion. |
| Push count | `2-4` chapters | Single pushes fail to build rhythm. Over `4` chapters fatigue viewers on repeating color walls. |

## Known Pitfalls
- Demo tuning used grayscale placeholder assets. Verify parameters with real assets on first production use.
- Separate from `wipe-transitions`: use geometric wipes on neutral single seams. Use this card as a rhythmic structural spine across consecutive chapters.
- Separate from `shot-transitions`: this card holds medium energy and fixed upward direction. Hand off major energy jumps (such as entering the outro) to flash cuts.
- Keep push direction strictly upward across the film. Changing direction mid-film breaks structural cadence.
- Avoid starting inner card animations during the `26f` fullscreen push. Wait until `95%` landing so two layers never compete for focus.
- Use high-saturation brand hues in production. Low saturation weakens figure-ground unity and disconnects cards from the backdrop.

## Reference Implementation
`demos/transition/bottom-push-stack-wipe/BottomPushStackWipe.tsx`
Source reference: `slack-promo` (`22-27s`)
