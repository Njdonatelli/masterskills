---
name: paper-title-card
summary: One sentence stamps onto paper word by word, highlights one word in italic accent color, and closes with a short underline.
use: Chapter transitions, value-statement title cards, pre-feature guide cards, or breathing beats across a video.
duration: 1.7–1.8s (50–55f)
energy: Low (breathing beat separating two high-energy shots)
tags: transition, rhythm
---

## Intent
Give viewers one sentence of breathing room between two product scenes to state what comes next and why it matters. Letterpress texture places the title card inside the same visual world as ink-on-paper product UI shots.

## Motion Core
- Words in a single sentence enter sequentially as scale compresses from large to 1 while blur drops to 0 and opacity rises (letterpress stamp formula). Demo copy uses the `video-shotcraft` slogan `"Direct the film. / Let the agent shoot it."` with `"shoot"` as the accent word. Mark `br` tokens to force balanced line breaks with no orphan words.
- Highlight exactly one focus word per sentence with `italic` and accent color (amber in the template film).
- Close with an accent short underline expanding `scaleX 0→1`.
- Fade the card out at the tail to transition to the next shot. Optionally attach a small monospace subline with `DigitRoll` counters.

## Parameters
| Parameter | Typical Value | Behavior |
|-----------|---------------|----------|
| Word entry | Word `i` delay = `4 + i·4`, `9f`, `bezier(0.2,0.75,0.3,1)`; scale `1.28→1`, blur `7px→0`, opacity `0→1` | Starting at scale `1.28` creates the stamped-ink feel. Dark `TitleCard` variant uses 40px rise and `blur 10` for the same formula. |
| Focus word | `italic` + accent `oklch(52% 0.115 65)`, strictly one per sentence | Two accents cancel focus. Choose a feature name or concrete benefit word (C2). |
| Underline | 16→34f `scaleX 0→1`, 220×6px accent color | Signals closure and prepares viewers for the upcoming cut. |
| Duration | All 4 title cards stay at 50–55f (≈1.8s) | Standardize card length to one reading beat. Longer cards drag pacing; shorter cards cut off reading. |
| Layout | 116px serif on paper `oklch(97.5% 0.008 82)` + center warm radial light; 8f fade at end | Matching paper tone prevents title cards from feeling like external ad breaks. |
| Subline | Small monospace + `DigitRoll` (demo `"12 shots rendered today"`); see `list-stack-press` for digit-roll specs | Concrete numbers boost credibility. Ensure digits finish rolling before the card starts fading out by scheduling backwards from the exit frame. |

## Sound
Pair all title cards uniformly with `swoosh-quick` (template places them at f220, f565, f725, and f885). Identical elements share identical sounds per lexicon rules (S2). Omit landing impact sounds here so energy stays reserved for adjacent shots.

## Known Pitfalls
- Keep copy concrete by naming product features and measurable outcomes. Reviewers rewrote abstract phrasing word by word (C2: changed `"one board"` to `"one place to go"` and added `"Paper Radar"`). Rewrite card copy once final product shots lock (C1).
- Place a guide card before major features (C2 ruling: precede the document shot with a line such as `"Every project, linked to your weekly report"`). Title cards act as chapter signposts, not filler.

## Reference Source
demos/typography/paper-title-card/PaperTitleCard.tsx (originally `template/src/aifl/PaperTitleCard.tsx`; parameterized `words`, `sub`, and `subDigits` props accept custom copy)
