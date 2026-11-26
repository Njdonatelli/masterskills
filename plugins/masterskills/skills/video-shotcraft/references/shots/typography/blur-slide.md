---
name: blur-slide
summary: Title words enter sequentially. One ease-out curve drives y 0.38em→0, blur 18→0, and opacity 0→1 at a 4f stagger. The subtitle starts before the title finishes.
use: Almost any title and subtitle pair. Use for hero copy, section headings, or a neutral default text reveal that yields focus.
duration: About 4.0s (120f@30fps)
energy: Low (converges once, no peaks, no loop)
---

## Intent
This card is the **default choice** for a text reveal. It avoids spectacle and mechanical stiffness. It places each word softly at its target position. One rule creates its controlled quality. The y, blur, and opacity channels share one progress value `p` and one easing curve. Each word emerges from defocus instead of a separate slide and fade. Use this card for titles when heavy techniques like glitch or wheels need hero focus.

## Motion Core
- Word progress uses `p = ramp(frame, start, dur, EASE.out)` at quint-out strength. Bind all three channels to `p`: `opacity = p`, `translateY = (1-p)·dy`, and `blur = (1-p)·B`px. In the demo, hero-word letter spacing also tightens on `p`.
- Main title (170px serif, two lines): Line 1 has 3 words. It starts at 10f with a 4f stagger and runs 22f per word. Line 2 pauses 6f for breath. The word `"feel"` starts at 26f. Hero word `"cinematic."` starts at 30f with a 30f window and settles last. Set `dy = 64`px and `B = 18`px.
- Subtitle (46px sans-serif, 9 words): Start at 34f with a 2.4f stagger, 20f per word, `dy = 26`px, and `B = 9`px. Use tighter spacing and smaller offsets. **Magnitude creates hierarchy, not duration.**
- Stagger instead of queuing: The subtitle starts at 34f, and the main title finishes at 60f. Both sections overlap by 26f. Sequential queuing feels like two beats. Overlap forms one sentence.
- Split by word, not character: Call `text.split(' ')` to assign one span per word. Use `gap:0.32em` on `line` for spacing instead of space characters. Character-level entry fragments the line. Word-level entry gives a spoken cadence.
- Demo layout: Use the paper look (warm white paper, ink, and vermilion). A magazine masthead (`video-shotcraft` wordmark) and footer hairline frame the page. Left-align on a 168px grid: uppercase vermilion eyebrow, 170px serif title, and 46px sans-serif subtitle. A 760px issue number at 5% ink drifts slowly in reverse for parallax. The text layer zooms slowly `1→1.03` (`smooth`). The footer hairline draws from 72f to close the hold segment.

## Parameters
| Parameter | Typical Value | Behavior |
|-----------|---------------|----------|
| Word stagger | Main 4f / Subtitle 2.4f | 3–4f gives a clear word-by-word pace. Below 2f enters together without stagger. Above 8f makes viewers count words. |
| Word entrance window | Main 22f (hero word 30f) / Subtitle 20f, `EASE.out` | Below 10f feels abrupt. Above 30f drifts slowly and delays the sentence. |
| y offset | Main 64px (≈0.38em) / Subtitle 26px | Unequal offsets establish hierarchy. Below 0.15em disappears. Above 0.6em slides from outside the frame. |
| blur channel | Main `(1-p)·18`px / Subtitle `(1-p)·9`px | Creates the controlled feel. Removing blur degrades to a plain fade and rise. Above 12% of font size blurs into blobs. |
| Title-subtitle overlap | Main 10f–60f / Subtitle 34f–80f | A ~26f overlap unifies both lines into one sentence. Starting after the title finishes splits them into two beats. |
| Font size and weight | 170px serif 400 vs. 46px sans-serif 400 | Keep at least a 2x size ratio for hierarchy. With equal weights, separate by font family. Weight 600+ competes with the main title. |
| Closing hold | Subtitle finishes at 80f, ~40f tail (only slow zoom and footer line finish) | If static hold stays below 8f, the shot cuts before viewers finish reading. |

## Known Pitfalls
- The demo uses placeholder text. These parameters are initial values, not final production settings. Verify them with real assets before first production use.
- **Match word count closely when replacing text.** Demo uses 5 main words on 2 lines and 9 subtitle words. Total stagger equals `gap × word count`. Doubling word count pushes the last word into the closing hold. Above 8 words, reduce `gap` to 2–2.5f.
- All three channels must share one `p` value. Separate easing expressions desynchronize, leaving words stopped while still blurred.
- Split Chinese text manually into semantic segments. `split(' ')` returns one block on Chinese text. Divide into 3–5 spans instead of single characters.
- Each line uses an absolutely positioned `flex` row on a 168px left grid, with `gap` instead of spaces. Keep line 1 under ~1450px wide (~17 chars in 170px serif), or it collides with the issue number.
- This is a **low-energy default card** with a different role from glitch or wheel cards. It should coexist with them in one video. Use heavy techniques for hero moments and this card for all other titles.

## Reference Source
demos/typography/blur-slide/
(BlurSlide.tsx)
