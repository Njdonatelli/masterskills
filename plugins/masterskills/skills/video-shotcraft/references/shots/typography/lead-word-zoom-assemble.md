---
name: lead-word-zoom-assemble
summary: The first word fills the center at 2.3x scale and drifts 6% closer during a hold. One curve shrinks it to final size and slides the line left while trailing words enter slots from 0.5em right, pivoting on the lead word center and baseline. The whole line shifts up as a subline appears, holds, then crash-zooms into defocus.
use: Brand or product "Introducing" title cards, second shot of a launch opener, or single-line claims that feature one giant word before completing the sentence.
duration: About 2.8s (84f@30fps; assembly finishes f36, lift and subline f32–46, static 26f, final 12f crash)
energy: Medium-High (opens with full-frame giant text, then runs one unified motion without a second impact)
tags: opening
---

## Intent
Fading an entire sentence in at once causes viewers to miss all 5 words. This card enforces **physical reading order**: show one giant word first, drifting toward the viewer, so viewers read it immediately. Then shrink that word to sentence scale while the rest of the line emerges around it. By landing, viewers have read the main word twice.

The true control key is the **pivot**, not the scale curve. The lead word moves from frame center to its slot in the line. If `transform-origin` sits at the line box center, scale and horizontal slide pull glyphs in opposite directions and cause visible baseline jitter in final frames. Pin `transform-origin` horizontally to the lead word center and vertically to the baseline so both axes hold steady and the line shrinks cleanly without drift.

## Motion Core
- **Sum two scale segments into one `scale`:**
  `scale = interpolate(f, [0,12], [2.3, 2.3·1.06], PUSH_EASE) + interpolate(f, [12,24], [0, 1-2.3·1.06], ZOOM_EASE)`.
  Segment 1 advances during the hold (`cubic-bezier(.25,1,.5,1)`, stopping gently at peak). Segment 2 shrinks from peak to final scale `1`. Summing avoids velocity breaks between segments.
- **Bind shrink and left slide to `ZOOM_EASE`** (`cubic-bezier(.5,0,.05,1)`, heavy ease-in-out, zero rebound):
  `translate = interpolate(f, [12,36], [slideDistance, 0], ZOOM_EASE)`. Both actions must combine into **one** motion. Separate curves split the move into shrink first, then slide.
- **Calculate horizontal offset:** `slideDistance = lineWidth · (0.5 - leadRatio)`, where `leadRatio` equals the lead word center fraction across the line. Shift the line right by this amount so the lead word begins centered.
- **Measure the pivot at mount:** Pause rendering with `delayRender` to measure line `offsetWidth`, lead word `offsetLeft + offsetWidth/2`, and baseline. Measure baseline via a **zero-size `inline-block` ruler** (`<span style={{display:'inline-block',width:0,height:0}}>` `offsetTop`), which beats approximations like `lineHeight × 0.8`. Resume via `continueRender` and set `transform-origin` to `${leadRatio*100}% ${baseline}px`.
- **Push trailing words into slots instead of fading:** For word `i` (`i≥1`), start at `pushStart = 12 + 6 + (i-1)·4`, drive `translate` from `0.5em → 0` (`cubic-bezier(.22,.8,.36,1)`, fast launch, soft stop), and complete opacity in 2f. Opacity must finish quickly so words feel pushed into place rather than emerging passively.
- **Place word spaces outside `inline-block` spans.** Trailing spaces inside word spans clip inside line boxes and fuse words together after landing (fixed from an upstream bug).
- **Three-beat scene closing:** From f32–46, shift the whole line `translateY 0→−56px` (`outCubic`) while the subline rises 16px and fades to opaque in the **same window** so no empty beat appears. Hold completely static for 26f across f46–72. Across f72–83, crash the scene (`scale 1→1.2`, `blur 0→9px`, `opacity 1→0.45`, ease-in-quad) to transition into the next shot.
- **Demo styling:** Start the lead word with 8px→0 defocus over 6f, and add velocity-driven blur during shrink (≤3.5px, 0 at rest). Use a low-contrast indigo primary light with a subtle warm accent mesh, grain, and vignette.
- **Accent word:** Tint one exact matching word (demo uses brand name `video-shotcraft`). Entering its slot provides built-in highlight without adding a second motion.

## Parameters
| Parameter | Typical Value | Behavior |
|-----------|---------------|----------|
| Initial scale | `initialScale 2.3` | Bleeds slightly past frame edges so the word feels huge. Below 1.8 loses impact and looks like ordinary large text. |
| Hold advance | `pushScale 1.06`, full 12f hold | 6% is the minimum visible drift toward the viewer. Above 1.15 feels like a reverse bounce when shrinking starts. |
| Hold | 12f | Time for viewers to read the lead word alone. Below 8f cuts off long words. Above 20f stalls pacing. |
| Shrink | 12f, `ZOOM_EASE` | Must match slide curve. Using a faster curve finishes scaling before sliding and splits motion into two beats. |
| Left slide | `assembleDuration 24f` | Twice as long as shrink. Position keeps gliding after size locks, adding smooth cinematic flow. |
| Suffix delay | `wordDelay 6f` (after shrink start) | Release trailing words only after the lead word starts shrinking, or words collide unreadably. |
| Word stagger | `wordStagger 4f` | 4f reads as sequential insertion. `0` drops all trailing words together like a group fade. |
| Word push | `wordDuration 12f`, `wordPush 0.5em` | 0.5em starts just outside the slot. Above 1em looks like off-screen entry and fights the inward shrink. |
| Word opacity | `wordFade 2f` | Deliberately short. Above 6f reads as gentle fade instead of slot insertion. |
| Type specs | 96px / 600 / −0.03em | Negative tracking keeps text tight at 2.3x scale. Positive tracking looks like a flat banner. |
| Lift + subline | f34–50, −56px, subline in same window | Both must share the same window. Lifting first leaves an awkward empty beat. |
| Static hold | 22f | Reading time after landing. Below 15f starves the subline. |
| Crash exit | Final 12f, scale→1.2, blur→9px | Forms the **first half** of a transition. Match momentum to frame 1 of the next shot; solo playback looks unfinished by design. |

## Known Pitfalls
- **A wrong pivot jitters the baseline.** `transform-origin` must pair lead-word center `%` with baseline `px`. Default `50% 50%` makes scale and slide fight each other and bounces the baseline visibly near the end.
- Do not estimate baseline. Formulas like `lineHeight × 0.8` err by pixels across fonts, multiplying into ten-plus pixels of bounce at 2.3x. The zero-size `inline-block` ruler `offsetTop` is the only reliable source.
- Keep the full line at `opacity: 0` during `delayRender`. Skipping this flashes one misaligned giant frame before measurement completes.
- Mount-time layout depends on **rendered fonts in the runtime**. Font fallback differences shift total line width and `leadRatio`. Hardcode the three measured constants if cross-platform determinism is critical.
- Separate CSS `scale` and `translate` properties are used instead of shorthand `transform`. Mixing both overwrites one property; if merging into `transform`, keep `translate` before `scale`.
- Placing spaces inside word spans clips them inside line boxes, visibly merging words at 96px.
- Keep the lead word **short**. About 10 characters like `"Introducing"` fits cleanly. Beyond 14 characters, 2.3x scale clips letters off both frame edges.
- Color only one accent word. Coloring two words splits focus and turns the slot landing cue into decorative rainbow text.
- The final crash is a transition prefix, not an outro. Replace crash with a static hold or opacity fade if closing a video.

## Reference Source
demos/typography/lead-word-zoom-assemble/
(LeadWordZoomAssemble.tsx)
