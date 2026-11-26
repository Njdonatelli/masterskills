---
name: type-and-filter
summary: Live UI search flow: camera pushes onto search input while typing, widens as unmatched cards clear, moves the match to row 1, and clicks through
use: Hands-on workflow demos for search, filter, and open-detail flows
duration: ~2.5s (118–190f)
energy: Medium (measured interactive pace after high-speed card deals)
---

## Intent
Walk viewers through one user action step by step: watch what types into search, see the grid narrow, and follow the click.
Because this is the only human-paced cursor action in a fast film, keep typing natural rather than rushed.

## Core Motion
- Push camera to search input (`zoom 2.0`, `~30px` input text), type chars with a solid cursor, then widen to `zoom 1.0` during the pause.
- After the brief pause, fade non-matching cards down in reading order so the grid collapses.
- Slide the matching card into slot 1 of row 1 while lifting it slightly with a wider shadow.
- Glide the fixed-size pointer to the target card, fire a double accent ripple click, and push toward it to hand off to a cut.

## Parameter Table
| Parameter | Typical Value | Tuning Notes |
|------|--------|----------|
| Typing pace | `3f/char` (`TYPE_START=128`, `"nano-lab"` `8` chars ending `~149`) | Tuned slower (`"unhurried"`) after v1 failed review for rushing (R3). |
| Pause gap | Wait `~11f` (`0.37s`) until `FILTER_START=160` | Filtering immediately after typing feels automated instead of human. |
| Cursor blink | Solid while typing, `8f` blink cycle after, click `176f`, clear `185f` | Blinking mid-typing looks stuttered. Solid-to-blink marks typing end. |
| Card exit | `25` non-matches stagger `0.4f` in reading order (`5f` fade + `8px` drop) | Simultaneous vanishes look like a crash. Even `0.4f` stagger reads smoothly. |
| Target slide | `10f` to row-1 slot (`bezier(0.35,0,0.2,1)`), `sin` lift `z 18px`, `scale +0.02` | Always land inside the true layout slot (Q9) instead of hovering mid-screen. |
| Click & push | Double ripple (`3f` gap, `10f` each, `14→54/78`) + `3px` stroke + `40px` glow, `16f` zoom `2.2` | Hand off zoom to `assets/lib/FlashCut.tsx` (`from = cut - 5` straddling the cut `5f` each side). |
| Search patch | Cover baked screenshot placeholder with fill (keep search icon), layer live text | Typing over screenshot placeholders creates double-text ghosting. |

## Sound
Sync `keyboard.mp3` via `<Sequence>` trimmed to `24f` matching typing length (S4).
Place `click-camera` at max film volume (`vol 0.6`, S2) on click, and pair `whoosh-fast` with card exits.

## Known Pitfalls
- First-pass typing and filtering almost always run too fast (`v1` failed R3 review). Start drafts at `3f/char`.
- Always move the filtered card into its true row-1 layout slot (Q9). Hovering in empty space broke v1 and forced a rewrite.

## Reference Code
demos/interaction/type-and-filter/TypeAndFilter.tsx (originally `template/src/aifl/live/SceneFlyIn.tsx` frames `118–190`)
