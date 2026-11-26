---
name: neon-triple-marquee
summary: Three rows of outlined neon words scroll in opposite directions across a brick wall, illuminating in 1/3 phase rotation.
use: Outro keyword recap chanting a three-word tagline or theme. Fits music-driven segments without narration.
duration: 4-5s (demo 150f: 18f sequential ignition + loop + 18f sequential shutoff + 8f off-state hold)
energy: Medium-high (constant motion with rotating row pulses and zero abrupt impacts)
tags: typography
---

## Intent
One marquee row reads as web decoration. Three stacked rows moving in opposite directions with alternating illumination create a visual chant. Enforce brightness alternation so one row blazes in full neon while the other two drop to dim glass outlines. Opposite scroll directions enclose attention so the three terms feel continuous.

## Motion Core
- Continuous wrap: place copies at fixed `unitW` intervals. Offset by `(frame*speed) % unitW` using linear motion (permitted for marquees).
- Three-layer hollow tube type (`-webkit-text-stroke`, `color: transparent`): `0.3` dim glass holds structure. Active colored tubes raise stroke `6->10px` with three `drop-shadow` layers (`9/36/90px`) and `2->3.8px` white core. Drive `screen`-blended brick light spill behind each active row so bricks illuminate physically.
- Phase rotation: `42f` cycle giving each row a `14f` slot over `16f` (`2f` handoff overlap prevents black gaps). Slots flicker `2f` (`0.6->0.25->full`), ramp `3f`, hold peak, and decay `5f` (`ease-in`). One row stays bright while two stay dim.
- Camera angle: place the wall in `perspective 1700` tilted `rotateY -17 deg -> -9 deg` with gradual `scale 1->1.05`. Add a wet floor reflection of the bottom row (`3px` blur, fade mask) and matching ground light pools.
- Palette: ice cyan `#38d9ff`, magenta `#ff3d9a`, and sodium amber `#ffae34` on blue-black brick `#0a0b14`. Middle row reverses direction and moves slightly faster (`9/11/9 px/f`).
- Power sequence: rows ignite sequentially at `0/5/10f` via deterministic flicker. At `124f`, rows flicker twice and extinguish top-to-bottom (`6f` stagger). Dim glass outlines remain instead of pitch black.
- Font: `Avenir Next Condensed Heavy` `286px` (fallback `DIN Condensed`, `Impact`). Measure spacing on canvas and separate words with matching hollow diamonds.

## Parameters
| Parameter | Typical Value | Tuning Notes |
|---|---|---|
| Font size / leading | `286px` condensed, `290px` row pitch filling wall | Row gaps above `80px` read like three separate banners instead of one word wall. |
| Scroll speed | `9/11/9 px/f`, middle row reversed | Condensed glyphs sit tightly, so keep below wide-font speed. Over `20` blurs copy. Uniform speed flattens depth. |
| Pulse cycle | `42f` period, `14f` slot + `2f` overlap | Under `30f` looks erratic. Over `70f` breaks rhythm. Zero overlap creates dark gaps every `14f`. |
| Brightness range | Dim glass `0.3`, active stroke `6->10px` + 3-layer glow | Dim state below `0.2` hides unlit rows and breaks three-row structure. |
| Glow stack | Three `drop-shadow` layers (`9/36/90px`) + `0.55` wall spill | Single glow layers under `20px` read like outlined text instead of neon. Omit spill and copy floats off brick. |
| Wall tilt | `rotateY -17 deg -> -9 deg`, `perspective 1700` | Over `25 deg` compresses far words past legibility. `0 deg` flattens depth. |
| Power on/off | Entry: `5f` staggered ignition. Exit: `6f` staggered shutoff from `124f` | Hard cuts look unfinished. Simultaneous fades lose power-down ceremony. |

## Known Pitfalls
- Demo tuning used grayscale placeholder assets. Verify parameters with real assets on first production use.
- Separate from `page-waterfall-wall`: that card scrolls page captures vertically to prove content volume. This outro card scrolls keywords horizontally to reinforce themes.
- Separate from `outro-group-photo-launch`: use group photo for peak finales. Use this card as a pre-finale recap or lighter outro. Chain via fade instead of stacking.
- Allocate at least `ceil(1920/unitW)+3` copies per row. Short phrases (`<=4` chars) yield small `unitW` values that leave right-edge gaps during wrap if copies are sparse.
- When unifying rows onto one brand color, keep strong contrast between `0.3` dim glass and three-layer active glow.
- Angled `3D` `drop-shadow` stacks carry heavy render cost (`approx. 7s` per `150f` at `1080p` in demo). Render floor reflection tubes without glow to speed rendering.

## Reference Implementation
`demos/outro/neon-triple-marquee/NeonTripleMarquee.tsx`
Source reference: `clickup-30` (`61-64.5s`)
