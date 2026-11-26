---
name: shot-transitions
summary: Three camera-handoff styles matched by energy and seam meaning: flash-cut flash, whip-pan brake, and portal mask-wipe.
use: General cut transitions between adjacent shots. Select one style per seam during storyboarding after ordering shots.
duration: n/a (technique card — allocate frame spans from neighboring shot budgets per table below)
energy: n/a (technique card without standalone energy slot)
---

## Intent
Individual shot cards control their own entrances and endings, yet unmasked cuts leak momentum. Strong launch films (such as Linear Releases, reviewed `2026-07-11`) bridge scene changes using spatial motion, focus handoffs, or dark title holds. Select between white-flash masking, blurred whip panning, and deep element portal expansion.

## Three-Style Selection
| Style | Method | Cut Type |
|---|---|---|
| A. `flash-cut` | Camera pushes across one white flash straddling the cut frame to conceal the page swap. | Interactive drill-down or page-to-page cuts with matched energy. |
| B. `whip-pan` (brake) | Camera whips sideways until middle frames blur illegibly, swaps scenes inside blur, then decelerates along a tail. | Fast sequential feature beats (high energy to high energy) ending on readable UI. |
| C. `mask-wipe` (portal) | One UI card expands into a fullscreen window while the next scene grows from inside it. | Causal drill-down cuts moving from feature overview into feature detail. |

## Parameters
| Parameter | Typical Value | Tuning Notes |
|---|---|---|
| A. `flash-cut` | `assets/lib/FlashCut.tsx`, `from = cut - 5`, `5f` each side | See `type-and-filter` for setup. Reserve flashes strictly for hard cuts rather than decorative glow (Rule Q4). |
| B. `whip-pan` (brake) | Hold `>=20f`, travel `70%` in `30%` time (`~300px/f`), then decelerate `30%` over `~48f` via one velocity curve (`SpeedBlur`, cap `64px`). Demo drives counter `No 02->09` and `1.2x` target lift. | Keep tail deceleration under `60f` so it never steals the next entrance. Span enough distance to reach `>=300px/f` blur. Align both scenes on one horizontal Y axis. Avoid `CameraMotionBlur`, which tints 8-bit UI yellow. |
| C. `portal-wipe` | Lift card (`-10px`, `1.03x`), expand `40f` (`bezier(0.7,0,0.3,1)`), scale inner scene `~0.42->1` on shared `t`, fade card over `28%`. Use `2` parallax layers (`0.08/0.3`, zero blur), hold `>=30f`. | Drive portal and inner scene on the exact same `t` curve to prevent slip. Over `2` layers or `0.85` spread with blur failed review. Stop parallax completely after arrival so text stays sharp. |

## Known Pitfalls
- Assign transition styles per seam during storyboarding (`key motion` column) and subtract transition frames from shot budgets early (Rule R3).
- Never stack multiple transitions on one seam (such as adding a flash onto a whip pan or portal wipe).
- Style B and C values started from placeholder tests plus real-asset verification (`PortalWipeV2.tsx`, `WhipBrakeReal.tsx`). Follow concrete user review rulings if conflicts appear.
- For Style C, render the clicked card's true detail world inside the portal at `2x/4x` resolution (Rule Q2). Unrelated worlds break logic.
- Style C baselines come from custom `video-shotcraft` `Workspace` UI. Verify with real captures in production.

## Reference Implementation
Style A: `template/src/aifl/Main.tsx` (`assets/lib/FlashCut.tsx`)
Style B (`whip-pan` brake): `demos/transition/shot-transitions/WhipBrakeReal.tsx`
Style C (`portal-wipe`): `demos/transition/shot-transitions/PortalWipeV2.tsx`
