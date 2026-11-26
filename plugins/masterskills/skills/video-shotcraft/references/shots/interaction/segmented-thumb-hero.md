---
name: segmented-thumb-hero
summary: Oversized segmented control close-up: pill springs up, arrow cursor clicks, white thumb slides in 8 frames, and icons swap with spring pop
use: Mode-switch or binary-choice reveals (Prompt -> Film, Chat -> Agent) driven by one close-up UI control
duration: ~3.5s (demo 110f: 18f lift + 24f cursor + click + 8f thumb slide + icon pop + hold)
energy: Medium (focused UI control close-up without shock clutter)
---

## Intent
Instead of swapping an entire page to announce a new mode, enlarge a segmented control to `1080px` wide.
Let the **8-frame thumb slide carry the story** cleanly from A to B with zero page clutter.
Keep all four beats in order: cursor entry -> click ripple -> thumb slide -> new icon pop.

## Core Motion
- Oversized `1080×220` pill rises `200px` from below (`spring damping 14 / stiffness 120`) while its shadow tightens (`24→12px`).
- Oversized `130px` white outlined arrow cursor glides from bottom-right over `24f Easing.out(cubic)`, then scales `1→0.86→1` (`3f` down, `4f` rebound).
- **Strict `8f` thumb slide** (`Easing.out(cubic)`, demo `52→60f`) carries the core beat from segment A to segment B.
- At frame `60`, the new icon pops (`spring(damping 10, stiffness 220)`) while the old icon shrinks `width` to `0` (`6f Easing.in`).
- Click ripple widens a `3px` accent ring (`12f Easing.out(quad)`) from the exact pointer tip to confirm input.

## Parameter Table
| Parameter | Typical Value | Tuning Notes |
|------|--------|----------|
| Control size | `1080×220`, `16px` thumb inset | Widths under `600px` lose close-up weight on the sliding thumb. |
| Thumb slide | `8f Easing.out(cubic)` | Over `14f` feels like slow motion, while under `5f` looks like a teleport. |
| Cursor entry | `24f` from off-screen (`ease-out`) | Linear paths or times under `14f` make the cursor look thrown in. |
| Click press | `scale 0.86` + `12f` ripple | Sliding the thumb without cursor press and ripple breaks cause and effect. |
| Icon pop | `spring damping 10 / stiffness 220` | Damping below `8` bounces too long. Collapse old icon width so text recenters. |
| End hold | `>=30f` static on settled mode | Cutting straight after arrival hides the newly active mode. |

## Known Pitfalls
- Parameters come from grayscale placeholder tuning and are not final. Verify them with real assets on first live use.
- Pair carefully with `cursor-flyover` (full-page context clicks): both fit one film, never on the same click.
- Animate `width` alongside `scale` to zero on the departing icon so remaining text recenters without leaving a ghost gap.
- Stick to two-option (`A / B`) controls. Three or more slots rush an `8f` slide or drag timing out.
- Layer the click ripple above the thumb and lock its center to the click point. Letting it ride the thumb turns it into a trail.
- Keep an expressive icon (such as the demo smiling clapperboard) on the new slot so switching modes feels rewarding.

## Reference Code
demos/interaction/segmented-thumb-hero/
(SegmentedThumbHero.tsx)
Source clip: perplexity-promo 2.3–5s
