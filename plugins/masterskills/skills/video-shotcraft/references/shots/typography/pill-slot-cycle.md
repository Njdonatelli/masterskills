---
name: pill-slot-cycle
summary: A fixed sentence stem holds still while a trailing pill cycles slot-machine style every ~0.7s. Old pills accelerate upward, new pills enter with blur, and a final phrase closes.
use: Compact feature lists faster than vertical lists and richer than character rolls, or single-claim taglines cycling verbs.
duration: 12f entry + 21f/word × word count + 14f close + hold, ~6.7s for 6 words (demo 200f with 48f hold)
energy: Medium (steady metronome beat without spikes)
---

## Intent
Listing six features across six rows takes six beats and crowds the frame. Slot cycling packs them into **one slot inside one sentence**. A fixed stem (`"One skill to ___"`) makes the claim (demo: `Storyboard it` → `Capture the page` → `Move the camera` → `Cut on the beat` → `Design the sound` → `Render the film`). Each pill gives proof, and `"do it all."` lands last to close. Three acts run in order: promise, proof, conclusion. Keep the **stem stationary**, because viewers lock eyes on the slot and stem jitter breaks focus.

## Motion Core
- Anchor the sentence stem absolutely by its left edge. **Never use flex centering**, because pill width changes trigger stem reflow (round 1 review ruling).
- Run each beat for `21f` (~`0.7s`). Swap positions in the first `8f` and hold static for `13f` so viewers finish reading.
- Entry: `translateY 120→0` plus `blur 14→4→0` on `Easing.out(cubic)`. Exit: `translateY 0→-130` plus `blur 0→10` on `Easing.in(cubic)`. Incoming items brake into place while outgoing items accelerate away, creating upward page-flip motion.
- Place an invisible spacer pill (`visibility hidden`) inside the slot. Stack incoming and outgoing pills absolutely so slot width adapts without jitter.
- Closing beat: launch the last pill up (`7f` `ease-in`). Drop `"do it all."` from `90px` below with `Easing.back(1.4)` overshoot (the sole overshoot). Once landed, center the full line over `26f` (`smooth`) and tighten gap between `"to"` and `"do"`.

## Parameters
| Parameter | Typical Value | Behavior |
|-----------|---------------|----------|
| Beat length | `21f`/word, `5–7` words | Below `16f` prevents full reading. Above `28f` breaks metronome drive. Above `8` words makes viewers count beats. |
| Swap window | First `8f` of beat | Extending past `12f` leaves old and new pills visible together too long so they compete. |
| Travel distance | Enter `+120` / exit `-130px` | Below `80px` resembles an in-place swap. Slightly farther exit makes departure decisive. |
| Motion blur | Enter `≤14` / exit `≤12px` vertical blur from velocity (`0` at rest), enter `rotateX -38°→0`, exit `0→34°` | Without blur, swaps look stiff. Above `20px` smears mid-frames into solid blocks. |
| Closing overshoot | `Easing.back(1.4)`, `14f` | Above `2` looks cartoonish. Removing overshoot flattens hierarchy between proof beats and conclusion. |
| Closing hold | `≥45f` static on final sentence | This full sentence is the point of the shot. Skipping the hold wastes the list. |

## Known Pitfalls
- The demo uses grayscale and placeholder assets. These parameters are initial values, not final production settings. Verify them with real assets before first production use.
- This card cycles whole-word pills inside a live sentence rather than rolling digits or characters. Use strictly for `"stem + verb phrase"` lines, not raw numbers or standalone titles.
- Separate role from `typewriter-moves`: typewriter builds a sentence character by character, while this card swaps parts inside an existing sentence. Both can appear in one video, never on one sentence.
- Separate role from `type-rhythm-sync`: that card animates styling on static text, while this card swaps text content. Align beats to drums without adding weight pulses.
- Match pill lengths closely (demo longest: `"Capture the page"` and `"Design the sound"`). Over `2x` length variance jerks slot width and unbalances the sentence.
- Match font size and weight across stem and closing phrase (`96px/800` in demo). Making `"do it all."` larger turns a sentence completion into a competing headline.

## Reference Source
demos/typography/pill-slot-cycle/
(PillSlotCycle.tsx)
Source clip: notion-ai 4.5–8.5s
