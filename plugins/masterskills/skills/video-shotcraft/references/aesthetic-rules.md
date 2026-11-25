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
Precedent: The user said, "Hold for one second after the first title finishes typing." The user later clarified, "Not the first title card. Hold the opening and closing `AI field lab` animations for 1 extra second." We paused the wrong object first, reverted, and reworked. Both opening and closing wordmarks now hold for 1 full second.
Self-check: Does every memorable frame get a full static hold? Did you give pause time to brand elements instead of ordinary cards?

### R2. Create speed from acceleration, bind group motion to physical metaphors, and end with a 0.5s pause
Rule: Use non-linear easing and uneven staggering for all entrances and scrolls. Linear motion looks cheap. Accelerate large groups of items into position using a physical metaphor such as dealing cards. Hold static for `0.5s` after the grid fills before cutting.
Precedent: The user said, "As cards stack downward, speed and scroll rate must increase, then pause for 0.5 seconds at the end." The user added, "The final speed is still too slow. Cards should move to their slots automatically at increasing speed." We first added an accelerated scroll and a `0.5s` pause. Then we switched to hard card-deal acceleration. Five abstract flood attempts failed, whereas the card-dealing metaphor passed in one round.
Self-check: Does any element move at constant linear velocity? Does batch entry accelerate toward the end and pause briefly after landing?

### R3. Prefer slower pacing: make the first draft slower, keep main action arcs ≥3s, and match human interaction speed
Rule: Keep the opening main action arc (focus, hover, and settle) at least `3s` long. Match simulated interactions (typing, filtering, clicking) to real human speed. Viewers must be able to follow the sequence. Reserve hold frames in the timeline because first drafts are almost always too fast.
Precedent: Six independent feedback items requested slower pacing or longer holds, and zero items requested faster motion. The user said, "The first shot is still too fast. Reduce its speed to 3 seconds." The user also said, "Typing in the search box and filtering cards happens too fast. Reduce the speed." We slowed the opening to a `3s` macro shot and rebuilt the interaction segment with calm type-and-filter pacing.
Self-check: Watch each shot as a first-time viewer. Which detail moves too fast to read? Can you repeat the simulated UI steps in real time alongside the video?

### R4. Constrain timing on beat cuts without amplifying motion: limit full-frame impacts to ≤3 per video and animate element layers by default
Rule: Strong-beat BGM cuts do not mean pulsing the entire frame on every beat. Treat full-frame or camera-layer impacts (scale pumps, camera shake, flash frames, negative frames) as major slams. Limit them to `≤3` instances across the video. Align them to the strongest hits from `music-beat-sync.md` §2b. Space adjacent instances by `≥16` beats. Apply all other beat animations only to hero element layers. Limit beat-pump bursts to `≤4` beats per burst and `≤1` burst per video. Treat the kick hit list as a candidate pool, not a trigger. **Count one technique or set-piece use as one slot, not its internal sub-events.** One card use (three flashes in `paparazzi`, three cuts in `trailer-bumper`) uses one slot. The card's own burst limits and video-wide caps still apply.
Precedent: On 2026-08-22, the user reported, "When music plays, the camera shakes with the rhythm and hurts viewing comfort." We had mapped every kick in `music-beat-sync.md` to a full-frame pump. Strong drum tracks have a kick on nearly every beat, turning camera-layer scaling into beat-frequency jitter. This rule matches `Q3`: `Q3` bans random noise jitter (`handheld`), and `R4` bans rhythmic beat jitter.
Self-check: Inspect 8 consecutive beats in a high-energy section frame by frame. Does the full frame scale or shift on every beat? Count all full-frame or camera-layer impacts across the video. Do they stay within 3 instances and match the strongest hit list?

---

## Quality, Camera, and Composition (Q)

### Q1. Capture real screenshots for existing pages, restrict custom UI to non-replica scenes, and sanitize risky data
Rule: For shots showing existing product pages, capture real pages first with a headless browser (full-page textures, element cutouts, and coordinate JSON). Never rebuild existing pages from manual mock textures. You can build custom UI only in non-replica scenes (abstract openings, brand segments, or standalone showcase components). Custom UI must meet publication-grade quality (`Q10`) and clear visual meaning. Otherwise, revert to real screenshots. Keep public demo data only after the product brief confirms it is safe. Replace, redact, or freeze all customer, personal, internal, secret, live, or sensitive data before capture. Apply this same data rule to custom UI assets.
Precedent: The user said, "Use real pages and add animation to them." The user also said, "Do not use real data. Fabricate fake data and do not mention customer names." We rebuilt the shots from the real dashboard page and discarded an afternoon of manual texture work. On 2026-07-13, the user refined the rule: "Assets do not all need to come from real screenshots. You can craft custom UI components if quality and clarity stay high." The ban now targets manual replicas of existing pages.
Self-check: Check every UI asset. Does it depict an existing page? If yes, did it come from a real screenshot? Do custom UI pieces meet `Q10` quality and clarity? Does all source data follow the approved policy without unauthorized customer, personal, internal, or secret values?

### Q2. Rasterize UI textures at native high resolution before shrinking in 3D, and check the texture chain first for blurry text
Rule: Rasterize UI textures in 3D scenes at `2–4x` display size. Downsample them in 3D. Magnify using layout-level CSS `zoom` instead of `transform: scale()`. When text appears blurry, inspect the rasterization pipeline before adjusting the camera or `DoF`.
Precedent: The user flagged blur across three rounds: "The cards became clearly blurry," "Still not sharp enough, with visible pixel blocks," and "Text sharpness in the first shot is still unsolved." Adjusting `DoF` failed to fix the blur. Native-size rasterization delivered true `4x` sharpness. Applying CSS `zoom` across all 3D page layers fixed the root cause.
Self-check: Inspect zoomed or perspective shots frame by frame at full size. Do text edges show pixel blocks? Is the source texture resolution at least `2x` the rendered display size?

Technique details (from the `hires-rasterize-3d-text` card; reference implementation in `template/src/aifl/live/PageCam.tsx`):
- **Root cause**: Chromium rasterizes 3D composited layers at a `1920`px layout width, then scales them on the GPU. Downsampling content before upscaling makes text blurry regardless of camera or depth-of-field parameters.
- **Solution**: Magnify using CSS `zoom` (layout-level scaling) instead of `transform: scale(zoom)`. Chromium then rasterizes at the magnified device size and downsamples from a sharp source. Convert coordinates using `Tx = 960/zoom − cx` to preserve flat-mode framing (see `PageCam.tsx:100-114`). Omitting this conversion shifts the focal target.
- **Supporting setup**: Capture full pages at `2x` (`deviceScaleFactor: 2`). Capture hero elements separately at `4x`. Apply a `6f` crossfade during camera approach to hide the lower-resolution page texture. Longer fades reveal misalignment between the two layers.
- **Debug order**: Check the texture resolution chain first when text blurs: capture scale, rasterization path, and scaling method. Inspect the camera last. `DoF` creates atmosphere only and never fixes sharpness issues. Verify text edges on cropped, magnified frames rather than thumbnails.

### Q3. Keep the camera steady: omit handheld shake in product promo videos by default
Rule: Disable `handheld shake` in bright-background UI promotional videos. Use tiny camera noise values only in dark atmospheric videos targeting a documentary feel. Inspect rendered frames to confirm no accidental jitter occurs.
Precedent: The user asked, "The camera angle looks bad, and why is there a slight jitter?" Removing `handheld shake` and reframing reduced jitter complaints to zero. Another dark atmospheric video kept `shake=0.02` without complaints, establishing the inferred scope boundary.
Self-check: Inspect rendered frames for every shot. Does any unintended camera jitter appear without a narrative reason?

### Q4. Limit sheen and sweep effects: never apply to groups, allow at most once on the hero element per shot, and clip to rounded corners
Rule: Never broadcast `glint` or sweeping light effects across multiple elements. Animate batch entrances through motion alone rather than flashing each item. Clip every remaining light effect to its host element's `border-radius` and `overflow` bounds. Light spilling outside rounded corners looks cheap. Do not ban light effects completely. Single-target `sheen` or sweep highlights on a hero element remain allowed if the rendered frames look good.
Precedent: The user rejected two effects: "Every card does not need to flash," and "Remove the sweeping glare when cards appear. It looks bad." We removed per-card `glint`, deleted the sweeping glare, and clipped chip highlights inside rounded corners. On 2026-07-13, the user clarified that the rejection targeted poor implementation quality rather than the technique itself. The group ban and corner-clipping requirement remain unchanged, while well-built single-target sweeps stay permitted.
Self-check: Count all `glint` and `sweep` occurrences in the video. Does any shot apply them beyond one hero occurrence? Does `border-radius` clip every light effect? Did you watch every remaining light effect at normal playback speed and confirm its quality?

### Q5. Focus the opening on one hero: one subject with a complete motion arc outperforms group choreography
Rule: Keep the opening focused on minimal elements: one hero subject executing one complete motion arc. That arc includes spotlight, approach, hover, stroke glow, and settle. Multiple competing elements weaken the first impression.
Precedent: The user said, "In the first shot, focus on one card and give it better texture." After six full opening rewrites in one night, the single-card structure locked and stayed unchanged through final delivery.
Self-check: How many focal targets compete for attention in the opening shot? Does the hero element complete a clear start-middle-end motion arc?

### Q6. Prioritize readability in camera angles: shoot dense information straight-on, shoot text close-ups horizontally from the side, and verify tilted shots individually
Rule: Choose stylized camera angles per shot rather than globally. Narrative or emotional shots can tilt, while dense lists and stacks must remain straight-on. Use horizontal side angles for text-heavy card close-ups. Avoid steep low or high angles that distort text legibility.
Precedent: Applying tilted angles globally failed review. The user wrote, "This does not look good. The change to the content list page (paper list in the template) is also bad. Revert it." We reverted the list page to straight-on framing. The user also said, "Focus on one card from the left side instead of from below." We switched to a left-side hero camera.
Self-check: Inspect every tilted camera shot. Why did you tilt the camera? Can viewers read all text clearly from that angle?

### Q7. Use four elements for object close-ups: side tilt, perceptible height, orbital camera motion, and a contrasting dark textured background
Rule: Give object and asset close-ups strong environmental contrast. Combine a tilted side angle, stacked volume with clear height, an `orbit` move, and a dark contrasting background such as brushed metal. Transition back to the main scene by moving the camera away smoothly.
Precedent: The user requested, "Tilt the camera from the side. Give stacked items clear height, and orbit around the stack. Use a dark metallic background. Then move the camera back to reveal the dashboard background." We refined the initial `pile` close-up `orbit` into the final dark brushed-metal backdrop, taller stack, and orbital pullback.
Self-check: Does the close-up subject show clear volume and background contrast? Does the camera execute an orbital or pullback move instead of staying static?

### Q8. Build the ending as a launch group photo: move elements from all sides around the wordmark at peak energy
Rule: End multi-feature products with a group-photo layout. Pull one representative element from each demonstrated feature toward the center from multiple directions to form a fixed group. Match the closing production scale to peak video energy using a `crane` move, stage lighting, and particles. Initial endings are almost always too conservative.
Precedent: The user said, "Core elements from every page should move in from different directions to form a group-photo frame." The user added, "Add more effects, animation, and camera movement so it feels like a product launch." We upgraded the assembly to launch scale with a `crane` move, stage lighting, and gold dust particles.
Self-check: Does the ending represent the highest energy point of the video? Does the final frame include one representative element from every showcased feature?

### Q9. Land animated entrances inside real layout slots, never floating above the page
Rule: Embed incoming elements directly into real page layout slots and expand scroll flows. Never leave elements floating permanently above the interface, which looks artificial.
Precedent: The user said, "The research question list should enter from above and embed into the dashboard." The user also said, "Do not leave 10 project cards floating over the page. Scroll downward and align them below without overlap." We embedded row elements into the layout and converted the grid to scroll-driven expansion across almost the entire file.
Self-check: Does every incoming element land at real coordinates inside the page layout? Does any element remain suspended above the page permanently?

### Q10. Make document mockups publication-grade: native typography, full text density, and complete page chrome
Rule: Viewers read every word visible on screen. Fill document and report mockups with realistic text density using the product's native typography and styling. Include full layout chrome such as sidebars and comment panes. Low-effort poster-plus-slogan mockups require complete rework.
Precedent: The user specified, "Weekly report text must match the current layout and style, with mock content filling the page and both the left sidebar and right comment pane fully visible." After rejecting the initial sticker-and-slogan mockup, we rebuilt the shot with full native typography and both sidebars visible.
Self-check: Pause on any frame of a document shot. Does the copy read like real product data? Are all structural chrome elements (sidebars, comments, headers) visible in frame?

### Q11. Enforce minimum effective text heights for readable copy: ≥5% frame height for captions, ≥3% for supporting text, measured in final pixels
Rule: Calibrate `1080p` exports for mobile and small-embed playback. Narrative captions require an **effective height of `≥56px` (`≥5.2%` of frame height; `60px` recommended)**. Subtitles, counters, and URLs require `≥32px` (`≥3%`). Calculate `effective height = fontSize × all ancestor scales × perspective compression` (estimate `cos(rotY)` for 3D shots). Measure actual pixels on rendered frames rather than code `fontSize`. Classify text into two states only: **texture** and **readable**. Texture text covers small screenshot details blurred or dimmed so viewers skip reading. Readable text meets size thresholds with clear contrast, using a scrim or shadow over light backgrounds. Never ship an unreadable middle state after reflowing text. Delete unreadable text rather than leaving it tiny. Never shrink closing URLs or calls to action below threshold.
Precedent: On 2026-07-25, the user said, "Several shots have tiny text that is completely unreadable." An audit of the gallery promo found `S1/S2/S4` captions at `38–40px` (`~3.5%` frame height), `S6` sub-copy at `30px`, closing URL at `25px`, and a "reflowed for readability" `S2` subtitle at only `19px`. That `19px` subtitle exemplified the broken middle state. Raising all six locations to `60/40/34px` tiers passed verification.
Self-check: Shrink one frame from each captioned shot to `480px` width to simulate mobile playback. Can you read every sentence? Measure rendered pixel heights for all readable text: are captions `≥56px` and supporting text `≥32px`? Does any text sit in an unreadable middle state?

---

## Sound (S)

### S1. Match music and SFX to video genre, not isolated UI events: pair driving electronic BGM with cinematic SFX and ban game sound-pack timbres (ban the timbre, not the action)
Rule: Build the promotional SFX palette from `whoosh` (camera movement), `impact` (landing), `riser` (buildup), `sparkle` (light effect), and `transition` (scene change). Ban game sound-pack timbres. Select driving, rhythmic electronic BGM such as tech-house. Audition candidate tracks directly inside the edited video before deciding.
Precedent: The user said, "Both the music and SFX sound too much like a video game. Find music with strong drums and rhythm, plus typical product launch video SFX." We replaced all `Kenney CC0` game sounds with `Mixkit` tech-house BGM and `whoosh/impact/riser/sparkle` SFX. The final BGM passed after three iterations in 34 minutes and became the template reference.

**Ban the timbre, not the action** (prevent misreading this rule): This rule bans game-pack synthetic timbres such as synth plucks, bloops, cartoon bounces, and game-over chimes. It does not ban adding audio to click actions. When the video shows a click, switch, or break, add its matching Foley sound as required by `S4`. Apply this test question: does the sound resemble a **real physical object** (shutter, mechanical switch, glass, paper) or a **game-engine feedback alert**? Keep the physical sound. Reject the game alert.
- The template video uses `click-camera.mp3` at `0.6` volume (its loudest SFX), which is a real camera shutter sound rather than a UI beep.
- Inspect every Freesound UI search result individually. Real switch Foley often mixes with synthetic `confirmation`, `tone`, `bleep`, and `notification` files. Use synthetic alerts only when a video intentionally depicts system notifications (see `sound-design.md` §3.3).
- Real glass, paper, and surface sounds qualify as Foley and fit visual actions.

Self-check: Close your eyes and listen to the audio track alone. Does it sound like a product launch teaser or a mobile game? Did you audition the BGM inside the edited video? Does every UI sound match physical object Foley rather than a game alert?

### S2. Manage SFX in a frame-locked table: alternate dual samples, decrease volume in steps, and accelerate intervals for rapid bursts
Rule: Manage all SFX in one declarative `{ frame, src, volume }` table. Annotate the matching visual action on every row. Never place SFX by guesswork. Prevent machine-gun repetition during rapid bursts with three methods: alternate two distinct samples, decrease volume in steps across the sequence (for example `0.40→0.25` across six hits), and accelerate intervals to follow the animation curve. When hits merge past individual perception, fade the sequence into a `swoosh`. (This repository varies repeats without `playbackRate` pitch shifting.)
Precedent: The user said, "When weekly items appear in the left sidebar of the weekly report, change the sound effect to match each week appearing." We created the frame-locked SFX table and added two alternating pluck samples. We accelerated intervals from `8f` to `3f` and decreased the six weekly pop volumes from `0.40` to `0.25`.
Self-check: Does every SFX row lock to a specific frame number with a matching action comment? Do rapid bursts sound like intentional musical rhythm instead of robotic repetition?

### S3. Finalize audio after locking picture; re-anchor the entire SFX table whenever the timeline changes
Rule: Place BGM and SFX after the picture structure is largely locked. Any edit to shot duration or order requires re-anchoring every row in the SFX table before delivery. Audio lag relative to video is a mandatory pre-delivery check.
Precedent: The user instructed, "After making these edits, adjust all SFX positions to match the new timeline." We re-anchored the entire SFX table to the updated `1085f` timeline. Eleven hours after anchoring the first SFX pass, major picture edits forced a full rebuild. Two of the three total SFX passes happened solely because picture edits shifted the timeline.
Self-check: Did any shot duration or sequence order change in this round? If yes, did you verify and update every row in the SFX table?

### S4. Prefer physical Foley over decorative audio, and trim clips to match exact action duration
Rule: Match audio directly to visible actions (keyboard typing for typing shots, individual pops for list item entries). Never mask distinct actions with generic `whoosh` sounds. Trim long recordings with `Sequence` duration limits so each sound ends with its visual action.
Precedent: The user said, "Add typing SFX when the weekly report content appears." We added typewriter audio to the document reveal and trimmed `keyboard.mp3` to `24f` and `44f` segments matching each context.

Key operating practices (`sound-design.md` §4.1): Set playback windows and gain from measurements of each downloaded file.
**Set explicit `durationInFrames` for action clips >5s**, stretch ambient tracks across the shot, and keep natural `impact` reverb tails.
**Watch quiet assets with peaks <-12dB**: Because `volume` acts as a multiplier, `1.0` may still get buried under BGM.
Prefer replacing or normalizing the source file. If using gain `>1`, measure peak levels on the rendered output. Then re-measure the file and update the source record.

Self-check: Does every distinct visual action (typing, clicking, landing) have dedicated Foley? Does any SFX continue sounding after its visual action ends? Can you hear every SFX clearly against BGM in the final render?

### S5. Compensate two alignment offsets: measure output track lag once per render pipeline and measure asset peak lag per file
Rule: Rendered exports show a constant audio lag relative to video. The output encoding and muxing pipeline causes this lag (AAC encoder priming, typically `2048` samples `≈1.28f@30fps` at `48kHz`; tracked in `remotion-dev/remotion#7099`), not `<Audio>` or `Sequence.from`. Measure this offset once per render pipeline (Remotion version, codec, sample rate, and container). Extract audio from a rendered export. Run normalized cross-correlation against `2–3` sharp original SFX files. Confirm consistent residuals across probes. Record the pipeline parameters with the measured value. Subtract the offset inside the render-layer `from` formula rather than editing individual frame numbers. Measure each asset's internal peak lag separately when the energy peak does not sit at file start. Apply `from = target peak frame − peak lag − output offset`. Keep truncation windows unchanged and note the `2f` intro boundary described in `sound-design.md` §4.6.
Precedent: `AiflPromo` measured `click` lag at `2032` samples and `impact` lag at `2066` samples (`≈1.27–1.29f`). Those numbers match AAC encoder priming because the output `elst` box did not declare pre-roll trimming. The older `promo-ink` project measured `4f` (`≈133ms`, unverified root cause), proving that offset constants must never transfer across pipelines. Without both compensations, the heaviest hit lagged by `0.27s`, causing obvious sync errors. Even a `2–3f` offset makes intentional beat-aligned motion read as random jitter (one cause of the 2026-08-22 feedback).
Self-check: Did you measure output track offset for this exact render pipeline and record its four parameters? Is compensation applied inside one central `from` expression rather than scattered across table numbers? Did you measure peak lag for every asset with a delayed attack?

---

## Copy (C)

### C1. Rewrite copy against final locked visuals, and add short captions to animation-only shots
Rule: Treat initial copy as placeholder text. After locking the visuals, rewrite every copy line shot by shot against the rendered picture. Add short narrative captions to pure animation segments so no shot stays silent, except clean closing brand frames.
Precedent: The user requested, "Rewrite the copy based on the full video content because the current copy does not match the visuals well. Also add narration captions to the animated sections." We rewrote the title copy and added bottom captions to the live-product segments.
Self-check: Compare every line of copy against its scene. Does the text match what appears on screen? Does any animation segment last over 3 seconds without a caption?

### C2. Write slogans as "team + product feature + concrete benefit", replace abstract metaphors, and precede major features with a lead-in card
Rule: Write concrete copy naming actual product features (`Paper Radar`, `weekly report`). Replace vague metaphors such as `board` and `place`. Insert a lead-in title card before revealing major features.
Precedent: The user edited three phrases word by word: change `'All your research, one board'` to `'All team's research, one place to go'`, change `'The morning reading'` to `'Paper Radar, tailored for your morning reading'`, and add a text card before the final document shot. We updated all three phrases and added the document `lead-in` title card.
Self-check: Does every slogan include a specific feature name or concrete benefit? Does any line rely solely on an abstract metaphor?

### C3. Place 3D annotations inside the same 3D space: use page-space coordinates, shared perspective, angled framing, large text, and marker highlights
Rule: When annotating a subject inside a 3D scene, place the annotation inside the same 3D space (page-space coordinates, shared camera perspective, `translateZ` elevation, and drop shadow). Flat screen-space overlays feel disconnected from the scene. Style annotations with large serif typography and highlighter marks on keywords.
Precedent: The user rejected the initial flat text overlay and specified: "Put the text on the left, make it larger and bolder with a highlight, suspend it in 3D space, and shoot it at an angle." We moved the `hero-hover` annotation into page-space 3D with angled perspective and marker highlights.
Self-check: Inspect every text block inside a 3D shot. Does it move with the 3D scene camera, or does it stay glued flat to the screen?

---

## Process (P)

### P1. Render and inspect still frames before every handoff; never delegate first-pass QA to the user
Rule: After every edit round, render and inspect keyframe stills yourself (checking composition, jitter, text sharpness, and clipping). Use pixel-level tools (cropped zoom inspection and two-frame diffs) when needed before asking the user to review.
Precedent: On first review, the user asked, "Did you take screenshots to inspect quality yourself? The camera angle looks bad and there is slight jitter." That prompted `crop/diff/measure` self-check scripts and versioned `out/qa/` still archives, shifting reviews to frame-based inspection.
Self-check: Which rendered frames did you inspect before sending this build? Do key shots have saved screenshots proving quality?

### P2. Deconstruct reference material into an explicit technique list, then evaluate each technique per shot instead of applying globally
Rule: When given a reference video, extract frames and write a `motion breakdown` in the spec. List each animation, transition, and effect implementation. Adopt or reject each technique based on project fit. Treat reference images as examples for one shot category rather than a blanket style mandate for the whole video.
Precedent: The user said, "Extract as many frames as possible from the reference video, reproduce them, and adapt them to our project. Skip anything that does not fit." Writing the `motion breakdown` into the spec led to smooth approvals. Conversely, applying three reference images globally as a uniform tilted camera triggered a rejection and rollback.
Self-check: Did you record an explicit keep or discard decision for every reference technique? Did you treat a single reference image as a global video style?

### P3. Clarify ambiguous feedback targets before editing; revert the entire commit cleanly if you edit the wrong target
Rule: Confirm which element ambiguous feedback ("the first title") refers to before editing. If you modify the wrong target, revert the entire commit cleanly and rebuild on the correct target. Never patch over the mistake. Keep commits atomic so every change reverts cleanly.
Precedent: The user corrected, "Not the first title card. I mean the opening and closing `AI field lab` animations." Having misunderstood and held `card1`, we cleanly reverted the commit within 8 minutes and reworked the correct target to approval.
Self-check: Are you certain which object the user feedback targets? Does your current commit granularity allow a one-step clean rollback?

### P4. Map every item on a feature list to one shot, give each animation technique one hero spotlight, and delete duplicate shots or messages
Rule: List all required product features (`dashboard`, `detail`, `papers`, `weekly report`, `brand`) before production. Map each feature to a dedicated shot. Give each animation technique (fly-in, stacking, page turn) only one hero role across the video. Audit every shot by asking what new information it contributes. Delete any repeated visual asset or repeated tagline.
Precedent: The user noted, "Other animations feel repetitive and fail to showcase the full site," and "Great work, but where is the weekly report section?" We added the missing feature shot. Later, the user said, "The second-to-last shot repeats the project cards and can be deleted," prompting us to cut the duplicate overview shot and deduplicate closing slogans.
Self-check: Does every item on the feature list have a dedicated shot? Do any two shots reuse the same hero motion technique or communicate the same message?
