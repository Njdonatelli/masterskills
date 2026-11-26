---
name: paper-title-card
summary: One sentence stamps onto paper word by word. One focus word turns italic accent color before a short underline closes.
use: Chapter transitions, value-statement title cards, pre-feature guide cards, or breathing beats across a video.
duration: 1.7–1.8s (50–55f)
energy: Low (breathing beat separating two high-energy shots)
tags: transition, rhythm
---

## Intent
Give viewers one sentence of breathing room between two product scenes to state what comes next and why it matters. Letterpress texture places the title card inside the same visual world as ink-on-paper product UI shots.

## Motion Core
- Words enter sequentially as scale compresses toward `1`, blur drops to `0`, and opacity rises (`letterpress` stamp). Demo copy uses `"Direct the film. / Let the agent shoot it."` with `"shoot"` in accent color. Use `br` tokens to balance lines with zero orphan words.
- Highlight strictly one focus word per sentence with `italic` and accent color (amber in the template film).
- Close with an accent short underline expanding `scaleX 0→1`.
- Drop card opacity to `0` at the end to transition to the next shot. Optionally attach a small monospace subline with `DigitRoll` counters.

## Parameters
| Parameter | Typical Value | Behavior |
|-----------|---------------|----------|
| Word entry | Word `i` delay = `4 + i·4`, `9f`, `bezier(0.2,0.75,0.3,1)`, `scale 1.28→1`, `blur 7px→0`, `opacity 0→1` | Starting at `1.28` creates stamped-ink feel. Dark `TitleCard` uses `40px` rise and `blur 10` on the same curve. |
| Focus word | `italic` + accent `oklch(52% 0.115 65)`, one per sentence | Two accents cancel focus. Pick a feature name or concrete benefit word (C2). |
| Underline | `16→34f` `scaleX 0→1`, `220×6px` accent color | Signals closure and prepares viewers for the next cut. |
| Duration | All `4` title cards stay at `50–55f` (≈`1.8s`) | Fix card length to one reading beat. Longer cards drag rhythm, while shorter cards prevent reading. |
| Layout | `116px` serif on paper `oklch(97.5% 0.008 82)` + warm radial light, `8f` exit fade | Matching paper tone prevents title cards from feeling like external ad breaks. |
| Subline | Small monospace + `DigitRoll` (demo `"12 shots rendered today"`), see `list-stack-press` | Concrete numbers boost credibility. Ensure digits stop rolling before exit fade begins by scheduling backward from the exit frame. |

## Sound
Pair all title cards uniformly with `swoosh-quick` (template places them at `f220`, `f565`, `f725`, and `f885`). Identical elements share identical sounds per lexicon rules (S2). Omit landing impact sounds here so energy stays reserved for adjacent shots.

## Known Pitfalls
- Keep copy concrete with product feature names and measurable gains. Reviewers rewrote abstract copy word by word (C2 changed `"one board"` to `"one place to go"` and added `"Paper Radar"`). Rewrite copy after final shots lock (C1).
- Place a guide card before major features (C2 ruling: precede the document shot with `"Every project, linked to your weekly report"`). Title cards act as chapter signposts, not filler.

## Reference Source
demos/typography/paper-title-card/PaperTitleCard.tsx (originally `template/src/aifl/PaperTitleCard.tsx`, parameterized `words`, `sub`, and `subDigits` props accept custom copy)
