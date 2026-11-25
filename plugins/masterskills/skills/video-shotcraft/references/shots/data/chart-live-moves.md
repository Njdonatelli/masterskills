---
name: chart-live-moves
summary: Three live data shots: oscilloscope-stream draws live spikes, unit-dot-swarm-regroup gathers 320 dots into a big number, and axis-rescale-shock breaks the Y axis ceiling
use: Data storytelling segments showing live telemetry, user-level dot counts, or explosive growth past chart limits
duration: 165–192f each (5.5–6.4s)
energy: Medium-high (data drives the plot)
---

## Intent
Charts act as storytellers rather than static illustrations.
All three styles share one **core rule** from review tests: **use real chart context** (real axes, numbers, and titles), because grayscale blocks fail to prove data meaning.
Style A (`oscilloscope-stream`) writes a live curve at the right edge while old trace scrolls left and triggers one sharp spike (`2.2×` amplitude) with a glowing jump readout.
Style B (`unit-dot-swarm-regroup`) marshals 320 dots (`~40 renders` each) from scatter into three labeled clusters, then columns on a real axis, and finally into the dot-matrix figure `"12,847"`.
Style C (`axis-rescale-shock`) sends a climbing line `226px` straight through the ceiling rule into the KPI header, pauses briefly, and rescales the Y axis while flattening the old curve into a baseline.

## Three-Style Guide
| Style | Core Action | Use |
|----|----------|------|
| A `oscilloscope-stream` | Scroll sample window at `8px/f`, fire a Gaussian spike (precursor + aftershock), brake to zero motion, then slowly zoom toward the spike. | Monitoring and telemetry products showing a live system |
| B `unit-dot-swarm-regroup` | Move 320 dots in three staggered spring acts (`stiffness 150`, `damping 13`, `8f` stagger) through sunflower-spiral clusters into dot-matrix digits. | User counts or breakdowns where every dot represents people or units |
| C `axis-rescale-shock` | Burst `226px` past the top rule with crack sparks, run a synced axis rescale (new ticks, denser grid, flat baseline), and add `10px` impact shake. | Peak growth moment showing literal off-the-charts scale |

## Parameter Table
| Parameter | Typical Value | Tuning Notes |
|------|--------|----------|
| Real context | Real title, axis labels, units, and readouts | **Required rule**: all three failed review as grayscale stubs and passed with real labels. |
| Hero color | Highlight only the main event (coral spike, cobalt `Launch film` cluster, terracotta burst) | All-gray charts hide the focal event. |
| A Scroll speed | `8px/f` | `5.5px/f` works, while `8px/f` reads clearer. Keep waveform math pure with zero randomness. |
| B Dot count / size | `320` dots, `20px` diameter (stretch into capsules up to `+20px` by speed) | Fewer dots break digit shapes, and smaller dots lose unit scale. Excess stretch smears the swarm. |
| C Burst height | `226px` above the ceiling rule | `80px` feels tame. Crossing into the header zone creates real shock. |
| End hold | `>=36f` complete stop on all three styles | Trailing chart drift looks unfinished. |

## Known Pitfalls
- Demo values illustrate `video-shotcraft` telemetry (farm fps, renders by film type, monthly renders). Parameters come from demo tuning, so verify them with real project data.
- Size labels and readouts for full-frame viewing (`>=32px` labels, `120–176px` hero digits). Fill the viewport instead of shrinking the chart inside a card.
- Treat the three styles as separate techniques, not a bundle. Limit each style to once per video in spaced segments.
- Fire Style A's spike and Style C's axis rescale once per shot. Repeating the twist weakens it.
- Precompute Style B's final dot coordinates carefully. The demo samples single-stroke font skeletons along equal arc lengths in dual normal rows to place all 320 dots without overlap.
- Distinguish from `dataviz-landscape-open` (ambient opening mood): these three styles prove specific data claims mid-story.
- Sound: add an alert tick on A's spike, one whoosh per B migration act, and a riser into a sharp mechanical snap on C's rescale.

## Reference Code
demos/data/chart-live-moves/
(AxisRescaleShockV2.tsx / OscilloscopeStreamV2.tsx / UnitDotSwarmRegroupV2.tsx)
