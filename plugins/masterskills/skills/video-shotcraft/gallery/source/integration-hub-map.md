---
name: integration-hub-map
summary: An old page flips 180° in one sweep (with brief edge flash) into a new hub page. Five app icons appear together on one frame, then five rainbow light pipes connect together with flowing pulses.
use: Integration or ecosystem sections ("one product connects everything"), version-upgrade pivots, or dark neon feature peaks.
duration: About 0.5s windup + 1.2s fast flip + 0.7s connect + 1.5s pulse hold, total 4.5–5s
energy: Medium-High (flip delivers impact, flowing pulses sustain post-landing energy)
tags: effects
---

## Intent
Flipping a card signals a new era as an old page turns `180°` into a central hub. Use a full flip rather than a partial tilt. Execute it swiftly with tail braking in one turn without mid-turn stalls. (Reviews rejected edge pauses and harsh `linear` turns.) Flash the `90°` edge briefly (`1–3f` pulse, long edge glows failed review). Connect the ecosystem in **two synchronized beats**. Five icons pop together (beat 1), then five pipes draw together (beat 2) so everything unites at once. Continuous pipe pulses supply life after landing.

## Motion Core
- Card flip: `rotateY 0→180°` over `35f` on `Easing.out(cubic)` using a two-sided card (old page front, new hub back). Cover 80% of the turn in the first 41% of time for soft landing.
- Edge flash: `2f` bloom pulse near `90°` (`0→1→0.25→0`, returning to `0` within `4f`).
- Two-beat connect: five icons appear together on `tIcon` (`flip end + 3f`). Then all five pipes start drawing together `+10f` later (`tPipe`) and finish simultaneously in `9f`.
- Flow pulses: bright dashed pulses cycle continuously from icon to hub at ~`4.6px/f` with staggered phases. Add subtle breathing on the connected hub page.
- Background: dark violet grain with emerging neon rectangular accents.

## Parameters
| Parameter | Typical Value | Behavior |
|-----------|---------------|----------|
| Flip duration | `35f` (reviews rejected `70f` as twice too slow) | Below `24f` hides the two-sided flip. Reserve ~60% of time for the final 20% landing angle. |
| Flip curve | Monotonic `ease-out`, zero stalls | Edge pauses and segmented curves failed review, as did mechanical `linear` starts and stops. |
| Edge flash | `2f` pulse, `4f` decay | Reviews rejected extended edge glow. Keep strictly to one quick flash. |
| Two-beat pacing | Icons sync on `tIcon` → `+10f` pipes sync on `tPipe` | Two staggered drafts failed. Review required simultaneous entry followed by simultaneous connect. Gaps `<6f` merge into one beat. |
| Pipe draw | `9f` synchronized completion | `18f` felt slow. Normalize draw progress by each pipe length so all pipes arrive on the same frame. |
| Flow pulses | ~`4.6px/f` loop, staggered phase | Static lines lacked data flow. Equal phases resemble blinking lines. |

## Known Pitfalls
- The demo uses grayscale and placeholder assets. These parameters are initial values, not final production settings. Verify them with real assets before first production use.
- Review history locked the two-beat synchronous timing after rejecting staggered pipes twice and staggered icons once. Simultaneous arrival defines this card's rhythm.
- Separate role from `glow-flyline-moves`: that card highlights flyline light effects themselves, while this card structures a flip-connect-flow story.
- Separate role from `canvas-materialize-moves`: that card makes workspace elements tangible, while this card tells a page-replacement upgrade story.
- SVG pitfall: strict horizontal or vertical `<line>` elements have zero bounding-box height or width (`bbox=0`). This silently breaks SVG filters and `objectBoundingBox` gradients (which hid three pipes in tests). Define per-pipe gradients with `gradientUnits="userSpaceOnUse"`.

## Reference Source
demos/ui-entrance/integration-hub-map/
(IntegrationHubMap.tsx)
Source clip: clickup-30.mp4
