---
name: radial-ripple-phone-chips
summary: Four concentric sand circles breathe out of phase while a center phone feed scrolls steadily and two white feature chips spring outward and float
use: Mobile product "here it is" freeze frames, split two-feature callouts, and opening or closing product overviews
duration: ~5.6s (168f@30fps)
energy: Low (calm breathing pace sustained by out-of-phase background ripples)
---

## Intent
Keep a centered mobile device looking alive with minimal motion.
Concentric rings create gentle breathing depth, steady feed scrolling proves live UI, and side chips name two features.
Keeping all three motion layers subtle avoids visual clutter and dead static frames.

## Core Motion
- Build at native `1080p` pixels (no `DesignStage` scale) on warm `sand` tones, showing `video-shotcraft` feed inside a `430×900` phone (`83%` height).
  ShotcraftMark and wordmark rise bottom-left after both chips settle.
- Four solid circles (`2240/1760/1280/840px`, `#dccbb4→#f2eadf`) pulse `scale 1 ± 0.06` over `1.5` sine cycles with `1.7 rad` phase offsets.
- Phone (`12px` titanium bezel, `9px` black rim, `70px` radius, Dynamic Island, buttons, glass sheen) rises `90px` (`0–26f snappy`) as shadows tighten.
- Inside screen: header, hero card, `8` episode cards, and mini-player (`translateY 0→-560px` at constant speed over `t 0.08→0.98`).
- Chips pop via `springAt(t0, damping 13, stiffness 190)` (`scale 0.8→1`, `28px` outward slide, `5f` opacity) at `37f` (left) and `67f` (right).
- Chips blend over `24f smooth` starting `18f` post-pop into gentle `±8px` sine float (`2` cycles).

## Parameter Table
| Parameter | Typical Value | Tuning Notes |
|------|--------|----------|
| Ring sizes | `4` rings: `2240/1760/1280/840px` (`1080p`) | Fewer than `4` leaves gaps. Let the outer ring overflow the frame so it avoids looking like one flat disk. |
| Pulse amplitude | `scale 1±0.06`, `1.5` cycles | Values near `0.1` pump hard instead of reading as gentle water ripples. |
| Phase offset | `1.7 rad` between rings | Zero phase offset scales everything together instead of rippling outward. |
| Phone shadows | `0 4px 10px` + `0 40px 80px -20px` + `0 90px 140px -40px` (`sand.shadow`) | Shadows lift the phone above the rings. Omitting them flattens the stack. |
| Feed scroll | `translateY 0→-560px`, `t 0.08→0.98` constant speed | Easing looks like manual finger drag instead of ambient autoplay. |
| Chip pop | `spring damping 13 / stiffness 190`, `scale 0.8→1`, `28px` shift | Keep damping below `20` so the overshoot pop feels springy. |
| Chip timing | Left `37f` / Right `67f` (`1s` gap) | Synced pops read as static tags. Staggering lets viewers read left then right. |
| Chip float | `±8px`, `2` cycles, `24f` blend `18f` after pop | Float over `~12px` competes with background ring motion. |
| Chip font | `36px / 600` weight + `60px` accent icon circle | Size chips for full-frame `1080p` reading rather than tiny `12–20px` stickers. |

## Known Pitfalls
- Position chips off phone edges (`right: 1920 − PX + CHIP_GAP`, `left: PX + PW + CHIP_GAP`) inside `96px` margins.
- Capture real feed screenshots taller than `560px + screenHeight` so scrolling never exposes blank bottom space.
- Keep card titles inside `~390px` width near `18` chars with `nowrap + ellipsis` so lines never wrap and stretch cards.
- Render solid circles from largest to smallest in DOM order, because reversing order hides inner rings.
- Swap `ACCENT` (`#c4552d` terracotta) once to recolor feed art, progress bars, play buttons, and chip icons.

## Reference Code
demos/effects/radial-ripple-phone-chips/
(RadialRipplePhoneChips.tsx)
