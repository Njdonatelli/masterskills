---
name: list-stack-press
summary: List cards rise from below frame to stack upward. Each landing presses the pile down while an odometer counter ticks per card.
use: Daily feed, radar, or inbox shots showing steady item piling over time.
duration: About 3s (18–88f)
energy: Medium
---

## Intent
Stacking needs physical mass. Every incoming card presses the entire settled pile downward before rebounding. Viewers feel tangible weight from accumulated items while a synced counter locks the total.

## Motion Core
- **Anticipation beat (Disney Principle 2):** trigger one prep beat `4–6f` before card 1 enters. Light the zero counter with `scale(0.96)→1` to draw eyes toward the stack zone, then launch card 1. Run once per sequence, never per card.
- Cards rise from below screen at even beats with alternating subtle tilts that flatten on landing.
- Each landing presses the pile `6px` and rebounds in `8f` (`stackPress` follow-through per Principle 5 to convey mass).
- Follow drag hierarchy on landing (Principle 5). The card stops first, the stack rebounds next, and the highlight bar grows `2–4f` later.
- Sweep one `glaze` highlight across the full stack at the end.
- Screen-space `DigitRoll` ticks one step per card while the camera tracks down with stack growth.

## Parameters
| Parameter | Typical Value | Behavior |
|-----------|---------------|----------|
| Cadence | `CUES=[18,30,42,54,66]` (`12f` step), `22f` flight, `bezier(0.45,0.05,0.25,1.12)` overshoot | Small sets (5 cards) handle even timing. Large batches need accelerating cues (compare `deck-deal` R2). |
| Entry path | Rise `600px` from bottom, `±2°` alternating tilt to flat, `scale 1.06→1` | Alternating tilts break symmetry. Uniform tilt looks copy-pasted. |
| Stack press | Press pile `6px`, rebound `8f` (`[cue,cue+4,cue+8]→[0,6,0]`) | Primary source of physical weight. Removing it flattens stacking into plain layout entry. |
| Shadows | Dual `softShadow` by height: `elevation≈56` in air, `3` at rest (tighter on press), vertical motion blur | Shares depth language with `deck-deal` and `spotlight`. |
| Highlight bar | `2–4f` post-land, grow accent bar (amber in template) under title (`y156–176`) via `multiply` (`7f + 5f`, final `5f + 4f` inside `~12f` tail) | Secondary motion trails landing press without competing. Compress final element to fit before the cut. |
| Glaze sweep | `360px` wide, `rotate 14°`, `mixBlendMode soft-light`, sweeps `−500→2300` across `f74→87`, clipped to card corners | Sweep once across the whole stack rather than per card (Q4). |
| Counter (`digit-roll`) | Continuous odometer `pos` (`+1` per card, `8f` roll, `bezier(0.25,0.8,0.25,1)`) via `pos·lineH` on doubled `0–9` strip (`overflow hidden`, `tabular-nums`) | Must finish each roll under `12f` card gap before end. Re-keying on `count` restarts 22f rolls from `0` and freezes on `4` (PR #40 ruling). Enable `tabular-nums` to stop horizontal jitter. |
| Camera | Continuous `zoom 1.35→0.86` tracking down stack (`PageCam2D` per-frame input prevents stops at keyframes) | Keep straight front-on camera only (see Known Pitfalls). |

## Sound
Omit long sounds on individual landings. Lock `click-camera` to counter settle (`f648` in template) and `transition-soft` to shot entry (`f623`). Follow S2 anti-machine-gun rules if adding per-card pops.

## Known Pitfalls
- Dense stack and list shots **must stay straight front-on (Q6)**. This shot rolled back to straight view during a stylized-angle pass. Validate stylized angles per shot instead of globally.
- Per-card `glint` sweeps failed review twice (Q4). Keep row highlights as static bars and let stack compression drive motion.
- Shares motion vocabulary with `history-list-stack` (`document-typewriter-reveal` tail). Keep one dominant stacking shot per video (P4) and demote secondary uses.
- Anticipation and drag ratios follow Disney's 12 Principles (`pixel2motion`) and yield to explicit review rulings when conflicts arise.
- Verify anticipation visually at playback speed (`deck-deal` 2026-07-09 ruling: invisible offsets required 12x boost). Never trust micro-ratios invisible outside frame stepping.

## Reference Source
demos/ui-entrance/list-stack-press/ListStackPress.tsx (originally `template/src/aifl/live/ScenePapers.tsx`)
