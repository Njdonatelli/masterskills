---
name: document-typewriter-reveal
summary: A real-layout document window floats on a dark stage and types itself behind a caret. A sidebar follows, history entries drop into track slots, and the camera recedes to full window.
use: Document, report, or note feature shots, and highest-density beat in a video.
duration: 150f (about 5s, including history-list-stack tail and tagline hold)
energy: Low-Medium (highest density, steady pace lets viewers read text)
tags: ui-entrance
---

## Intent
Viewers read every word on screen. This shot persuades only when the document looks real. Typewriter reveal turns a static page into a live document writing itself. Dropping history items into the sidebar adds time depth that proves ongoing work.

## Motion Core
- Content blocks type in pairs on a fixed beat. Page background masks anchor right and narrow left to right as an accent caret rides the reveal edge.
- Person `@-mention` tags grow an accent background highlight after their wipe completes.
- Left and right columns enter as background patches retract top to bottom. A thin inner accent line grows with the reveal and vanishes.
- Tail segment (`history-list-stack`): six history items drop into sidebar track slots from above, each paired with a soft pop sound.
- Camera pulls wider from an angled title close-up to the full window so both columns fit frame. Next, tilt slightly upward to clear bottom space for a one-line tagline and zoom slowly. Float the page as a rounded window with bright rim and shadow on a dark stage.

## Parameters
| Parameter | Typical Value | Behavior |
|-----------|---------------|----------|
| Typing beat | 20 blocks in pairs, pair `g` cue = `8 + g·4.4`, `9f` wipe per block, last pair finishes ~`57f` (before `64f` settle) | Typing block by block exceeds budget. Check `blocks × beat` against frame budget first. |
| Reveal method | Mask width `100%→0`, `bezier(0.4,0,0.6,1)`, color sampled from paper with right overhang (`120px` on bold title). `3px` caret (dark violet + glow) tracks newest block and vanishes `2f` after finish. Blink `8f` before typing. | Multiple simultaneous carets break realism. Keep strictly one active caret at all times. |
| `li` bullets | Extend mask `28px` left (`::marker` sits ~`22px` left of text) | Without left overhang, list bullets appear early. Check baked texture details carefully. |
| `@-mention` | Start `4f` after wipe, grow accent fill (violet `0.4`) over `8f` via `mix-blend-mode: multiply` over baked text. Skip non-person headings. | Delayed fill feels like active marking. Appearing on the wipe frame resembles a static graphic. |
| Two columns | Left cue `54` / Right cue `62`, patch retracts top to bottom (`10f`) + `2px` inner accent line grows and clears (`24f`) | Stagger columns away from body text so they never compete for attention. |
| History drop | 6 items, `cue = 66 + i·5` (after `64f` sidebar wipe), `9f` drop each from `−48px` with `bezier(0.2,1.15,0.3,1)` bounce, air shadow `0 12·air px 24·air px` | Align DOM-rendered items strictly below baked items at matching line height. |
| Stage | Aurora dark stage: backlight (`translateZ −40` in page space), `0 0 0 1.5px` rim + `70px` shadow, top highlight. `84px` two-part tagline (part 2 accent) aligned left to window edge. | Warm paper in a cold dark stage acts like a lamp. Match stage and window light direction without washing paper pale. |
| Camera | Custom 3D window camera (CSS `zoom`, Q2) via monotonic Hermite spline. Keyframes: `f0` `1.42/rotY −18°/rotX 8°` → `f26` `1.24` → `f64` `0.86` → `f104` `0.74/rotX 9°/up 78px` → `f150` `0.746`. | Starting closer than `1.6x` hides dark stage and window rim, looking flat. Keep both columns inside frame at `f64` (Q10). |

## Sound
Trim `keyboard.mp3` to ~`50f` (`8→57f`) to match typing span (Foley equals action length, S4). Trigger 6 history pops every `5f`, stepping volume from `0.40` down to `0.25` for distance decay (S2).

## Known Pitfalls
- Mock content must look publication-grade with native typography, full text density, and full sidebar visibility (Q10). Thin placeholder docs force a full shot redo.
- Data safety: never include real client or member names in mock content (Q1).
- If the source page is a live collaborative document, full recaptures overwrite approved textures. Use an incremental script to update single keys only.
- Accent colors (caret, `@-mention`, inner line) use amber in the reference template. Swap all three uniformly to the target brand accent.

## Reference Source
demos/ui-entrance/document-typewriter-reveal/DocumentTypewriterReveal.tsx (originally `template/src/aifl/live/SceneWbr.tsx`, typing SFX in `template/src/aifl/Main.tsx`, carries weekly report scene in template film)
