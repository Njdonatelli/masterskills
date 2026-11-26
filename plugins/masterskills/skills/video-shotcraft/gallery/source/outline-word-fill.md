---
name: outline-word-fill
summary: An outlined word (thin warm-gray stroke, weight 500) shrinks rapidly from 3.2x scale. A large dashed circle shrinks from 2.8x while spinning slowly, and side dashed lines extend inward. After brief stroke brightening, solid hot-white text cuts on in 1 frame with a brief flash glow.
use: Heavy single-word benefit or slogan beats, rhythmic anchor shots, or emphasis frames in dark-theme brand videos.
duration: About 3.0s (90f@30fps, short beat + 36f hold)
energy: High (3.2x shrink plus instant light snap creates tight high impact)
---

## Intent
To hit like a nail, a word needs **two landings** instead of a slow fade. Giant hollow letters shrink abruptly into position (size lock), then strokes flip to solid white in one frame (material lock). During the `1.5s` gap, the shrinking dashed ring and side horizontal lines act as targeting crosshairs. The flash then confirms arrival. The fill **must switch instantaneously**, because a slow wipe turns a decisive hit into soft ornament.

## Motion Core
- (Demo uses 1920×1080 native coordinates and frame numbers with the `ember` warm-black and orange look.)
- Rapid outline shrink: `scale = mix(3.2, 1, ramp(f, 2, 11, EASE.snappy))` with opacity rising across `2–8f`. **The 11f window** hits with impact. Add velocity-scaled defocus during scaling (`0` at rest).
- Dual-layer text: stack `outline` (`color:transparent`, `-webkit-text-stroke:2px` warm gray) and `solid` (hot white `#fff5ee`, `opacity 0`). Set `220px` / **weight 500** Helvetica Neue. Medium weight avoids ballooned hollow gaps from weight `800`.
- Dashed outer ring (`r=410`, `dasharray 22 18`), inner `72`-tick ring (long ticks every `30°`), and `4` ticks: fade `8–18f`. They shrink `2.8→1` across `8–52f` (`EASE.out`, **44f, slowest curve**). Main ring spins `0.22°/f` and stops at flash while inner ring keeps creeping.
- Side dashed lines (`dasharray 14 12`): extend inward across `28–46f` from frame edges to `28px` outside the circle, tipped with target dots. Above lines, `34px` monospace labels (`BEFORE 1 week` / `AFTER 4 hrs`) show before-and-after speed.
- Stroke pre-heat: across `44–53f`, warm gray shifts toward bright orange-white. Faint outer glow prepares the hard cut.
- **Instant fill:** on frame `54`, `lit = frame >= 54 ? 1 : 0` swaps `solid` and `outline` opacity in 1 frame with zero transition frames. Ring and side lines lock orange while the right readout turns orange on the same frame.
- Brief flash glow: `flash = lit · (1 − ramp(f, 54, 8))` drives `14px` white and `60px` orange `text-shadow` layers. Glow decays in `8f` to a faint rim. One shockwave ring expands `160px` from the circle over `14f` and vanishes. Stage light pulses once in sync.
- Settling: across `56–70f`, inner eyebrow (logo and wordmark) and `40px` subline (`"One prompt to a finished promo."`) rise inside the ring. Hold `70–90f` under `1→1.015` slow zoom.

## Parameters
| Parameter | Typical Value | Behavior |
|-----------|---------------|----------|
| Shrink | `scale 3.2 → 1`, `11f`, `snappy` | `3.2x` feels like stepping back from camera. Below `2x` feels ordinary. Above `20f` loses impact like a slow zoom. |
| Font size & weight | `220px` / **500**, ~1/3 frame width | Weight `700+` leaves huge voids inside thin strokes like balloon type. `500` balances line and fill. |
| Stroke | `2px` warm gray (`138,118,104`), warms before cut | Thin stroke signals technical drafting. Above `4px` looks cartoonish. Removing pre-heat makes the hard cut feel arbitrary. |
| Dashed circle | `r=410`, `dash 22 18`, `scale 2.8→1` (`44f`), `0.22°/f` spin, locks at cut | Slow `44f` shrink contrasts with fast `11f` text hit. Shrinking to `20f` merges both moves. |
| Side dashed lines | `dash 14 12`, extend inward `28–46f` to `28px` outside ring | Stop outside the ring without piercing it. Crossing full width turns lines into a crosshair over text. |
| Instant fill | Frame `54` hard cut (frame check, not normalized time) | **Core goal of this card.** Any slow wipe (`>3f`) turns the punch into soft ornament. |
| Flash glow | `14px` white + `60px` orange, `8f` decay, `14f` shockwave ring | Brief decay resembles a spark. Persistent glow resembles cheap neon text. |
| Duration | `90f` (`3.0s`): `36f` hold after flash | Holds shorter than `20f` cut before viewers read subline and metrics. |

## Known Pitfalls
- The demo uses grayscale and placeholder assets. These parameters are initial values, not final production settings. Verify them with real assets before first production use.
- **Fit one short word only (demo `"Faster"`, 6 letters).** Font size `220` and ring radius `410` use fixed coordinates. Longer words pierce the ring and hit side lines unless you adjust `SIZE`, `R`, and endpoints together.
- `-webkit-text-stroke` requires Chromium or WebKit. Firefox renders outlines invisible until the flash frame. Remotion renders in Chromium.
- Trigger the instant fill by **frame number** (`frame >= POP`). Early drafts used normalized time `seg(0.742, 0.762)`, stretching into a multi-frame fade when clip length grows. Move `POP` directly when changing timing.
- Dark grounds only: warm black, fine strokes, and bloom define the effect. Outlines disappear on light backgrounds and need full redesign.
- Sound dependent: place one sharp heavy hit (metal, switch, or sub-impact) on the flash frame (`sound-design.md`). Do not pair beside `word-relay-geometry` in one video, because this card extends part 1 of that card.

## Reference Source
demos/typography/outline-word-fill/
(OutlineWordFill.tsx)
