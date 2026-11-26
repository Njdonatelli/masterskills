# Motion Workbench: Visual Guide

After delivery, edit your film in a browser. Move shots, change speed, edit text, adjust colors, add motion or SFX, and export MP4 files.
This guide covers every panel by interface area. See [references/workbench.md](../references/workbench.md) for the integration contract and authoring rules, and see [workbench/README.md](README.md) for technical notes.

## How to Open

The skill runs this command automatically at delivery wrap-up and opens your browser. You can also run it manually at any time:

```bash
node workbench/scripts/open.mjs <project-dir>     # First run installs dependencies automatically
```

- The editor opens at `http://localhost:5198/`. Opening with `?import=project` decomposes the film into tracks using the project manifest.
- Reopening the same film version keeps your prior edits. When project code changes (different content hash), the workbench re-imports and saves prior edits to undo (`⌘Z` restores them).
- Browser `localStorage` saves edits automatically across reloads. Stop the server with `kill $(cat workbench/.dev.pid)`.

## Interface Overview

![Workbench overview](docs/overview.png)

Five areas span the window from left to right and top to bottom:

| Area | Position | Function |
|---|---|---|
| Topbar | Top | Project name, Undo / Redo, Export video, Export JSON / Import, Reset demo |
| Library | Left sidebar | Film units, project media, 150 demo motion cards, sound, and themes. Click to preview, or drag to timeline |
| Preview | Center | Live Remotion Player preview and transport controls |
| Properties panel | Right sidebar | Selected clip text, font size, colors, timing, speed, and layer settings |
| Timeline | Bottom | Multi-track editing: move, trim, split, duplicate, retime, and reorder tracks |

Drag any of the three splitters to resize sidebar widths and timeline height. The workbench saves your layout sizes.

## Topbar

![Topbar](docs/topbar.png)

- **Project name**: Click to edit directly. Exported MP4 and JSON files use this name.
- **Undo / Redo** (`⌘Z` / `⇧⌘Z`): Records one step per edit gesture. Continuous edits in one control within `0.8` seconds merge into one step.
- **Export video**: Sends the project to the dev server for Remotion rendering while showing percentage progress on the button. When complete, it switches to `✓ Exported · Show file` to open the MP4 location (`workbench/exports/`). Export duration ends precisely at the last clip's end frame.
- **Export JSON / Import**: Export the project as JSON to archive, share, or paste into Remotion Studio's Props panel.
- **Reset demo**: Restores the built-in demo project (undoable).

## Library

Three library tabs provide assets. **Click any item to preview in the center, or drag it onto the timeline to add a clip.**

### Media

![Media tab](docs/library-media.png)

- **Import film**: Re-imports and splits the film from `src/workbench.ts` (one undo step).
- **Film units (add another copy)**: Lists each shot, title card, caption strip, and transition card with duration and `tunable` labels. Drag another copy onto a track to reuse that unit.
- **Media files (project public/)**: Lists images and videos from the project `public/` folder, grouped by folder.

### Motion

![Motion tab](docs/library-cards.png)

- The `Workbench` group provides `4` native parameterized cards: `Basic text`, `Title card` (Ink Press), `Caption strip`, and `Warm flash cut`. Edit their copy, colors, and font sizes in the properties panel.
- Below that, all **`150` demo motion cards** appear under gallery categories (Opening & Brand, Typography, Data, etc.). Thumbnails show static hero frames and **loop only on mouse hover** to keep the sidebar calm.
- Badges show card duration. Cards marked `tunable` expose Content & style controls in the properties panel. Any demo card placed on a track supports trimming, retiming, freezing, and layer transforms.

### Sound

The Sound tab provides Freesound search access, project audio, and BGM options.

- **Project audio**: Lists audio files from project `public/`, showing `Used ×N` badges for usage counts in the original film.
- **Freesound**: Click `Find sounds on Freesound ↗` to search for SFX, then ask the agent to download selections per [sfx-sourcing.md](../references/sfx-sourcing.md). Reopen the workbench to list new downloads under Project audio.
- **BGM options**: Includes `5` music tracks stored in `assets/audio/bgm/`.
- Audio clips on tracks support trimming in points, retiming (`playbackRate`), and volume adjustments without muting.

## Preview & Transport

![Preview area](docs/preview.png)

- The center Remotion Player matches final renders frame for frame (pixel-verified). Editing properties or dragging clips updates the preview immediately.
- Transport controls: `⏮` Go to start, `▶ / ⏸` Play / Pause (`Space`), timecode (`seconds.frames / total`), Loop switch, resolution, and frame rate.
- Click the canvas directly to play or pause. Press `←` or `→` to step one frame, or hold `Shift` to step `10` frames.
- Clicking any library item opens **Preview** mode and loops that card alone. Click `✕ Back to project` to return to the timeline preview:

![Card preview](docs/card-preview.png)

## Properties Panel

![Properties panel](docs/inspector.png)

Selecting a clip on the timeline opens three sections in the right sidebar:

- **Content & style**: Built from the card `schema` (text, multiline text, sliders, colors, selects, toggles). Film shots expose copy and color settings while hiding rhythm constants (entrance timing, easing, camera paths).
- **Timing & speed**: Start, duration (seconds), speed slider with `0.5× / 1× / 1.5× / 2×` presets, in point, and `↺ Original duration`. When card FPS differs from project FPS, a notice line reports the conversion.
- **Layer**: Opacity, Scale, Offset X, and Offset Y.

`Delete clip` at the bottom works identically to pressing `Delete`.

## Timeline

![Timeline](docs/timeline.png)

- **Toolbar**: `✂ Split` (`S`, cuts at playhead), `⧉ Duplicate` (`⌘D`), `🗑 Delete` (`Delete`), `＋ Track` (adds at top), `⤢ Fit` (zooms to fit), and Zoom slider.
- **Track headers**: Drag the left handle vertically to reorder tracks (upper tracks cover lower ones). Click `👁` to hide or show a track, or `×` to delete it. Imported films keep original z-order: `Transitions > Captions > Overlays > Shots > Music > SFX`.
- **Clips**: Drag the clip body to move horizontally (snaps automatically to adjacent clip edges) or vertically across tracks. Drag left or right edges to trim in and out points. Clip badges show duration, speed multiplier, in-point seconds, and opacity.
- **Ruler**: Click or drag the ruler to move the red playhead line.
- Clips on the same track can overlap (use separate tracks for explicit layering).

## Keyboard Shortcuts

| Key | Action |
|---|---|
| `Space` | Play / Pause |
| `← / →` | Step `1` frame (hold `Shift` for `10` frames) |
| `S` | Split selected clip at playhead |
| `⌘D` | Duplicate selected clip |
| `Delete / Backspace` | Delete selected clip |
| `⌘Z / ⇧⌘Z` | Undo / Redo |

## Typical Edit Workflow

1. After delivery, the workbench opens automatically with your film split across tracks.
2. Click `S1 Ink line open` on the timeline. In the right sidebar, edit `Wordmark` to your brand name and increase `Wordmark size`. The preview updates immediately.
3. To delay a caption, drag the caption clip right on the timeline. To make a shot slower, slide Speed to `0.8×`.
4. Drag an intro card (such as `Data Dawn Opening`) from `Motion` onto the top track. Drag a `whoosh` clip from `Sound` and align it to the card start.
5. Click `Export video`, wait for progress to reach 100%, and click `✓ Exported · Show file` to locate your MP4.

## Advanced

- Make custom films editable per property: expose context settings as `props` plus `schema` and create `src/workbench.ts` per [references/workbench.md](../references/workbench.md) §2–§3.
- Verify lossless decomposition: run `cd workbench && npm run parity` to compare imported tracks against the original render frame by frame.
- Open Remotion Studio: run `cd workbench && npm run studio` to inspect each card as a standalone composition sharing the workbench `schema`.
