---
name: deck-deal-flyin
summary: Close-up camera orbits a card stack on dark brushed graphite as light expands across an adjacent page board. Cards deal faster and faster into grid slots as the camera rises backward into a diagonal runway overview.
use: Card walls and dense list pages proving high content volume and rapid pile build.
duration: 150f (about 5s, 0–36 stack close-up + prep, 36–~101 deal, 108–150 full-board hold)
energy: High (workhorse momentum builder, avoid placing as frame-1 opener)
---

## Intent
Open with curiosity: what is this physical pile? Then deliver the answer: dozens of items dealing themselves into page slots. Viewers must sense steady volume as every card snaps rapidly into place.

## Motion Core
- First half (`pile-orbit-open`, optional): stack all cards with physical height on dark brushed graphite beside the page board. Top light isolates the stack while a tight oblique camera orbits around it. As the camera recedes, light spreads from the stack across the board while dark margins stay visible to the end.
- **Anticipation beat (Disney Principle 2):** run one prep beat right before card 1 launches. Press the stack down and retract the top card opposite the throw direction to direct eyes toward the pile. Apply once per sequence, **never per card**, or pauses ruin accelerating beats (R2).
- Second half (`deck-deal`): deal 26 cards in reading order toward target grid slots at rapid intervals. Each card flies on a z-arc with overshoot settle and press rebound. (`settle` and `press` apply Principle 5 follow-through so stops never look frozen.)
- Camera tracks along the board while rising, pitching back, and banking into a diagonal runway overview showing all 26 cards. Dim the distant tail for depth. During the closing hold (`>0.5s`, `1.5%` slow advance only), show a bottom-left tagline and live landing counter. Stagger final settling (`lagged` hierarchy). Cards lock first, shadows tighten ~3f later, and trails vanish last. Elements never freeze on one frame.

## Parameters
| Parameter | Typical Value | Behavior |
|-----------|---------------|----------|
| Orbit path | Monotonic cubic Hermite spline (continuous velocity across keyframes): `f0→30` orbits `rotX 48/rotY −30/rotZ 9/zoom 1.9` to `rotX 42/rotY 24/rotZ −6/zoom 1.8`, `persp 1100` | Requires four traits: oblique tilt, physical stack height, orbit arc, and dark metal contrast (Q7). |
| Stack height | `STACK_STEP=3px` × 26 cards → top card `z≈78px`, deterministic jitter `(((k*7)%9)−4)*2` for `±8px` and `rotZ ±3°` | Keep jitter deterministic via formulas for exact rerenders. True randomness flickers across frames. |
| Graphite desk | 4 layers: expanding radial light, `104deg` specular highlight, deterministic `feTurbulence` brushed tile (`baseFrequency 0.0018×0.62`, alpha `0.4`), `115deg` gray gradient spanning `4000px`. Board (`x 352–1568` + extension) starts under `0.88` dark veil and clears across `34→64f`. Unlit zones dim landed cards equally. | Never swap metal for full white paper. Dark/light contrast creates depth. Reduce brushed contrast at `0.5x` zoom to avoid moire. |
| Anticipation | `10f` before first cue (`26→36`): press stack `48px` (60% height) and pull top card back `30px` (`easeOut`), then release | **Amplitude must clear perception:** early `4px/2px` failed until boosted 12x (`48/30px`, verdict 2026-07-09). Verify visibility at normal playback. Borrow frames from late orbit rather than dealing. |
| Deal cadence | Card `k` cue = `36 + 4k − 0.0792·k(k−1)`, shrinking gap from `4f` to `0.2f` | Uniform timing looks robotic, and mild speedups fell short. Accelerate aggressively (R2/B3). |
| Card count | 10 real cards + 16 `extras` = 26 cards, grid extends 5 rows (`2036px` paper) | High volume proves rapid intake. Land `extras` inside real grid slots rather than floating loosely (Q9). |
| Single card flight | `deal 8f` (`bezier(0.3,0,0.2,1)`, `+110px sin` z-arc, `1.06` peak) + `settle 4f` (`bezier(0.3,0,0.25,1.15)`) + `press 2f` (`0.996→1`) | Keep `y1>1` on Bezier for bounce. `6f` follow-through equals ~30% of `8f` travel. Lock identity transform after landing to prevent subpixel drift. |
| Settling order | Card locks after press, floor shadow tightens `0 32px→0 2px` 2–4f later, and trail clears 3–5f last | Applies Principle 5 drag hierarchy at rest start while locking all layers static by rest end (`assets/lib/helpers/motion.ts` `lagged`). |
| Card blur | 5% path-lagged `blur(6px)` ghost at `opacity 0.25·(1−t)` | Far cheaper and sufficient per card compared to full motion blur. |
| Camera blur | Wrap fast tracking (`≥30px/f`) in `@remotion/motion-blur` `<CameraMotionBlur shutterAngle={180} samples={10}>` via `<Sequence>`. Omit on slow orbit (`<10px/f`). | At 30fps, `50–70px/f` pans strobe without shutter blur. Above `270` smears too much, and `+1` sample doubles render time. Wrapping orbit blurs `1px` metal grain. |
| Track + rise | `f62` board top (`zoom 0.8`, `rotX 22`) → `f86` mid (`zoom 0.56`, `rotX 38`, `rotZ −10`) → `f110` runway (`zoom 0.5`, `rotX 52`, `rotY −6`, `rotZ −26`, `persp 3300`, `x +300px`) → `f150` `zoom 0.508` | Raise `persp` (`1100→3300`) as pitch climbs so near cards stay past the lens. Hold nearly static once full board lands (R2). |

## Sound
Pair orbit recession and initial deal with `whoosh-big` (`f308` in template), and accelerating deal with `whoosh-fast` (`f340/356`). Prevent machine-gun clicks by alternating dual samples, lowering volume per step, and matching accelerating gaps. When hits merge too close, crossfade into one `swoosh` instead of per-card clicks (S2).

## Known Pitfalls
- Abstract flood prototypes failed multiple rounds until the card-dealing metaphor passed in one round (R2/B3). Always pick a physical metaphor before coding group moves.
- Card textures must slice real UI elements (Q1) rather than hand-drawn fake cards. Reuse real slices offset across `extras`.
- Launching all cards together resembles an explosion. Accelerating stagger creates rhythm. If cutting the opening orbit, establish another origin for the deck.
- Anticipation and drag defaults follow Disney's 12 Principles (`pixel2motion`). Yield to explicit review verdicts (such as R2 hard snaps) when conflicts occur.
- Standard `20–30%` anticipation shrinks invisibly under wide camera zoom. **Compute screen pixel distance before ratios**, because viewers watch wide shots rather than macro close-ups.
- `<Sequence>` shifts frame numbers and `<CameraMotionBlur>` uses `Freeze` internally, breaking `PageCam` sampling with horizontal artifacts. Pass explicit absolute `frame` props to `PageCam` (supported in `lib`).

## Reference Source
demos/ui-entrance/deck-deal-flyin/DeckDealFlyin.tsx (originally `template/src/aifl/live/SceneFlyIn.tsx` `0–113` span)
