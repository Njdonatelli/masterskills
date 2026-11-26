# `template/` — Ink Press Finished Film Template: Paper-and-Ink Morning Promo (`36.2s`)

This verified promotional video project serves as a close-replication template. Replace screenshots with captures from a web or desktop product. Adapt each shot per this guide to match template quality.

- Specs: `1920×1080` at `30fps`, `1085` frames (`36.2s`), SFX-only (no-BGM version)
- Style: Paper, ink, and amber (paper `#f2eee6`, ink text, large serif titles, amber accents)
- Run: `npm install && npx remotion studio src/index.ts` (preview) or `npx remotion render src/index.ts AiflPromo out/promo.mp4` (render)
- Verification still: `npx remotion still src/index.ts AiflPromo out/qa/f150.png --frame=150`

## 1. Film Structure (`AIFL_SHOTS` in `src/aifl/Main.tsx`)

Energy structure: brand opening (low), three feature segments alternating with title rests (medium-high and low), and a closing assembly at peak energy. Both wordmark moments (opening and closing) hold static for `1` full second after landing.

| # | Frame Range | Duration | Scene File | Content | Shot Card |
|---|---|---|---|---|---|
| 1 | 0–220 | 7.3s | `live/SceneOpen.tsx` | Ink line draw and stamped wordmark opening, dashboard wide shot, spotlight on hero card (hover, beam sweep, settle) | `brand-ink-open` / `spotlight-hero-card` (see aesthetic rules `Q2` for high-res rasterization) |
| 2 | 220–275 | 1.8s | `PaperTitleCard.tsx` | Title card 1: "All your team's research, one place to go." | `paper-title-card` |
| 3 | 275–465 | 6.3s | `live/SceneFlyIn.tsx` | Deck pile close-up orbit, card-deal grid entry, scroll, search typing, filter, click push-in | `deck-deal-flyin` / `type-and-filter` |
| 4 | 465–565 | 3.3s | `live/SceneDetail.tsx` | Detail page macro close-up with rows embedding sequentially | `row-embed` |
| 5 | 565–620 | 1.8s | `PaperTitleCard.tsx` | Title card 2: "Paper Radar…" (with `DigitRoll` numeric subtitle) | `paper-title-card` |
| 6 | 620–725 | 3.5s | `live/ScenePapers.tsx` | Paper radar list stack press and counter landing | `list-stack-press` |
| 7 | 725–775 | 1.7s | `PaperTitleCard.tsx` | Title card 3: "Every project, linked to your weekly report." | `paper-title-card` |
| 8 | 775–885 | 3.7s | `live/SceneWbr.tsx` | Self-writing weekly report typewriter reveal and past reports appearing in sidebar | `document-typewriter-reveal` |
| 9 | 885–940 | 1.8s | `PaperTitleCard.tsx` | Title card 4: "The whole team, on the same page." | `paper-title-card` |
| 10 | 940–1085 | 4.8s | `live/SceneOutroLive.tsx` | Defocus, multi-element group assembly, letterpress wordmark slam (`riser→impact→sparkle`), `1s` hold | `outro-group-photo-launch` |

Overlay layers (all managed declaratively and exported from `Main.tsx` so `src/workbench.ts` can decompose the film into tracks, see [../references/workbench.md](../references/workbench.md)):
- **TITLE_CARDS**: Copy table for four title cards (`*word*` marks amber italic emphasis parsed by `parseWords`). `card2` adds a subtitle and rolling digits.
- **CAPTIONS**: Six full-width bottom narration captions (absolute frame table), layered over feature segments only (omitted on title cards and outro).
- **FLASH_CUTS / FlashCut**: Four warm-white flash transitions (`from = cut − 5`), straddling `5f` on each side of hard cuts.
- **SFX frame table**: `30+` `{from, src, volume}` rows, each annotated with its visual action. Long `keyboard` clips trim via `Sequence` duration (`sfxDuration`: `24f` or `44f`).

## 2. Shared Foundation Components

| File | Role | Key Notes |
|---|---|---|
| `live/Scene*.tsx` · `PaperTitleCard` · `Caption` | Export `*_DEFAULTS` (copy, font sizes, palette) and read them as defaulted props. `src/workbench.ts` schemas reference the same objects, updating screen values directly while hiding easing, timing, and camera keys | Edit `DEFAULTS` first instead of scattered literals when adapting products. Colors match sRGB renders of original `oklch` tokens (ink `#13110f`, amber `#955905`, muted ink `#65635f`, deep amber `#ae6700`) |
| `live/PageCam.tsx` | 2.5D page camera (base for all real-page shots) | Interpolates `{frame,cx,cy,zoom,rotX/Y/Z,persp}` keyframes over full-page captures. Positions children in page CSS pixels matching `layout.json`. **Uses CSS `zoom` for layout scaling in 3D mode** (`transform: scale` downsamples first and blurs text, see `Q2`). Optional top gradient `dof` blur strip |
| `PaperTitleCard.tsx` | Title card pause frame | Large serif type enters word by word with amber accents. Supports `DigitRoll` numeric subtitle |
| `FlashCut.tsx` | Warm-white flash cut | Covers `10f` across hard cuts only. Never use as decorative light glare |
| `Caption.tsx` | Bottom full-width narration | Small monospace text with wide tracking and subtle entrance and exit nudges |
| `DigitRoll.tsx` | Odometer digit roll | Scrolls digits sequentially into place |
| `live-layout.json` | Page element coordinates | Stores `{x,y,w,h}` in full-page CSS pixels plus `pageH` per page. Scenes read it for flight targets, masks, and floating items |

## 3. Asset Inventory (`public/`)

- `textures/live/*.png`: Full-page `2x` screenshots (`projects-full`, `detail-full`, `papers-full`, `wbr-full`), cutouts (`card1–10`, `paper1–5`, `float-*`, `nav`), `projects-empty`, and `4x` `card4-hires`.
- `audio/*.mp3`: `11` SFX files used in this film (fixed historical dependencies, see `public/audio/ATTRIBUTION.md` for sources and unverified items).

> Note: Template screenshots depict a fictional internal research tool using fabricated demo data. Replace the entire asset set with screenshots of your target product before distributing externally.

## 4. Product Adaptation Guide (Shortest Path to Quality)

1. **Capture assets** (see [../references/pipeline.md](../references/pipeline.md) Phase 4 for capture rules, since template mode borrows capture tooling only and skips Phases 0–3):
   Copy `../assets/scripts/capture-template.mjs` into your target project. Update `BASE_URL` and selectors. Generate full-page `2x` captures, transparent element cutouts, and `layout.json`.
   Match template filenames (`projects-full`, `detail-full`, etc.) to replace `public/` files directly.
2. **Replace `layout` coordinates**: Overwrite `src/aifl/live-layout.json` with your new `layout.json`.
   All flight targets, masks, and floating cards read coordinates from this file, updating animations automatically.
3. **Adapt shot by shot** (follow Section 1 table order):
   - Read the matching shot card and scene source code in full before changing parameters.
   - Update `PageCam` keys (`cx`, `cy`, `zoom`), element cutout filenames, card counts or slot loops, and copy.
   - Keep easing curves, duration ratios, hold budgets, and SFX anchor structure untouched. Changing these ruins tuned pacing.
4. **Update copy**: Edit `TITLE_CARDS` (`*word*` marks emphasis), `CAPTIONS`, and outro brand name or tagline.
   When shot structure changes, update `src/workbench.ts` (add `scene(...)` or `title(...)`). Run `cd ../workbench && npm run parity` to check lossless decomposition.
5. **Replace SFX**: Source replacement SFX from Freesound per `../references/sfx-sourcing.md`. Download files into `public/audio/sfx/` and keep source logs.
   Keep SFX action roles and anchor structure. Update `src`, durations, and gain, then align to new file peaks.
   Keep legacy audio solely for template previews and regression checks. Honor explicit user requests to keep original sounds only after verifying licenses.
6. **Verify**: Run `npx remotion still` after editing each shot (check mid-entrance, peak, and post-settle frames).
   Render the full film after all edits. Extract frames with `ffmpeg` to review, then verify every item in [../references/aesthetic-rules.md](../references/aesthetic-rules.md).
7. **Adjust timing**: When adding or removing shots, shift `AIFL_SHOTS` `from` offsets first. Shift `CAPTIONS`, `SFX`, and `FlashCut` frames afterward.
   Finalize the visual timeline before editing the SFX table because every timeline edit shifts all SFX anchors.

## 5. Quality Checklist (Hard Requirements for Replication)

- Keep text sharp in 3D: pair `2x` full-page textures with `PageCam` layout `zoom` and `4x` close-up element captures.
- Pause after settlement: hold wordmarks for `≥30f` and hold static for `≥15f` after batch motion finishes.
- Give each animation technique at most one hero role across the video.
- Land entering elements inside real layout slots (`layout.json` coordinates) instead of leaving them floating.
- Choose cinematic SFX (`whoosh`, `impact`, `riser`, `sparkle`, `transition`). Ban game UI timbres, and end with `riser→impact→sparkle` where appropriate.
- When using BGM, deliver with-BGM and no-BGM (SFX kept) renders from one timeline. Gate `<Audio>` behind `bgm`, and pass `--props=props-nobgm.json` containing `{"bgm":false}` (shells on Windows strip inline JSON quotes).
- Ensure deterministic rendering: forbid `Math.random` and `Date.now`, and use fixed seeds for all pseudo-random values.
