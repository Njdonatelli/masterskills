---
name: carousel-3d
summary: Eight cards form a 3D ring rotating one turn (steady base plus stepped 45° stops). Cards orbit around Y with matching dual faces and backface-visibility:hidden. Every card stays upright under a fixed camera.
use: Looping showcases for portfolios, template libraries, or integration catalogs, and exact loop background beds or hero shots.
duration: About 5.6s (168f@30fps)
energy: Medium (endless steady loop punctuated every 45° by a stop beat)
---

## Intent
Horizontal sliders always expose a start and end. A 3D ring loops endlessly so viewers never see an endpoint. This card solves the hardest failure mode of ring carousels: mirrored card backs. Mount identical forward-facing textures on front and back. Every card then stays upright from both inside and outside the ring.

## Motion Core
- (Demo: acid-lime graphite dark gallery for `video-shotcraft` recipes, `340×460` cards, `700px` radius, 1920×1080 native coordinates.)
- Single-line ring layout: `transform: rotateY(i*360/N) translateZ(RADIUS)`. Rotating azimuth first and pushing along local Z faces every card outward. The active front card pushes forward `44px` along its normal (translation only) to signal selection.
- Spin the ring on the parent (`ring.transform = rotateY(-spin)`) while card transforms stay purely positional. **Never rotate cards around X or Z**, guaranteeing upright cards.
- Hybrid spin curve: `turn = 0.5·f/168 + 0.5·stepPart(f)`, where `stepPart` runs 21f/beat (`8f` dock + `13f` `smooth` step). Linear spin drives continuous motion, while steps dock every 45°. Over `8 × 21f = 168f`, `turn` hits `1` for an exact loop.
- Dual-sided identical faces: place identical content on `front` and `back`, rotate `back` by `rotateY(180deg)`, and set `backface-visibility:hidden`. Both outside and inside viewers see upright text instead of mirrored glyphs.
- Front highlight: `hl = smooth(1 - |azimuth|/26°)` drives neon border, graphite-to-lime tint, and `44px` push. Clipped caption rows (monospace index + 72px title) step upward in sync and freeze during dock holds.
- Fixed camera with zero movement: set `perspective: 2200px` and ring `translateZ(-RADIUS) rotateX(-9deg)`. Front cards sit at `z=0` for sharp native text rasterization. Motion stays in the gallery rather than flying the camera.
- Floor plane: lay a `2.7x` reflective disc and 96-tick compass ring flat below (`rotateX(90deg)`). Add a `scaleY(-1)` reflection ring. Place `8%` opacity and mask on leaf elements rather than `preserve-3d` parents (which flatten 3D context).
- Depth haze: tint cards toward background color by `(1-cos θ)/2` up to `70%` at the rear. Front and back layers separate instantly.

## Parameters
| Parameter | Typical Value | Behavior |
|-----------|---------------|----------|
| Card count | `N=8` (45° azimuth steps) | 8 cards at 700px radius never touch edges. Above 12 overlaps adjacent frames unless you increase `RADIUS`. |
| Ring radius | `RADIUS=700px` (`340×460` card) | `radius/cardWidth ≈ 2` balances spacing. Below `1.5x`, rear cards peek awkwardly through front gaps. |
| Spin mix | 50% linear + 50% stepped (21f/step, 8f dock) | Above 70% stepped stalls at stops. Below 30% flattens beats back into constant spin. |
| Turns | `1` full turn (`8` steps) | Both turns and step counts must stay integers so frame 168 aligns with frame 0. |
| Perspective | `perspective: 2200px` | Gentle perspective for 700px radius. Below `1200` distorts near cards like a fisheye lens. |
| Camera pitch | `rotateX(-9deg)` | Subtle downward tilt exposes floor disc and tick ring. Beyond `-20°` squashes the ring flat. |
| Highlight arc | `±26°` azimuth | Wider arcs half-light neighbors and blur focus. Narrower arcs leave the ring dim between stops. |
| Reflection | `8%` opacity, fading from `62%` | Above `15%` makes reflected text readable and clashes with captions below. |

## Known Pitfalls
- Infinite loops have **no opening or climax**. Stepped docking supplies rhythm, making this best suited for background beds, loop assets, or foreground title overlays.
- Update every card transform per frame (`rotateY(i*45) translateZ(RADIUS + 44·hl)`). Keep rotation fixed and vary normal push only so cards never rotate individually.
- Include both standard and `-webkit-backface-visibility:hidden` (present in code). Omitting the vendor prefix shows front and back together in WebKit.
- Demo cards use placeholder recipe faces (monospace code, art, numeral, title). When swapping real screenshots, **mount identical images on `front` and `back`** to keep orientation intact.
- Because rear cards always show readable front-facing backs, you cannot flip cards to reveal hidden backsides without dropping `backface-hidden`.
- Dark background, graphite cards, and depth haze work as one system. Light themes require mixing haze toward the light background color and dropping reflection opacity to ~`5%`.
- Captions index from the stepped layer rather than real azimuth angle. Linear spin drifts the front card ~`8.6°` left during docks, staying inside `±26°`. Verify highlight range if changing spin ratios.

## Reference Source
demos/ui-entrance/carousel-3d/
(Carousel3D.tsx)
