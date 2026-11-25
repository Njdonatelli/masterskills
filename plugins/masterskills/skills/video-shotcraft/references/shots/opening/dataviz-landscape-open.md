---
name: dataviz-landscape-open
summary: On a dark data landscape, tributary light streams merge into one main trunk as mock ID labels float above and a shallow-DoF camera glides forward.
use: Abstract brand opening ("data universe" metaphor) leading into a bright product section or wordmark. Unlike glow-flyline-moves (card-to-card links), this shot builds a full-frame opening landscape.
duration: 5-8s (opening atmosphere shot, max 1 per film; demo is 180f)
energy: Low start with gradual rise (entry position that leaves headroom for later escalation)
tags: data, camera
---

## Intent
This brand-opening shot builds on the Linear Releases launch film. Present the product's data world as a dark landscape where tributary streams converge from deep space into one main trunk. Three details create realism. First, mock issue or task ID labels float on the streams (`video-shotcraft` shot numbers and camera moves in the demo). Second, strong depth of field blurs foreground lines, keeps mid-ground labels sharp, and fades distant lines into fog. Third, the camera glides at steady low speed because this atmosphere shot leaves high speed for later cuts. Custom-built UI is permitted here because this abstract opening does not replicate an existing product page.

## Motion Phases
| Phase | Frame Range (30 fps ref, demo 180f) | Content |
|---|---|---|
| 1. Grow | `f0-70` | The main trunk traces toward the vanishing point (`36f` `out-cubic` with a tip light). Tributaries enter off-screen at `4-6f` staggers and merge tangentially. |
| 2. Flyover | `f0-180` | The camera flies low along the trunk with lateral drift (overlapping growth). Labels rise at irregular `f44-96` staggers. Light pulses flow along finished streams. |
| 3. Handoff | `f104-180` | New labels stop. An accent glow blooms at the vanishing point and a large title lands in the sky. Camera decelerates via `bezier` to a hold of at least `30f`. |

## Parameters
| Parameter | Typical Value | Tuning Notes |
|---|---|---|
| Stream count | `8-14` tributaries merging into `1` trunk (demo uses `11`, including `1` close foreground stream) | More than `approx. 16` streams looks like a generic screensaver. Keep one single trunk per the single-hero principle. |
| Ground projection | Pinhole projection on a true perspective ground plane: `sx = 960 + F*(X-camX)/Z'`, `sy = horizon + F*camH/Z'`, `F=1100`, `camH=220`, horizon at `0.39` frame height | Flat SVG parallax requires manual 3-layer tuning. True perspective yields foreshortening, parallax, and convergence automatically. |
| Merge topology | Tributaries merge via `bezier` curves matching the trunk's tangent at each junction, vanishing point at right `1/3` | Perpendicular intersections read like circuit traces instead of streams. Centering the vanishing point looks rigid. |
| Depth of field | Split segments by `Z'`: `Z' < 1000` gets `blur 11px` and `1.3x` width, mid-ground stays sharp, `Z' > 2600` fades into fog, `width = world_width * F / Z'` | Without foreground blur, the field reads like a wireframe. Without distant fog, lines bunch into a bright blob on the horizon. |
| Camera flight | Advance `950` world units over `180f`, `bezier(0.3,0.3,0.55,1)`, plus lateral drift `-140->110` | Start moving at frame 0 and decelerate smoothly at the end. High speed turns this into a chase shot. Omit lateral drift and parallax weakens. |
| Segment rendering | Sample each curve at equal arc lengths and draw segments with `butt` linecaps | Round linecaps stack semi-transparent circles at joints and look like beaded chains. |
| Flow pulses | Narrow bright pulses drift along completed paths toward the merge point in mid and far depth | Without continuous pulses after growth ends, the second half feels like a static map flyover instead of live data flow. |
| Labels | `5-9` mid-ground pins (demo uses `6`): accent square pin on path, short stem, monospace ID pill, perspective scale `1500/Z'` clamped to `0.7-1.7`, sorted back-to-front | Keep stem height much lower than camera height, or every label projects onto the horizon line. Check start and end frames so labels never overlap. |
| Growth timing | Main trunk `30-40f` `out-cubic` first, tributaries staggered `3-6f` | Simultaneous growth looks like a loading indicator. |
| Ending | Stop adding labels at least `15f` before handoff, decelerate without hard braking, raise title (`kicker` + two `108px` lines) word by word | Abrupt camera braking breaks the ambient tone (same issue seen in `glow-orb` convergence reviews). |

## Known Pitfalls
- Adapted from the Linear Releases opening (single reference sample). Treat parameters as ranges and verify on real assets on first production use.
- Do not place this shot adjacent to `glow-flyline-moves`. Both use glowing lines on dark grounds, so placing them back-to-back looks repetitive. Separate them with at least 2 bright-stage shots.
- Entering or exiting a dark field carries transition cost. Use a hidden cut from `shot-transitions` before bright product shots instead of hard-cutting brightness.
- Pure bright white lines turn into a tangled web. Separate brightness by depth layer per the parameter table, and keep `1-2px` soft glow on streams so they avoid looking like raw wireframes (permitted under Rule Q4).
- Ensure label text reaches at least `18px` equivalent height in the target frame so labels remain readable rather than decorative noise (matches Rule Q6).
- Sound: underscore with a low-frequency pad or `riser`. Do not trigger per-label pops (matches Rule S2 batch discipline). Trigger one `whoosh` or `impact` on the handoff frame.

## Reference Implementation
`demos/opening/dataviz-landscape-open/DatavizLandscapeOpen.tsx`
