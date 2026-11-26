---
name: card-stack
summary: Template cards (9 in demo) spring from below frame at accelerating stagger into one pile. Once all land, the stack fans out 6.5° and 138px per index before extracting the center hero card.
use: Product sections showing a collection, establishing shots for card walls or template catalogs, or pre-logo builders.
duration: About 5.0s (150f@30fps)
energy: Medium-High (rapid entry bursts followed by one unified fan sweep)
---

## Intent
Pile cards into one unified stack first, then open them into individual cards. Order matters: establish the **whole** mass before showing **variety**. Saving the fan motion for one unified closing sweep keeps fan geometry from fighting entry beats.

## Motion Core
- (Demo: porcelain template catalog launch for `video-shotcraft`, 9 `320×440` cards in 1920×1080 native coordinates.)
- Separate and sum two motion layers: per-card entry springs and a shared fan curve. Combine both into `translate3d(tx, y, tz) rotate(rot)`.
- Entry: launch frame `2 + stagger(i, 9, 40, EASE.out)` shrinks intervals steadily (wide then tight, faster and faster). Each card runs `springAt(f, start, {damping:13, stiffness:150})` from `y=820px` to `0` (~20f settle). Add alternating `±9°` tilt and vertical motion blur (≤10px).
- Weight impact: each card lands ~6f past launch and presses the stack down `5px` (`9f` sine envelope). Stacked rest uses deterministic `±3.2°` and `±11px` jitter, then tightens 2% across `62–72f` as anticipation before fanning.
- Fan sweep: `springAt(f, 68, {damping:20, stiffness:95})` acts as the sole fan clock with one wrist-flick overshoot. Set targets via `k = i-4`, `rot = k*6.5°`, and `tx = k*138px` around `transform-origin: 50% 130%` below bottom edge.
- Lock stacking order by index (`zIndex = i`, left over right) across the whole shot. Top card never swaps between stack and fan states.
- Camera: advance slowly `1→1.06` during piling for weight. Recede to `0.88` across `64→106f` so the full fan fits frame as contact shadow widens from `220` to `760`.
- Finale: extract the center solid cobalt-blue card (`"Launch"`, `"Launch film"`) `72px` along its axis (`overshoot`). Add a `3px` cobalt border and one light sweep (Q4). Headline `"Start from a shot recipe."` (88px) rises word by word with subline, followed by 28f hold.

## Parameters
| Parameter | Typical Value | Behavior |
|-----------|---------------|----------|
| Card count | `N=9` (odd count gives a true center card) | `9 × 6.5° = 52°` span hits comfort limit. Past 11 cards, lower angle step to `4–5°` or outer cards exit frame. |
| Entry stagger | `40f` span, `EASE.out` distribution | Accelerating cadence feels like one deck. Uniform gaps feel like roll call. Below `20f` lumps cards into one blob. |
| Entry travel | `y 820→0`, spring `damping 13` | Start off-frame. Damping below `10` bounces twice and clutters adjacent entries. |
| Stack press | `5px`, `sin 9f` | Supplies physical weight. Above `10px` makes the stack feel like a trampoline. |
| Fan spring | `damping 20 / stiffness 95` | One slight overshoot mimics a wrist flick. Damping `>26` feels stiff. Below `16` wobbles back and forth. |
| Fan geometry | `k*6.5°`, `tx = k*138px` | Scale angle and offset proportionally. Raising angle without spacing makes cards intersect. |
| Depth | `tz = i*2`, `perspective 1800px` | Subtly separates planes while z-order and dual shadows carry depth. |
| Pivot origin | `transform-origin: 50% 130%` | `130%` sets pivot distance below cards. Changing to `50% 50%` turns the fan into a pinwheel. |
| Hero extract | `72px` overshoot + border + sweep | Reserve strictly for center card once. Below `40px` hides selection. Above `120px` hits the headline. |

## Known Pitfalls
- Entry and fan windows meet tightly: card 9 launches at `42f` and lands ~`62f`, right when `62f` anticipation starts. Adding cards or stagger pushes flight into fanning. Delay anticipation and fan start whenever adding cards.
- Even card counts produce half-integer `k` (`±0.5, ±1.5…`) with no center card, shifting hero extraction off-center. Center-over-edges `zIndex` pops the top card when fanning. Keep `N=9` and monotonic `zIndex`.
- Cards measure `320×440` centered via `left = CX-CW/2, top = CY-CH/2`, so pivot height scales with `CH`. Re-check edge margins after resizing (`0.88` zoom keeps outer corners ~100px from borders).
- Demo faces use placeholder recipe cards (generative art, title, monospace metadata) in pale tints with one solid cobalt hero. Keep real replacements mostly low-saturation so one hero dominates.
- Camera recedes to `0.88` across `64→106f` to keep outer cards inside frame. Cut after hero extraction settles (~120f) instead of holding long on the open fan.

## Reference Source
demos/ui-entrance/card-stack/
(CardStack.tsx)
