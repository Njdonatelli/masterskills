---
name: outro-group-photo-launch
summary: UI pieces fly from all edges around the wordmark while a crane settle, stage light, and gold dust close the film.
use: Brand outro finale assembling a "family portrait" across multi-feature products.
duration: Approx. 4.8s (145f)
energy: Peak (highest energy shot of the entire film)
---

## Intent
Recall one representative element from every shown feature onto the stage around the wordmark. Leave viewers with one closing message: all these features belong to one unified product. Stage the finale at full launch-event scale as the peak energy moment of the film.

## Motion Core
- Nine UI components (`nav`, cards, rows, search box, stat bars, doc header) fly from all edges with rotation. Apply velocity motion blur during flight. Press down on landing with tightened contact shadow and `1.5%` compression (zero per-item glow per Rule Q4).
- The wordmark (demo: `video-shotcraft` mark, lowercase wordmark, kicker) stamps letter by letter. Surrounding elements dim slightly into the back row. Draw the rule and shoot extension lines outward.
- Crane camera move: the group drops `rotateX 4 deg -> 0` and `scale 1.06 -> 1`, then advances gradually.
- Launch atmosphere trio: an opening light band crosses screen. A stage light glows behind the wordmark, and deterministic gold dust drifts upward.
- Background UI blurs gradually into soft depth of field.

## Parameters
| Parameter | Typical Value | Tuning Notes |
|---|---|---|
| Element entry | `9` items staggered every `3f` from `f4` (`12f` flight each, start `+/-360-500px`), drawn in cue order | Include one element per demonstrated feature per Rule Q8 check. Viewers notice missing features. |
| Flight easing | `bezier(0.34,1.4,0.44,1)` | Prior `bezier(0.25,0.9,0.3,1)` never crossed `1`. Keep `y1 > 1` so landings bounce visibly. |
| Flight pose | `rot*2 -> settled rot` (`+/-5 deg`), `scale 1.12 -> 1`, `0.3*px/f` blur (cap `22`), landing shadow + `1.5%` press | Keep resting angles within `+/-5 deg` so the group looks composed without stiffness. |
| Step back | At wordmark entry (`42-50f`), all items drop `opacity -12%` and `saturate -8%` | Supporting elements must yield visually so the wordmark leads over `9` items. |
| Crane settle | `perspective(1400px) rotateX(4 deg -> 0) scale(1.06 -> 1)` over `40f`, then `+0.035` push (`36f` `in-out` zero-start) | `4 deg` pitch already creates grounded crane motion. Larger angles risk motion discomfort. |
| Atmosphere trio | Band `2-14f` (`600px`, `0.12` peak), light `42->50->58f`, `20` gold motes + `6` bokeh spots | Derive every particle deterministically from item index for reproducible renders. Over `30` motes looks like snow. |
| Wordmark | Mark (`38f`) + `118px` letters (`42+i*1.8`), rule (`58->70f`) + `190px` lines, bg blur (`0->14`), `30f` hold | Hold the finished wordmark for 1 full second per Rule R1. Keep the outro caption-free (Rule C1 exception). |

## Sound
Use a three-beat cue sequence: `riser-cine` builds across assembly (`f945` in template). `impact-deep-whoosh` hits wordmark stamp (`f980`, `vol 0.55` film peak), and `sparkle` highlights rule draw (`f1005`). Keep this sequence unchanged from the template film (Rule S2 and `sound-design.md` §4.3).

## Known Pitfalls
- First outro drafts routinely start too quiet (Rule Q8 evolved through quiet sign-off -> group photo -> launch event). Build crane motion, stage light, and gold dust from draft one.
- Establish the multi-direction group photo layout before layering lights and dust. Effects without strong composition fail to hold the finale.
- Deduplicate outro taglines against earlier wordmark subtitles so no sentence repeats inside one film (Rule P4).

## Reference Implementation
`demos/outro/outro-group-photo-launch/OutroGroupPhotoLaunch.tsx` (formerly `template/src/aifl/live/SceneOutroLive.tsx`, see `template/src/aifl/Main.tsx` for `30f` sign-off hold)
