---
name: promo-energy-arc
summary: Full-film energy arc: low brand opening, single-hero showcase, alternating feature shots with title-card rests, and peak launch finale.
use: Default structure for 30-60s multi-feature web promo videos. Fill this skeleton before selecting shot cards.
segments: 4 segments + 2-4 breathing title cards
---

## Intent

This sequence combines pacing rules R1-R3, Q5, Q8, and P4 into one fill-in energy curve. The template film (1085f) and two independent reproductions (900f each) converge on this exact skeleton. It is a default structure, not a strict mandate. Each project may deviate deliberately if you record the deviation in the design spec.

## Segment Table

| Segment | Share | Energy | Role | Candidate Shot Cards |
|---|---|---|---|---|
| 1. Brand Opening | 8-12% (30s video), or up to 20% for opening + hero combined (template film) | Low | Wordmark impression plus hold >=1s (R1), then transition to product page | brand-ink-open |
| 2. Single-Hero Showcase | 12-15% | Medium (highest craft, slowest pace) | One hero subject, one complete motion arc >=3s (Q5/R3) to establish the core unit | spotlight-hero-card (+aesthetic-rules.md Q2 high-res rasterize technique) |
| 3. Feature Build | 55-65% | Med-High alternating with Low | Bind one unique feature per shot and use each technique once as hero (P4). Insert breathing title cards between shots as needed | deck-deal-flyin / type-and-filter / list-stack-press / row-embed / document-typewriter-reveal |
| 4. Launch Finale | 13-16% | Peak (highest in film) | Representative elements from shown features group around wordmark (Q8), with closing hold >=1s (R1) | outro-group-photo-launch |

Breathing title card (`paper-title-card`) rule: insert one card after every 1-2 feature shots, 50-55f each (~1.8s), 2-4 cards total. Place a title card before major features as an anchor card (C2). The 10-shot template uses 4 title cards, while the two reproductions use 2 each. Choose title-card density based on the feature shot count.

## Fill-In Workflow (Replaces Ad-Hoc Derivation)

1. List all product features (P4), and count the number of feature shots N.
2. Allocate total frames using the segment table. Subtract budgets for Segments 1, 2, 4, and title cards first, then divide the remainder across Segment 3. Inside each shot budget, **reserve hold and rest frames first** (R1 settled hold >=30f, batch finish rest 15f, R3). Then choreograph motion inside the remaining frames instead of searching for gaps afterward.
3. Alternate energy in Segment 3: alternate high-energy shots (card deal, stack) with steady-pace shots (interaction, reading fields). Place the highest-density shot (document or report) right before the finale. Both the template film and the two reproductions place document or report shots second or third from the end.
4. Scan `shots/` frontmatter per slot to choose cards, and read every selected card in full.
5. After ordering shots, select transitions at each cut using the three `shot-transitions` patterns. Write transitions into the "Key Motion" column of the storyboard table. Subtract transition frames from adjacent shot budgets.

## Known Pitfalls

- Treating the skeleton as a rigid mandate: segment percentages are single-case data from the template film (single-case precedent). Merge segments boldly for 15s shorts or single-feature products. Always keep the opening hold (Segment 1) and peak finale (Segment 4).
- Stacking only high-energy shots in Segment 3: back-to-back high energy feels noisy. Alternation and title cards create rhythm.
- **Writing breathing title cards as a second tagline.** Delete any title card that repeats outro copy (P4 precedent: remove duplicate outro taglines).

## Reference Implementation

`template/src/aifl/Main.tsx` `AIFL_SHOTS` segment table (`sum=1085f`).
