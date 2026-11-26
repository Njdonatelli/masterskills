---
name: glass-pill-dictation-typing
summary: A fixed-width glass pill enters slightly oversized and settles, typing speech text as its warm inner and ambient glow clears to frosted glass
use: Voice or AI input bar openings, "speak to it" UI cues, and quiet pauses between high-energy segments
duration: ~3.3s (100f@30fps)
energy: Low (quietest pause in a film, driven solely by fading glow)
---

## Intent
Tell one small story through **light yielding to text**.
While idle, the input glows warmly waiting for speech.
As spoken words type across it, that glow recedes until neutral frosted glass remains.
In `3.3s`, execute only three beats: appear, type, and dim light.
Skip extra bounces or color shifts so this beat works as a calm rest.

## Core Motion
- Fixed-width pill (`1240×132`, `66px` radius, `padding: 0 20px 0 58px`, `56px` text, `92px` wave button) keeps steady width while typing.
- Entry: `scale 1.25→1` (`20f snappy`), `opacity 1` by `2f`, and `6px→0` blur over `14f` so it drops from near the lens.
- Glass material: `backdrop-filter: blur(26px) saturate(1.3)`, white top gradient, `1.5px` white border, specular edge, inner shadow, and two warm floor shadows.
- Inner gradient (`linear-gradient(90deg, α0 → α.18 @38% → α.62 @78% → apricot α.95 @100%)`) plus a bottom-right `screen` glow stays inside the pill.
- Typing: cursor leads at `f2`, text types linearly at `2f/char` from `f8` across `28` chars, and cursor clears over `f66–74`.
- Light fade `g = 1 − smooth(f10→f72)` drives four targets together: inner gradient, sun orb, floor glare, and wave button (`60g px` glow).
- Five wave bars (`[30,16,24,13,20]` heights) breathe gently by `±2.4·sin(f·0.5 + i·1.7)`.

## Parameter Table
| Parameter | Typical Value | Tuning Notes |
|------|--------|----------|
| Fixed width | `1240px` (`~1.8×` sentence width) | **Core rule**: resizing width makes the bar look like a tag chip instead of an input bar. |
| Entry scale | `scale 1.25→1`, `20f snappy` | `1.25×` drops cleanly into focus. Values near `1.5×` feel like a sudden popup. |
| Opacity timing | Hit `1` within first `2f` | Fading alongside scale softens the physical landing weight. |
| Inner light | `90deg`, `0 → .18@38% → .62@78% → .95@100%` | Keep glow inside the pill. Strong outer glow reads as a badge instead of input standby. |
| Typing pace | `28` chars, `2f/char` linear from `f8` | Adding pauses reads like a delay. Dictated speech types at an even pace. |
| Light fade | `1 → 0` (`f10→f72 smooth`) synced to typing | Syncing light fade with typing carries the entire cause-and-effect link. |
| Backdrop sync | Sun orb `0.15+0.6g`, floor glare `0.22g` | Light stages hide fading inner glow unless ambient stage glow dims with it. |
| Wave bars | `5` bars, `±2.4px` breath | Amplitudes reaching `6px` read as active recording instead of idle standby. |
| Cursor timing | Lead at `f2`, clear `f66–74` | Showing the cursor before text signals an active ready input box. |

## Known Pitfalls
- Place warm background orbs behind the pill in one stacking context so `backdrop-filter` blurs real color instead of white.
- Keep light-stage apricot high (`.95`) and fade ambient glow in sync. On dark themes, darken the stage and lower glow color without changing curves.
- Wave bars loop outside `g`. Tune wave frequency to an integer multiple of `2π / duration` for clean loops.
- Keep the `1e-6` epsilon in `floor(p·len + 1e-6)` so floating-point math never drops the final char.
- Recolor only `WARM` and `APRICOT` to adapt inner gradient, outer glow, backdrop sun, and button colors to a new brand.
- Scale fixed pill width (`~1.8–2×` sentence width) and typing window when changing sentence length.

## Reference Code
demos/interaction/glass-pill-dictation-typing/
(GlassPillDictationTyping.tsx)
