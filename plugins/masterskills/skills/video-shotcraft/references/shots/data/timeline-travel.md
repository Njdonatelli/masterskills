---
name: timeline-travel
summary: Horizontal timeline travel: the camera sprints past version ticks as milestone cards spring upright, then brakes sharply and zooms closer
use: Changelog or product history segments ("we ship fast"). Use this for horizontal timelines and scroll-brake-moves for vertical lists.
duration: 4–5s
energy: Medium-high (sprint-to-brake rhythm shot)
tags: camera
---

## Intent
Present version history as travel along a timeline, inspired by *The Kingdom* opening title sequence.
The camera eases up, sprints past `v1.0/v2.0/v3.0` ticks while cards spring upright, and brakes hard on "today" with a closer zoom.
Speed conveys fast shipping, while the abrupt stop marks today as the main point.

## Motion Phases
| Phase | Frame Range | Content |
|------|------|------|
| 1 Rest | `f0–12` | Empty axis and opening tick stay static. |
| 2 Fast pan | `~f12–100` | World `translateX` runs piecewise easing: slow start -> sprint -> hard brake in final `12%`. |
| 3 Card spring | Mid-pan | Cards spring upright (`scaleY` from bottom, `spring damping ~11` overshoot) `6f` before camera reaches each tick. |
| 4 Brake push | `10f` from brake frame | Zoom `scale 1→1.28` toward final tick (`out cubic`), then hold static `>=30f`. |

## Parameter Table
| Parameter | Typical Value | Tuning Notes |
|------|--------|----------|
| Speed curve | Input `[0,0.15,0.88,1]` -> output `[0,0.055,0.9,1]` | Without a fast middle sprint, travel reads like flat slides. |
| Pop trigger | Launch each card `6f` before `camXAt` hits its tick | Triggering at arrival is late, while much earlier feels like a preview. |
| Tick density | `3–5` major ticks + minor sub-ticks | Sub-ticks act as visual speed cues. Removing them hides travel speed. |
| Brake zoom | `1→1.28` over `10f` | Stopping without zooming feels like a pause instead of an arrival. |

## Known Pitfalls
- Parameters come from grayscale placeholder tuning and are not final. Verify them with real assets on first live use.
- Wrap only the fast middle sprint in `CameraMotionBlur` (review rule #8) when cards need extra blur.
- Budget the `>=30f` end hold first and move the brake frame earlier if needed (v1 failed at `25f`).
- Put real milestone shots on popped cards, and slow the end enough that the final two cards read clearly (Q6).
- Sound: place a light tap on each card pop and a solid impact on the final brake (S2).

## Reference Code
demos/data/timeline-travel/
(TimelineTravel.tsx)
