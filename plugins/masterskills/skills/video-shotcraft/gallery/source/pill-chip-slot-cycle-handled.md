---
name: pill-chip-slot-cycle-handled
summary: On a white background, words inside a dark pill roll vertically in `"Your chip Handled"`. Pill width interpolates across pre-measured text widths so flanking words glide apart as ghost items appear at 13% opacity.
use: "\"We handle ___ for you\" claims, single-line SaaS feature summaries, or light-background hero beats."
duration: About 5.0s (150f@30fps, static hold, 3 switches at 0.25/0.47/0.69, closing hold)
energy: Medium (three steady beats with continuous width change)
---

## Intent
Slot cycling follows two methods. You can freeze the sentence behind a fixed wheel. Alternatively, let the sentence **adapt** as the pill widens and pushes flanking words. This card uses the adaptive method. Computing widths precisely rewards you with responsive typography. `"Your"` and `"Handled"` shift smoothly and give the pill physical weight. Dim gray ghost items above and below also signal a scrollable list so viewers expect more items.

## Motion Core
- Width pre-measurement: during `setup`, measure `offsetWidth` of each word via hidden `<span>` elements. Add `74px` padding and store in `widths[]` (include fallback `o.w.length·13` if unmounted).
- Accumulate position `pos` across `3` windows at switch points `[0.25, 0.47, 0.69]`, each `0.12` wide (≈`18f`) with `E.inOutCubic`. **Ease both ends** to match a mechanical wheel start and stop.
- Shift inner column `colIn` vertically by `-pos·48`px (line height `48` matches pill height). Interpolate pill width via `lerp(frac, widths[ci], widths[ci+1])` **per frame** so width adjusts continuously while `flex:none` side text shifts directly in flex layout.
- Place ghost items outside the pill inside `chipWrap` at top `−38px` and bottom `58px`. Pull neighbor text around `near = round(pos)` and offset by `(pos-near)·48·0.5` (**half-speed parallax**, half inner speed, to suggest an outer drum).
- Drive ghost opacity with `0.13 · (0.4 + settle·0.6)`, where `settle = 1 - min(1, |pos-near|·3)`, so ghosts dim mid-roll and sharpen at rest.
- Each row pairs an `18px` emoji with `22px` `700`-weight white text inside a `#1a1c24` pill (`0 8px 24px rgba(20,22,40,.22)` shadow and `overflow:hidden`).

## Parameters
| Parameter | Typical Value | Behavior |
|-----------|---------------|----------|
| Word list | 4 words + emojis (`Shots`/`Camera`/`Sound`/`Renders`), 3 switches | Length variance sets jump size. Demo spans `5` to `7` letters. Over `2x` length jump snaps the pill violently and jerks sentence balance. |
| Switch points | `[0.25, 0.47, 0.69]`, window `0.12` (≈`18f`) | Leaves ~`0.10` (≈`15f`) static read holds between shifts. Holding until `0.25` lets viewers read the pattern first. |
| Easing | `E.inOutCubic` | Ease on both ends mimics wheel start and stop. `outCubic` snaps upward and jerks pill width abruptly. |
| Pill geometry | Height `48px`, radius `99`, `#1a1c24`, width = text + `74` | `+74` covers horizontal padding and emoji space. Below `50` crowds edges. Above `100` bloats the pill into a giant button. |
| Ghost items | Top `−38` / bottom `58px`, base opacity `0.13` | `0.13` stays legible without competing. Above `0.25` resembles three stacked rows. Removing ghosts erases the list cue. |
| Ghost parallax | `(pos-near)·48·0.5` (half speed) | Half speed creates outer-ring depth. Equal speed slides all three rows together like one flat block. |
| Font size | Side text `30px/800`, pill text `22px/700` | Smaller pill text keeps badge hierarchy below the sentence. Equal or larger pill text makes two titles compete. |
| Color palette | Ground `#fbfbfd`, text `#15171d`, white text inside pill | Dark badge on light ground defines this look. Dark themes hide the pill and require full redesign. |

## Known Pitfalls
- The demo uses grayscale and placeholder assets. These parameters are initial values, not final production settings. Verify them with real assets before first production use.
- **Width relies on `offsetWidth` during `setup`.** Measuring before webfonts load captures fallback widths and mis-sizes the pill. Wait for webfonts or use off-screen canvas `measureText`. The `length·13` fallback only stops crashes, not width errors.
- Keep word length differences within `2x`. Adaptive width creates charm and risk. Jumping from `5` to `8` letters (such as `Sales` to `Workflow`) hits the upper limit before flanking words whip visually.
- Keep `flex:none` on flanking text. Otherwise flex squashes flanking words instead of shifting them sideways.
- Ghost text reads neighbors of `round(pos)`, swapping once at midpoint (`pos=x.5`). At `0.13` opacity, `settle` hides this swap. Raising ghost opacity to `0.25+` exposes the jump.
- Emoji glyph widths vary across platforms (especially `⚙️` with variation selectors) and shift widths by several pixels. Replace system emojis with monochrome custom icons in production.
- Split role from `vertical-word-roll-blur-cycle`: that card uses fixed width, bare words, and drum blur (sentence words). This card uses adaptive width, a dark pill, and ghosts (badges). Keep at most one per video. Sync the 3 landings with light switch clicks alternating dual samples (`sound-design.md`).

## Reference Source
demos/typography/pill-chip-slot-cycle-handled/
(PillChipSlotCycleHandled.tsx)
