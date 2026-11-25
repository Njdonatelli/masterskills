# pipeline: Eight-Stage Production Pipeline

Eight stages keep direction errors out of expensive per-shot implementation. Empirical details come from retrospectives of delivered promo videos (see `template/` for the template video).

## Contents

- Stage 0: Product Understanding and Execution Constraints
- Stage 1: Visual Direction and Styleframe
- Stage 2: Feature-to-Shot Mapping
- Stage 3: Storyboard and Production Release
- Stage 4: Final Asset Capture
- Stage 5: Per-Shot Implementation
- Stage 6: Sound Design
- Stage 7: Independent Final Review and Delivery

This document defines the complete pipeline for **Autonomous Mode**. In Stages 0-3, the agent makes and records decisions from project content without waiting for user confirmations. The agent then runs Stages 4-7 continuously. Explicit user requirements for purpose, audience, features, aspect ratio, audio, and data remain strict constraints.

Template Mode skips this pipeline and follows `template/TEMPLATE.md`. When `template/TEMPLATE.md` cites Stage 4, it borrows only the capture method.

**When Guided Mode enters this file from `guided-free-creation.md`, do not restart from Stage 0.** Guided Mode already completed and confirmed Stages 0-3. Continue directly from Stage 4 (Final Asset Capture). Do not ask questions again or redesign confirmed decisions.

Two execution principles apply from past production retrospectives:

1. **The final design spec and storyboard together form the production release.** Put the storyboard table inside the design spec (`| # | Time | Shot | Key Motion |`). Do not reopen confirmed business or creative questions after release. Resolve only open implementation details.
2. **QA runs throughout production, not only at the end.** Finish each shot task with visual inspection using `npx remotion still` (archive outputs by version in `out/qa/`). Render the full video after each feedback round. Stage 7 upgrades this ongoing check into a formal report against `aesthetic-rules.md`.

Note on ordering flexibility: styleframes may use HTML and a small set of safe preview assets first. **Capture final assets from the approved storyboard before starting per-shot implementation.** Asset errors discovered after per-shot coding waste an entire scene.

---

## Stage 0: Product Understanding and Execution Constraints

Before writing video code or capturing final assets, inspect the project in read-only mode. Check product positioning, main features, page states, visual tokens, startup commands, and data risks. From project evidence and user descriptions, generate the product brief and the requirement-to-execution table. Define how purpose, audience, core value, required features, duration, aspect ratio, language, audio, and data policy shape this video.

In Autonomous Mode, infer missing defaults dynamically and write them into the design spec without pausing. If the user specified BGM, analyze the beat first using `references/music-beat-sync.md`. Otherwise, select BGM in Stage 6 to fit the product and distribution channel. Use public demo data only after confirming its public status. Replace, anonymize, or freeze customer, personal, internal, secret, live, or sensitive data first.

**Outputs**: Product brief, requirement-to-execution table, and explicit data and audio constraints.

---

## Stage 1: Visual Direction and Styleframe

**Goal**: Lock the palette, typography, lighting, and camera feel with the cheapest artifact before writing any Remotion code.

**Steps**:

1. Generate up to 3 written visual directions for the current project. Attach **motion tokens** to each direction (see the "Brand-to-Motion Parameters" table below). Do not include Ink Press as a fixed option.
2. In Autonomous Mode, select the best direction from product visuals, purpose, and audience. Write the choice and trade-offs into the design spec without pausing.
3. For the selected direction, **do not render video or write Remotion code**. Build a pure HTML/CSS styleframe page with 2-3 static `1920x1080` key frames.
4. Capture screenshots with Playwright or Puppeteer to verify fonts, palette, materials, composition, lighting, and density. Evaluate easing and camera speed using motion tokens, Gallery sample videos, or short motion tests. You may skip the styleframe if strict brand guidelines or a clear reference video exists, provided you record the reason.
5. If the user gives a reference video, download it and extract about 100 frames with ffmpeg (`select=eq(n,...)` and `tile=4x5` contact sheet). Analyze each animation, transition, and effect as a motion breakdown. Write a three-column table (`Technique | Reference Implementation | Trade-Off`) into the design spec. **Adapt selectively instead of copying blindly.** Treat reference images the same way: they show the look of one shot type, not a rule for the whole film.

**Deriving motion parameters from the brand**: Do not guess easing or duration. Place the brand on two axes first, then start from the closest preset:

- **Energy axis**: Low (calm, premium, institutional) to High (athletic, startup, entertainment). This axis sets duration, overshoot, and squash amplitude.
- **Tone axis**: Serious (finance, healthcare, enterprise) to Playful (consumer, social, children). This axis sets path curvature and secondary motion count. Product visuals provide evidence (sharp geometry signals engineering, while rounded corners and bright colors signal playful warmth). Explicit brand words from the user override visual inference.

| Preset (Category) | Base Duration @ 30fps | Entrance Easing | Overshoot | Squash |
|---|---|---|---|---|
| Trusted Pro (fintech/enterprise/B2B) | ~21f | bezier(0,0,0.2,1) | 1.0 (no bounce) | 0 |
| Refined Luxury (luxury/fashion) | ~48f | bezier(0.4,0,0.6,1) | <=1.02 | 0 |
| Bold Energy (sports/gaming/startup) | ~18f | bezier(0.16,1,0.3,1) | 1.12 | 0.25 |
| Playful Joy (consumer/social) | ~27f | bezier(0.34,1.56,0.64,1) | 1.08 | 0.18 |
| Calm Care (health/education) | ~42f | symmetric ease-in-out | 1.0 | <=0.04 |
| Warm Friendly (SMB/community) | ~26f | bezier(0.25,0.46,0.45,0.94) | 1.04 | 0.08 |

Usage: Select a preset, adjust along both axes, and write tokens into the design spec. Check two rules:
(1) Describe the film's motion in three words and verify they match the brand words.
(2) Apply one token set across entrances, transitions, and hold pacing. One brand uses one motion voice. Mixing two token sets reads as inconsistent.
If a preset conflicts with hard library precedents, the precedent wins: bounce landings require `y1 > 1`. "Trusted Pro has no bounce" applies only to fades and slides without a landing metaphor.

**Outputs**: Styleframe for the selected direction, color/type/lighting tokens, motion tokens, and (when a reference video exists) a motion breakdown table.

**Common pitfalls**:

- Using rendered video for style proposals is too expensive and raises the cost of changing direction. Static frames are enough to lock visual tone.
- Applying a reference camera angle globally hurts legibility. Choose stylized angles per shot (use frontal views for dense lists and stacks).

---

## Stage 2: Feature-to-Shot Mapping

**Goal**: Select the right motion grammar for every required feature without writing the full storyboard yet.

**Steps**:

1. **List all product features first, and map each one to a shot.** Missing a core feature forces rework. Use each animation technique (fly-in, stack, page flip) as the main hero only once per film. Duplicate motion techniques signal rework.
2. Scan all frontmatter in `references/shots/` for purpose, energy, suggested duration, limits, and required page states. Select a primary and backup card for each feature. In Autonomous Mode, decide the final choice and record the rationale.
3. Read the selected cards in full, and locate exact demo source code via "Reference Implementation". If no card fits, you may write custom motion code, but document the scope and validation risk in the design spec.

**Outputs**: Feature-to-shot mapping table, selected card names, variants, demo source files, and reference sample locations.

---

## Stage 3: Storyboard and Production Release

**Goal**: Arrange the approved features and shot mappings into a sequenced energy curve and convert it into a frame-level plan. Autonomous Mode approves the release internally without pausing.

**Steps**:

1. Check `references/sequences/` for an applicable sequence template. If one applies, allocate segments and frame budgets using its workflow. Arrange the mapped shots from a low-energy opening through alternating feature blocks and breathing rests to a peak finale.
2. **When BGM is specified**: Build the music structure table first (full-energy starts and breakdown beat numbers, per `music-beat-sync.md` §2). Anchor all shot boundaries to beat numbers. Assign the strongest hits to the 2-3 major slams in the film. Use breakdown sections as natural brand breathing holds.
3. Write the full storyboard table: shot order, duration, feature info, page state, shot card and variant, primary motion, asset source, captions, transitions, and SFX. Present one main motion idea per shot.
4. **Reserve frame budgets for holds and rests when planning the timeline**: hold the settled brand wordmark for `>=1s` (`30f`), leave `0.5s` rest after batch animations settle, and give the opening hero action `>=3s`. Pacing rework runs in one direction only: too fast always causes rework, while slower pacing is never rejected.
5. Verify consistency across the storyboard, product brief, requirement decisions, visual direction, and shot mapping. Release the production internally and convert the storyboard into a frame timeline in the implementation plan: `| shot | from | duration | Content |` (for beat-synced films, express `from` and `to` with `beatF(n)`). Assign source files and QA check frames for every shot.

**Outputs**: Design spec (style tokens, motion breakdown, storyboard table) and frame timeline.

**Common pitfalls**:

- Ordering shots by instinct without checking the feature list causes missed features and repetitive motion techniques.
- Overloading the opening fails. Keep the opening minimal and focused: one hero subject and one complete motion arc.
- Omitting breathing holds from the time budget fills every frame with motion. Adding holds later forces shifting every downstream frame.

---

## Stage 4: Final Asset Capture

**Prerequisites**: The final design spec and storyboard have production release. Guided Mode releases on user confirmation. Autonomous Mode releases after an internal consistency check and log entry. Small safe screenshots captured earlier for styleframes verify direction only and must not replace final assets.

**Goal**: Capture all real page assets needed by the final storyboard, including full-page textures, element cutouts, and coordinate maps for 2.5D camera moves and page-space animations.

**Steps**:

1. Start the product's local dev server (for desktop apps, use a window capture tool to produce the same three asset outputs).
2. Copy `assets/scripts/capture-template.mjs` into the project, edit `BASE_URL` and selectors, and run it once to output all three asset types:
   - **Full-page 2x screenshot**: viewport `1920x1080`, `deviceScaleFactor: 2`. Wait for `document.fonts.ready` plus `600ms` settle before capture. Wait an extra `1.5-2s` for live-sync pages.
   - **Per-element cutout**: Capture each element by semantic selector. Use transparent backgrounds for floating elements. Capture an empty backplate for shots where cards fly onto an empty board.
   - **`layout.json`**: Record `{x,y,w,h}` bounding boxes in full-page coordinates and `pageH` per page for flight targets, masks, and entrance zones.
3. Support incremental re-capture per page or per element. Freeze, synthesize, or anonymize live data sources per the Stage 0 data policy before final capture.

**Outputs**: Full-page images, element cutouts, and empty backplates in `public/textures/`, `layout.json`, and a rerunnable capture script.

**Common pitfalls**:

- Running full capture before storyboard release causes duplicate captures when page states or asset scopes change.
- Coding custom HTML to fake existing pages fails quality checks. Use real screenshots for existing pages and reserve custom-coded UI for non-replication scenes.
- Failing to freeze live data sources, or capturing full pages without `layout.json` coordinates.

---

## Stage 5: Per-Shot Implementation

**Prerequisites**: A runnable Remotion project (`30fps`, `1920x1080`, Composition registered in `src/index.ts`). For new projects, initialize with `npx create-video@latest` and copy `assets/lib/` components into the project. In Template Mode, start from `template/`.

**Goal**: Implement each shot along the frame timeline and verify its quality immediately. QA starts in this stage instead of at the end.

**Steps**:

1. **Resolve and read three sources for every shot (strict rule, never skip)**: Validate the card name and `style-key` in `gallery/api/library.json`. Read the full shot card. Locate and read the exact demo TSX file via "Reference Implementation". Copy the matching `assets/lib/` components into the project. Record the Gallery reference sample path for build checks and final review. Do not recommend styles marked "Reference only: custom implementation required" by default. Implement them only if the user requests them explicitly, and log the risk. For styles marked "Dynamic preview unavailable", never claim verification against a sample video. Demo code holds the tuned parameter truth (easing, duration ratios, mask timing, and pitfall workarounds). You may adapt it to the target product, but do not downgrade any parameter marked under "Known Pitfalls / Critical Constraints". Writing from memory produces visibly lower quality.
2. **`PageCam` is the foundation for all real-page shots**: It combines full-page textures, a keyframed 2.5D camera, and page-space overlays. Children align in page CSS pixels using the `layout.json` coordinate system.
3. **Still-frame QA (most frequent check)**: Define two QA frame numbers per shot in the plan. Immediately after finishing a shot, run `npx remotion still src/index.ts <Comp> out/qa/<name>.png --frame=<N>`. Inspect composition, clipping, and text sharpness with your eyes before marking the shot complete. Archive QA stills by version in `out/qa/` so user frame feedback maps directly.
4. **Render the full video after every edit round**: Run `npx remotion render src/index.ts <Comp> out/promo.mp4`. Extract key frames with `ffmpeg -i out/promo.mp4 -vf "select=eq(n,...)"` and inspect them. Use the loop: render stills for edited shots, then render the full video. This cost is reasonable and prevents transition seam surprises.
5. Prepare helper tools for pixel-level checks: crop and zoom to check text sharpness, compute two-frame pixel diffs, and measure element bounding boxes for framing.
6. **Strict deterministic rendering**: Ban `Date.now()`, `Math.random()`, and argument-free `new Date()`. Derive all pseudorandom values from index-based seeds using `mulberry32` or a hash function. This guarantees identical frames and zero jitter across renders.
7. Check continuously against `references/aesthetic-rules.md` (do not wait for Stage 7): bouncing landings require `y1 > 1`, clip light effects to rounded corners, and fix blurry 3D text at the rasterization path (CSS `zoom` layout scaling instead of transform scale) before adjusting DoF.
8. Clarify ambiguous user feedback (such as "the first title") before editing. If an edit is wrong, revert the commit and restart cleanly instead of patching over broken code. Make one commit per change for clean rollbacks.
9. **Expose hooks for the post-delivery Motion Workbench** (`references/workbench.md` §2-3): Write the schedule once (`SHOTS` is the single source of truth). Derive and `export` caption tables, SFX pinned frames, and transitions from `SHOTS`. Make context-level shot parameters (copy, color, font size, position) props with defaults, and keep pacing-critical timing as constants. Import these tables in `src/workbench.ts` and add `component`, `props`, and `schema` for each unit. Template Mode includes `template/src/workbench.ts`. In Autonomous or Guided Mode, write `src/workbench.ts` after locking the timeline, and run `cd workbench && npm run parity` before delivery to prove lossless track import.

**Outputs**: Per-shot commits, `out/qa/` still archive, full MP4 per iteration, and `src/workbench.ts` manifest.

**Stage deliverable**: Full rendered video (one build per iteration) plus key still frames. Autonomous Mode does not pause at this output for confirmation. User feedback enters the next iteration when provided. Users may paste screenshots from the video so both sides review by frame number.

**Common pitfalls**:

- Leaving first inspection to the user: extract frames and watch the video yourself before delivery. Users must never discover poor camera angles or micro-jitter first.
- Skipping demo code and coding from scratch reintroduces bugs already solved over multiple review rounds.
- Adding handheld camera shake by default: omit camera noise on product promo videos unless documentary realism is an explicit goal.
- Mass decorative glints or blooms: let batch elements enter through motion alone. One high-quality light effect works, while mass glows look cheap.
- Blurry text during 3D camera moves: the root cause is texture resolution or rasterization path. Fix the asset pipeline (`2x` textures, CSS `zoom`, and `4x` standalone captures for key elements) before touching camera or DoF.
- Fly-in animations ending in mid-air: every element must land inside a real layout slot (embedded, aligned, or stacked in flow). Floating above the page looks fake.

---

## Stage 6: Sound Design

**Goal**: BGM sets the energy skeleton for the full film, while SFX pin to motion key frames on every beat. Use sounds that fit a product promo film rather than UI system alerts.

**Prerequisite (most expensive ordering rule)**: **Start sound design only after locking the visual timeline.** Every timeline edit forces re-aligning the entire SFX table. If visuals change later, always run a full SFX frame re-alignment at the end. Audio-visual sync is a mandatory check.

**Steps** (see `references/sound-design.md` for details and precedents):

1. Read `references/sound-design.md` and `references/sfx-sourcing.md`. Search Freesound for SFX matching storyboard actions, materials, durations, and timbre. For new projects, do not pick audio from the template or a shared local library. Default to CC0, or use CC BY when attribution is allowed. Prioritize relevance and source match over download counts or rating counts.
2. Download SFX into `public/audio/sfx/` using `assets/scripts/sfx-source.py get`. Verify the license on the detail page, and save `audio-manifest.json` and `FREESOUND-CREDITS.md`. The script downloads MP3 previews, so do not label them as lossless originals. If lossless quality is required, obtain the original file via the source page workflow and measure it again.
3. **BGM**: Keep prior beat analysis if the user specified BGM. Otherwise select BGM to fit the product direction (you may use options in `assets/audio/bgm/`). Audition candidates inside the rendered film, and set volume from measurements to leave headroom for SFX and voiceover. Control BGM with the `bgm` inputProp so both BGM and no-BGM (SFX kept) versions render from one timeline.
4. Select timbre by film genre and physical source: `whoosh` for camera moves, `impact` for landings, `riser` for buildups, `sparkle` for light accents, and `transition` for scene cuts. Clicks, toggles, and fractures need Foley sounds. Use synthetic alert tones only with an explicit narrative reason.
5. **Central SFX table with relative frame pinning**: Use `{ from, src, volume }[]` and comment each entry with its action. Express `from` as `SHOTS.x.from + offset` or `beatF(n)`, never raw absolute frame numbers. Subtract source audio peak offset and output track offset per `sound-design` §4.6. Remotion must read fixed files inside the project.
6. Use download analysis records to set playback windows, gain, and candidate peaks. Set `durationInFrames` explicitly for action samples longer than `5s`. Place ambience by section, and let `impact` reverb decay naturally. After audio processing, measure again and update file hashes and edit logs. A 10ms energy peak is not LUFS or true peak, and does not automatically equal the semantic hit point.
7. Prevent machine-gun repetition in rapid bursts: alternate distinct samples, decrease volume step by step, match spacing to animation acceleration, and merge dense sequences into a single `swoosh`. On beat-heavy films, add SFX only to unique visual actions and reserve accents for a few storyboard peaks.
8. Listen inside the full video context and verify peaks to confirm Foley is audible, has zero clipping, and does not mask required speech. Metadata and numeric measurements do not replace listening tests. If a candidate has not been auditioned yet, state that fact honestly.
9. If the storyboard uses a closing three-beat phrase, match Freesound `riser->impact->sparkle` files to the actual motion. Do not copy template filenames or frame numbers. If a download fails, do not substitute old library files silently. Retry only the failed items.

**Outputs**: Final video with audio, relative SFX pinning table, project-local audio files, license manifest, credit file, and measurement log. Deliver CC BY credits with the output for post descriptions or film credits.

**Stage deliverable**: Rendered video with sound. Autonomous Mode proceeds to final review without pausing.

**Common pitfalls**:

- Pinning SFX precisely before locking visuals and forgetting to verify SFX frames after later edits.
- Selecting by download count instead of matching sound source, or substituting synthetic tones for real UI Foley.
- Omitting playback windows on long samples, or copying gain values without checking source peak levels.
- Labeling MP3 previews as lossless originals, saving only search tags as license records, or leaving CC BY credits only inside code.
- Referencing remote URLs directly on the render timeline, which makes renders non-reproducible when networks change.

---

## Stage 7: Independent Final Review and Delivery

**Goal**: Upgrade ongoing still and video checks into a formal full-film audit. Verify the final video matches the product brief, requirement-to-execution table, visual direction, shot mapping, and storyboard for the active mode. Output a line-by-line report against the final-review and aesthetic rules before final delivery.

**Steps**:

1. Render the latest full video and extract all key frames with ffmpeg (at least three frames per shot: mid-entrance, action peak, and settled hold). For videos with BGM, render both BGM and no-BGM (SFX kept) versions here from the same timeline using the Stage 6 `bgm` inputProp. Write `props-nobgm.json` containing `{"bgm":false}`, then run `npx remotion render ... --props=props-nobgm.json` (reliable cross-platform). Note that macOS and Linux also accept inline `--props='{"bgm":false}'`, while Windows shells strip double quotes from inline JSON. Do not create a separate project or strip audio later with ffmpeg. Use distinct filenames such as `promo.mp4` and `promo-nobgm.mp4`.
2. **Independent final review (mandatory)**: Assign a third-party review to an independent subagent with a clean context. Give it no production excuses, edit history, or hints that the video should pass. Provide only: the latest final video (both versions for BGM videos to check A8), extracted key frames, creation mode, product brief, requirement-to-execution table, visual direction and tokens, styleframe or skip reason, feature-to-shot mapping, Gallery card names and variants, matching `library.json` entries, exact demo TSX files via card docs, Gallery reference samples or extracted frames, final storyboard, selected shot cards, `references/final-review.md`, and `references/aesthetic-rules.md`.
3. The reviewer checks product goals, feature completeness, visual direction consistency, shot card and variant fidelity, storyboard alignment, data safety, audio-visual sync, and visual technical quality per `final-review.md`. Inspect every shot frame by frame and watch the video. Write specific verdicts such as `"F2 ✗ (Frame 340: confirmed knowledge-graph feature missing)"` or `"Q2 ✗ (Frame 615: blurry text)"`, with verifiable frame numbers or screenshots for every item. Shot card adaptation does not require pixel identity with Gallery samples, but it must preserve motion grammar, key timing, Known Pitfalls / Critical Constraints parameters, and the user-specified variant.
4. Content audit: ask what new information each shot adds, and delete duplicate shots or duplicate taglines. Rewrite copy against final visuals, and add explanatory captions to pure-animation segments so no segment stays silent.
5. Audio-visual sync final check: scrub every SFX entry frame by frame to confirm zero offset (if the timeline changed after Stage 6, re-align before checking). For beat-synced videos, run post-render verification per `music-beat-sync.md` §5 and require all cut errors `<=3f`.
6. Route fixes from the review report back into short loops in Stages 3, 5, or 6: plan or storyboard deviations go to Stage 3, visual code fixes go to Stage 5, and audio fixes go to Stage 6. Repeat until the checklist passes, then render the final delivery. For the final render, repeat the dual-version export from Step 1 (with BGM and without BGM) so users can supply custom music or platform tracks later.

**Outputs**: Independent review report (`final-review` plus `aesthetic-rules` checklist with frame-number evidence) and final rendered videos (with BGM and without BGM).

**Deliverables**: Review report and both final video files (with BGM and without BGM).

After delivery, run `node workbench/scripts/open.mjs <project-dir>` proactively to launch the Motion Workbench (which splits the video into tracks in the browser so the user can edit visually and export, per `references/workbench.md`). Then end by stating three items in order (1, 2, 3): (1) optional credit in social descriptions for the skill author with links to all three platform accounts, (2) invitation to submit the video to the Showcase page using plain everyday language (mentioning user handles), and (3) optional JianYing project export (run `references/jianying-export.md` if requested). See `SKILL.md` under "Post-Delivery Steps" for exact wording and account links.

**Common pitfalls**:

- Treating QA as a final-stage task only: Stage 7 closes the loop. Without still-frame checks in Stages 1-5, accumulated defects make the checklist useless.
- Writing "all pass ✓" reports without evidence: users read every frame and check screenshots directly. Every finding must cite verifiable frame numbers or screenshots.
- Letting the producer agent write the final review: confirmation bias is unavoidable, so never skip the independent subagent review.
- Checking only aesthetics instead of mode-specific production baselines: missed features, visual drift, wrong shot variants, and unconfirmed data all fail final review.
