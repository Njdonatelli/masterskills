---
name: outline-word-fill
summary: An outlined word (thin warm-gray stroke, weight 500) shrinks rapidly from 3.2x scale. A large dashed circle shrinks from 2.8x while spinning slowly, and side dashed lines extend inward. After brief stroke brightening, solid hot-white text cuts on in 1 frame with a brief flash glow.
use: Heavy single-word benefit or slogan beats, rhythmic anchor shots, or emphasis frames in dark-theme brand videos.
duration: About 3.0s (90f@30fps, short beat + 36f hold)
energy: High (3.2x shrink plus instantaneous illumination creates tight high impact)
---

## Intent
To hit like a nail, a word needs **two landings** instead of a slow fade: giant hollow letters shrink abruptly into position (size lock), then the stroke flips to solid white in a single frame (material lock). During the 1.5s gap, the shrinking dashed ring and inward horizontal lines act like targeting crosshairs so illumination reads as confirmation. The fill **must switch instantaneously**, because a slow wipe turns a decisive beat into a soft ornament.

## Motion Core
- (Demo uses 1920×1080 native coordinates and frame numbers with the `ember` warm-black and orange look.)
- Rapid outline shrink: `scale = mix(3.2, 1, ramp(f, 2, 11, EASE.snappy))` with opacity rising across 2–8f. **The 11f window** acts like an impact hit. Add velocity-scaled defocus during scaling that returns to 0 at rest.
- Dual-layer text: stack `outline` (`color:transparent` and `-webkit-text-stroke:2px` warm gray) and `solid` (hot white `#fff5ee`, initial `opacity 0`) at 220px / **weight 500** Helvetica Neue. Medium weight avoids the ballooned hollow shapes caused by weight 800.
- Dashed outer ring (`r=410`, `dasharray 22 18`), inner 72-tick ring (longer ticks every 30°, slow reverse spin), and 4 registration ticks: opacity rises 8–18f while `scale 2.8 → 1` eases slowly across 8–52f (`EASE.out`, **44f, slowest curve in the shot**). The main ring spins `0.22°/f` and locks on the flash frame while the inner ring keeps creeping so the hold stays alive.
- Horizontal side dashed lines (`dasharray 14 12`): extend inward across 28–46f from frame edges to `28px` outside the circle, tipped with target dots. Above the lines, 34px monospace labels (`BEFORE 1 week` / `AFTER 4 hrs`) frame speed as a before-and-after comparison.
- Stroke pre-heat: across 44–53f, warm gray shifts toward bright orange-white with faint outer glow to prepare the hard cut.
- **Instant fill:** On frame 54, `lit = frame >= 54 ? 1 : 0` swaps `solid` and `outline` opacity in 1 frame with zero intermediate frames. On the same frame, ring and side lines lock to orange and the right readout turns orange.
- Brief flash glow: `flash = lit · (1 − ramp(f, 54, 8))` drives two `text-shadow` layers (14px white and 60px orange) that decay in 8f to a faint orange rim. One shockwave ring expands 160px from the circle over 14f and vanishes. The main stage light pulses once in sync.
- Settling: across 56–70f, an inner eyebrow (small `video-shotcraft` logo and lowercase monospace wordmark) and 40px subline (`"One prompt to a finished promo."`) rise inside the ring, then hold 70–90f under slow `1→1.015` zoom.

## Parameters
| Parameter | Typical Value | Behavior |
|-----------|---------------|----------|
| Shrink | `scale 3.2 → 1`, 11f, `snappy` | `3.2x` feels like stepping back from the camera. Below `2x` feels ordinary. Above `20f` loses impact like a slow zoom. |
| Font size and weight | 220px / **500**, ~1/3 frame width | Weight `700+` leaves too much dark void inside thin strokes like balloon type. `500` balances line and fill. |
| Stroke | 2px warm gray (`138,118,104`), warms before cut | Thin stroke signals technical drafting. Above `4px` looks cartoonish. Removing pre-heat makes the hard cut feel arbitrary. |
| Dashed circle | `r=410`, `dash 22 18`, scale `2.8→1` (44f), `0.22°/f` spin, locks at cut | Slow 44f shrink contrasts with the fast 11f text hit. Shrinking the window to 20f merges both moves. |
| Side dashed lines | `dash 14 12`, extend inward 28–46f to 28px outside ring | Stop outside the ring without piercing it. Crossing full width turns it into a crosshair over text. |
| Instant fill | Frame 54 hard cut (frame check, not normalized time) | **Core purpose of this card.** Any slow wipe (>3f) ruins the decisive snap. |
| Flash glow | 14px white + 60px orange, 8f decay; 14f shockwave ring | Brief decay reads as ignition. Persistent glow looks like cheap neon text. |
| Duration | 90f (3.0s): 36f hold after illumination | Holds shorter than 20f cut away before viewers read the subline and metrics. |

## Known Pitfalls
- The demo uses grayscale and placeholder assets. These parameters are initial values, not final production settings. Verify them with real assets before first production use.
- **Fits one short word only (demo `"Faster"`, 6 letters).** Font size 220 and ring radius 410 are fixed coordinates. Longer words pierce the ring and collide with horizontal line endpoints. Adjust `SIZE`, `R`, and endpoint offsets together for two words or 4 Chinese characters.
- `-webkit-text-stroke` requires Chromium or WebKit. In Firefox, the outline layer renders transparent until the flash frame appears. Remotion renders in Chromium cleanly.
- Drive the instant fill by **frame number** (`frame >= POP`). Earlier drafts used normalized time `seg(0.742, 0.762)`, which stretches into a multi-frame crossfade when clip length increases. Move `POP` directly when changing timing.
- Dark backgrounds only: warm black, fine strokes, and bloom define the effect. Outlines nearly vanish on light backgrounds and require full redesign.
- Sound dependent: place one sharp heavy hit (metal, switch, or sub-impact) exactly on the flash frame (`sound-design.md`). Do not place beside `word-relay-geometry` in one video, because this card extends part 1 of that card.

## Reference Source
demos/typography/outline-word-fill/
(OutlineWordFill.tsx)
