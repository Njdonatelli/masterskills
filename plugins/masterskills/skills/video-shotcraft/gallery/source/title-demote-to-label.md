---
name: title-demote-to-label
summary: Two title-demote variants. In A, a centered title shrinks to 0.3x into the top-left corner as content grows below. Variant B adds a highlight sweep first.
use: Section openers handing focus to content, tutorial chapter changes, or Variant B for text and editing apps.
duration: A ~3.7s (112f) / B ~4.5s (134f), demo chains both for 246f
energy: Low-Medium (layout shift atmospheric shot)
tags: transition
---

## Intent
Standard chapter titles appear, vanish, and yield the screen to unrelated content. This card **demotes the title without removing it**. Giant centered text pauses to announce the topic. It then shrinks to `0.3x` in the top-left corner as a persistent label. Viewers retain spatial context because the former title remains visible. Body content grows underneath during flight with zero dead gaps.

## Motion Core
- Drive demote with **one continuous tween** over `26f` asymmetric in-out (`bezier(0.6,0,0.18,1)`). Bind `scale 1→0.22` (`220px` title → ≈`48px` label) and position `(960,540)→(216,196)` to one curve. Splitting shrink and move creates two separate beats.
- Set `transform-origin` to left-center and decay centering offset `translate(-50%)` via `translate(${-(1-dem)*50}%, -50%)`. Otherwise the label lands half a width off target.
- Entry reveal: letters rise from a clip baseline (`rise`, `16f`/glyph, `1.6f` stagger). An overshooting vermilion period lands `10f` later. Monospace eyebrow `"CHAPTER 01"` tightens tracking into place. Hold static `≥18f` (`20f` with `1.5%` slow advance in demo) so viewers read the title. Vanish eyebrow over `6f` at launch and wipe `"01 /"` left to right before landing.
- Staggered content (demo shows `video-shotcraft` workspace under `"Frame."` and `"Craft."`): Variant A shows `60px` intro plus 3 cards. Variant B shows `58px` script, inline highlight, connector, and card. Expand each block left to right (`width 0.3→1`, zero squash) with `30px` rise and opacity, staggering tight then loose. Begin growth `12f` into flight so content grows during travel without empty pauses. Delay full-width divider lines past the title path.
- Variant B selection highlight: animate `left` and `width` separately. Expand `width 0→100%` (`10f`) to cover text, then shift `left 0→100%` (`8f`) to clear left to right. Begin shrink only after clearing finishes.
- Add velocity-driven directional motion blur during flight (`0` at rest). Variant B uses `20%` accent fill with a trailing caret.
- Chaining both variants without white flashes: share one stage where A content exits up (`12f`) before B enters. Before B shrinks, move Label A up one row, scale to `0.7`, and dim gray as a crumb. Label B then lands in the active slot (`TITLE_DEMOTE_TO_LABEL_DURATION = 246f`, `paper` look).

## Parameters
| Parameter | Typical Value | Behavior |
|-----------|---------------|----------|
| Demote tween | `26f` asymmetric in-out, `scale→0.22` (settles ≈`48px`) | Below `14f` snaps abruptly. Above `0.45` crowds content. Below `40px` becomes illegible. |
| Announcement hold | `≥18f` static after reveal | Skipping hold moves the title away before viewers finish reading. |
| Content stagger | Tight then loose, `18–22f` per block, `width 0.3→1` | Showing all blocks together resembles a page reload instead of growth. |
| Growth start | `+12f` after shrink starts | Waiting for full arrival leaves an `8f` dead pause. |
| Highlight sweep | Expand `10f` / hold `10f` / clear `8f`, `20%` accent fill | Hold `<5f` resembles a flash bug. Moving before clearing drags a dirty block across screen. |
| Section handoff | Old content exits up `12f`, old label shifts up `1` row and dims in `16f` | Without shifting the old label, the new label collides onto it. |

## Known Pitfalls
- The demo uses grayscale and placeholder assets. These parameters are initial values, not final production settings. Verify them with real assets before first production use.
- Separate from the retired 3D camera-pinned scene title method (spatial). That method locks titles in 3D space, whereas this card demotes 2D layout hierarchy. Pick one style per video.
- Keep all elements clear along the flight path. Staggered body blocks grow safely underneath, whereas simultaneous modals or cursors steal focus mid-flight.
- Multi-section chains must **stack labels onto separate lines without overlapping** by shifting older labels upward first.
- Variant B highlight implies editable text. Omit it on non-editor products so the visual cue stays truthful.
- Keep titles to **≤3 words**. Because labels shrink to `0.3x`, long phrases reduce to unreadable gray bars.

## Reference Source
demos/typography/title-demote-to-label/
(TitleDemoteToLabel.tsx)
Source clip: perplexity-promo 16–18.5s, Variant B inspired by framer text-selection-title
