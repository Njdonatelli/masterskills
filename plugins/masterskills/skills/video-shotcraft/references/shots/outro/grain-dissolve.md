---
name: grain-dissolve
summary: A line of text erupts into boiling grain noise inside a hatched frame. It then condenses into a glowing short wordmark.
use: Launch-announcement outro ("XX. Now Live"). Compresses a full phrase into a short brand mark on one energy pulse.
duration: Approx. 2.0s (60f at 30fps: dissolve 0.26-0.56s, condense 1.2-1.42s, settle to end)
energy: Medium-high (short single energy pulse suited for an outro downbeat)
---

## Intent
Turn message compression into a physical event. A sentence destabilizes into boiling grain particles while a selection frame signals extraction. Particles then collapse inward into a larger, brighter brand wordmark, showing that everything distills to this name.

## Motion Core
- One SVG filter drives the shot: `feTurbulence` (`fractalNoise`, `baseFrequency` `0.9->1.3`), `feDisplacementMap` (`scale 0->52`), and `feGaussianBlur` (`0->1.1px`). One `burst` curve (`t=0.13-0.28`, `outCubic`) drives all three filters.
- Update noise seeds per frame via `seed = floor(t*46)` so grain particles boil continuously without freezing.
- Cross-fade over `t=0.60-0.71`: the `26px` line drops opacity `1->0` while the `44px` wordmark rises `0->1` inside one shared filter. Swapping at peak turbulence hides the switch.
- Over `t=0.68-0.90`, a `lock` curve returns displacement scale and blur to `0` so particles lock into sharp letterforms.
- Three-stage white glow: `0.3` weak glow on dissolve, `0.7` surge on condensation, and `0.45` decay after `t=0.88`. Render tight and wide cool-white bloom layers (`4-33px`) inside the filter at `1920x1080` native resolution for fine grain.
- A hatched selection box (`45 deg` lines + four checkerboard handles) appears with `burst`. It hides over `t=0.55-0.64` before condensation ends.

## Parameters
| Parameter | Typical Value | Tuning Notes |
|---|---|---|
| Displacement scale | Peak `52` | Below `30` gives rough edges only. Above `80` breaks legibility. Keep silhouettes faintly readable. |
| `baseFrequency` | `0.9` adding `+0.4` | Higher values yield finer grain. Below `0.5` creates large warps instead of sand grain. |
| Seed rate | `floor(t*46)` (`46` steps in `2s`) | Lower rates reveal repeating patterns. Keep at least `20` seed updates per second. |
| Dissolve window | `0.13-0.28` (`outCubic`) | Keep the initial `0.13` static hold so distortion contrasts against clear text. |
| Swap window | `0.60-0.71` (`inOutCubic`) | Swap text inside peak turbulence. Early swaps reveal overlapping text ghosts. |
| Glow envelope | `burst*0.3 + cond*0.7 - settle*0.45` | Align the condensation surge with a BGM accent. Keep resting glow above `0` for warm aftermath. |

## Known Pitfalls
- Demo dissolves `"{ video-shotcraft. Now Live }"` into lowercase `video-shotcraft`. When replacing copy, update both `<text>` lines so sentence and wordmark name the same brand.
- Longer brand marks (`>6` chars) require smaller text or wider selection boxes (`bw`). For the `15`-char demo name, text scaled `33px->26px`, wordmark scaled `54px->44px`, and scatter bounds widened.
- `feDisplacementMap` runs slowly in Safari. A `2s` burst stays acceptable, so benchmark frame rate before lengthening duration.
- Hide the selection frame (`0.55-0.64`) before condensation ends (`0.71`). Leaving the box visible after lock implies an unfinished selection.

## Reference Implementation
`demos/outro/grain-dissolve/GrainDissolve.tsx`
