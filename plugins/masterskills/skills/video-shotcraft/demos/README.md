# `demos/` — Shot Card Reference Implementations

Most shot cards point here under "Reference Implementation". Read each card first. Follow its explicit path to find the exact demo file instead of guessing from card names. These components implement tuned Remotion effects: **read the exact source code before using a card** (`SKILL.md` Principle 5).

`_legacy/` stores retired shots solely for older workbench projects. It never belongs in the active library. Never use it for new films. The library index, gallery, and smoke scans exclude it. See [`_legacy/README.md`](_legacy/README.md) for compatibility notes.

Usage: Copy the needed `.tsx` file into your Remotion project (`30fps` / `1920×1080`) and register a `Composition`. Each file exports `export const <Stem>: React.FC` alongside `<UPPER_SNAKE_CASE>_DURATION` (frame count at `30fps`):

```tsx
import { BlurSlide, BLUR_SLIDE_DURATION } from './blur-slide/BlurSlide';
<Composition id="BlurSlide" component={BlurSlide}
  durationInFrames={BLUR_SLIDE_DURATION} fps={30} width={1920} height={1080} />
```

All animations are pure deterministic functions of frame number (no `Math.random` or `Date`). In 2026-10, the library completed two revision rounds. For each shot, the author kept one version (original, pass 1 polish, or pass 2 redesign) and retired `66` shots (`shot-polish/decisions.json`). The author then unified visible logos and brand copy to `video-shotcraft` and matching taglines. When adapting a demo for your product, swap `Brand.tsx` assets for your own mark and copy.

Shared dependencies (copy any imported helper when copying a demo and update import paths):

- `_fixtures/Brand.tsx`: `video-shotcraft` brand components including the path-drawn `<ShotcraftMark>` emblem, `<ShotcraftWordmark>`, `BRAND` palette, and `PITCH` copy (`assets/brand/BRAND.md`). Depends on `react` only.
- `_fixtures/Look.tsx`: Pass-2 visual system providing `8` `LOOKS` palettes. Dark themes include `midnight`, `aurora`, `ember`, `graphite`, and `lime`. Light themes include `paper`, `porcelain`, and `sand`. It also provides `TYPE`, `type()`, `<Stage>`, `<GridFloor>`, `<Dust>`, `<Sheen>`, `<TextReveal>`, `stagger`, `springAt`, and `glow`. Imported by pass-2 demos, depending on `./Polish`.
- `_fixtures/Polish.tsx`: Polish helpers providing `EASE` Bezier curves, `ramp`, `mix`, `velocity`, and directional `SpeedBlur`. It also provides `softShadow`, `hairline`, `surface`, `Grain`, `Vignette`, and `Backdrop`. Depends on `remotion` and `react` only.
- `_fixtures/Fixtures.tsx`: Mock UI components (`FakeDashboard`, `Card`, `TitleBlock`, `G` palette) using `video-shotcraft` branding in topbars and sidebars (depends on `./Brand`). Used by ~`20` original and pass-1 demos.
- `_fixtures/Motion.tsx`: `DesignStage` using `480×270` design coordinates plus `E` easing table, `seg`, `lerp`, `rand`, and `useT`. Used by ~`12` Motion-series original and pass-1 demos (`fracture`, `bezier-source-converge-merge`, `radial-wave`, etc.).
- `_fixtures/PageCam2D.tsx`: 2.5D page camera (self-contained with the same coordinate math as template `PageCam`). Used by `spotlight-hero-card`, `type-and-filter`, `row-embed`, `list-stack-press`, and `outro-group-photo-launch`.
- `_textures/`: Real page screenshots and `live-layout.json`. Demos reading `staticFile('textures/live/xxx.png')` require copying matching files from `_textures/` into `public/textures/live/`. Affected cards: `crash-zoom-punch` (both variants), `depth-layer-moves`, `shot-transitions` (`whip-brake`), `speed-ramp-freeze` (`freeze-annotate`), `spotlight-hero-card`, `type-and-filter`, `deck-deal-flyin`, `row-embed`, `list-stack-press`, `document-typewriter-reveal`, `page-waterfall-wall`, and `outro-group-photo-launch`. Screenshots depict existing product pages (`aesthetic-rules.md` `Q1`). Page headers use `video-shotcraft` branding (`Shotcraft Weekly` on the weekly report) while remaining page content stays intact.

Four demos require `@remotion/motion-blur` (`CameraMotionBlur`). Install via `npm i @remotion/motion-blur`:

- `camera/space-camera-moves/DroneDiveLanding.tsx`
- `opening/crane-rise-reveal/CraneRiseReveal.tsx`
- `opening/fracture/Fracture.tsx`
- `opening/magician-card-flourish/MagicianCardFlourish.tsx`

Other fast motion uses velocity-driven blur (`SpeedBlur` or local helpers). `CameraMotionBlur` multisampling runs slowly and tints near-static frames gray or yellow.

Fonts: Demos use system font stacks only (`SF`, `Helvetica Neue`, `Iowan Old Style`, `Avenir Next Condensed`, `Futura` on macOS) without `@remotion/google-fonts`. Four demos hardcode letter widths or centers measured on local `SF Pro`: `letter-drop-physics`, `letterform-zoom`, `beat-step-list-theme-cycle`, and `pill-chip-slot-cycle-handled`. Switching fonts or sizes requires re-measuring per inline comments. Variable font-weight animation (`font-weight-pump`) requires system variable fonts and degrades to stepped weights when unavailable.

## Real Video Footage (`ClipCard`, `assets/lib/ClipCard.tsx`)

All `152` shot cards originally assumed generated DOM/SVG visuals or page screenshots, leaving no wrapper for real MP4 footage. `assets/lib/ClipCard` wraps video inside a rounded card. Camera rigs for rectangular cards (`spotlight-hero-card`, `magician-card-flourish`, `neon-frame-orbit-drop`, `quad-split-parallel-scenes`) then drive real footage directly. Copy `assets/lib/ClipCard.tsx` into your project to use it:

```tsx
import { ClipCard } from './assets/lib/ClipCard';

// Place footage in public/clips/demo.mp4. When shorter than the shot, pass
// loopDurationInFrames to crossfade loop (OffthreadVideo lacks a loop prop and freezes at end)
<ClipCard src="clips/demo.mp4" size={560} caption="AI generated"
  loopDurationInFrames={60} durationInFrames={120} />
```

| Parameter | Default | Description |
|---|---|---|
| `src` | Required | Video path under `public/` (resolved via `staticFile`) |
| `caption` / `captionSize` | None / `17` | Monospace subtitle below card. Raise `captionSize` to `≥32px` for small cards or wide cameras (`Q11`) |
| `size` / `radius` | `560` / `20` | Card side length (square footage) / corner radius |
| `muted` | `true` | When `false`, loop crossfades balance audio so dual tracks never stack at full gain |
| `startFrom` | `0` | Video frame index to begin playback (trim start) |
| `loopDurationInFrames` | None | Playable video duration in composition frames to enable looping |
| `loopCrossfadeInFrames` | `8` | Overlap crossfade frame count between loop cycles |
| `durationInFrames` | Composition duration | Enclosing shot duration. **Always pass this** or short shots inside long compositions render invisible layers |

Known caveats:
- Omitting `durationInFrames` computes loop layers from total composition duration (creates extra layers in short shots inside long films).
- Passing `startFrom` `≥` playable length or `step < crossfade` reverts to single-pass playback without looping.
- Looping clips work best at `30fps` in square aspect ratios (camera rigs assume square cards).

Reference demo: `demos/ui-entrance/clipcard-looping/ClipCardLooping.tsx` (regression tests three cases: `muted=false` loop, `startFrom>0` loop, and short `Sequence` in a long `Composition`).

## Testing and Verification

1. **Type checking** (`pr-checks.yml` `verify` job): `find demos -name '*.tsx'` checks all files with `tsc --noEmit --strict`. Every new demo must pass strict compilation.
2. **Render smoke test** (`assets/scripts/smoke-render-demos.py`): Scans demos exporting `_DURATION` or `_DUR` and builds `template/src/smoke-root.tsx`. It renders frame `0` for each demo with `remotion still`, requiring non-empty output and zero crashes. This catches demos that compile cleanly yet fail at runtime (invalid composition IDs, missing imports, missing textures). Run full checks locally:

   ```bash
   # Requires template dependencies and motion-blur (installed temporarily in CI)
   cd template && npm ci && npm i --no-save "@remotion/motion-blur@$(node -p "require('./package.json').dependencies.remotion")"
   cd .. && python3 assets/scripts/smoke-render-demos.py        # Full suite
   python3 assets/scripts/smoke-render-demos.py --subset BlurSlide,GlitchCycle  # Subset
   python3 assets/scripts/smoke-render-demos.py --list          # List renderable demos
   ```

   Passing missing or invalid names to `--subset` exits with code `1` and an explicit error.
   The script skips demos requiring real MP4 footage (such as `ClipCardLooping` reading `public/clips/`) and logs them without failing full runs.
