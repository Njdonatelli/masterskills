---
name: theme-switch-moves
summary: Two in-place theme switches: theme-sweep-toggle sweeps a glowing diagonal edge, and palette-theme-ripple collapses a command bar into a dark ripple
use: Dark-mode feature demos showing one identical UI switching skins in place rather than cutting to a new scene
duration: A 140f (4.7s) / B 156f (5.2s)
energy: A Medium / B Medium-high (chain cause and effect)
---

## Intent
Show light-to-dark theme switches in place without cutting scenes.
Style A (`theme-sweep-toggle`, seen in Notion/Figma/Linear) clicks a top switch and sweeps a `15°` diagonal glow so both skins coexist mid-pass.
Style B (`palette-theme-ripple`) types `"dark"` in `⌘K`, collapses the palette CRT-style into one bright dot, and radiates dark mode from that dot.

## Two-Style Guide
| Style | Method | Use |
|----|------|------|
| A `theme-sweep-toggle` | Zoom `2.0` on switch and flip moon knob. Sweep `15°` `clip-path` (`64f bezier(.3,0,.35,1)`, core + glow) while widening `30f`. | Direct theme-toggle feature showcase |
| B `palette-theme-ripple` | Drop `⌘K` bar, type `"dark"`, and collapse into a `5f` dot. Widen circle `6→1260px`, pop dark view `1.035→1`, and ease out. | Highlight segment linking command palette to dark mode |

## Parameter Table
| Parameter | Typical Value | Tuning Notes |
|------|--------|----------|
| Dark skin build | Remap each color token (`bg/card/border`) manually | CSS `invert` filters ruin avatars and photos with wrong colors. |
| A Over-sweep | Extend diagonal polygon `400px` past bottom-left bounds | Stopping at screen bounds leaves a light triangle in the corner. |
| A Causal link | Start sweep near switch (`~6f` post-click) as camera widens | Far edges or delays past `10f` break the link from switch click to sweep. |
| A Hero split | Finish full-screen widen (`40f`) before line crosses center (`~44–50f`) | Late widening misses the dual-theme diagonal poster frame. |
| A Night cues | Light dark-only cues (`Today` pill, current-time line, rim light) after sweep | Semantic cues sell night mode better than `scale 0.99` dips or flashes. |
| B Origin lock | Hold dot `5f` with side flare, start ripple at exact dot XY on dot end frame | **Core rule**: any coordinate or frame drift snaps the command-to-ripple chain. |
| B Ripple radius | End radius `~1.1×` distance from center to farthest corner (`1260px`) | Oversized end radii (`2000+`) flash past edges before curving cleanly. |
| B Light cleanup | Unmount the light-mode layer once covered | Required for a clean static final state. |

## Known Pitfalls
- Demo builds custom `video-shotcraft` UI (release calendar and gallery). Verify parameters with real assets on first live use.
- Match pixel positions strictly between light and dark versions. Any shift looks like switching to a different page.
- Capture real light and dark screenshots on live apps (Q1) instead of applying color-invert filters.
- Limit theme switches to one per film. Repeating a toggle turns a feature story into visual noise.
- Sound (S4): pair Style A's diagonal sweep with a long whoosh. Pair Style B's Enter key with a click into a ripple whoosh.

## Reference Code
demos/interaction/theme-switch-moves/
(PaletteThemeRipple.tsx / ThemeSweepToggle.tsx)
