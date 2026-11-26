---
name: magician-card-flourish
summary: A blue starburst flashes for 0.3s on midnight blue. Then a card spins along an arc toward camera and freezes at 86% height.
use: Theatrical single-card, poster, or cover reveal on pure dark fields. Fits hero key visuals or bold product reveals.
duration: 156f total (5.2s: 0.3s flash, 1.6s flight, freeze, sheen, copy reveal, 3.3s hold)
energy: High (single burst that stops completely at the freeze frame)
tags: ui-entrance, effects
---

## Intent
Stage a magician's card flourish. A blue starburst flashes, and a card emerges from deep center space as a small dot. It arcs rapidly toward camera while spinning, then freezes abruptly near full height. Follow three rules. First, flash the starburst before launch for `0.3s`. Second, shape flight as slow-in anticipation, burst acceleration, and a decelerating arc. Third, freeze instantly with zero bounce and exact whole turns so the front face aligns straight.

## Motion Core
- Opening starburst (converged across reviews against reference `IMG_2505`):
  - Diagonal X-shaped needle beams start at `-38 deg` and `52 deg` and rotate `90 deg` during the flash (`easeInOut`). Major axis `840`, minor axis `420` (`2:1` ratio).
  - Beams stay saturated blue (`#3f9bff -> #2277f2`) across full length, reserving white for the inner `5%` core. Each axis stacks wide blur bloom, bright main beam, and overexposed core.
  - Center uses a tiny `26px` bright core, `140px` blue halo, and `10` alternating radial spikes counter-rotating gently. Avoid solid white spheres.
  - Timing: brighten over `2.5f`, peak flicker, then collapse within `9f` (`0.3s`).
- Launch flight: card starts deep at flash center (`cx=700`, `scale approx. 0.11`) with perspective `scale = F/(F+z)` (`z: 14000->0`). Path uses `14%` slow-in covering `6%` travel, steep burst, and `easeOut(cubic)` deceleration. A single sine arch swings upper-right over the copy zone before returning to rest. Blue flight glow smears under motion blur.
- Spin: `13` full rotations around the diagonal card axis. The first `40%` runs near-constant high speed. The final `60%` decays to power `2.4` so spin slows near camera, with whole turns ensuring front alignment.
- Freeze (`f=57`, `TAKEOFF+48`): stop all card motion at `approx. 86%` frame height. A card-shaped blue pulse expands over `22f` as backlight and stage key light ignite. Dim the stage during flash so the starburst acts as sole light source.
- Sheen: `8f` after freeze, one diagonal `sheen` band crosses left to right (`screen` blend, clipped to rounded corners).
- Card face: deep navy `video-shotcraft` `"Launch Film"` ticket. Show brand header (`mark` + lowercase name) and central mark on crosshairs (clear of inner gaps). Add `58px` title (`approx. 100px` zoomed) and mono stub. Holographic foil shifts hue during spin until landing. Card back also centers the mark.
- Right-side copy post-freeze: `NOW SHOWING` kicker tightens tracking (`63f`). Two-line `132px` headline `"Craft / the shot."` rises (`67/74f`). Subtitle `"Cinematic product videos, crafted by your agent."` enters word by word (`86f`).
- Size the card at frozen scale (`x1.72`) and rasterize via CSS `zoom` so shrinking keeps frozen text sharp (Rule Q2).

## Parameters
| Parameter | Typical Value | Tuning Notes |
|---|---|---|
| Flash duration | `9f` (`0.3s`, compressed from `1.5s->0.8s->0.5s` per review) | Light serves only as the cue. Over `15f` steals focus from the card. |
| Starburst spin | `90 deg` continuous rotation during flash (static tilt failed review) | Rotation must read per frame. Over `120 deg` looks like a propeller. |
| Beam color | Pure saturated blue across full beam | Long white cores or cyan-gray tints failed color review. |
| Flash center | Tiny core + halo + radial spikes | Never render a solid white ball at center. Keep optical glow only. |
| Launch curve | `14%` slow-in -> burst -> decelerating arc | Linear or pure `easeOut` removes launch anticipation. |
| Spin decay | Power `2.4` deceleration over final `60%` | Constant spin failed review. Whole turns lock front alignment. |
| Frozen height | `86%` frame height (leaves right side for copy) | `1.0x` failed as too tight. Centered solo cards may scale to `94%`. |
| Hard freeze | Instant stop with zero rebound | Instant stillness sells magic. Rebound reads like a physical toy. |

## Known Pitfalls
- Demo tuning used grayscale placeholder assets. Verify parameters with real assets on first production use.
- Quality precedent: geometric blocks looked cheap until replaced with optical glow matched to user reference images. Request reference images early when visual quality targets are subtle.
- Never place thin needle beams inside `CameraMotionBlur`, which splits rotation into striped artifacts. Render the flash layer outside motion blur.
- Size the starburst SVG `viewBox` larger than beam length plus rotation sweep radius so tips never clip flat.
- Separate from `card-flip-reveal` and `deck-deal-flyin`: those cards coordinate multi-card rhythm, whereas this card conjures one hero item.

## Reference Implementation
`demos/opening/magician-card-flourish/MagicianCardFlourish.tsx`
Source reference: custom user specification converged over multiple iterations.
