---
name: flying-words
summary: Twenty-two keywords sit on a flat ellipse by golden angle and fly forward along z past the camera. Opacity follows a [0,1,0.5,0.2,0] life curve across 2 full cycles for an exact loop.
use: Motion backgrounds for keyword clouds or feature lists, high-density intro or outro beds, or deep-space transitions.
duration: About 6.0s (180f@30fps, 2 full loops, exact repeat)
energy: High (continuous 3D motion across the frame with zero static frames)
---

## Intent
Static word clouds look dated and crowded. A word tunnel spreads those same keywords **along the timeline**. They spawn in the distance, grow, and pass the camera. Viewers read only three to five words at once, yet perceive high volume. Because this is a background layer with a static camera, foreground titles or UI overlay without conflict. Swap the word array for project keywords without altering motion logic.

## Motion Core
- Perspective (in 480 design space): `perspective:1100px` with words advancing linearly along z from **−1750 to +800px**. Positive z passes the camera plane, creating the fly-past feel. Demo renders at 1920px (`×4`): `P=4400`, z `−7000→+3200`, and computes projection manually via `s = P/(P−z)` (matching CSS perspective).
- Golden-angle layout: `a = i·2.39996 + rand(i·7+1)·0.8` and radius `r = 82 + rand·165` (native `×4`: `330 + rand·660`). Multiply y radius by `0.6` to flatten into an ellipse that avoids center and prevents crowding.
- Life curve `OP=[0,1,0.5,0.2,0]` at `OT=[0,0.25,0.6,0.85,1]`. **Brighten fast in quarter 1. Dim to 50% mid-travel, and trail to 0 at exit.** Dimming mid-range stops words from blocking foreground titles.
- Outward drift `drift = 0.5 + u·1.35`: distant words cluster near center and spread outward as they approach, reinforcing depth along z.
- Near-plane defocus: apply linear blur for `u > 0.86` proportional to `(u-0.86)` to mask giant text edges near the lens. Convey speed via directional trailing along `-v` (demo uses 6 decaying `text-shadow` ghosts, far cheaper than SVG filters). Add atmospheric haze defocus on the first 22% of depth.
- Demo adds two depth references locked to tunnel motion. Ten elliptical hairline rings thicken and vanish up close. Fifty-six dust motes stretch along radial velocity (`2.6f` travel length). Tunnel rolls gently by `±2.5°·sin(2πt)` so start and end align.
- Foreground: demo centers static typography (monospace eyebrow, 112px title, radial dark vignette). Words entering the title ellipse drop to 20% opacity to prove non-competing layering while keeping the loop intact.
- `CYCLES = 2` is an integer cycle count. With `t = frame / DURATION`, the frame after the end equals frame 0 for exact looping. Assign phases evenly as `ph = i/N` with deterministic spawns. A center electric-blue glow pulses twice via `opacity = 0.82 + sin(t·4π)·0.14` to anchor the vanishing point.

## Parameters
| Parameter | Typical Value | Behavior |
|-----------|---------------|----------|
| Word list | 22 words, size `20 + rand·16`px (20–36, native 64–120), 700 weight + 6 serif italic accents | Word count binds to `i/N`. Below 12 looks sparse. Above 30 crowds near words. Size variance adds depth, whereas equal sizes look flat. |
| Depth range | z −1750 to +800px, perspective 1100 (native `×4`) | Starting past −2500 makes distant words unreadable. Stopping before 0 halts words before passing the lens. |
| Drift factor | `drift = 0.5 + u·1.35` | Below 1 erupts from center like an explosion. Above 2 exits frame too early like a fountain. |
| Life curve | `[0,1,0.5,0.2,0]` at `[0,0.25,0.6,0.85,1]` | Mid `0.5` yields space to foreground elements. Full brightness steals focus. Dropping to 0 early empties the tunnel. |
| Cycle count | `CYCLES = 2` (must be integer) | Fractional cycles break alignment between `t=1` and `t=0`. Higher counts speed word travel. |
| Near blur | Linear defocus above `u>0.86` + velocity trail | Threshold `0.95` exposes harsh giant edges. Factor above 40 turns final frames into solid color blobs. |
| Color palette | Demo (`midnight`): three cool whites `#f2f5ff/#c3cbe2/#8a95b5` + 4 electric-blue accents `#86a8ff`, center glow | Light glowing text on dark ground defines this look. White backgrounds break the effect without full re-theming. |
| Center glow | ~1040×720 radial gradient, 2 breaths per clip | Removing it leaves no focal point. Match breathing frequency to `CYCLES` so beats align. |

## Known Pitfalls
- The demo uses grayscale and placeholder assets. These parameters are initial values, not final production settings. Verify them with real assets before first production use.
- **Match word count and word length near demo range.** Demo uses `22` words of `4–9` letters each. Phase distributes via `i/N`, so changing word count shifts density. Chinese glyphs are over twice as wide as English letters. Reduce font size accordingly, or near words fill the frame.
- `CYCLES` must stay an integer so start and end frames match. Adjust transit speed with integer cycle counts only.
- Use strictly as a background layer. Mid-range `0.5` opacity intentionally yields to foreground titles. Full brightness creates visual clutter.
- Dark backgrounds only: `text-shadow` glow and vignette produce half the effect. Light grounds turn blurred words into muddy smudges. Keep all 22 nodes mounted in DOM and animate `transform` and `opacity` only. Never add or remove nodes per frame in Remotion.

## Reference Source
demos/typography/flying-words/
(FlyingWords.tsx)
