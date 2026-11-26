---
name: word-relay-geometry
summary: "Three benefit words relay with custom geometry: dashed wheel with comet, three interlocking rings, and metallic sheen. Outgoing words shrink and vanish as incoming outlines fill."
use: Three-point benefit claims ("Faster / Tighter / Stronger"), brand value beats, or mid-video momentum segments.
duration: About 6.0s (180f@30fps, three ~60f beats overlapping by 6f)
energy: Medium-High (three advancing beats, continuous geometry motion, background particles, zero static frames)
---

## Intent
Three-point benefit claims often fail as three hard-cut title cards. This relay pairs each word with **custom geometry**. A spinning dashed wheel proves speed (`Faster`), three rings pull tighter (`Tighter`), and a metallic sheen locks into white (`Stronger`). Only word 3 gets sheen and white lock to mark the conclusion. Micro-dust, shared stage lighting, and a three-part bottom bar unify all three beats inside one space.

## Motion Core
- (Demo uses `graphite` dark filmic title card at 1920×1080 native coordinates with `"Faster / Tighter / Stronger"`.)
- Beat schedule: `Faster 2→62f`, `Tighter 56→122f`, `Stronger 116→180f`. Enter in `14f` (`snappy`, `scale 1.06→1`, `10px→0` blur) and exit in `10f` (`ease-in`, `scale 1→0.86`, `0→12px` blur), overlapping `6f` at handoffs. Beat 3 skips exit and holds `22f` after white lock.
- Build each word from three layers (`230px/800`, static Helvetica Neue). `outline` (`-webkit-text-stroke:2px` + transparent fill) lands before solid white `fill` wipes. Apply `padding: 0.08em 0.1em 0.28em` across all layers so `mask` and `background-clip` never clip `g` descenders or right edges.
- First two words wipe fill horizontally via `±7%` soft `mask-image`. Start `10f` after entry over `18f` (`swift`), dropping outline opacity to `0.2`.
- `Faster` geometry: dashed circle (`r=400`, `dash 10 16`) plus outer 120-tick ring (`r=452`, reverse spin). Scales `0.4→1` (`snappy`) over `22f` while spinning `+160°` to brake like a flywheel before steady spin. A 16-segment fading comet arc orbits `r=400` at `7.5°/frame`. Speed contrast sells pace.
- `Tighter` geometry: three solid rings (`r=218`, `pathLength=1`, `dashoffset` trim) rotated `rotate(-90 cx 0)`. Draw in `22f` (`out`) at `0/6/12f` delays with glowing nib dots that vanish at end. At `92f`, spacing contracts `340→300` over `14f` (`swift`). Strokes brighten and four diamond rivets pop (`overshoot`) to confirm lock.
- `Stronger` drops geometry: at `120f`, outline becomes vertical chrome gradient (bright top, dark waist, bright bottom). Across `124→148f`, a warm-champagne white band (`100deg`, `background-size:300%`) sweeps left to right. Across `146→158f`, fill locks pure white with one glow pulse. A floor light band widens (`snappy`) from `0.2` while stage light boosts.
- Below each word, `40px` sublines rise word by word (`video-shotcraft` claims in demo). Top-left `01 / 03` counter, top-right mark, and bottom 3-step bar anchor layout. Camera zooms smoothly `1→1.025` throughout without jitter.

## Parameters
| Parameter | Typical Value | Behavior |
|-----------|---------------|----------|
| Beat slots | ~`60f` each, `6f` overlap | ~`2s` per word gives minimum time to read text and geometry. Overlap `<3f` resembles a hard cut. `>12f` clashes two words. |
| Entry / exit | Enter `14f` `snappy` / Exit `10f` `exit` | Short exits keep departures decisive. `out` curves on exit look reluctant. |
| `outline→fill` | `18f` `swift`, `±7%` edge, `0.2` leftover outline | Faint outline echo adds depth instead of flat `0`. Over `30f` resembles a progress bar. |
| Dashed circle | `r=400`, `dash 10 16`, `scale 0.4→1`, `+160°` braking spin | Braking spin proves speed. Scale above `0.7` hides growth. |
| Comet arc | `7.5°/frame`, `16` fading segments | Must orbit `8x+` faster than the ring to convey speed contrast. Below `8` breaks tail into dashes. |
| Trim draw | `6f` stagger per ring, `22f` draw each | Phase lag creates sequential interlocking. Simultaneous draw resembles three unrelated rings. |
| Interlock squeeze | Spacing `340→300` (`14f` `swift`) + intersection rivets | Offset below `20px` disappears. Above `60px` crowds all three rings together. |
| Metallic sheen | `100deg`, `background-size:300%`, `24f` `smooth` | `300%` confines white band to a narrow highlight. Keep chrome gradient underneath so text avoids flat gray before sweep. |
| White lock | `12f` + glow pulse + floor light band | Sole concluding reward in the shot. Removing it makes all three words equal without payoff. |
| Type & colors | Words `230px/800`, sublines `40px`, geometry `rgba(236,238,244,.42)`, `graphite` dark ground | Keep geometry dimmer than text so geometry stays subordinate. |

## Known Pitfalls
- The demo uses grayscale and placeholder assets. These parameters are initial values, not final production settings. Verify them with real assets before first production use.
- **Keep all three words short and grammatically parallel.** Demo uses `6–8` letter comparatives. Ring radii and spacing use fixed coordinates. Long words pierce the dashed circle or overlap rings unless you update `r` and spacing.
- `-webkit-text-stroke` requires Chromium or WebKit. Firefox renders outlines invisible until fill wipes. Verify preview browsers even though Remotion uses Chromium.
- Normalized `pathLength=1` fails on `<circle>` in some older browsers and draws the full ring at once. Check one test frame in your target renderer first.
- Exit trim subtracts exit progress directly from entry trim. Slots shorter than `40f` erase rings before drawing finishes.
- Sheen and white fill stack as separate DOM nodes swapped by opacity. Insufficient window overlap flashes `1–2` semi-transparent gray frames.
- Grant the metallic lock upgrade strictly once on word 3 (P4 rule). Giving sheen to all three words kills hierarchy. Sync 3 entry hits on audio, placing one distinct accent hit on the final white lock (`sound-design.md`).

## Reference Source
demos/typography/word-relay-geometry/
(WordRelayGeometry.tsx)
