---
name: spotlight-hero-card
summary: In a darkened theater, a spotlight locks one card. The camera pushes obliquely as the card rises for two outline beams, then reseats it.
use: Single-hero product opening. Establishes one core card, item, or module as the primary hero of the opening shot.
duration: 172f (approx. 5.7s: lock at f34, reseat at f142, 30f static hold)
energy: Medium (high-finish shot with deliberate steady pacing)
tags: effects, camera
---

## Intent
Open with one clear message: this card is the product's core unit. A spotlight guides viewer focus, lift conveys weight, outline beams signify inspection, and reseating restores page context.

## Motion Core
- Theater blackout: darken the real capture (Rule Q1) via `multiply` (`approx. 6-14%` luminance, warm black `rgba(14,12,10)` keeping hue). Only the light pool keeps native color. Power on at `f1-6`, dip to `62%`, then stabilize.
- Light pool: multi-stop radial gradient simulating Gaussian falloff plus warm `soft-light`. Pause `2-3f` across `3` waypoints (`EASE.smooth` `in-out`) before locking center, shrinking pool radius with a `6%` lock pulse. Across `f38-58`, blend the round pool into a page-space card mask (`translateZ 1px`, `0.94` warm black). Cut a soft card hole (`sigma 22` + `15%` bleed `sigma 60`). Place the card higher in Z to keep native contrast. Drop `soft-light` on the card, add a hairline rim, and pulse surroundings `+/-1.2%` gently.
- Volumetric beam: place source high right off-frame. Cast a trapezoidal beam (`28px` outer blur, soft `clip-path` core) with deterministic dust motes. Cut beam opacity `45%` after camera push.
- Camera moves from upright overview to a left-dominant oblique close-up. Shift focus slightly left so the card sits right beside 3D copy, then lock.
- Card rises with overshoot, hovers on a sine bob, and reseats with press and one champagne pulse. Cast floating shadows bottom-left opposite the upper-right light.
- Trace an SVG `rounded-rect` outline beam twice around the card. Lap 1 runs fast and bright. Lap 2 runs slower and dimmer (champagne gold, white core).
- Place a matching backdrop patch with champagne border in the vacated slot and brighten briefly to vanish at reseat.
- 3D hover annotation (Rule C3): left of card, draw two white lines (`"Your product, / in motion."`). Size at `34px` page-space (`approx. 100px` zoomed). Grow a champagne marker bar behind the keyword `12f` later (flipping text to ink) over a dark scrim. Render text in a separate camera-synced layer (`camAt`) above lighting overlays so self-lit copy escapes `multiply` dimming. Lower annotation Z (`translateZ 92->4`) during reseat into one unified closing poster.

## Parameters
| Parameter | Typical Value | Tuning Notes |
|---|---|---|
| Hero selection | `cards[3]`, centered at `x=960` | Pick a card that frames well after camera push rather than picking arbitrarily. |
| Camera | Hold `zoom 0.8` (`0-40f`) -> `18f` push (`zoom 2.6`, `rotY 34 deg`, `rotX 8 deg`, `persp 1200`, `-105px X, -10px Y`), lock | Side-horizontal angles read better than steep upward angles (Rule Q6). Omit tail zoom drift. Animate light gently during hold (Rule R1). |
| Blackout | Outside pool `multiply 0.90->0.94` (`approx. 6-10%` luminance) | Below `0.8` reads like a dimmed UI rather than a stage. Above `0.96` erases page context. |
| Spotlight | `3` waypoints (`4->28f`), radius `400->300`, `+6%` lock pulse, warm `soft-light 0.24`, convert to card-shaped mask | Round pools darken card edges and overexpose centers. Switch to a card-shaped mask at lock. Waypoints sell search intent. |
| Light beam | Source `(pool.x+420, -720)`, width `0.6x` pool, `screen 0.34->0.06` gradient | Close sources look like small flashlights. Wide beams merge into the pool. |
| Action arc | Rise `10f` (`bezier(0.2,1.25,0.3,1)` overshoot) -> hover `58f` (`4px` `40f` bob, `z=110px*lift`) -> reseat `18f`, press `0.997` | Total arc (`approx. 108f / 3.6s`) meets Rule R3 (`>=3s`) because initial drafts run too fast. |
| Outline beam | Lap 1 `68->82f` (`strokeWidth 5+2.5`), lap 2 `88->108f` (`3.5+1.75`, `opacity 0.62`), `strokeDasharray "0.16 1"` | Two speeds convey sustained scanning instead of one blink. Grant outline beams only once to the hero (Rule Q4). |
| Dual shadow | Offset bottom-left `-10*lift, 10*lift ... -36*lift 48*lift 90*lift` scaled by height | Static shadows break levitation. Aim shadows opposite the upper-right source. |

## Sound
Pin a low `light-clunk` at power-on (`f2`). Pin `whoosh-big` to card lift (`f56` demo, `f127` template). Pin `sparkle` to outline trace (`f68`) and `transition-snap` to reseat (`f142`). Assign dedicated cues per event per Rules S2 and S4.

## Known Pitfalls
- Group entrances dilute opening focus (Rule Q5). Open with one hero subject and one complete action arc.
- Blurry text in close-ups comes from rasterization resolution rather than depth of field. Apply CSS `zoom` high-resolution rasterization per Rule Q2.
- Repeated per-card glints failed review twice (Rule Q4). Grant light passes strictly to the hero card.
- Place the dark card-mask overlay in page space (`PageCam` between page Z and card Z) so perspective tracks accurately. Keep card `translateZ >= +2px` above the dark layer at reseat to avoid Z-fighting.
- Stop the annotation scrim short of the card left edge so no dark wedge crosses the card surface.
- Render 3D annotations above lighting overlays in a shared camera transform so `multiply` darkness never dims self-lit copy.

## Reference Implementation
`demos/opening/spotlight-hero-card/SpotlightHeroCard.tsx` (derived from `template/src/aifl/live/SceneOpen.tsx` frames `82-220`, updated to dark-theater staging)
