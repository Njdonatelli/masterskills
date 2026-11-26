# final-review: Independent Final Review

An independent reviewer uses this checklist to verify that the final video matches the production baseline for the active mode. The reviewer also checks visual technical quality against `aesthetic-rules.md`. Run the reviewer in a clean context with zero production participation. Do not give the reviewer production excuses, edit history, or hints about expected verdicts.

## Review Inputs

- Latest rendered MP4 and key frames for each shot.
- Active creation mode: Template Mode, Autonomous Mode, or Guided Mode.
- Product brief and required features to show.
- Requirement-to-execution table.
- Visual direction, brand tokens, styleframe (or skip reason), and banned styles (from Guided Mode or Autonomous Mode). For Template Mode, provide the template structure and asset-swap log.
- Feature-to-shot mapping.
- Gallery card names and specific variants (user-specified or recorded in the design spec).
- Matching card and `style-key` records from `gallery/api/library.json`.
- Exact demo TSX source code located via card docs.
- Matching Gallery reference samples, or key frames and contact sheets extracted from them.
- Final storyboard, captions, page states, and SFX plan.
- Selected `references/shots/*.md` files.
- `aesthetic-rules.md`.
- Data compliance policy.

If any input is missing, mark the check "Cannot verify". Do not guess the production baseline. If the index, card doc, demo source, and Gallery reference sample conflict, report each conflict source explicitly. Do not select one source as truth silently.

## Checklist Items

### P: Product Goals

- P1: Are product positioning, target users, and core selling points clear?
- P2: Does the video focus on the feature priorities confirmed or recorded for the active mode?
- P3: Does the video show any nonexistent, unconfirmed, or misleading feature claim?
- P4: Does every execution choice in the requirement-to-execution table appear in the storyboard, copy, page states, audio, and assets? Never replace project evidence with a fixed "audience or purpose to style" stereotype.

### F: Feature Completeness

- F1: Does every required feature have at least one clearly recognizable shot?
- F2: Does each shot add new information, with zero duplicate features and zero duplicate taglines?
- F3: Do page states explain the feature to viewers rather than showing decorative motion only?

### V: Visual Direction

- V1: Do typography, color palette, materials, corner radius, lighting, and density match the visual direction?
- V2: Do motion speed, overshoot, holds, and energy curve match the motion tokens?
- V3: Does any shot drift away from the baseline into Ink Press, cyberpunk neon, or another unrelated style?
- V4: Does the video use any banned color, effect, or brand trait?

### S: Shot Cards and Gallery Variants

- S1: Do the shot cards in the feature mapping actually appear in their assigned shots?
- S2: When the user named `card-name · style-key`, do `style-key`, exact demo TSX, and Gallery sample match one variant? Does the video use it?
- S3: Does the video match the demo TSX and Gallery sample in motion grammar, timing, easing, and mask timing?
- S4: Does any shot violate a parameter under "Known Pitfalls / Critical Constraints" on the card?
- S5: Do adapted screenshots, coordinates, and brand tokens fit naturally?
- S6: For "Reference only: custom implementation required" styles, did the user name them explicitly, and is risk logged? Do styles marked "Dynamic preview unavailable" avoid claiming sample parity?

Pixel identity with Gallery samples is not required. Check fidelity to motion grammar and key parameters. Allow target product adjustments for screenshots, coordinates, copy, brand visuals, and framing.

### B: Storyboard Alignment

- B1: Do shot order, durations, and feature details match the confirmed or recorded final storyboard?
- B2: Do primary motions, page states, asset sources, captions, transitions, and SFX match the storyboard?
- B3: Does the wordmark hold for at least 1 second? Do batch animations rest for at least 0.5 seconds after settling?
- B4: Were any key shots deleted, replaced, or added without justification after storyboard release?

### D: Data and Asset Safety

- D1: Does the video follow the agreed policy for real, synthetic, or anonymized data?
- D2: Does any frame expose customer, personal, secret, internal URL, or other sensitive information?
- D3: Do real product scenes use real screenshots instead of low-quality custom-coded UI?
- D4: Did screenshot states, fonts, images, and dynamic data load completely?
- D5: Does public demo data have verifiable public status? Are customer, personal, internal, secret, live, or other sensitive data synthetic, anonymized, or frozen?

### A: Audio and Rhythm

- A1: Does BGM match the audio direction? Does its volume leave headroom for SFX and optional voiceover?
- A2: Do SFX pin to real motion key frames without visible offset?
- A3: On strong-beat music, are all cut offsets within 3 frames?
- A4: Do the closing energy peak and `riser->impact->sparkle` phrase work (and match actual motions when used)?
- A5: Do long samples (especially action samples >5s) set `durationInFrames` explicitly, with zero SFX lingering after the motion ends?
- A6: Is every SFX audible in the **rendered output** (preview clamps volume to 1.0)? For quiet recordings (peak <-12dB), did you swap, pre-normalize, or boost gain >1 without clipping `max_volume`?
- A7: Do UI sound effects use physical object textures that fit the film genre? If any synthetic tone, bleep, or notification appears, does it have a "system alert" narrative reason (`sound-design` §3.3)?
- A8: For BGM videos, did delivery include BGM and no-BGM (SFX kept) versions from one timeline? Are frames and SFX identical?
- A9: For beat-synced or SFX-dense videos, did the build compensate output offset and peak lag (`sound-design` §4.6)? Are constant, four-part pipeline, probe, method, and date logged? Is `SOURCE_BEAT0` clean with zero drift (`music-beat-sync` §5b)?
- A10: Do new or replaced SFX come from Freesound (except user-specified audio)? Does each file log URL, author, license, preview/original flag, hash, and metrics? Are CC BY credits ready, unknown/BY-NC excluded, edits logged, local files used, and listening verified?

### Q: Visual Technical Quality

Run the full `aesthetic-rules.md` checklist. Inspect text sharpness, framing, rounded-corner masking, 3D texture clarity, landing slots, and camera shake. Also check transition seams, cheap light effects, readable hold duration, and deterministic rendering.

## Report Format

Number each verdict, and attach a frame number or screenshot to every issue:

```text
P1 ✓ Product positioning and core selling points are clear.
F2 ✗ Frame 340: The confirmed knowledge-graph feature is missing from the video.
V3 ✗ Frame 420: Large amber paper textures drift from the confirmed dark-blue tech direction.
S2 ✗ Frame 515: The user selected whip-pan, but the build uses flash-cut.
Q2 ✗ Frame 615: Body text blurs after the 3D push-in, shown in key frame f615.png.
```

End by grouping findings by severity: Must Fix, Recommended, and Cannot Verify. Never replace item-by-item checks with an unverified "looks good overall". Never mark items as passing just to make the report look clean.
