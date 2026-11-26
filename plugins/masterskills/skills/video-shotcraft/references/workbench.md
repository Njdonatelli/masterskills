# Motion Workbench: Visual Post-Production After Video Delivery

`workbench/` provides a CapCut-style browser editor (multi-track timeline, media library, properties panel, live Remotion preview, and one-click export). The team ported it from the sister project `video-talkcraft`.
After the skill renders the final video, **open the workbench automatically**. Users can move shots, extend holds, edit title copy, swap SFX, adjust speed, and export MP4 files without editing `.tsx` code.

**When to trigger**: After delivering a finished video in any mode, run the command below to open the workbench. Share the URL with the user. Present items 1–3 of the delivery wrap-up afterward (see `SKILL.md`). Never wait for the user to ask.

```bash
# Run from the skill root. <project-dir> is the folder containing package.json and remotion.config.ts.
node workbench/scripts/open.mjs <project-dir>
# Links project src/ and public/ -> builds index -> starts dev server (5198) -> opens browser and imports film
```

The first run installs npm packages automatically (one-time setup taking about 1 minute). The dev server stays active in the background. Stop it with `kill $(cat workbench/.dev.pid)`.
Both skill workbenches use distinct ports (`talkcraft` on `5199`, `shotcraft` on `5198`) and can run together.

## 1. Three Editable Tiers: Supported Edits and Code Requirements

The workbench divides a film into clips (`Project → Track → Clip`), giving each clip three editable surfaces:

| Tier | What Users Can Edit | Code Requirements |
|---|---|---|
| **Timing and layers** (all clips) | Start, duration (freezes last frame past end), speed (`0.25×–4×`), in point, opacity, scale, offset, track order, hide track | Pure function of `useCurrentFrame()`, clamped tweens, no `Date.now` or `Math.random` (Rule 9). **Existing demos (`150` of `152` wired automatically, see §4) and all film shots load without edits** |
| **Content and style** (properties panel) | Copy, colors, font sizes, positions, toggles, enums edited visually | Expose context parameters as **props with defaults** and supply a `schema` field list (see §3). Demo `CONFIG` constants remain fixed until refactored |
| **Decomposed import** (split film into tracks) | Every shot, transition, caption, and SFX loads as an editable segment to move, delete, or duplicate | Provide `src/workbench.ts` (§2) sharing one timing source with `Main.tsx`. Unedited imports render identically to the original film |

This model matches `talkcraft`. `talkcraft` copies all `79` template cards into `gen/*.tsx` (`CONFIG` to `props` + `schema` while keeping rhythm constants `FIXED`). It links films via `@kbsrc`, splits `SHOTS`, `SFX_CUES`, and `WIPE_TIMES`, and writes per-shot `kscene-sNN` cards.
`shotcraft` differs in two ways. It connects `150` demo components **as-is** without maintaining duplicate files, and it defines editable shot fields via **`schema` inside the manifest**. Future property editing depends on writing shot components per §3 during production rather than editing the workbench later.

## 2. Project Integration Manifest: `src/workbench.ts`

Export a `WORKBENCH` constant matching the TypeScript shape in `workbench/src/cards/manifest.ts`. Your project file does not need to import that file if its structure matches:

```ts
export const WORKBENCH = {
  name: 'Ink Press · AIFL promo',
  fps: 30, width: 1920, height: 1080,
  total: AIFL_TOTAL,                 // Total film frames
  background: '#f2eee6',             // Outer AbsoluteFill background color in Main
  revision: undefined,               // Optional version ID. If omitted, content hash detects changes
  shots: [                           // Shots: from/duration match <Sequence> (absolute frames)
    { id: 'morning', label: 'S1 Ink line open', from: 0, duration: 220, component: SceneOpen },
    { id: 'card1', label: 'Title card 1', from: 220, duration: 55,
      component: TitleCardUnit,                     // Prop-driven wrapper component
      props: { text: 'All your team’s research, *one* place to go.' },  // Actual film values
      schema: [{ type: 'textarea', key: 'text', label: 'Copy', default: '' }],
      durationProp: 'duration',                     // Injects clip duration so exit fade adapts
      cardId: 'title-card', cardName: 'Title card' }, // Four title cards share one library card
    // ...
  ],
  transitions: [...],                // Transition layer (flash cuts / light bars), same shape
  captions: [...],                   // Captions / narration strips
  overlays: [...],                   // Full-film overlays (grids / vignettes)
  sfx: SFX.map(s => ({ from: s.from, duration: 90, src: `audio/${s.src}`, volume: s.volume })),
  bgm: [{ from: 0, duration: TOTAL, src: 'audio/bgm.mp3', volume: 0.34 }],
  order: ['transitions', 'captions', 'overlays'],   // Overlay z-order (top to bottom), default
  original: AiflMain,                // Untouched composition for parity comparison
};
```

**Example parameterization**: All six template scenes, title cards, and captions export `*_DEFAULTS` (copy, font sizes, palette). Each component reads those defaults as props. Manifest `schema` entries reference those same objects, updating screen values directly while hiding easing, timing, and camera keys. Convert demo constants (`CONFIG` or top-level `const`) into `DEFAULTS + Partial<typeof DEFAULTS>` to expose them.

**Single source of truth**: Import every manifest table (`SHOTS`, `CAPTIONS`, `SFX`, title card copy) from `Main.tsx` rather than duplicating numbers. See `template/src/workbench.ts` and `template/src/aifl/Main.tsx`. Both files share `AIFL_SHOTS`, `TITLE_CARDS`, `CAPTIONS`, `SFX`, `FLASH_CUTS`, and `sfxDuration`.

**Version check**: Opening `?import=project` triggers re-import only when saved `source` differs from `manifestKey`. The key hashes `name`, total frames, and `revision`. If you omit `revision`, it hashes manifest content (`timing`, `label`, `props`, card grouping, component `displayName`, and SFX). Changing shot timing, copy, SFX, or components creates a new version. Prior saves move onto the undo stack (`⌘Z` restores them).

**Grouping rules**: Units sharing one `cardId` (or identical `component`) share one film unit card in the library. Users can drag copies of that unit onto tracks. `label` sets the timeline display name in any language. The workbench defaults to English. It translates known labels via `workbench/src/i18n.ts` across English, Chinese, and Russian, showing unknown labels as written. Card IDs follow `proj:<kind>:<cardId|first-unit-id>`. If an explicit `cardId` collides with another group's first unit ID, later groups add a `~2` suffix and log a warning. Repeat unit IDs trigger the same suffix. Assign unique unit IDs or explicit `cardId` values instead of relying on suffixes.

**Asset paths**: Keep `sfx[].src` and similar paths relative to project `public/`. The workbench links project `public/*` into its own `public/` directory using directory junctions on Windows. When file symlinks fail with `EPERM`, it copies root files and records ownership. Switching projects deletes only unmodified managed copies while keeping user files and raising errors on name conflicts. Re-run `open.mjs <project-dir>` after updating copied source files. The `*word*` syntax in copy is Ink Press's emphasis DSL (`parseWords`). Projects can define custom DSLs because any string, number, or boolean prop works in the properties panel.

## 3. Writing Editable Shots During Production

In pipeline Phase 5, implement every shot as follows:

1. **Expose context parameters as props with defaults**: Include copy, colors, font sizes, positions, toggles, and line-delimited text DSL data. **Keep rhythm locks as constants** (entrance durations, stagger intervals, easing curves, camera paths). Exposing rhythm parameters degrades motion craft, matching `talkcraft`'s `FIXED` vs. open boundary.
2. **Use `duration` or `dur` props in component logic**: Drive exit fades from that prop. Declare `durationProp` in the manifest. Extending a clip then moves its exit fade rather than freezing early.
3. **Maintain one timing table**: `SHOTS` in `timeline.ts` or `Main.tsx` is the single source of truth. Derive and export SFX anchors, captions, and transition points from it. `workbench.ts` only imports them and adds `component` and `schema`.
4. **Write pure deterministic functions**: Never read `useVideoConfig().durationInFrames` to assume global timeline length. (`motion-lab` `useT()` normalization is the exception, and the workbench scales animation speed when clips stretch.)
5. Run `npm run parity` (§5) before delivery to verify lossless decomposition.
6. **Ensure real-time preview performance**: Player composites in real time instead of waiting for full rasterization on every frame. Large procedural gradients or `backdrop-filter` elements inside per-frame `zoom` 3D layers (`PageCam`) flicker when Chrome falls behind. Template S3's metal desk flickered in preview while every other shot stayed stable (measured via CDP screencast luminance). Branch heavy decorative layers using `getRemotionEnvironment().isRendering`. Keep full effects during export. In preview, swap solid colors or lighter substitutes with matching geometry and timing (`METAL_PREVIEW` in `SceneFlyIn.tsx`). `parity` compares rendered frames only, so the check stays valid.

Valid `schema` field types are `text`, `textarea`, `number`, `slider`, `color`, `select`, and `boolean`, defined in `workbench/src/cards/types.ts`. (`number` accepts `min`, `max`, `step`, and `unit`, while `select` accepts `options`.)

## 4. How the Shot Library (`demos/`) Appears in the Workbench

`scripts/gen-index.mjs` scans `demos/<category>/<card>/<Component>.tsx`. It registers each component exporting `<Component>: React.FC` with no required props (`150` of `152` `.tsx` files). It skips `ClipCardLooping` (requires real `.mp4` files) and `page-waterfall-wall/VerticalTicker` (helper component). Names, categories, and one-line summaries originate from gallery `library.json` and `translations.js`. Previews load `gallery/media/<style>.mp4` via `gallery/fetch-media.sh`, or loop live in Player.
Duration lookup follows this chain: exported `*_DURATION` or `*_DUR`, card `.md` `NNNf`, internal `const *DUR*`, and default `150f`. The winning source writes to `DEMO_MODULES[].durationSource`, and clips remain trimmable on the timeline.
Demo cards start with empty schemas (timing and layers editable, properties locked). To expose demo properties, convert `CONFIG` into props per §3 and export `schema`. Automatic reading of `export const schema` is a planned extension.

The workbench provides `4` native parameterized cards: `Basic text`, `Title card` (Ink Press), `Caption strip`, and `Warm flash cut`. They live in `workbench/src/cards/inkpress/` and expose copy, colors, and font sizes.

## 5. Export, Remotion Studio, and Parity Verification

- **Export video**: Clicking `Export video` in the topbar starts Remotion CLI via the dev server and renders MP4 files to `workbench/exports/`. Before rendering, it dereferences `public/` into `.render-public/` because Remotion's static server refuses symlinks. `remotion.config.ts` matches template settings: JPEG frames, ANGLE GL, concurrency `4`. Export API errors return `{ error: { code, details? } }`, and failed job polls include `error`. Valid `code` values are `alreadyRunning`, `invalidProject`, `syncFailed`, `spawnFailed`, `notFound`, and `renderFailed` (see `workbench/src/export-errors.ts`). The client localizes UI notices for English, Chinese, and Russian while keeping `lastLine` and `logTail` verbatim from logs.
- **Remotion Studio**: Run `cd workbench && npm run studio` to open Studio. Inspect `Main` (pasted project JSON), `ProjImported` (imported tracks), `ProjOriginal` (original composition), and per-card compositions with Zod schemas.
- **Parity check**: Run `npm run parity -- --frames 150,240,470,1000` (requires Python 3 and Pillow). It renders `ProjImported` and `ProjOriginal` PNGs at matching frames and compares pixels. Pixel difference `< 0.1%` passes. Exit codes: `0` match, `1` mismatch, `2` inconclusive (for example missing Pillow) to prevent false passes. Run after every manifest or `Main.tsx` timeline edit.

## 6. Known Boundaries

- Clips on the same track can overlap (use separate tracks for explicit layering). Speed changes apply uniform linear retiming without speed curves.
- Library cards (demos and native cards) run at `30fps` (`CARD_FPS`), while film units inherit manifest `fps` (`CardDef.sourceFps`). On projects with another `fps`, dragging a card converts duration and applies inverse speed via `clipDefaultsFor` to preserve pace. Media cards (`timing: "realtime"` for video, audio, and images) convert duration without retiming. Freeze frames keep `useVideoConfig().fps`. Cards timing themselves by seconds (`spring({fps})`) drift outside `30fps`, so the properties panel warns you. Film units match project `fps`. Timecodes, clip seconds, and preview padding use project `fps`.
- `open.mjs` restarts only its own dev server (verified via `.dev.pid` and process command line). If a manual server holds the port, the script exits with an error because Vite locks `@proj` at startup.
- Audio clips trim to total film duration on import. That matches how `<Sequence>` trims audio past composition end in the original render.
- Demo cards needing grayscale textures (`textures/live/*.png`) use the project's `public/textures` when present and default to `demos/_textures` otherwise. Custom project textures sharing those filenames replace demo card textures.
- Project `src/` links via symlink into the workbench, resolving `react` and `remotion` from workbench `node_modules` (`remotion 4.0.484`, `React 19`). If a project imports packages beyond `@remotion/three`, `three`, `@remotion/motion-blur`, and `@remotion/google-fonts`, install matching versions in `workbench/` first.
- Scope split with `jianying-export.md`: Use JianYing export when users want to edit further in external editing software. Use Motion Workbench when users want fast browser edits and per-shot parameterized properties (`JianYing` supports whole-segment speed changes only).
