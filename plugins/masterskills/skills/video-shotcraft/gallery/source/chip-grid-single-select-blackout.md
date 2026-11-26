---
name: chip-grid-single-select-blackout
summary: Five option chips enter in a 3+2 grid, flash 1 gray press frame, darken one chip while dimming others, then settle pricing below
use: Single-select, plan picker, or tier choice demos showing clear click-to-checkout cause and effect
duration: ~5.5s (165f@30fps)
energy: Medium-low (one 1-frame press flash peaks the move, calm settle throughout)
---

## Intent
Splitting a click into a `1f` gray flash plus a `5f` ink fill mirrors real `:active → :selected` UI states.
Viewers watch the finger press down and the system confirm instead of watching a generic fade.
Dim other chips to `18%` while **locking their places (`transform: none`)**, because reflowing makes viewers think the page reloaded.

## Core Motion
- Center five chips in a `3+2` grid (`96px` tall, `48px` radius, `22px` gap, `36px` text, widths `346/364/476/236/330`).
  Chips enter at `8f` (`3f` stagger, `16f snappy`) below an eyebrow and `84px` prompt.
- Cursor arcs via `swift` across `26–54f` and clicks at `56f`.
- **1-frame gray press**: render `rgba(120,128,146,.5)` overlay strictly on `FS=56`.
- **Dark invert**: `57→62f linear` (`5f`) switches background to `#0b1020`, flips text white, and widens `✓` from `0`.
- **Press bounce**: `sc = 1 + sin(pr·π)*0.04` over `57→66f` returns smoothly to exact `1`.
- **Dim others**: `57→66f outQuad` lowers unselected chips to `18%` opacity with `transform: none`.
- Add one soft cobalt floor glow under the active chip and deepen its shadow as it rises.
- **Settle**: at `101f` (`~1.5s` post-click), fade others to `0` (`9f`), raise the black chip (`18f`) to `y=330` (`scale 0.88`, centered), and slide the prompt away.
- Price reveal: `$42.00` rises (`108f`) and gets struck (`118f`).
  Next `$34.44` (`180px`) rises per digit (`116f`), `"Save 18% · billed $413.28 yearly"` pops (`128f`), and `134–165f` holds still.

## Parameter Table
| Parameter | Typical Value | Tuning Notes |
|------|--------|----------|
| Grid entry | Start `8f`, `3f` stagger, `16f snappy` each | Finish all five chips within `1s` to save time for the choice beat. |
| Click frame | `FS = 56f` (`~1/3` runtime) | Clicking before `40f` rushes viewers before they read the options. |
| Press flash | Strict `1` frame, `rgba(120,128,146,.5)` | **Keep 1 frame only**: `2+` frames look like a hover state instead of a click press. |
| Dark invert | `57→62f linear` (`5f`) | Linear timing makes state confirm feel sharp instead of soft. |
| Press bounce | `1 + sin(pr·π)·0.04` over `9f` | Keep bounce light at `0.04`. Values around `0.1` feel toy-like. |
| Locked dim | `18%` opacity, `transform: none` | **Core rule**: dimming in place reads as unselected, whereas moving looks deleted. |
| Settle time | `101f` (`~1.5s` post-click), `18f smooth` | Wait at least `1.5s` so viewers register the chosen chip clearly. |
| Top center | Move to `y=330`, `scale→0.88`, recenter X | Center horizontally from fixed widths to stop left drift. Keep `>=0.85` so text stays `>=32px`. |
| Price order | Old price -> strike -> new price -> savings pill (`8–10f` gaps) | Show and strike the old price first so savings read clearly. |

## Known Pitfalls
- Recenter math uses a fixed width table instead of runtime `offsetWidth`. Update that width array whenever editing labels.
- Keep `transform: 'none'` explicitly on unselected chips instead of flex reflow so dimming items never shifts neighbors.
- Replace all placeholder copy (`5` billing labels, `$42.00 → $34.44/mo`, `Save 18%`), testing long names against fixed widths.

## Reference Code
demos/interaction/chip-grid-single-select-blackout/
(ChipGridSingleSelectBlackout.tsx)
