---
name: scanline-annotate-focus
summary: A constant-speed scanline sweeps an existing page, clamping corner brackets and typing mono readout tags as a top counter ticks 00/06→06/06
use: AI page-read or brand-audit shots, design-system breakdowns, and product self-scan sequences
duration: ~5s (150f@30fps)
energy: Medium (steady mechanical pacing driven by the linear scanline and tagged beats)
---

## Intent
Turn abstract page reading into a clear visual chain: the scanline crosses a block, brackets clamp it, and a tag labels it.
Viewers watch a machine read the page.
Move the scanline at constant speed and fire every tag **strictly after** the beam crosses that block's bottom edge.

## Core Motion
- Separate colors strictly: **brand color** (`#C4552D` terracotta) stays inside page UI, while **machine color** (`#2B4FD8` cobalt) marks scans and tags.
- The demo page (`video-shotcraft` site with ShotcraftMark, H1, cover, CTA, palette) sits in a `1560×840` window, creeping `1.000→1.035` closer.
- Across `6→80f`, the scanline sweeps `y -20→860` at **strict constant speed** (`3px` core, `140px` wash, `18px` dots, `Y 0412` cursor).
- Compute triggers from bottom edges (`ft = frameAtY(y + h)`, `4f` min gap). Demo hits `LOGO 19f`, `NAV 23f`, `H1 48f`, `CTA 68f`, `HERO 72f`, and `PALETTE 77f`.
- Brackets (`3.5px` round strokes) clamp from `76px` outside via `spring(damping 15, stiffness 210)` and trim arms `40→26px` `3f` later.
  A cobalt focus flash (`0.075` fill + `2px` inner stroke) spans `ft+3→+18`.
- Tags start at `ft+5` (`50px` cobalt pill, `32px` mono at `~2.2` chars/frame, width growing with text, `8px→0` rise).
- Top bar updates `SIGNALS 0n / 06` live, switches to `BRAND READ` `8f` after the final hit, and holds `~60f`.

## Parameter Table
| Parameter | Typical Value | Tuning Notes |
|------|--------|----------|
| Scanline sweep | `74f` constant speed across `y -20→860` | **Zero easing**: easing feels hand-dragged, and sweeps under `60f` crowd tags. |
| Trigger formula | `ft = SCAN0 + (y+h−Y0)/(Y1−Y0)·(SCAN1−SCAN0)` | Edit only `SCAN0/SCAN1/Y0/Y1` to re-time the sweep while keeping triggers synced. |
| Minimum gap | `prev + 4f` | Clamping separates same-row blocks (`LOGO` and `NAV`) into readable beats. |
| Bracket clamp | `76px` outer start -> `0`, `spring damping 15` | Use fixed pixel offset instead of scaling so all targets clamp equal travel. |
| Bracket size | Arms `40→26px`, stroke `3.5px` | Arms longer than `1/3` of the short side look like full boxes instead of reticles. |
| Focus flash | `0.075` peak fill | Values past `0.12` on bright backgrounds read as gray highlight boxes. |
| Tag typing | `ft+5` start, `~2.2` chars/frame, `32px` mono | Delay `5f` so brackets land before naming. Grow pill width with text. |
| Live counter | Count `fired` at runtime, `30px` mono | Never hardcode counter numbers so `bbox` edits stay exact. |

## Known Pitfalls
- Re-measure every target `x/y/w/h` manually (leave `12–16px` padding) when swapping page layouts so triggers match boundaries.
- Choose from four tag spots (`right / above / below / belowRight`) via `CHAR_W = 0.6em` to prevent clipping.
- Use deep saturated machine colors on bright pages because pale glowing beams wash out.
- Never mix this card (`scanline-annotate-focus`, reads an existing page) with `scanline-assemble-flyin` (builds a page from empty wireframe).

## Reference Code
demos/effects/scanline-annotate-focus/
(ScanlineAnnotateFocus.tsx)
