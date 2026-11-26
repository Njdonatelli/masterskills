---
name: gauge-readout-moves
summary: Two gauge readout shots: needle-sweep-selftest sweeps needles across 270° before settling, and tape-scroll-fixed-pointer races a tape past a fixed needle
use: Dashboard boot sequences or metric reveals. Use A for multi-dial startup, and use B for large single-metric jumps.
duration: A 140f (4.7s) / B 150f (5s)
energy: Medium-high (mechanical gauge pace)
---

## Intent
Turn metric readouts into physical gauge actions.
Style A runs a startup self-test: three dial needles sweep the full `270°` arc, light ticks in turn, and rebound onto real values.
Dials stagger like waves, numbers pop below on landing, and a pill flips from `Running self-test...` to `Ready to render`.
Style B locks a center pointer over a scrolling tape that breaks its old cap, sprints `~100px/f`, and spring-brakes onto target.

## Two-Style Guide
| Style | Method | Use |
|----|------|------|
| A `needle-sweep-selftest` | Sweep needles `12f ease-out` across `270°` lighting ticks, then rebound within `24f` (`~8°` overshoot, `4f` stagger). Pop digits and flip `Ready to render`. | Dashboard openings and system-ready sequences |
| B `tape-scroll-fixed-pointer` | Creep tape to limit, break cap, recoil `-5`, and sprint `22f` (`~100px/f` with blur). Spring-brake onto the new mark. | Large single-metric jumps such as quota or speed gains |

## Parameter Table
| Parameter | Typical Value | Tuning Notes |
|------|--------|----------|
| A Full sweep | Full `270°` arc, reverse at peak | Sweeping only to target loses the self-test feel. Light passed red-zone ticks too. |
| A Overshoot | `~8°` return swing (tune damping to arc) | Zero overshoot looks digital. Overshoot gives needles physical weight. |
| A Dial stagger | `4f` per dial (`left → center → right`) | Synced sweeps look cloned. Stagger builds a wave across dials. |
| B Sprint speed | `5px/unit`, peak `~100px/f` on the jump | Slow speeds fail to sell moving tapes. Pair tall tapes with vertical blur. |
| B Brake bounce | Spring overshoot past target, then return | Rebound gives the brake stopping weight. |
| Complete stop | Hold `>=30f` static (`~66f` in A, lock constants at `110f` in B) | Trailing needle drift ruins gauge shots. |

## Known Pitfalls
- Parameters come from grayscale placeholder tuning and are not final. Verify them with real assets on first live use.
- Do not add `ring-close-overfill` here yet. It failed prior review and waits for a rebuild.
- Style A draws custom SVG gauges. Zoom into native dashboard gauges first when filming live products.
- Sound: add a rising whoosh plus one click per dial settle in Style A. Add a low roll into a clunk at Style B's brake.

## Reference Code
demos/data/gauge-readout-moves/
(NeedleSweepSelftest.tsx / TapeScrollFixedPointer.tsx)
