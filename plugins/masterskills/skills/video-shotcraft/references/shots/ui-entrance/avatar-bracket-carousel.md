---
name: avatar-bracket-carousel
summary: "In a \"Your ___ agent\" layout, a fixed bracket holds center while avatars scroll by three springs. Center avatars grow sharp, outer avatars shrink and blur, role chips swap, and brackets pulse 7%."
use: "\"One slot, multiple roles\" feature lists, or hero taglines for team, persona, or preset tools."
duration: About 5.2s (156f@30fps)
energy: Medium (three even switches set a steady beat, and bracket pulse adds the sole accent)
---

## Intent
Listing four roles across four lines creates a plain table. Packing those roles into one sentence slot turns the line into one claim backed by four examples. Keep the sentence still while only the slot changes. The fixed four-corner bracket locks viewer eyes onto the `92×92` frame. Four swaps then appear as **one active slot** instead of four passing avatars.

## Motion Core
- Accumulate continuous position `pos` across three springs: `[0.24, 0.46, 0.68].forEach(s0 => pos += seg(t, s0, s0+0.14, k => E.spring(k, 0.25)))`. Continuous `pos` computes exact slot distance per frame instead of integer jumps.
- Derive four channels from `d = |k - pos|`: `scale = max(0.5, 1-d*0.38)`, `opacity = max(0, 1-d*0.62)`, `blur = min(3, d*2.4)`, and `translateY = (k-pos)*76`. One distance value synchronizes entry and exit without extra timelines.
- Stack all queue nodes on the `0×0` anchor inside `slot` (`left:-29px, top:-29px`). Shift vertically with `(k-pos)*STEP`. Off-slot avatars continue to render behind opacity and blur.
- Layer initial queue entry over rotation: `el.style.opacity = op * seg(t, 0.02+k*0.03, 0.12+k*0.03)`. Four avatars stagger by `0.03` within `0.15` to form the queue. This term then stays at `1` while rotation runs.
- Drive role chips from `pos` on a steeper slope: `opacity = max(0, 1-|k-pos|*2.2)`. Slope `2.2` vs. avatar `0.62` clears chips past `0.45` steps. Two text labels never overlap on screen.
- Bracket pulse: compute `breath = Σ sin(seg(t, s0, s0+0.1) * π)`. Clamp via `min(1, breath)` and add `0.07` to `scale` so pulses peak mid-switch and return to `0`.

## Parameters
| Parameter | Typical Value | Behavior |
|-----------|---------------|----------|
| Switch points | `0.24 / 0.46 / 0.68`, step `0.22` (≈34f / 1.14s) | Sets read time per role. Below `0.12` prevents label reading. Above `0.3` breaks metronome rhythm. |
| Switch travel | Window `0.14` (≈22f), `E.spring(k, 0.25)` | Uses 64% of step and leaves ~12f static hold. Damping `0.25` rebounds once. Lower damping shakes into the next beat. |
| Step pitch | `STEP=76px` (`92px` box, `58px` avatar) | Must exceed avatar width so circles never touch. `76/92` keeps neighbors visible at box edges to mark a queue. |
| Scale falloff | `1 - d*0.38`, floor `0.5` | Shrinks to `0.62` at one step. Steeper slopes clamp early at `0.5` and form two flat sizes. |
| Opacity falloff | `1 - d*0.62` | Drops to `0` past `1.6` steps so ~3 avatars show. Lowering slope to `0.3` reveals all four and weakens bracket focus. |
| Blur falloff | `d*2.4`, cap `3px` | Adds depth cues (~`2.4px` at adjacent slots). Above `4px` blurs neighbors into flat blobs. |
| Label falloff | `1 - d*2.2` | Must drop faster than avatar `0.62`. Otherwise two text labels overlap in half-opacity. |
| Bracket pulse | Window `0.1`, `sin(·π)` × `0.07` | `7%` feels like a mechanical lock. Above `15%` steals focus from avatars. |

## Known Pitfalls
- Four avatars match three switches so `pos` lands at `3` (last item). If adding a fifth avatar, add a fourth switch before `0.86` for hold time. Otherwise the last avatar never enters the box.
- Switch points sit in two hardcoded arrays (`pos` sum and `breath` sum). Update both arrays together when editing timing. Otherwise bracket pulses desync from avatar moves.
- Only `0.09` separates entry stagger end (`0.15`) from switch 1 (`0.24`). With 5+ avatars, `0.12+k*0.03` ends later. Delay the first switch to match.
- Avatars use white line icons over gray gradient discs. Reserve accent color for the 4 SVG corners and one chip dot. Keep that color rule when adding real avatars so portraits never steal accent focus.
- Four SVG bracket paths assume a fixed `92×92` viewBox (`M4,26 L4,4 L26,4`, etc.). Re-export path coordinates when resizing the box to prevent stroke distortion.
- `"Your ___ agent"` (demo: `video-shotcraft` roles `Director / Editor / Animator / Sound`) centers via `flex + gap:22px` around a `92px` slot so text never reflows. Check left and right text widths in Chinese so the slot stays centered.

## Reference Source
demos/ui-entrance/avatar-bracket-carousel/
(AvatarBracketCarousel.tsx)
