---
name: autolayout-gap-dial
summary: A live gap dial pushes a row of link blocks apart as badge digits tick in sync, then an underdamped spring rebounds into rest
use: Design-tool or low-code demos showing live numeric layout control wrapped in editor chrome
duration: ~5s (150f: box entry + 10f dip + 34f expand + 20f hold + spring rebound + rest hold)
energy: Medium (precise tool feel locked to synced digits and block spacing)
---

## Intent
Design tools promise live layout updates, yet promos often jump straight from clicking a panel to the finished screen.
This shot keeps cause and effect intact: badge digits tick step-by-step while blocks shift on the **exact same frame**.
Bounding frames, `8` handles, and guides borrow editor UI language, while an underdamped spring rebounds tighter than start.
Use `type-and-filter` when typed search narrows lists, and use this card when numeric input drives layout spacing.

## Core Motion
- **One `gap` value drives everything**: block positions, gap lines, badges, top readout, and ruler dial compute from one variable per frame.
- Value curve: dip `12→6` (`10f swift`), expand `6→104` (`34f swift` in-out), and hold `20f`.
  Return via `spring(damping 9, stiffness 80, mass 1.1)` (`×0.45` squeeze to `~7`, clamped `>=0`).
- Top readout (`196px` tabular digits + `px` + `760px` sliding ruler under a gold needle) turns gold with `~6f` trail while moving.
  Digits step by `2` with `1+0.06·|sin|` speed-gated scale ticks.
- Outer link blocks get stronger horizontal blur (`blockSpeed = (i−2)·dgap/dt`), dropping to zero at rest.
- Bounding outline springs inward from `26px` out as `8` handles pop (`1.2f` stagger) with total size and dashed guide lines.
- Dark `graphite` demo colors only the active digit gold while the camera creeps `2.5%` closer.

## Parameter Table
| Parameter | Typical Value | Tuning Notes |
|------|--------|----------|
| Gap range | `12→104px` (enlarged from `20→24` source) | Small shifts barely show at video speed. Multiply range `4–5×` so viewers see the move. |
| Recoil dip | `12→6` over `10f swift` | Recoiling before pushing builds force. Dips past `30%` read as jitter. |
| Expand time | `34f swift` | Faster moves look twitchy, while past `60f` breaks the link between ticks and spacing. |
| Peak hold | `20f` | Holds below `12f` hide the widest gap layout. |
| Return spring | `damping 9`, overshoot `×0.45` down to `~7px` | Underdamped overshoot adds tactile release feel. Values `>=13` stop flat. |
| Digit step | Step by `2`, `0.06 × speedGate` scale pulse | Single-unit ticks blur like millisecond timers. Stepping by `2` mimics notched dials. |
| Motion blur | Horizontal `stdDeviation = min(9, \|blockSpeed\|×0.5)` | Enable only while blocks move so text stays sharp during holds. |
| Guide math | `58px` guide ticks, `+74px` measure line, centered badge | Compute guides live from `gap` so no line lags by even `1` frame. |
| Block widths | Mixed widths (`252/206/278/268/220`, height `120`) | Equal widths look like diagrams. Mixed widths feel like real nav links. |

## Known Pitfalls
- Parameters come from grayscale placeholder tuning and are not final. Verify them with real assets on first live use.
- Compute badge digits and block coordinates from one shared `gap` source on the exact same frame (`1f` lag breaks trust).
- Remove the huge top readout and ruler dial if your live shot already displays a real inspector input box.
- Reuse this pattern for one metric per shot (`radius`, `padding`, or `rotate`). Changing two at once confuses viewers.
- Reserve bounding outlines and handles for design-tool audiences who recognize Figma or Framer editor chrome.
- Sound: play a light dial click at each stepped number tick and a soft pop when the spring settles.

## Reference Code
demos/interaction/autolayout-gap-dial/
(AutolayoutGapDial.tsx)
Source clip: framer-ai 4.5–5.5s
