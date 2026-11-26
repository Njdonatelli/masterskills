---
name: gradient-transition
summary: The backdrop shifts continuously across linear, radial, and conic CSS gradients by animating angle, color stops, center, and radius per parameter.
use: Continuous atmospheric backdrop motion supporting static typography or minimal UI layouts without stealing foreground focus.
duration: Approx. 6.7s (200f at 30fps: linear 0-2.3s, radial 1.9-4.4s, conic 3.9-6.7s)
energy: Low (pure backdrop motion leaving energy headroom for foreground elements)
---

## Intent
Treat CSS gradients as animated parameter sets rather than static images. Within any gradient family, animating angles, stops, centers, and radii creates continuous motion. Narrow cross-fades bridge transitions between linear, radial, and conic modes to form an active backdrop beneath quiet foreground layouts.

## Motion Core
- Stack three gradient layers (one per type) with narrow `12-14f` cross-fades while outgoing and incoming gradients stay actively moving.
- Linear phase (`0-68f`): rotate angle `18 deg -> 198 deg` (`EASE.swift` `in-out`) with three lightness tiers (`64 -> 40 -> 7`). Interpolate HSL channels separately via `mixH` (avoiding gray RGB midpoints) so contrast makes angle sweeps visible.
- Radial phase (`56-132f`): shift center `(24%,72%) -> (68%,38%)` while expanding radius `48% -> 80%` against near-black outer stops. The light glides across space.
- Conic phase (`118-200f`): rotate a continuous `A->B->C->A` three-stop cycle (violet, magenta, ice blue) `from 0 -> 250 deg` on a long `ease-out` deceleration. Anchor behind right-of-center (`64%,54%`) with darker outer and text-side edges.
- Low-res canvas optimization: render all three layers inside a `480x270` box scaled `4x` (`transform: scale(4)`). Scaling softens edges naturally, runs conic `blur(9px)` (`36px` equivalent) at `1/16` pixel cost, and receives top-level grain to stop banding.
- Demo foreground: pair each phase with one `180px` matching verb (`"Bend light."`, `"Focus it."`, `video-shotcraft` lockup). Display live parameter values in monospace below.

## Parameters
| Parameter | Typical Value | Tuning Notes |
|---|---|---|
| Phase overlap | Start next phase `12f` before prior phase ends | Keeps both layers moving during cross-fade. Zero overlap exposes a handoff pause. |
| Cross-fade | `56-68f` and `118-132f` (`EASE.smooth` `in-out`) | Wider fades show conflicting gradient structures. Narrow fades with motion blend invisibly. |
| HSL interpolation | Independent `h/s/l` `lerp` | Hue jumps over `180 deg` take the long arc (`340->160`). Add `+360` for short paths. |
| Lightness spread | Linear light `64`, mid `40`, dark `7` | Spreads under `20` hide rotating lines behind flat color shifts. |
| Radial drift | Diagonal center shift + `48%->80%` radius | Stationary centers expanding in place feel like breathing rather than traveling light. |
| Conic angle | `from 0->250 deg` (partial turn, long `ease-out`) | Stop short of `360 deg` on one-shot plays to avoid resetting start framing. Use `360 deg` only for loops. |
| Stop palette | Shared violet / magenta / ice-blue loop | Pair bright accents with dark grounding stops so radial glow spots stay distinct. |

## Known Pitfalls
- Place a dark scrim behind foreground copy (`left linear dim` + `vignette` in demo). Bright conic bands otherwise ruin contrast.
- Never pass percentage values to `radial-gradient(circle R ...)`, because CSS rejects `circle 45%` and renders black. Convert radius to pixels for the `480px` canvas or use `ellipse X% Y%`.
- Rebuilding CSS gradient strings every frame triggers paint instead of compositing. Benchmark low-end browsers for live web playback. Remotion server renders safely.
- Limit conic stops to `3`-color `A->B->C->A` cycles for brand focus. Seven-color rainbows look theatrical and unbranded.
- Any single phase works standalone (for example, re-normalizing `0-68f` for a minimal sweeping linear backdrop).

## Reference Implementation
`demos/transition/gradient-transition/GradientTransition.tsx`
