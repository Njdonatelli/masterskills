# Aesthetic Rules (Precedent-Based)

Source: Rework precedents from shipped promotional videos (see `template/` for the finished template).

**How to use this document**:
- Each entry requires three parts: a rule, a precedent (user quote and rework log), and self-check questions.
- Check every entry during Phase 7 acceptance in `pipeline.md`.
- Output a report using `<ID> ✓` or `<ID> ✗ (<location>)`, where `<location>` is the shot name or frame number.
- You can break a rule intentionally for style needs.
- Record each exception and its reason in the project documentation.
- ID prefixes: `R` (rhythm), `Q` (quality, camera, and composition), `S` (sound), `C` (copy), and `P` (process).
- Never renumber published IDs. Append new entries only.

## Contents

- Rhythm (R)
- Quality, Camera, and Composition (Q)
- Sound (S)
- Copy (C)
- Process (P)

---

## Rhythm (R)

### R1. Hold key information after settlement, and hold brand wordmarks for 1 full second
Rule: Hold information elements (title cards, numbers, full grids) static for `≥1s` before cutting. Give pause time to brand wordmarks first, not ordinary content cards.
Precedent: The user said, "Hold for one second after the first title finishes typing." The user later said, "Not the first title card. Hold the opening and closing `AI field lab` animations for 1 extra second." We paused the wrong object first, reverted, and reworked. Both opening and closing wordmarks now hold for 1 full second.
Self-check: Does every memorable frame get a full static hold? Did you give pause time to brand elements instead of ordinary cards?

### R2. Create speed from acceleration, bind group motion to physical metaphors, and end with a 0.5s pause
Rule: Use non-linear easing and uneven staggering for all entrances and scrolls. Linear motion looks cheap. Accelerate large groups into place using a physical metaphor such as dealing cards. Hold static for `0.5s` after the grid fills before cutting.
Precedent: The user said, "As cards stack downward, increase speed and scroll rate. Pause 0.5 seconds at the end." The user added, "Final speed is too slow. Move cards into slots automatically at rising speed." We added an accelerated scroll and a `0.5s` pause, then switched to card-deal acceleration. Five abstract flood attempts failed. The card-dealing metaphor passed in one round.
Self-check: Does any element move at constant linear velocity? Does batch entry accelerate toward the end and pause briefly after landing?

### R3. Prefer slower pacing: slow the first draft, keep main action arcs ≥3s, and match human interaction speed
Rule: Keep the opening action arc (focus, hover, settle) at least `3s` long. Match simulated interactions (typing, filtering, clicking) to human speed so viewers can repeat them. Reserve hold frames in the timeline because first drafts are almost always too fast.
Precedent: Six feedback items asked for slower pacing or longer holds. Zero items asked for faster motion. The user said, "The first shot is too fast. Slow it to 3 seconds." The user added, "Typing and card filtering move too fast. Reduce their speed." We slowed the opening to `3s` and rebuilt the interaction with calm pacing.
Self-check: Watch each shot as a first-time viewer. Which detail moves too fast to read? Can you repeat the UI steps in real time alongside the video?

### R4. Constrain timing on beat cuts without amplifying motion: limit full-frame impacts to ≤3 per video and animate element layers by default
Rule: Strong-beat BGM cuts do not mean pulsing the entire frame on every beat. Treat full-frame or camera-layer impacts (scale pumps, camera shake, flash frames, negative frames) as major slams. Limit them to `≤3` instances per video. Align them to the strongest hits in `music-beat-sync.md` §2b. Space adjacent instances by `≥16` beats. Apply all other beat animations only to hero element layers. Limit beat-pump bursts to `≤4` beats per burst and `≤1` burst per video. Treat the kick hit list as a candidate pool, not a trigger. **Count one technique use as one slot, not its sub-events.** One card use (three flashes in `paparazzi`, three cuts in `trailer-bumper`) takes one slot. Card burst limits and per-video caps still apply.
Precedent: On 2026-08-22, the user reported, "When music plays, the camera shakes with the rhythm and hurts comfort." We had mapped every kick in `music-beat-sync.md` to a full-frame pump. Strong drum tracks place a kick on almost every beat, turning camera scaling into beat jitter. `Q3` bans noise jitter (`handheld`), and `R4` bans rhythmic beat jitter.
Self-check: Inspect 8 consecutive beats in a high-energy section frame by frame. Does the full frame scale or shift on every beat? Count all full-frame or camera-layer impacts. Do they stay within 3 slots and match the strongest hit list?

---

## Quality, Camera, and Composition (Q)

### Q1. Capture real screenshots for existing pages, restrict custom UI to non-replica scenes, and sanitize risky data
Rule: For existing product pages, capture real pages first with a headless browser (full-page textures, element cutouts, coordinate JSON). Never rebuild existing pages from manual mock textures. Build custom UI only in non-replica scenes (abstract openings, brand segments, standalone showcase items). Custom UI must meet publication-grade quality (`Q10`) and clear visual meaning. Otherwise, revert to real screenshots. Keep public demo data only after the product brief confirms safety. Replace, redact, or freeze all customer, personal, internal, secret, live, or sensitive data before capture. Apply this data rule to custom UI assets too.
Precedent: The user said, "Use real pages and add animation." The user added, "Use fake data and omit customer names." We rebuilt shots from the real dashboard and discarded manual textures. On 2026-07-13, the user clarified: "Not all assets require real screenshots. Build custom UI if quality and clarity stay high." The ban now targets manual replicas of existing pages.
Self-check: Check every UI asset. Does it show an existing page? If yes, did you capture a real screenshot? Do custom UI pieces meet `Q10` quality and clarity? Does all source data omit unauthorized sensitive values?

### Q2. Rasterize UI textures at native high resolution before shrinking in 3D, and check the texture chain first for blurry text
Rule: Rasterize UI textures in 3D scenes at `2–4x` display size. Downsample them in 3D. Magnify with layout-level CSS `zoom` instead of `transform: scale()`. When text blurs, inspect the rasterization pipeline before adjusting the camera or `DoF`.
Precedent: The user flagged blur in three rounds: "Cards turned blurry," "Still lacks sharpness, with pixel blocks," and "First-shot text sharpness remains broken." Adjusting `DoF` failed. Native-size rasterization delivered `4x` sharpness. Applying CSS `zoom` across all 3D page layers fixed the root cause.
Self-check: Inspect zoomed or perspective frames at full size. Do text edges show pixel blocks? Is the source texture resolution at least `2x` the display size?

Technique details (from the `hires-rasterize-3d-text` card, reference in `template/src/aifl/live/PageCam.tsx`):
- **Root cause**: Chromium rasterizes 3D composited layers at `1920`px layout width, then scales them on the GPU. Downsampling before upscaling blurs text regardless of camera or depth-of-field settings.
- **Solution**: Magnify using CSS `zoom` (layout-level scaling) instead of `transform: scale(zoom)`. Chromium then rasterizes at the larger device size and downsamples from a sharp source. Convert coordinates using `Tx = 960/zoom − cx` to keep flat-mode framing (see `PageCam.tsx:100-114`). Omitting this conversion shifts the focal point.
- **Supporting setup**: Capture full pages at `2x` (`deviceScaleFactor: 2`). Capture hero elements separately at `4x`. Apply a `6f` crossfade during camera approach to hide the lower-resolution page texture. Longer fades expose alignment offsets between both layers.
- **Debug order**: Check the texture chain first when text blurs: capture scale, rasterization path, and scaling method. Inspect the camera last. `DoF` adds atmosphere only and never fixes sharpness. Verify text edges on cropped, zoomed frames rather than thumbnails.

### Q3. Keep the camera steady: omit handheld shake in product promo videos by default
Rule: Disable `handheld shake` in bright UI promotional videos. Use tiny camera noise only in dark atmospheric videos targeting a documentary feel. Inspect rendered frames to prevent accidental jitter.
Precedent: The user asked, "The camera angle looks bad, and why does it jitter slightly?" Removing `handheld shake` and reframing eliminated jitter complaints. A separate dark atmospheric video kept `shake=0.02` without complaints, setting the inferred boundary.
Self-check: Inspect rendered frames for every shot. Does any unintended camera jitter occur without narrative cause?

### Q4. Limit sheen and sweep effects: never apply to groups, allow at most once on the hero element per shot, and clip to rounded corners
Rule: Never apply `glint` or sweep effects across multiple elements. Animate batch entries with motion alone instead of flashing items. Clip every remaining light effect to its host element's `border-radius` and `overflow` bounds. Light spilling outside rounded corners looks cheap. Do not ban light effects outright. Single-target `sheen` or sweep highlights on a hero element remain valid if rendered frames look good.
Precedent: The user rejected two effects: "Every card does not need to flash," and "Remove the sweeping glare on card entry. It looks bad." We removed per-card `glint`, removed the sweep glare, and clipped chip highlights inside rounded corners. On 2026-07-13, the user noted the rejection targeted poor craft rather than the technique itself. The group ban and corner clipping stay active, while strong single-target sweeps remain allowed.
Self-check: Count all `glint` and `sweep` uses in the video. Does any shot exceed one hero use? Does `border-radius` clip every light effect? Did you watch each light effect at full playback speed?

### Q5. Focus the opening on one hero: one subject with a complete motion arc outperforms group choreography
Rule: Keep the opening minimal: one hero subject executing one complete motion arc. That arc covers spotlight, approach, hover, stroke glow, and settle. Competing elements weaken the first impression.
Precedent: The user said, "Focus the first shot on one card with better texture." After six full opening rewrites in one night, the single-card design locked and held until final delivery.
Self-check: How many focal targets compete in the opening shot? Does the hero element complete a clear start-middle-end arc?

### Q6. Prioritize readability in camera angles: shoot dense information straight-on, shoot text close-ups horizontally from the side, and verify tilted shots individually
Rule: Select stylized camera angles per shot rather than globally. Narrative or emotional shots can tilt, while dense lists and stacks stay straight-on. Shoot text-heavy card close-ups horizontally from the side. Avoid steep low or high angles that hurt text legibility.
Precedent: Global tilted angles failed review. The user said, "This looks bad, including the change to the content list page (paper list in the template). Revert it." We reverted the list page to straight-on framing. The user added, "Shoot that single card from the left instead of from below." We switched to a left-side hero camera.
Self-check: Inspect every tilted camera shot. Why did you tilt the camera? Can viewers read all text clearly from that angle?

### Q7. Use four elements for object close-ups: side tilt, perceptible height, orbital camera motion, and a contrasting dark textured background
Rule: Give object close-ups strong environmental contrast. Combine a tilted side angle, visible stack height, an `orbit` move, and a dark contrasting background such as brushed metal. Transition to the main scene by moving the camera away steadily.
Precedent: The user said, "Tilt the camera from the side. Give stacked items visible height and orbit around them. Use a dark metallic background. Move the camera back to reveal the dashboard." We upgraded the initial `pile` close-up `orbit` to dark brushed metal, taller stacks, and an orbital pullback.
Self-check: Does the close-up subject show clear volume and background contrast? Does the camera execute an orbital or pullback move instead of staying static?

### Q8. Build the ending as a launch group photo: move elements from all sides around the wordmark at peak energy
Rule: End multi-feature products with a group-photo frame. Pull one representative item per demonstrated feature toward the center from all directions. Match closing scale to peak energy using a `crane` move, stage lighting, and particles. First-draft endings are almost always too conservative.
Precedent: The user said, "Pull core items from every page from different directions into a group-photo frame." The user added, "Add more effects, animation, and camera movement like a product launch." We upgraded the assembly with a `crane` move, stage lights, and gold dust.
Self-check: Does the ending mark the highest energy point in the video? Does the final frame include one item from every showcased feature?

### Q9. Land animated entrances inside real layout slots, never floating above the page
Rule: Embed incoming items directly into real page layout slots and expand scroll flows. Never leave items floating permanently above the UI, which looks fake.
Precedent: The user said, "Move the research question list from above directly into the dashboard." The user added, "Do not leave 10 project cards floating above. Scroll down and place them below without overlap." We embedded rows into the layout and converted the grid to scroll-driven expansion.
Self-check: Does every entering element land at real page layout coordinates? Does any element remain suspended above the page permanently?

### Q10. Make document mockups publication-grade: native typography, full text density, and complete page chrome
Rule: Viewers read every visible word on screen. Fill document mockups with realistic text density using the product's native typography and styling. Include full layout chrome such as sidebars and comment panes. Low-effort poster-plus-slogan mockups require full rework.
Precedent: The user said, "Match weekly report text to the real layout and style. Fill the text completely and show both sidebars." After rejecting the initial sticker-and-slogan draft, we rebuilt the shot with native typography and both sidebars visible.
Self-check: Pause on any frame of a document shot. Does the copy read like real product data? Are all structural chrome pieces (sidebars, comments, headers) visible?

### Q11. Enforce minimum effective text heights for readable copy: ≥5% frame height for captions, ≥3% for supporting text, measured in final pixels
Rule: Calibrate `1080p` exports for mobile and small-embed playback. Narrative captions require an **effective height of `≥56px` (`≥5.2%` of frame height, `60px` recommended)**. Subtitles, counters, and URLs require `≥32px` (`≥3%`). Compute `effective height = fontSize × all ancestor scales × perspective compression` (estimate `cos(rotY)` for 3D shots). Measure actual pixels on rendered frames rather than code `fontSize`. Classify text into two states only: **texture** and **readable**. Texture text covers small screenshot details blurred or dimmed so viewers skip reading. Readable text meets size thresholds with clear contrast, using a scrim or shadow over light backgrounds. Never ship an unreadable middle state after reflowing text. Delete unreadable text rather than leaving it tiny. Never shrink closing URLs or calls to action below threshold.
Precedent: On 2026-07-25, the user said, "Several shots use tiny unreadable text." An audit found `S1/S2/S4` captions at `38–40px` (`~3.5%` frame height), `S6` sub-copy at `30px`, closing URL at `25px`, and a reflowed `S2` subtitle at `19px`. That `19px` subtitle proved the broken middle state. Raising all six locations to `60/40/34px` tiers passed review.
Self-check: Shrink one frame per captioned shot to `480px` width to simulate mobile playback. Can you read every line? Measure rendered pixel heights for readable text: are captions `≥56px` and supporting text `≥32px`? Does any text sit in an unreadable middle state?

---

## Sound (S)

### S1. Match music and SFX to video genre, not isolated UI events: pair driving electronic BGM with cinematic SFX and ban game sound-pack timbres (ban the timbre, not the action)
Rule: Build promo SFX from `whoosh`, `impact`, `riser`, `sparkle`, and `transition`. Ban timbres from game sound packs. Select driving, rhythmic electronic BGM such as tech-house. Audition candidate tracks inside the edited video before deciding.
Precedent: The user said, "The music and SFX sound too much like a video game. Find strong-drum rhythmic music and real product launch SFX." We replaced all `Kenney CC0` game sounds with `Mixkit` tech-house BGM and `whoosh/impact/riser/sparkle` SFX. The BGM passed after three tries in 34 minutes and became the template track.

**Ban the timbre, not the action** (prevent misreading this rule): This rule bans synthetic game-pack timbres such as synth plucks, bloops, cartoon bounces, and chimes. It never bans adding sound to click actions. When the video shows a click, switch, or break, add its matching Foley sound per `S4`. Ask this test question: does the sound resemble a **real physical object** (shutter, switch, glass, paper) or a **game-engine alert**? Keep the physical sound. Reject the game alert.
- The template uses `click-camera.mp3` at `0.6` volume (its loudest SFX), a real camera shutter sound rather than a UI beep.
- Inspect every Freesound UI search result individually. Real switch Foley often mixes with synthetic `confirmation`, `tone`, `bleep`, and `notification` clips. Use synthetic alerts only when a video intentionally shows system alerts (see `sound-design.md` §3.3).
- Real glass, paper, and surface recordings qualify as Foley and fit visual actions.

Self-check: Close your eyes and listen to the audio alone. Does it resemble a product launch teaser or a mobile game? Did you audition the BGM inside the edited video? Does every UI sound match physical Foley instead of a game alert?

### S2. Manage SFX in a frame-locked table: alternate dual samples, decrease volume in steps, and accelerate intervals for rapid bursts
Rule: Store all SFX in one declarative `{ frame, src, volume }` table. Annotate the matching visual action on every row. Never place SFX by guesswork. Prevent machine-gun repetition in bursts using three methods:
- Alternate two distinct samples.
- Decrease volume in steps across the sequence (for example `0.40→0.25` across six hits).
- Accelerate hit intervals to follow the animation curve.
When hits merge past individual perception, crossfade into a `swoosh`. (This repository avoids `playbackRate` pitch shifting.)
Precedent: The user said, "Change the sound when weekly items appear in the weekly report sidebar so it tracks each week." We built the frame-locked SFX table and added two alternating pluck samples. We shortened intervals from `8f` to `3f` and stepped six weekly pop volumes from `0.40` to `0.25`.
Self-check: Does every SFX row lock to an exact frame number with an action comment? Do rapid bursts sound musical rather than robotic?

### S3. Finalize audio after locking picture, and re-anchor the entire SFX table whenever the timeline changes
Rule: Place BGM and SFX after locking the picture structure. Any edit to shot duration or order requires re-anchoring every row in the SFX table before delivery. Audio lag relative to video is a mandatory pre-delivery check.
Precedent: The user said, "Adjust all SFX positions after those edits to match the new timeline." We re-anchored the entire SFX table to the `1085f` timeline. Eleven hours after anchoring the first pass, major picture edits forced a full rebuild. Two of three SFX passes happened solely because picture edits shifted the timeline.
Self-check: Did any shot duration or sequence order change in this round? If yes, did you verify and update every row in the SFX table?

### S4. Prefer physical Foley over decorative audio, and trim clips to match exact action duration
Rule: Match audio directly to visible actions (keyboard typing for typing shots, individual pops for list entries). Never mask distinct actions with generic `whoosh` clips. Trim long recordings with `Sequence` duration limits so each sound stops with its visual action.
Precedent: The user said, "Add typing SFX when weekly report content appears." We added typewriter audio to the document reveal and trimmed `keyboard.mp3` to `24f` and `44f` segments matching each context.

Key practices (`sound-design.md` §4.1): Base playback windows and gain on measurements of each downloaded file.
**Set explicit `durationInFrames` for action clips >5s**, stretch ambient tracks across shots, and keep natural `impact` reverb tails.
**Watch quiet assets with peaks <-12dB**: Because `volume` acts as a multiplier, `1.0` can still hide under BGM.
Replace or normalize the source file first. If using gain `>1`, measure peak levels on the rendered output. Then re-measure the file and update the source record.

Self-check: Does every distinct action (typing, clicking, landing) use dedicated Foley? Does any SFX play past the end of its visual action? Can you hear every SFX clearly over BGM in the final render?

### S5. Compensate two alignment offsets: measure output track lag once per render pipeline and measure asset peak lag per file
Rule: Rendered exports show a constant audio lag relative to video. The output encoding and muxing pipeline causes this lag, not `<Audio>` or `Sequence.from`. AAC encoder priming typically adds `2048` samples (`≈1.28f@30fps` at `48kHz`), tracked in `remotion-dev/remotion#7099`. Measure this offset once per render pipeline (Remotion version, codec, sample rate, and container). Extract audio from a rendered export. Run normalized cross-correlation against `2–3` sharp original SFX files. Confirm consistent residuals across probes. Record the pipeline parameters with the measured value. Subtract the offset inside the render-layer `from` formula rather than editing table frame numbers. Measure peak lag per file when an asset's energy peak sits away from start. Apply `from = target peak frame − peak lag − output offset`. Keep truncation windows unchanged and watch the `2f` intro limit from `sound-design.md` §4.6.
Precedent: `AiflPromo` measured `click` lag at `2032` samples and `impact` lag at `2066` samples (`≈1.27–1.29f`). Those numbers match AAC priming because the output `elst` box omitted pre-roll trimming. The older `promo-ink` project measured `4f` (`≈133ms`, unverified root cause), proving constants must never cross pipelines. Without both offsets, the heaviest hit lagged `0.27s`, breaking sync. A `2–3f` offset makes intentional beat motion look like random jitter (one cause of the 2026-08-22 feedback).
Self-check: Did you measure output track offset for this exact pipeline and record its four parameters? Does one central `from` formula apply the offset rather than manual table edits? Did you measure peak lag for every delayed-attack asset?

---

## Copy (C)

### C1. Rewrite copy against final locked visuals, and add short captions to animation-only shots
Rule: Treat first-draft copy as placeholder text. After locking visuals, rewrite every copy line shot by shot against the rendered picture. Add short narrative captions to pure animation segments so no shot stays silent, except clean closing brand frames.
Precedent: The user said, "Rewrite copy against the full video because current lines mismatch visuals. Also add narration captions to animated shots." We rewrote the title copy and added bottom captions to live-product segments.
Self-check: Compare every line of copy against its scene. Does the text match screen content? Does any animation segment last over 3 seconds without a caption?

### C2. Write slogans as "team + product feature + concrete benefit", replace abstract metaphors, and precede major features with a lead-in card
Rule: Write concrete copy naming actual product features (`Paper Radar`, `weekly report`). Replace vague metaphors such as `board` and `place`. Insert a lead-in title card before revealing major features.
Precedent: The user edited three phrases directly: `'All your research, one board'` became `'All team's research, one place to go'`, `'The morning reading'` became `'Paper Radar, tailored for your morning reading'`, and a text card preceded the final document shot. We updated all three phrases and added the document `lead-in` card.
Self-check: Does every slogan include a specific feature name or concrete benefit? Does any line rely solely on an abstract metaphor?

### C3. Place 3D annotations inside the same 3D space: use page-space coordinates, shared perspective, angled framing, large text, and marker highlights
Rule: Place 3D scene annotations inside the same 3D space (page coordinates, shared camera perspective, `translateZ` elevation, drop shadow). Flat screen-space overlays feel disconnected from the scene. Style annotations with large serif type and highlighter marks on keywords.
Precedent: The user rejected the initial flat overlay. They requested: "Put large highlighted text on the left, float it in 3D space, and shoot at an angle." We moved the `hero-hover` note into page-space 3D with angled perspective and marker highlights.
Self-check: Inspect every text block inside a 3D shot. Does it move with the 3D camera, or stay glued flat to the glass?

---

## Process (P)

### P1. Render and inspect still frames before every handoff, and never delegate first-pass QA to the user
Rule: After every edit round, render and inspect keyframe stills yourself (checking framing, jitter, text sharpness, and clipping). Use pixel tools (cropped zoom and two-frame diffs) before asking the user to review.
Precedent: On first review, the user asked, "Did you take screenshots to inspect quality? The camera angle looks bad and jitters." That started `crop/diff/measure` checks and versioned `out/qa/` still archives, moving reviews to frame evidence.
Self-check: Which rendered frames did you inspect before sending this build? Do key shots keep saved screenshots proving quality?

### P2. Deconstruct reference material into an explicit technique list, then evaluate each technique per shot instead of applying globally
Rule: When given a reference video, extract frames and write a `motion breakdown` in the spec. List each animation, transition, and effect implementation. Adopt or reject each technique per project fit. Treat reference images as examples for one shot category, never a blanket style for the whole video.
Precedent: The user said, "Extract frames from the reference video, reproduce them, and adapt only what fits." Writing the `motion breakdown` into the spec led to fast approvals. Conversely, applying three reference images globally as a tilted camera failed review and forced a rollback.
Self-check: Did you record an explicit keep or discard decision for every reference technique? Did you treat one reference image as a global video style?

### P3. Clarify ambiguous feedback targets before editing, and revert the entire commit cleanly if you edit the wrong target
Rule: Confirm which element ambiguous feedback ("the first title") targets before editing. If you edit the wrong target, revert the entire commit cleanly and rebuild on the correct target. Never patch over mistakes. Keep commits atomic for one-step rollback.
Precedent: The user clarified, "Not the first title card. Hold the opening and closing `AI field lab` animations." After holding `card1` by mistake, we cleanly reverted within 8 minutes and reworked the right target to approval.
Self-check: Do you know the exact target of the user feedback? Does your commit scope permit a clean one-step revert?

### P4. Map every item on a feature list to one shot, give each animation technique one hero spotlight, and delete duplicate shots or messages
Rule: List all required product features (`dashboard`, `detail`, `papers`, `weekly report`, `brand`) before production. Map each feature to a dedicated shot. Give each animation technique (fly-in, stacking, page turn) only one hero role across the video. Check what new information each shot adds. Delete any repeated visual asset or repeated tagline.
Precedent: The user said, "Animations repeat and miss full site features," and "Where is the weekly report?" We added the missing feature shot. Later, the user said, "The second-to-last shot repeats project cards. Remove it." We deleted the duplicate overview shot and deduplicated closing lines.
Self-check: Does every item on the feature list map to one shot? Do any two shots reuse the same hero technique or repeat one message?
