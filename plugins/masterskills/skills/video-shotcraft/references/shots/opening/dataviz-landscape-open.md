---
name: dataviz-landscape-open
summary: Light streams merge into one trunk on a dark landscape. Mock ID labels float above while a shallow-DoF camera glides.
use: Abstract brand opening ("data universe" metaphor) leading into product UI or wordmark. Unlike glow-flyline-moves, this shot spans a full opening terrain.
duration: 5-8s (opening atmosphere shot, max 1 per film, demo is 180f)
energy: Low start with gradual rise (entry level reserving headroom for later shots)
tags: data, camera
---

## Intent
This brand opening builds on the Linear Releases launch film. Stage the product data world as a dark terrain where tributary streams merge into one main trunk. Three cues build realism. First, mock issue or task ID labels float on streams (`video-shotcraft` shot numbers and moves in demo). Second, depth of field blurs near lines, keeps mid-ground labels sharp, and fades far lines into fog. Third, the camera glides steadily at low speed so later fast shots create clear contrast. Custom UI is permitted here because this abstract opening never copies an existing page.

## Motion Phases
| Phase | Frame Range (30 fps ref, demo 180f) | Content |
|---|---|---|
| 1. Grow | `f0-70` | Main trunk traces toward vanishing point (`36f` `out-cubic` with tip light). Tributaries enter off-screen at `4-6f` staggers and merge tangentially. |
| 2. Flyover | `f0-180` | Camera flies low along the trunk with lateral drift (overlapping growth). Labels rise at irregular `f44-96` staggers as pulses flow along paths. |
| 3. Handoff | `f104-180` | New labels stop. Accent glow blooms at the vanishing point and a large title lands in the sky. Camera decelerates via `bezier` to a `>=30f` hold. |

## Parameters
| Parameter | Typical Value | Tuning Notes |
|---|---|---|
| Stream count | `8-14` tributaries merging into `1` trunk (demo uses `11`, including `1` close foreground stream) | Over `approx. 16` streams looks like a screensaver. Keep one trunk per the single-hero rule. |
| Ground projection | Pinhole plane math: `sx = 960 + F*(X-camX)/Z'`, `sy = horizon + F*camH/Z'`, `F=1100`, `camH=220`, horizon `0.39` frame height | Flat SVG parallax requires manual 3-layer tuning. True perspective yields foreshortening, parallax, and convergence automatically. |
| Merge topology | Tributaries merge along `bezier` tangents matching trunk direction, vanishing point at right `1/3` | Perpendicular junctions look like circuit boards instead of streams. Centered vanishing points look rigid. |
| Depth of field | `Z' < 1000` uses `blur 11px` and `1.3x` width. Mid stays sharp. `Z' > 2600` fogs (`width = world_width * F / Z'`). | Without near blur, streams read like wireframes. Without far fog, horizon lines clump brightly. |
| Camera flight | Advance `950` world units over `180f`, `bezier(0.3,0.3,0.55,1)`, plus `-140->110` lateral drift | Move from frame 0 and decelerate gradually at end. Fast flight turns into a chase shot. |
| Segment draw | Sample curves at equal arc intervals using `butt` linecaps | Round linecaps stack semi-transparent dots at joints and look like beaded chains. |
| Flow pulses | Narrow bright pulses drift along finished curves toward the merge point in mid and far depth | Without continuous pulses after growth ends, the second half feels like a static map flyover. |
| Labels | `5-9` mid-ground pins (demo `6`): accent square pin, short stem, mono ID pill, scale `1500/Z'` (`0.7-1.7`), sorted back-to-front | Keep stems much shorter than camera height so labels stay off the horizon line. Verify zero overlap on start and end frames. |
| Growth timing | Main trunk `30-40f` `out-cubic` first, tributaries staggered `3-6f` | Simultaneous growth looks like a loading indicator. |
| Ending | Stop labels `>=15f` before handoff, decelerate without harsh braking, raise `kicker` + two `108px` lines word by word | Abrupt camera stops break ambient pacing (same finding as `glow-orb` convergence reviews). |

## Known Pitfalls
- Adapted from the Linear Releases opening (single reference sample). Treat numbers as tuning ranges and verify on real assets before production.
- Never place this shot adjacent to `glow-flyline-moves`. Both rely on glowing lines over dark backdrops, so back-to-back placement feels repetitive. Separate by at least 2 bright shots.
- Entering or exiting a dark field carries transition cost. Bridge to bright product shots using a hidden cut from `shot-transitions`.
- Pure bright white lines turn into a messy web. Separate brightness by depth layer per the table above, and apply `1-2px` soft glow on streams (permitted under Rule Q4).
- Keep label text at least `18px` equivalent height in frame so labels stay readable (Rule Q6).
- Sound: underscore with a low-frequency pad or `riser`. Omit per-label clicks (Rule S2 batch rule). Trigger one `whoosh` or `impact` on handoff.

## Reference Implementation
`demos/opening/dataviz-landscape-open/DatavizLandscapeOpen.tsx`
