---
name: stroke-segment-build
summary: Disconnected title strokes ignite in scrambled order while staying unreadable for 70% of the shot, then lock readable at peak.
use: Suspenseful product-name or hero-number opening reveal. Limit to 1 per film when delayed recognition beats type assembly.
duration: 165f (5.5s total: full illumination at f105 followed by 2s hold)
energy: Low start to medium finish (suspense curve peaking at full reveal)
tags: typography
---

## Intent
Inspired by the *Alien* title sequence, this card reveals type by energizing disconnected fragments rather than tracing continuous strokes. Scrambled segments leave viewers seeing abstract shapes for `70%` of runtime. Then final key strokes fire and reveal the word. Delayed recognition drives suspense, controlled by how long illegibility lasts and how late key strokes arrive.

## Motion Phases
| Phase | Frame Range | Content |
|---|---|---|
| 1. Dark stage | `f0-12` | Deep violet wall holds static under faint ambient light (avoid pitch black). |
| 2. Scrambled ignite | `f12-72` | First `13` segments fire on an `ease-out` stagger (`9f->3f` gaps). Each runs `7f` flicker (`on-off-on-half-on`), then holds `0.58`. |
| 3. Breath hold | `f72-86` | `14f` pause with zero new segments and faint electrical hum creates peak suspense. |
| 4. Key strokes | `f86 / f93 / f99` | Three key strokes land across three beats: lower spine of `S`, crossbar of `H`, bottom bowl of `P`. |
| 5. Reveal | `f105` | All tubes jump `0.58->1.0` with a `1.25` letter-shaped bloom surge, `scale 1->1.02`, lighting wall and floor. |
| 6. Hold | `f113-165` | Subtitle rises into static hold while camera advances `1->1.035` gently. |

## Parameters
| Parameter | Typical Value | Tuning Notes |
|---|---|---|
| Segment split | `16` segments across `4` letters (`260x400`, `30px` tube, round caps, `4%` gaps) | Fewer segments shorten suspense. Too many read as noise. Split `S` into two opposite `3`-part arcs. |
| Ignition order | Scrambled across letters, holding key strokes (`S` spine, `H` bar, `P` bowl) for last `3` steps | Sequential ignition kills suspense. Early key strokes reveal the word prematurely. |
| Timing curve | Sparse to dense (`9f->3f`, `stagger(..., EASE.out)`), `14f` pause, three `7f/6f` beats | Uniform steps lack tension. Pauses under `8f` disappear. Over `20f` feel stalled. |
| Illegible window | First `13` segments (`approx. 60%` duration) stay unreadable | Check mid-phase QA frames. Reorder segments if you can guess the word early. |
| Dim to full | `0.58` suspense level, `1.0` reveal + `1.25` surge | Suspense above `0.8` weakens full-power contrast. |
| Reveal pulse | `scale 1.02` + bloom surge | Neon tubes mount onto walls, so large scale shifts look fake. Put punch into light. |
| Wall bounce | `ambient = 0.12 + 0.5*lit_ratio + reveal_surge` | Wall light follows lit tube count physically. Constant wall light weakens ignition beats. |
| Floor reflection | Vertical flip at floor line, `blur 5px`, `opacity 0.42`, vertical fade mask | Apply fade mask before flipping so nothing leaks above floor line. |
| Unlit state | Omit unlit segments conditionally (never `opacity 0`) | Prevents hidden shapes from leaking silhouette or breaking static holds. |

## Known Pitfalls
- Demo tuning used a dark `aurora` neon sign. Recalibrate ignition curves and dim levels when using LED segments or glowing outlines.
- Use light gray for secondary copy on dark walls. Demo v1 used dark gray top copy that vanished during `P1` self-review.
- Never fake reveal bloom with a radial dot at center, which creates an artificial hotspot. Surge the letter-shaped glow itself.
- Floor reflections render the entire sign twice with two SVG blur passes, doubling frame render cost. Drop reflection first if render speed slows.
- Restrict words to `4-6` letters. Longer words complicate illegibility and multiply segment count.
- Choose recognizable real words (brand names, `SHIP`, `LIVE`) so recognition hits immediately.
- Sound: pair ignitions with sparse short electrical ticks decreasing in volume. Keep only low hum during pause. Anchor one `impact` and optional `riser` on reveal.

## Reference Implementation
`demos/opening/stroke-segment-build/StrokeSegmentBuild.tsx`
