---
name: lead-word-zoom-assemble
summary: The first word fills center at 2.3x scale and drifts 6% closer during a hold. One curve shrinks it, slides left, and pushes trailing words into slots around the lead word center and baseline. The line lifts as a subline appears, holds, then crash-zooms into defocus.
use: Brand or product "Introducing" title cards, second opener shots, or single-line claims starting on one giant word.
duration: About 2.8s (84f@30fps, assembly ends f36, lift and subline f32–46, static 26f, final 12f crash)
energy: Medium-High (opens with giant full-frame text, then runs one unified motion)
tags: opening
---

## Intent
Showing an entire sentence together causes viewers to miss all 5 words. This card enforces **physical reading order**. Show one giant word first, drifting toward the viewer, so viewers read it immediately. Shrink it to sentence size while the rest of the line emerges around it. Viewers then read the main word twice.

The true control key is the **pivot**, not the scale curve. The lead word moves from center to its line slot. If `transform-origin` sits at line center, scale and left slide fight each other. The baseline shakes visibly in late frames. Pin `transform-origin` horizontally to lead-word center and vertically to the baseline. Both axes stay locked so the line shrinks without drift.

## Motion Core
- **Sum two scale segments into one `scale`:**
  `scale = interpolate(f, [0,12], [2.3, 2.3·1.06], PUSH_EASE) + interpolate(f, [12,24], [0, 1-2.3·1.06], ZOOM_EASE)`.
  Segment 1 advances during hold (`cubic-bezier(.25,1,.5,1)`). Segment 2 shrinks from peak to `1`. Summing prevents velocity breaks between segments.
- **Bind shrink and left slide to `ZOOM_EASE`** (`cubic-bezier(.5,0,.05,1)`, zero rebound):
  `translate = interpolate(f, [12,36], [slideDistance, 0], ZOOM_EASE)`. Both moves must combine into **one** motion. Separate curves split into shrink first, then slide.
- **Calculate horizontal offset:** `slideDistance = lineWidth · (0.5 - leadRatio)`. Here `leadRatio` equals lead-word center ratio across the line. Shift the line right by this amount so the lead word starts centered.
- **Measure pivot at mount:** pause rendering via `delayRender` to read line `offsetWidth`, lead `offsetLeft + offsetWidth/2`, and baseline. Read baseline via a **zero-size `inline-block` ruler** (`<span style={{display:'inline-block',width:0,height:0}}>` `offsetTop`), far better than `lineHeight × 0.8`. Call `continueRender` and set `transform-origin` to `${leadRatio*100}% ${baseline}px`.
- **Push trailing words into slots instead of fading:** for word `i` (`i≥1`), start at `pushStart = 12 + 6 + (i-1)·4`. Drive `translate` `0.5em → 0` (`cubic-bezier(.22,.8,.36,1)`), finishing opacity in `2f`. Fast opacity makes words feel pushed into place rather than drifting in.
- **Place word spaces outside `inline-block` spans.** Trailing spaces inside spans clip inside line boxes. Words fuse together after landing (fixed upstream bug).
- **Three-beat scene closing:** across `f32–46`, shift the line `translateY 0→−56px` (`outCubic`). Raise the subline `16px` with opacity in the **same window** so no empty beat appears. Hold static for `26f` (`f46–72`), then crash across `f72–83` (`scale 1→1.2`, `blur 0→9px`, `opacity 1→0.45`, ease-in-quad).
- **Demo styling:** blur the lead word `8px→0` across `6f`. Add velocity blur during shrink (`≤3.5px`, `0` at rest). Use low-contrast indigo primary light with warm mesh, grain, and vignette.
- **Accent word:** tint one exact matching word (demo `video-shotcraft`). Landing in its slot highlights it without adding a second move.

## Parameters
| Parameter | Typical Value | Behavior |
|-----------|---------------|----------|
| Initial scale | `initialScale 2.3` | Bleeds past frame edges so the word feels giant. Below `1.8` resembles ordinary large text. |
| Hold advance | `pushScale 1.06`, full `12f` hold | `6%` is minimum visible drift. Above `1.15` feels like reverse bounce when shrink begins. |
| Hold | `12f` | Read time for lead word alone. Below `8f` truncates long words. Above `20f` stalls rhythm. |
| Shrink | `12f`, `ZOOM_EASE` | Must match slide curve. Faster curves finish size early and split into two beats. |
| Left slide | `assembleDuration 24f` | Twice as long as shrink. Position keeps gliding after size locks, yielding smooth flow. |
| Suffix delay | `wordDelay 6f` (after shrink start) | Release trailing words only after lead word shrinks, or glyphs collide. |
| Word stagger | `wordStagger 4f` | `4f` conveys sequential entry. `0` drops all suffixes together like a group fade. |
| Word push | `wordDuration 12f`, `wordPush 0.5em` | `0.5em` starts just outside the slot. Above `1em` resembles off-screen entry and fights shrink. |
| Word opacity | `wordFade 2f` | Intentionally short. Above `6f` resembles passive fade instead of slot push. |
| Type specs | `96px / 600 / −0.03em` | Negative tracking holds glyphs tight at `2.3x`. Positive tracking resembles a flat banner. |
| Lift + subline | `f34–50`, `−56px`, subline in same window | Share one window. Lifting first leaves an empty beat. |
| Static hold | `22f` | Read time after landing. Below `15f` starves the subline. |
| Crash exit | Final `12f`, `scale→1.2`, `blur→9px` | Forms the **first half** of a transition. Match frame 1 of the next shot. Solo playback intentionally stops early. |

## Known Pitfalls
- **Wrong pivot jitters the baseline.** `transform-origin` must pair lead center `%` with baseline `px`. Default `50% 50%` makes scale and slide fight and bounce visibly at landing.
- Never estimate baseline. `lineHeight × 0.8` errs by pixels across fonts and jumps ten-plus pixels at `2.3x`. Always use the zero-size `inline-block` `offsetTop` ruler.
- Keep the line at `opacity: 0` during `delayRender`. Otherwise frame 1 flashes misaligned giant text.
- Mount-time layout follows **runtime font metrics**. Fallback fonts shift line width and `leadRatio`. Hardcode the three constants if strict cross-platform stability matters.
- Use separate CSS `scale` and `translate` properties rather than shorthand `transform`, which overwrites properties. If combining into `transform`, keep `translate` before `scale`.
- Placing spaces inside word spans clips them inside line boxes and merges words at `96px`.
- Keep the lead word **short**. ~10 chars like `"Introducing"` fits well. Beyond 14 chars, `2.3x` scale clips both edges.
- Tint one accent word only. Two accent words split focus and erase the landing cue.
- Final crash is a transition prefix, not an outro. Swap crash for static hold or opacity fade when ending a video.

## Reference Source
demos/typography/lead-word-zoom-assemble/
(LeadWordZoomAssemble.tsx)
