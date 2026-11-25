---
name: document-typewriter-reveal
summary: A full real-layout document window floats in a dark scene and writes itself behind a caret. A sidebar follows, history entries drop into track slots, and the camera zooms wider from an angled title close-up to the full window.
use: Document, report, or note feature shots; highest information-density beat in a video.
duration: 150f (about 5s, including history-list-stack tail and tagline hold)
energy: Low-Medium (highest information density; steady pace gives viewers time to read)
tags: ui-entrance
---

## Intent
Viewers read every word on screen. This shot persuades only when the document looks real. Typewriter reveal turns a static page into an active document being written live. Dropping history items into the sidebar adds time depth that proves ongoing output.

## Motion Core
- Content blocks type in pairs on a fixed beat: page background masks anchor right and narrow left to right while an accent caret rides the reveal edge.
- Person `@-mention` tags grow an accent background highlight after their wipe completes.
- Left and right columns enter as background patches retract top to bottom, while a thin inner-edge accent line grows with the reveal and fades out.
- Tail segment (`history-list-stack`): Six history items drop into sidebar track slots from above, each paired with a soft pop sound.
- Camera pulls wider from an angled title close-up to the full window (both columns must fit inside the frame), then tilts slightly upward to reserve bottom space for a one-line tagline and zooms slowly. The page floats as a rounded app window with a bright edge, backlight, and long shadow inside a dark stage rather than filling the screen.

## Parameters
| Parameter | Typical Value | Behavior |
|-----------|---------------|----------|
| Typing beat | 20 blocks in pairs, pair `g` cue = `8 + g·4.4`, 9f wipe per block, last pair finishes ~57f (before 64f full-window settle) | Typing block by block exceeds the frame budget. Calculate `blocks × beat` against total budget before writing code. |
| Reveal method | Background mask width 100%→0, `bezier(0.4,0,0.6,1)`, mask color sampled from textured paper with right overhang (120px on title because bold glyphs exceed measured box width). 3px accent caret (darker aurora violet + soft glow) tracks only the newest block inside actual text width and vanishes 2f after finish. Blink 8f at title start before typing. | Showing multiple carets at once breaks realism. Keep strictly one active caret at any time. |
| `li` bullets | Extend mask 28px left (`::marker` sits ~22px left of text) | Without left overhang, list bullets appear prematurely. Audit baked texture details carefully. |
| `@-mention` | Start 4f after wipe, grow accent fill (aurora violet 0.4) over 8f with `mix-blend-mode: multiply` over baked text (normal blend washes names pale). Skip non-person headings. | Delayed highlight feels like intentional marking. Appearing on the wipe frame looks like a static image. |
| Two columns | Left cue 54 / Right cue 62, patch retracts top to bottom in 10f + 2px inner accent line grows and vanishes over 24f | Stagger column entries away from body text so they do not compete for attention. |
| History drop | 6 items, `cue = 66 + i·5` (after 64f sidebar wipe), 9f drop each from −48px with `bezier(0.2,1.15,0.3,1)` light bounce, air shadow `0 12·air px 24·air px` | Align DOM-rendered items strictly below baked items at matching line height. |
| Stage | Aurora dark stage: accent backlight behind window (`translateZ −40` in page space), `0 0 0 1.5px` rim + 70px long shadow, top highlight. 84px two-part tagline (part 2 accent) left-aligned with window left edge. | Warm paper in a cold dark stage acts like a lamp. Match stage and window light direction, and prevent backlight from washing out the paper. |
| Camera | Custom 3D window camera (layout CSS zoom, Q2) via monotonic cubic Hermite spline: f0 zoom 1.42 / rotY −18° / rotX 8° (top-left corner and stage light enter frame) → f26 1.24 → f64 full window 0.86 → f104 0.74 + rotX 9° + shift up 78px (room for tagline) → f150 0.746 | Starting closer than 1.6x fills the screen with paper, hides the dark stage and window rim, and looks flat. Both columns must remain inside the full-window frame (Q10). |

## Sound
Trim `keyboard.mp3` to ~50f (8→57f) to cover the typing span (Foley matches action length strictly, S4). Trigger 6 history pops every 5f, stepping volume from 0.40 down to 0.25 for distance decay (S2).

## Known Pitfalls
- Mock content must look publication-grade: native product typography, full text density, and full sidebar visibility (Q10). Low-effort placeholder docs force a full shot redo.
- Data compliance: Never show real client or member names in mock content (Q1).
- If the source page is a live collaborative document, full recaptures overwrite approved textures. Use an incremental script to refresh only the needed page or key.
- Accent colors (caret, `@-mention`, inner line) use amber in the reference template. Replace all three uniformly with the target brand accent.

## Reference Source
demos/ui-entrance/document-typewriter-reveal/DocumentTypewriterReveal.tsx (originally `template/src/aifl/live/SceneWbr.tsx`; typing SFX listed in `template/src/aifl/Main.tsx`; carries the weekly report scene in the template film)
