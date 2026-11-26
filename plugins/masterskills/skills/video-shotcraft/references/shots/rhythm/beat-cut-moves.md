---
name: beat-cut-moves
summary: Hard cuts act as percussion. Three white flashes cut between progressive crops of one subject before settling into a long freeze.
use: High-impact highlight beats using hard cuts as rhythmic hits, award-style freeze bursts, or key metric emphasis.
duration: 140f total (approx. 4.7s: 30f live footage + three flashes + 70f hold)
energy: High
tags: transition
---

## Intent
Existing rhythm cards control speed within one take (`speed-ramp-freeze`) or post-settle holds (`R` rules). This card controls multi-cut timing. Zero-transition hard cuts turn cut timing into percussion as three white flashes tighten intervals (`22f->18f`) like camera shutters. Follow the burst with an extended static hold to restore breathing room.

## Style Selection
| Style | Method | Use |
|---|---|---|
| A. `paparazzi-flash` | Three flashes hard-cut between crops (wide, card, `"Take 1"` detail). Aiming brackets lock each crop before flash, recoil settles, and flash 3 freezes (`video-shotcraft` `"Shot of the Year"` card). | Highlight punctuation: rapid award snaps, key metrics, or headline statements. |

## Parameters
| Parameter | Typical Value | Tuning Notes |
|---|---|---|
| Flash cuts | Frames `30/52/70` (`22f->18f` gaps) after `30f` live motion (subtle backdrop flashes) | Keep motion active before flash 1, or freeze flashes lose freeze contrast. |
| White flash | `opacity 0.95->0` over `4f` (`ease-out`) + deterministic `+/-2px` jitter | Start at `0.95` for punch. Decay over `6f` turns into a soft dissolve. |
| Shutter recoil | Entering crop drops `scale 1.03->1` over `6f` (`ease-out`) + `-16px->0` settle | Recoil adds camera punch. Removing recoil makes flashes feel like slide changes. |
| Three crops | Change CSS `zoom` focus on one asset: `1.0` wide, `1.6` card, `2.8` detail | Escalate strictly inward. Out-of-order crops break logic. Avoid clipping text edges. |
| Focus cue | `8f` pre-flash, brackets shrink `1.3x` onto next crop and turn champagne `3f` early | Signals the next crop target so each flash reads as a shutter press. |
| End hold | Hold final crop `70f` with `1->1.015` subtle advance and `"SAVED"` HUD fade | Double normal hold length after rapid cuts. Keep the frozen frame still. |

## Known Pitfalls
- Demo tuning used grayscale placeholder assets. Verify parameters with real assets on first production use.
- Sound alignment is mandatory. Pin each cut to BGM beats and shutter clicks relative to shot start (`sound-design.md` §4.5), never absolute frames.
- Keep all three crops inside one recognizable scene so viewers preserve spatial context. Never jump across unrelated screens or products.
- Limit to max 1 sequence per film (Rule P4 restraint). Repeating this climax weakens its punch.
- Treat the `70f` hold as a strict minimum floor. Rapid hard cuts require generous recovery time.
- Switch views on the exact cut frame with zero overlap. Even a `2f` cross-fade destroys hard-cut percussion.

## Reference Implementation
`demos/rhythm/beat-cut-moves/PaparazziFlash.tsx`
