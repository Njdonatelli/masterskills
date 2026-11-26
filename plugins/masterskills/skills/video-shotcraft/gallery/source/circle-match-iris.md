---
name: circle-match-iris
summary: An iris mask expands from the exact center of a foreground circle while the next scene's circular chart locks onto that point.
use: Scene cuts pairing a foreground circle (avatar, icon, round button) with a circular chart or ring in the next shot.
duration: 5.5s / 165f (40f focus + 7f wind-up + 37f ring-match iris + 58f sweep + 47f hold)
energy: Medium-high
---

## Intent
Generic iris wipes open from arbitrary points and express only a page change. Anchor the iris to one real foreground circle that morphs into a matching incoming circle. For example, turn a user avatar into that user's donut chart. Geometric match-cutting binds both scenes through shared form rather than container framing.

## Motion Core
- Concentric lock is mandatory: define one constant center (`CX=540, CY=540` in demo, matching avatar center). Share it across avatar, ripples, `clip-path` circle, incoming ring, and dial ticks. Computing centers separately causes drift.
- Attention lock: dim other rows to `approx. 32%` brightness and brighten the anchor row. Pulse avatar twice with two rings (`18f / 30f`). Advance camera `3%` around anchor origin, and shrink avatar to `0.9` (`40-47f`).
- Ring handoff (solid disc hollowing into ring): at iris open, match incoming stroke width to avatar diameter so it looks like the solid disc. Over `28f` (`expo-out`), expand radius `36->300`, thin stroke to `44px`, and shift solid neon green into a dark track. Drive iris radius as ring outer edge plus accelerating growth (`+2400px`, `54-84f` `ease-in`). The ring visibly opens the mask.
- Outgoing scene advances `1.03->1.22` around anchor center and dims (`ease-in`). Add a drop shadow and early neon rim light along the iris edge so incoming UI layers above outgoing UI.
- Ring sweep (`60-118f`): animate `strokeDasharray = sweep * circumference` from top (`rotate(-90)`) to `87%` with slow start and long tail. Sync the `200px` center counter and leading glow orb in lockstep.

## Parameters
| Parameter | Typical Value | Tuning Notes |
|---|---|---|
| Anchor pulse | `2` pulses `1->1.16` + `2` rings (`18f / 30f`, `22f` each) | Without pre-iris pulses, viewers miss which circle anchors the cut. |
| Ring handoff | Solid disc -> ring: `r 36->300`, stroke `72->44px` (`28f` `expo-out`) | Decoupling ring growth from iris expansion breaks the morph illusion. |
| Iris expand | Ring outer edge + `0->2400px` (`30f`, `bezier(.62,0,.32,1)`) | Under `20f` hides handoff. Center offset over `10px` breaks match immediately. |
| Outgoing recede | `scale 1.03->1.22` + luminance `1->0.45` (`34f` `ease-in`) | Static outgoing layers make the iris look like a pasted sticker. |
| Chart sweep | `60-118f` to `87%`, `bezier(.4,0,.12,1)` + synced counter | Async counters feel disconnected. Under `40f` rushes number reading. |
| Ending | Hold `47f` after sweep ends (`0.06 deg/f` dial drift + arc pulse only) | Follow Rule R1. |

## Known Pitfalls
- Demo uses custom dark neon `video-shotcraft` leaderboard UI (`Scene A` creator rank -> `Scene B` weekly render goal). Verify with real assets on first production use.
- Measure visual circle centers from real captures (excluding padding or margins). Refine constants after inspecting rendered transition frames.
- Foreground anchors must be true circles (`border-radius: 50%`). Squircles or rounded squares expose shape jumps at iris open. Cover non-circular anchors with a matching circular patch first if needed.
- Ensure strong semantic pairing (avatar -> personal stats, app icon -> app metrics). Matching shapes without causal meaning feels gimmicky.
- Follow the one-effect-per-seam rule from `shot-transitions`. Omit extra entrance animations on the incoming scene because this shot animates the chart entry directly.

## Reference Implementation
`demos/transition/circle-match-iris/CircleMatchIris.tsx`
