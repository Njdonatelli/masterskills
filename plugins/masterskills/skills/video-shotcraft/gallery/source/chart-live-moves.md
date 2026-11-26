---
name: chart-live-moves
summary: Three live data shots: oscilloscope-stream draws spikes, unit-dot-swarm-regroup gathers 320 dots into digits, and axis-rescale-shock breaks the Y ceiling
use: Data segments showing live telemetry, unit-level dot counts, or growth past chart limits
duration: 165–192f each (5.5–6.4s)
energy: Medium-high (data drives the plot)
---

## Intent
Charts act as actors rather than static figures.
All three styles share one **core rule**: **use real chart labels, axes, and units**, because gray stubs hide meaning.
Style A (`oscilloscope-stream`) draws a live curve at the right edge while old trace scrolls left and triggers one `2.2×` spike.
Style B (`unit-dot-swarm-regroup`) marshals `320` dots (`~40 renders` each) from scatter into three clusters, bars, and dot digits `"12,847"`.
Style C (`axis-rescale-shock`) drives a climbing line `226px` past the ceiling into KPI text, then rescales the Y axis flat.

## Three-Style Guide
| Style | Core Action | Use |
|----|----------|------|
| A `oscilloscope-stream` | Scroll sample window at `8px/f`, fire a Gaussian spike, brake to zero, then slowly zoom toward the spike. | Telemetry tools showing a live system |
| B `unit-dot-swarm-regroup` | Move `320` dots across three spring acts (`stiffness 150`, `damping 13`, `8f` stagger) through spiral clusters into digits. | User counts where each dot represents people or units |
| C `axis-rescale-shock` | Burst `226px` past the top rule with sparks, rescale ticks and grid, flatten old curves, and add `10px` shake. | Peak growth showing literal off-the-charts scale |

## Parameter Table
| Parameter | Typical Value | Tuning Notes |
|------|--------|----------|
| Real context | Real title, axis labels, units, and readouts | **Required rule**: gray stubs failed review across all three styles. |
| Hero color | Highlight only the main event (coral spike, cobalt cluster, terracotta burst) | All-gray charts hide the focal event. |
| A Scroll speed | `8px/f` | `5.5px/f` works, while `8px/f` reads clearer. Keep waveform math pure with zero random noise. |
| B Dot count / size | `320` dots, `20px` size (capsule stretch up to `+20px`) | Fewer dots break digit shapes. Excess stretch smears the swarm. |
| C Burst height | `226px` above the ceiling rule | `80px` feels tame. Crossing into header text sells shock. |
| End hold | `>=36f` complete stop on all three styles | Trailing chart drift looks unfinished. |

## Known Pitfalls
- Demo numbers show sample `video-shotcraft` metrics (`fps`, render counts). Verify parameters against real project data.
- Size labels (`>=32px`) and hero digits (`120–176px`) for full-frame viewing instead of shrinking charts inside cards.
- Treat the three styles as separate techniques. Limit each style to once per film in spaced segments.
- Fire Style A's spike and Style C's rescale once per shot. Repeating the twist weakens it.
- Precompute Style B's final dot positions carefully. Sample font skeletons along equal arc lengths in dual rows to fit `320` dots cleanly.
- Use `dataviz-landscape-open` for opening mood, and use these three styles to prove concrete claims mid-story.
- Sound: play an alert tick at A's spike and one whoosh per B move. Add a riser into a mechanical snap for C's rescale.

## Reference Code
demos/data/chart-live-moves/
(AxisRescaleShockV2.tsx / OscilloscopeStreamV2.tsx / UnitDotSwarmRegroupV2.tsx)
