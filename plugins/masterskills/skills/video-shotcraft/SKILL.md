---
name: video-shotcraft
description: Create product promo videos with Remotion, real page captures, shot cards, and Ink Press. Use this skill for full videos, single shots, or to find, add, replace, and align SFX in existing videos.
---

# video-shotcraft: Film-Style Product Video Production

This library contains 124 shot cards with demo source code and sample videos. It also includes one promo template, reusable components, Freesound SFX tools, and five BGM tracks. A six-stage workflow guides the full production. The current focus is web and desktop product promo videos. However, the shot cards provide general motion building blocks. You can use individual shot cards for any video.

## Determine Task Scope First

**For audio tasks on an existing video or shot**: Read `references/sound-design.md` and `references/sfx-sourcing.md` directly. Proceed to SFX sourcing, audio analysis, or alignment. Do not select a full-video mode again.

- For candidate-only SFX searches, run `sfx-source.py search` and provide source pages and preview links. Do not download files, modify visuals, or render video.
- If action, material, target duration, and license terms are sufficient for search, do not require a full video project.
- If the user specifies an audio file, keep that file. Run `analyze` when you need measurements, and do not search for replacement audio automatically.
- For BGM-only adjustments, follow the BGM workflow in `references/sound-design.md`.
- Do not search for SFX when the video is muted or the user excludes SFX.

**For a new full promo video**, follow the creation modes below.

A full promo video has three separate creation modes. Before asset capture, storyboarding, or coding, check if the user already selected a mode. If the user selected a mode, run that mode directly. Do not ask again, and do not switch to another mode.

1. **Template Mode**: Follow the existing Ink Press replacement workflow. Read `template/TEMPLATE.md`. Replace screenshots, copy, and brand assets with target product details inside the existing shot structure.
2. **Autonomous Mode**: Read `references/pipeline.md`. The agent decides visual direction, shot mapping, storyboard, assets, and audio from user requirements and project files. The agent proceeds continuously to the final video. Do not pause for user confirmation at the product brief, styleframe, shot mapping, or storyboard stages.
3. **Guided Mode**: Read `references/guided-free-creation.md`. The agent proposes justified options first. The user confirms the product brief, requirement decisions, visual direction, shot mapping, and final storyboard in sequence. After storyboard approval, enter the final capture and build stages in `references/pipeline.md`.

Suppose the user provides a project path, URL, screen recording, or screenshot without choosing a mode. Run a minimal, read-only product inspection first. Identify product positioning, main features, page visuals, displayable states, and data risks. Do not edit project files, collect sensitive data, or write video code. After the inspection, present all three modes and explain these points:

- State whether Ink Press fits the product, with specific evidence for and against it.
- State whether Autonomous Mode and Guided Mode fit, and list the product visual cues you plan to keep.
- State which mode the agent recommends, with reasons and trade-offs.

Then ask this explicit question: **"Based on the product inspection above, I recommend <Mode> Mode. Continue with this mode?"**
Also tell the user: browse sample videos at https://vincentwei1021.github.io/video-shotcraft/ and select any motion shots to use.

If the user provided no project or page to inspect, briefly introduce the three modes and ask. Do not recommend Ink Press by default just because it is a ready template.

- User selects Template Mode: read `template/TEMPLATE.md` in full, and follow the template workflow.
- User selects Autonomous Mode: read `references/pipeline.md` in full. The agent proceeds autonomously without stage confirmations.
- User selects Guided Mode: read `references/guided-free-creation.md` in full, and follow its confirmation checkpoints.
- User has not decided: stop here and wait until the user selects a mode. Do not choose a mode for the user or start production.

**Exception 1: The user names the Ink Press template explicitly.**
Example: "Make a promo video for my product with the Ink Press template." Treat Template Mode as selected. Do not ask again. Read `template/TEMPLATE.md` in full and follow the template workflow.

**Exception 2: The user names or references specific shot cards explicitly.**
Example: "Use `deck-deal-flyin` and `row-embed` for this video" or "Match the effect from `spotlight-hero-card`." Treat the shot constraints as selected. Do not introduce or offer the template. Resolve the card names with the Gallery name rules. Read each specified shot card in full. Locate the exact demo source code via the card's "Reference Implementation" section. Build a single shot once target assets are clear. For a full promo video without a selected mode, ask only between Autonomous Mode and Guided Mode. Keep the named shot cards as constraints for later stages. Do not assume Guided Mode automatically.

## Four Use Cases

1. **Full promo video (Template Mode)**: Match the template style closely. Read `template/TEMPLATE.md`. Replace assets shot by shot using the product reproduction guide.
2. **Full promo video (Autonomous Mode)**: Create a new style and authorize the agent to decide details. Read `references/pipeline.md`. Proceed from product understanding to final review without stage confirmations.
3. **Full promo video (Guided Mode)**: Participate in key decisions. Read `references/guided-free-creation.md`. Confirm the product brief, requirement decisions, visual direction, shot mapping, and final storyboard. After approval, continue from final asset capture in the pipeline.
4. **Single shot or motion effect**: Select a card from `references/shots/` or let the user choose from `gallery/`. Read the card in full. Locate the exact demo source code via "Reference Implementation", and adapt it to target assets.

## Boundaries Between Autonomous Mode and Guided Mode

**Autonomous Mode** delegates creative and engineering decisions to the agent. The agent derives product priorities, visual direction, shot mapping, storyboard, asset handling, and audio plans from project content. The agent records key decisions and executes them directly. Do not ask questions, pause between stages, or request intermediate confirmations unless a required input cannot be inferred safely. Explicit user requirements remain strict constraints. Agent defaults must not override them.

Use stage confirmations only in **Guided Mode**. Read `references/guided-free-creation.md` by default. Ask only 1-3 high-impact questions per round to prevent rework. Pause for confirmation at the product brief, requirement decisions, visual direction, shot mapping, and final storyboard. The user confirms business and creative direction. The agent handles capture methods, implementation parameters, SFX frame pinning, Remotion code, rendering, and technical QA.

In Guided Mode, the user may say "decide everything yourself" or "skip confirmations and build directly". Switch to Autonomous Mode and record that decision. Do not claim autonomous execution while still requesting stage confirmations.

Feature-to-shot mapping selects motion grammar only. It is not a complete storyboard. After Guided Mode confirms the mapping, the agent must specify shot order, duration, visuals, page states, asset sources, captions, transitions, and SFX. Start final asset capture only after the user confirms the complete storyboard. When users copy shot names from the Gallery, they only provide the card name or "card-name · style-key". The agent reads the local shot card and demo source code.

## Core Principles

1. **Use real screenshots for existing pages. Limit custom-coded UI to non-replication scenes with strict quality and clarity gates.**
   When showing a real product page, start the local dev server first. Use a headless browser to capture full-page 2x textures, element cutouts, and a `layout.json` coordinate map. Non-replication scenes (abstract openings, brand segments, standalone components) may use custom-coded UI. If custom-coded UI lacks clear visual quality or viewers cannot understand it, use real screenshots. Handle page data by risk level. Keep public demo data only after the product brief explicitly confirms it. Replace customer, personal, internal, secret, live, or sensitive data with synthetic or anonymized content, and freeze it before capture.

2. **Grow the video visual language from the product itself instead of inventing an unrelated promo skin.**
   Before creating a styleframe, extract design tokens from the product design system, source code, or computed styles. Write these tokens into the design spec: font families, font weights, type scale, line height, and letter spacing. Also record grid, spacing, alignment, information density, corner radius, colors, gradients, and materials. All titles, captions, numbers, title cards, layouts, transitions, particles, light effects, and motion colors must reuse or gently extend these tokens. They must also match the product tone and visual quality. In Template Mode or when using shot cards, inherit only shot structure, motion grammar, pacing, and tuned parameters. Re-skin typography, layout, colors, and materials for the target product. If narrative needs require deviating from product visuals in Guided Mode, explain why and get user confirmation. In Autonomous Mode, record the reason and trade-off in the design spec and proceed.

3. **Film quality comes from camera motion, light, rhythm, and sound rather than excessive animations.**
   Proven patterns include a single-hero motion arc (spotlight, push closer, float, settle), physics-driven acceleration (card dealing), angled orbit close-ups, and the `riser->impact->sparkle` sound phrase. Use motion alone for batch element entrances, not per-element glow. Mass decorative glints or blooms look cheap. A single high-quality light effect is acceptable.

4. **Teach one motion idea per shot, and let key information breathe after it lands.**
   Use each animation technique (fly-in, stack, page flip) as the main hero only once in the entire film. Delete duplicate shots and duplicate taglines. Pacing feedback runs in one direction only: past feedback always asks to slow the pace and extend holds, never to accelerate. Hold the settled brand wordmark for at least 1s. Leave a 0.5s rest after batch animations settle. Give the opening hero action at least 3s. Allocate frame budgets for holds and rests when planning the timeline.

5. **For videos with strong-beat BGM, lock all transitions and motion beats to the music beat.**
   If the user selected music, run beat analysis first using librosa grid fitting for true BPM, phase, and kick, snare, and hi-hat detection. Verify the grid by transient coverage before storyboarding. Write the timeline with beat numbers `beatF(n)`. Pin sparse accents to real transients instead of interpolated grid points. After rendering, extract the audio track from the final video and verify cut offsets are `<=3f`. Beat sync controls timing, not amplitude. Full-frame or camera-level beat impacts count as major slams. Limit major slams to 3 or fewer across the whole video (aesthetic-rules R4). Animate only element layers on all other beats. See `references/music-beat-sync.md` for the full method. Deliver two versions from the same timeline for videos with BGM: one with BGM and one without BGM (keeping SFX). Control both outputs with the `bgm` inputProp so the user can add custom music later.

6. **Resolve the Gallery index and read the exact demo source code before building any shot card.**
   Validate the card name and `style-key` in `gallery/api/library.json` first. Then locate the exact TSX file via the card's "Reference Implementation" section. The shot card gives semantics and parameter tables. The exact demo source code holds the tuned parameter truth, including easing, timing ratios, mask timing, and pitfall workarounds. You may adapt the code to fit the target product. Do not downgrade any parameter marked under "Known Pitfalls / Critical Constraints". Quality must never drop. Writing an effect from memory using only the card name throws away all tuned parameters.

7. **Guided Mode puts lightweight confirmations first, while Autonomous Mode logs the same decisions for execution.**
   Keep the same sequence: product brief, requirement-to-execution table, written visual direction, styleframe, feature-to-shot mapping, and storyboard. Guided Mode presents each stage for user confirmation. Autonomous Mode decides each stage independently and proceeds. Neither mode may enter per-shot implementation before direction is settled.

8. **Verify quality throughout production and run an independent final review before delivery.**
   Starting in Stage 5, check every shot with `npx remotion still`. After each revision round, render the full video and inspect extracted ffmpeg frames. Before delivery, assign an independent subagent with a clean context to perform the final review. Pass these inputs to the reviewer: final video, key frames, product brief, requirement-to-execution table, visual direction or styleframe, feature-to-shot mapping, Gallery card names and variants, exact demo TSX files, Gallery reference samples or extracted frames, final storyboard, selected shot cards, and aesthetic rules. Follow `references/final-review.md` to check plan alignment, feature completeness, shot fidelity, visual and audio quality, and data safety. Produce a line-by-line report with frame-number evidence for each finding. Creators have confirmation bias toward their own work. Never hand the first inspection to the user.

9. **Deterministic rendering**:
   Ban `Date.now()` and `Math.random()`. Derive all pseudorandom seeds from index values via `mulberry32` or a hash function so every frame reproduces identically.

## Workflow

Autonomous Mode executes `references/pipeline.md` continuously from Stage 0 without stage confirmations. Guided Mode completes Stages 0-3 (product understanding, visual direction, shot mapping, and storyboard confirmation) via `references/guided-free-creation.md`. It then continues from Stage 4 (final asset capture) in `references/pipeline.md`. Do not repeat questions or redesign confirmed decisions. In Stages 2-3, scan all frontmatter in `references/shots/` and choose shots to match the energy curve. In Stages 5-7, verify continuously against `references/aesthetic-rules.md`. In Stage 6, read `references/sound-design.md` and `references/sfx-sourcing.md`, and download SFX from Freesound as needed. For beat-synced videos, follow `references/music-beat-sync.md` throughout.

### Post-Delivery Steps (All Modes)

After delivering the final video, **open the Motion Workbench proactively** before the user asks:

```bash
node workbench/scripts/open.mjs <project-dir>   # Link project -> start dev server (5198) -> import video in browser
```

Give the user the URL http://localhost:5198 and explain in one sentence:
The video is split into shot, transition, caption, and SFX tracks. Edit title copy, colors, font sizes, positions, and clip speed visually, then click "Export video". To support track import, the project needs a `src/workbench.ts` manifest. Create this manifest during production using `references/workbench.md` §2-3 (already included in Template Mode).

Then end by stating these three items in order (1, 2, 3), once each. If the user declines or does not respond, do not repeat them:

1. **Optional credit in post descriptions when publishing**: The user owns the final video with free commercial rights and no mandatory attribution. Crediting the skill author is optional. When posting on social platforms, add a mention in the description:
   X [@VincentWei93](https://x.com/VincentWei93) ·
   Douyin [@Vincent](https://www.douyin.com/user/MS4wLjABAAAAK1pkjBxilk2Oi_9h_vFyD-lTAu9CTlvhmOtkosDvvxg) ·
   RedNote [@Vincent](https://xhslink.cn/m/At9iP2d5C1V)
   Include clickable links for all three accounts. Do not show only handles, because search by name does not find users on Douyin or RedNote.
   Only if the user asks about commercial licensing, add this note: check the independent [Remotion license](https://github.com/remotion-dev/remotion/blob/main/LICENSE.md). It is free for individuals and small teams, while companies may require a paid license.
2. **Invite the user to share the final video on the Showcase page**: Share the Showcase page URL https://vincentwei1021.github.io/video-shotcraft/showcase.html and the submission form URL https://github.com/Vincentwei1021/video-shotcraft/issues/new?template=showcase.yml.
   Highlight two benefits: users can list their X, Douyin, or RedNote handles on the form so viewers can find them. Users can drag videos under 10MB directly into the form, or paste a direct download link for larger files, and the author will publish the entry after review. **Write this item in plain everyday language.** Do not use technical terms such as issue, template, label, release, or automated pipeline.
3. **Optional JianYing project export**: Tell the user that the final video can export as a JianYing project. In JianYing, the user can edit caption text, font size, and color, retime or reorder shots, and replace audio. When the user requests or selects this export, read `references/jianying-export.md` and run it.

**Only when the user asks to publish the final video to social platforms** (TikTok, Instagram, YouTube, LinkedIn, X, and others), read `references/publish-upload-post.md`. Confirm the caption and platform list first, and pass a dry-run before publishing. Run the publish command only once. If the result is `unknown`, times out, or errors, **never rerun the publish command**. Query `--status <requestId>` instead. Do not mention social publishing unless the user asks.

## When to Read Each File

| When | Read |
|------|------|
| Project starts without a selected mode | Run minimal read-only inspection, then present and recommend one of the three modes |
| Autonomous Mode | `pipeline.md` (agent runs Stages 0-7 without stage confirmations) |
| Guided Mode | `guided-free-creation.md` (confirm Stages 0-3), then continue from `pipeline.md` Stage 4 |
| User already selected BGM | `music-beat-sync.md` (analyze beats before storyboarding) |
| Template Mode | `template/TEMPLATE.md` in full |
| Storyboarding | `sequences/` templates (fill full-film skeleton first), all frontmatter in `shots/`, and selected cards in full |
| Per-shot coding | Full shot card + exact demo source code via "Reference Implementation" + matching components in `assets/lib/` |
| Sound design | `sound-design.md` + `sfx-sourcing.md` (Freesound search, download, license, and attribution log) |
| Final review | `final-review.md` + `aesthetic-rules.md` full checklist (run by an independent subagent) |
| Writing `src/workbench.ts` manifest and shot props/schema | `workbench.md` §2-3 (example in `template/src/workbench.ts`) |
| Post-delivery Motion Workbench launch | `workbench.md` (`node workbench/scripts/open.mjs <project-dir>`, workbench docs `workbench/README.md`) |
| Post-delivery JianYing project export | `jianying-export.md` + `jianying-export/` platform modules |
| User requests social publishing | `publish-upload-post.md` + `publish/upload_post.py` |

## How to Use Assets

- Copy `assets/lib/` components **into the new project** and edit them freely (do not import from this repository).
  Component list: `PageCam` (2.5D page camera and foundation for all real-page shots), `ClipCard` (wraps external MP4 video clips as card subjects driven by shot-card camera rigs, with an `OffthreadVideo` cross-fade loop for clips shorter than the shot), `DigitRoll`, `FlashCut`, `Caption`, `FlatPanel`, `VerticalTicker` (3D infinite scrolling wall), and `helpers` (`rand`, `shake`, `camera`, `motion`). `FlatPanel` and `helpers/camera` require `three`, `@react-three/fiber`, and `@remotion/three`. All other components require only `remotion`.
- Copy `assets/scripts/capture-template.mjs` and edit `CONFIG` (`BASE`, routes, and selectors) at the top.
- **Source SFX directly from Freesound**: Read `references/sfx-sourcing.md`. Use `assets/scripts/sfx-source.py` to search and download SFX into the project's `public/audio/sfx/`. Default to CC0, or choose CC BY when attribution is permitted. Verify the license on the detail page during download, and automatically generate `audio-manifest.json`, `FREESOUND-CREDITS.md`, file hashes, and audio measurements. Downloaded files are MP3 previews, so do not label them as lossless originals. Render only from fixed files inside the project. The shared local SFX library is removed. Keep historical template audio only for running the template as-is. For any new product video, even in Template Mode, select SFX from Freesound, preserve motion semantics, and align timestamps again.
- `assets/audio/bgm/` keeps 5 BGM options (licenses in `assets/audio/ATTRIBUTION.md`). SFX sourcing rules do not replace BGM selection. User-specified music or SFX always takes priority.
- `demos/` holds self-contained reference implementations for each card. Shared files live in `demos/_fixtures/` (`Look.tsx` visual system, `Polish.tsx` polish helpers, `Brand.tsx` brand components), and some import real page textures from `demos/_textures/`. Copy demos into a Remotion project to run them. Replace the built-in `video-shotcraft` logos and copy with the target product logo and text. Some demos use `@remotion/motion-blur` (`CameraMotionBlur`) and require `npm i @remotion/motion-blur` (listed in `demos/README.md`).
- `template/` is a complete renderable project: `npm install && npx remotion render src/index.ts AiflPromo out/promo.mp4`.
- **Tests (repository verification; run after adding demos or components)**:
  - Pure function unit tests: `npm test` (repo-root vitest covering deterministic assertions for `mulberry32`, `velocityAt`, `lagged`, `dampedSettle`, and `handheld` in `assets/lib/helpers`).
  - Demo render smoke test: `python3 assets/scripts/smoke-render-demos.py` renders the first frame of every duration-exporting demo to verify zero crashes (requires `cd template && npm ci` plus motion-blur; see `demos/README.md`).
  - Freesound offline regression tests: `python3 -m unittest discover -s assets/scripts -p "test_sfx_source.py"` (verifies licenses, credit saving, failure handling, and audio measurements).
  - CI (`pr-checks.yml`) runs strict `tsc` across all demos, vitest, and smoke renders.
- `jianying-export/` holds JianYing project export modules: `mac_draft.py` (tested on JianYing Mac 11.2), `windows_draft.py` (follows upstream paths, untested on hardware), and `smoke_test.py` (run first on new environments). See `references/jianying-export.md` for workflow, timeline extraction, and track building. Requires a venv and `pip install pyJianYingDraft`.
- `publish/upload_post.py` handles social publishing via the Upload-Post API (stdlib-only Python). When the user requests social publishing (TikTok, Instagram, YouTube, LinkedIn, X, and others), follow `references/publish-upload-post.md`. Requires `UPLOAD_POST_API_KEY` and `UPLOAD_POST_USER`. Offline unit tests: `python3 -m unittest publish/test_upload_post.py`.
- `gallery/` static gallery: direct users to the online gallery at https://vincentwei1021.github.io/video-shotcraft/library.html first. To run locally, fetch sample MP4 files (excluded from git) via `gallery/fetch-media.sh`, then run `cd gallery && python3 -m http.server 4178`. Users can browse, search, and copy card names across 124 cards and 150 sample videos.
