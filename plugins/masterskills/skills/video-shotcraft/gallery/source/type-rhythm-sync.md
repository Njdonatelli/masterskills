---
name: type-rhythm-sync
summary: "Two audio-synced text modes: font-weight-pump thickens strokes on drum hits and rebounds. karaoke-fill-sync colors words sequentially in sync with narration."
use: Titles or taglines locked tightly to audio. Use Variant A for music beats (drums) and Variant B for spoken narration (word by word).
duration: A `FontWeightPump` 165f / B `KaraokeFillSync` 150f, A `14f`/beat at 128 BPM (9–13f decay), B `18–33f`/word
energy: A High (club pulse) / B Medium (reading guide)
tags: rhythm
---

## Intent
Earlier typography cards control entry motion rather than keeping on-screen text alive with audio. Variant A turns a headline into a bass instrument whose strokes thicken and rebound on kick drums. Variant B turns taglines into guided captions where each word fills with color left to right as narration speaks it. Both share one rule: **lock glyph positions and animate weight or color only**, with zero offset, entry, or exit.

## Two Variants
| Variant | Method | Use Case |
|---------|--------|----------|
| A `font-weight-pump` | Thin text thickens to black weight on drum hits (`fontWeight` curve) and decays over `9–13f`. Accent beats widen `6%`. Bar 2 adds top and bottom outline echo rows, and drop locks into a bold gradient poster. | Music-driven high-energy sections where titles act like a subwoofer. |
| B `karaoke-fill-sync` | On a light ground, two tagline lines (`"FRAME MOTION / CRAFT SHOTS"`) fill left to right at speech pace. Active words turn accent color and settle to ink above a tracking underline. | Narration callouts and guided multi-word taglines. |

## Parameters
| Parameter | Typical Value | Behavior |
|-----------|---------------|----------|
| A pulse envelope | `env=(1−t/D)^0.8` (`t` = frames since hit, `9f` center to `13f` outer, `0` when `t≥D`). Interpolate `fontWeight` `250+650·env` (SF Pro variable). Lock glyphs in **weight-900 slots** so thin strokes show gaps without reflow. Fallback: snap `300↔900` at `env>0.15` + `-webkit-text-stroke`. | Pre-allocating weight-900 slots prevents glyphs from colliding at peak stroke. |
| A beat map | `128 BPM` at `14f`/beat (`16/30/…/114`) + bar 9 drop (`128f`). Beat 1 of each bar adds `scaleX = 1+0.06·env` and pink tint. Drop hits `900` and settles at `780` with purple-to-pink gradient and light band. | Beat spacing must exceed max decay (`14>13`). Overlapping beats resemble stuttering. |
| A echo rows | From bar 2, add `2px` outline rows above and below lagging `2f`. Push `26px` per beat (`60px` on drop before return). | Escalate by adding layers rather than wider swings. Echoes in bar 1 leave zero room to build. |
| A beat meter | Bottom `8+1` step sequencer (two bars + `DROP` pad), active pad brightens and scales `12%`, passed pads stay dimly lit | Without this grid, muted previews and stills hide beat lock. Animate pads and text only, not full-screen camera pumping. |
| B word cues | `[start,end]` frame ranges per word, linear fill inside word, `4–10f` breath pauses between words | Drive timestamps from narration markers. Equal spacing sounds mechanical. |
| B demo timing | `FRAME` 20–38, `MOTION` 42–75 (slow long word), `CRAFT` 85–103, `SHOTS` 107–130, `0–19f` prep, `130–149f` hold | Longer windows for long words mimic human speech pace. |
| B fill method | Two stacked layers per word: `13%` ink base + top `mask-image: linear-gradient(90deg, #000 e−4%, transparent e+4%)` (`e=p·108−4`, or `clipPath: inset(0 (1−p)·100% 0 0)`). Active word turns accent and dims to ink over `10f`. | Per-word stacks avoid pixel-width tables that drift across full lines. |
| B underline guide | `8px` rounded bar under active word (accent), width `p·100%`, retracts left to right in `6f` when done | `4px` light gray vanishes in 1080p thumbnails (caught in batch renders). Clear line after reading. |
| B voice wave | `48` vertical bars beneath tagline reacting to speech, dropping at breaths, tinting read segment accent | Without this waveform, muted previews hide speech alignment. |
| Closing hold | `≥20f` static after final beat returns to `0` (A) or final word fills (B) | R1 breathing verdict. |

## Known Pitfalls
- The demo uses grayscale and placeholder assets. These parameters are initial values, not final production settings. Verify them with real assets before first production use.
- Both variants depend strictly on audio. Lock Variant A hits to drum frames and Variant B spans to spoken word bounds (`sound-design.md §4.5`). Without audio, A looks erratic and B looks arbitrary.
- Variant A relies on variable fonts (macOS SF Pro) to interpolate `wght` smoothly. Missing variable support snaps across coarse weights. Verify renderer font support or enable the stroke fallback.
- Use Variant A at most once per video (P4), because pumping headlines steal focus aggressively.
- Limit Variant B to `≤6` words per screen. Longer taglines make fill speed unreadable. Split lines or shots instead.

## Reference Source
demos/typography/type-rhythm-sync/
(FontWeightPump.tsx / KaraokeFillSync.tsx)
