# Visual Themes and Palette Editing

Open the **Themes** tab in the left sidebar. The upper section selects a preset. The lower section edits background, card surface, text, secondary text, accent, light fill, and border colors. Use the color picker or type a six-digit HEX value. Press `Enter` or leave the HEX field to apply it. The editor discards invalid input.

Available presets: Ink Press, Modern Light, Midnight, Sage, Coral, Iris, Deep Ocean, Obsidian Violet, and Vintage Kraft. Sage, Coral, and Iris replace earlier bright experiments with pale surfaces and restrained accents. Their existing IDs (`solar-pop`, `coral-burst`, `color-play`) remain compatible with saved projects. Coral's neutral surface, dark violet text, and coral accent direction draws on [Happy Hues](https://www.happyhues.co/). Those values fit this fixture rather than copying a full site.

- Project JSON and browser saves store `themeId` and optional `themeColors`. Edits support undo and redo. A continuous color-picker drag creates one undo step and keeps the active clip selected.
- Selecting another preset clears palette overrides. Clicking **Reset preset** clears overrides for the active preset. Explicit per-clip edits stay intact and take priority.
- Ink Press keeps its original raster screenshots and disables the palette editor. Select another preset to recolor both the film and demo UI assets.
- Editable presets keep the weekly heading in the report header band and place compact `36px` captions near the bottom. Explicit per-clip edits to text, size, and position still take priority.
- Themes apply only to adapted template scenes. Ordinary Gallery cards and editor chrome keep their own colors.
- The editor normalizes older projects lacking a theme marker once. Migration never infers or discards explicit edits.

## Single Palette Source

`src/themes/palettes.json` defines seven semantic colors for each editable preset. Both the scene adapter and `themes/ui.cjs` read this file. Add a palette, type ID, and manifest label to define a new preset without duplicating scene trees.

`src/themes/palette-assets.json` holds five trusted serialized demo pages and `27` crop definitions. Runtime SVG assets embed this markup inside `foreignObject` with validated HEX variables. Preview and video export share the same renderer with a bounded cache. Editing colors never runs a capture service or pixel recolor filter. Third-party screenshots still need a separately adapted source.

After modifying fixture markup or geometry, run `node scripts/build-palette-assets.cjs` from `template/`. Building requires Playwright in the development environment. Set `SHOTCRAFT_PLAYWRIGHT` and `SHOTCRAFT_BROWSER` to select an existing module and Chromium binary. This repository commits the compiled JSON, so end users skip those tools.

Optional manifest fields are `themes[].palette` and `paletteProp`, used alongside `themes`, `defaultTheme`, `themeProp`, and each unit's `themeKey`. Property resolution follows four steps in order: schema defaults, preset defaults, project palette, and explicit clip edits. Manifests without theme support keep their prior behavior.

## Direct Render

The `AiflPromo` composition accepts `theme` and optional `colors`:

```json
{"theme":"coral-burst","colors":{"accent":"#2459ad","surface":"#e1ecff"}}
```

Save this object as a props JSON file and run `npm run render -- --props=<file>`. Workbench exports store `project.themeId` and `project.themeColors` instead. Missing or unknown preset IDs revert to Ink Press.

## Verification and Provenance

Install dependencies in `workbench/` and `template/`. Run `npm run test:themes` and `npx tsc --noEmit` inside `workbench/`. Run `npx tsc --noEmit` inside `template/`. Tests check palette validation, precedence, reset, edit preservation, legacy saves, unthemed projects, history, copy, captions, and light/accent/shadow roles. PR `#80` records browser and export validation results.

This fixture depicts a fictional research workspace rather than a live service or real research results. Original assets keep their existing attribution and license terms. New fixture code and derived assets use this repository's Apache-2.0 license.

## Save, Import, and Export Palettes

Enter a palette name. Click **Save palette** to add the palette to **My themes**. Browser local storage saves up to `50` entries per manifest name independently from the timeline. Click an entry to apply it. Click its `×` button to remove it. Export a JSON file to archive or transfer a palette.

**Import palette** reads version-1 `shotcraft-palette` JSON files exported by this panel. It validates the base theme ID and all HEX fields, then applies colors without changing timeline edits. Click **Save palette** afterward to add the imported entry to **My themes**. Arbitrary color-site JSON schemas fail validation. **Export palette** downloads the active palette, name, and base theme ID. Vintage Kraft (`vintage-kraft`) keeps its procedural paper texture when saved or imported.
